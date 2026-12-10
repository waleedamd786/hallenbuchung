"""at01_cdp: Automatisierter Browserlauf zu AT-01 (Anmelden, Abmelden).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 06.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-01, AK-01.1, AK-01.2, UC-01, NFR-03; Issues #26, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at01_cdp.py <projektpfad> <arbeitsordner>
"""

import base64
import json
import os
import secrets
import socket
import struct
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

PROJEKT = Path(sys.argv[1])
ARBEIT = Path(sys.argv[2])
PY = PROJEKT / ".venv" / "Scripts" / "python.exe"
FLASK = PROJEKT / ".venv" / "Scripts" / "flask.exe"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
APP_PORT = 5057
CDP_PORT = 9337
BASIS = f"http://127.0.0.1:{APP_PORT}"
# Dokumentierte fiktive Demo-Zugangsdaten (README); nicht ausgeben.
EMAIL, PASSWORT = "demo1@example.test", "Demo1-Passwort!"

ergebnisse = []


def protokoll(schritt, erwartet, ok, beobachtet):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append((schritt, ok, beobachtet))
    print(f"Schritt {schritt}: {'OK' if ok else 'ABWEICHUNG'} | {beobachtet}")


class WebSocket:
    """Minimaler WebSocket-Client für das DevTools-Protokoll."""
    def __init__(self, url):
        """Verbinde mit ``url`` und prüfe den Handshake (Status 101)."""
        host_port, pfad = url[len("ws://"):].split("/", 1)
        host, port = host_port.split(":")
        self.s = socket.create_connection((host, int(port)), timeout=20)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(
            (f"GET /{pfad} HTTP/1.1\r\nHost: {host_port}\r\n"
             "Upgrade: websocket\r\nConnection: Upgrade\r\n"
             f"Sec-WebSocket-Key: {key}\r\n"
             "Sec-WebSocket-Version: 13\r\n\r\n").encode())
        antwort = b""
        while b"\r\n\r\n" not in antwort:
            antwort += self.s.recv(1)
        # Explizite Prüfung statt assert: bliebe bei python -O sonst
        # wirkungslos und ein fehlgeschlagener Handshake unbemerkt.
        if b" 101 " not in antwort.split(b"\r\n")[0]:
            raise ConnectionError(
                f"WebSocket-Handshake fehlgeschlagen: {antwort!r}")

    def senden(self, text):
        """Sende ``text`` als maskierten WebSocket-Textrahmen."""
        daten = text.encode()
        kopf = bytearray([0x81])
        n = len(daten)
        if n < 126:
            kopf.append(0x80 | n)
        elif n < 65536:
            kopf.append(0x80 | 126)
            kopf += struct.pack(">H", n)
        else:
            kopf.append(0x80 | 127)
            kopf += struct.pack(">Q", n)
        maske = os.urandom(4)
        kopf += maske
        self.s.sendall(bytes(kopf) + bytes(
            b ^ maske[i % 4] for i, b in enumerate(daten)))

    def _lesen(self, n):
        puffer = b""
        while len(puffer) < n:
            teil = self.s.recv(n - len(puffer))
            if not teil:
                raise ConnectionError("WebSocket geschlossen")
            puffer += teil
        return puffer

    def empfangen(self):
        """Empfange die nächste vollständige Nachricht als Text."""
        nutzdaten = b""
        while True:
            b1, b2 = self._lesen(2)
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._lesen(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._lesen(8))[0]
            nutzdaten += self._lesen(n)
            if b1 & 0x80:
                return nutzdaten.decode()


class Cdp:
    """Aufrufe und Ereignisse des Chrome-DevTools-Protokolls (CDP)."""
    def __init__(self, ws):
        """Merke Verbindung, Aufrufnummer und gepufferte Ereignisse."""
        self.ws, self.nr, self.ereignisse = ws, 0, []

    def rufe(self, methode, **params):
        """Rufe die CDP-Methode ``methode`` auf; liefere das Ergebnis.

        Zwischendurch eintreffende Ereignisse werden gepuffert; eine
        Fehlerantwort löst ``RuntimeError`` aus.
        """
        self.nr += 1
        self.ws.senden(json.dumps(
            {"id": self.nr, "method": methode, "params": params}))
        while True:
            m = json.loads(self.ws.empfangen())
            if m.get("id") == self.nr:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m.get("result", {})
            self.ereignisse.append(m)

    def warte_auf(self, name, timeout=15):
        """Warte bis zu ``timeout`` s auf das CDP-Ereignis ``name``."""
        ende = time.time() + timeout
        while time.time() < ende:
            for i, m in enumerate(self.ereignisse):
                if m.get("method") == name:
                    del self.ereignisse[: i + 1]
                    return m
            self.ereignisse.append(json.loads(self.ws.empfangen()))
        raise TimeoutError(name)

    def js(self, ausdruck):
        """Werte ``ausdruck`` im Browser aus und liefere den Wert."""
        r = self.rufe("Runtime.evaluate", expression=ausdruck,
                      returnByValue=True)
        return r["result"].get("value")

    def lade(self, aktion):
        """Führe ``aktion`` aus und warte, bis die Seite geladen ist."""
        self.ereignisse.clear()
        aktion()
        self.warte_auf("Page.loadEventFired")
        time.sleep(0.2)


def warte_auf_http(url, timeout=30):
    """Warte, bis ``url`` per HTTP antwortet (Serverstart)."""
    ende = time.time() + timeout
    while time.time() < ende:
        try:
            return urllib.request.urlopen(url, timeout=2).read()
        except OSError:
            time.sleep(0.3)
    raise TimeoutError(url)


def tippen(cdp, selektor, text):
    """Leere das Feld ``selektor`` und gib ``text`` per Tastatur ein."""
    cdp.js(f"(e=>{{e.value='';e.focus();}})"
           f"(document.querySelector('{selektor}'))")
    cdp.rufe("Input.insertText", text=text)


def anmelden(cdp, email, passwort):
    """Melde ``email`` über das geöffnete Anmeldeformular an."""
    tippen(cdp, "#email", email)
    tippen(cdp, "#passwort", passwort)
    cdp.lade(lambda: cdp.js(
        "document.querySelector('form[action$=\"/anmelden\"] "
        "button').click()"))


def zustand(cdp):
    """Liefere URL, Text, Meldung und Anmeldestatus der Seite."""
    return cdp.js(
        "({url: location.href, text: document.body.innerText,"
        " alert: (document.querySelector('[role=alert]')||{}).innerText"
        " || null,"
        " abmelden: !!document.querySelector("
        "'form[action$=\"/abmelden\"] button'),"
        " anmeldelink: !!document.querySelector("
        "'a[href$=\"/anmelden\"]')})")


def main():
    """Führe AT-01 mit eigener Datenbank aus und gib das Urteil aus."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / "db" / "hallenbuchung.db"
    umgebung = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db))
    server = subprocess.Popen(
        [str(FLASK), "--app", "hallenbuchung", "run",
         "--port", str(APP_PORT)],
        cwd=PROJEKT, env=umgebung,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    chrome = subprocess.Popen(
        [CHROME, "--headless=new", f"--remote-debugging-port={CDP_PORT}",
         f"--user-data-dir={ARBEIT / 'chrome-profil'}",
         "--no-first-run", "--no-default-browser-check", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        warte_auf_http(BASIS + "/")
        version = json.loads(warte_auf_http(
            f"http://127.0.0.1:{CDP_PORT}/json/version"))
        print("Browser:", version["Browser"], "|", version["User-Agent"])
        ziele = json.loads(warte_auf_http(
            f"http://127.0.0.1:{CDP_PORT}/json"))
        seite = next(z for z in ziele if z["type"] == "page")
        cdp = Cdp(WebSocket(seite["webSocketDebuggerUrl"]))
        cdp.rufe("Page.enable")

        # 1
        cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + "/anmelden"))
        f = cdp.js("({e: !!document.querySelector('#email'),"
                   " p: !!document.querySelector('#passwort'),"
                   " t: (document.querySelector("
                   "'input[name=csrf_token]')||{}).value||''})")
        z = zustand(cdp)
        protokoll(1, "", f["e"] and f["p"] and len(f["t"]) > 20
                  and z["anmeldelink"] and not z["abmelden"],
                  f"Felder E-Mail/Passwort vorhanden, CSRF-Token "
                  f"{len(f['t'])} Zeichen, Link 'Anmelden' sichtbar")
        # 2
        anmelden(cdp, EMAIL, "Falsches-Passwort!")
        z2 = zustand(cdp)
        protokoll(2, "", z2["alert"] is not None and not z2["abmelden"],
                  f"Meldung '{z2['alert']}', weiterhin Gast")
        # 3
        anmelden(cdp, "nobody@example.test", "Beliebig-123")
        z3 = zustand(cdp)
        protokoll(3, "", z3["alert"] == z2["alert"]
                  and not z3["abmelden"],
                  f"Meldung identisch mit Schritt 2: "
                  f"{z3['alert'] == z2['alert']}, weiterhin Gast")
        # 4
        anmelden(cdp, " Demo1@Example.test ", PASSWORT)
        z4 = zustand(cdp)
        protokoll(4, "", z4["url"] == BASIS + "/" and z4["abmelden"]
                  and f"Angemeldet als {EMAIL}" in z4["text"],
                  f"URL {z4['url'].replace(BASIS, '')}, Kopfzeile "
                  f"'Angemeldet als …' und 'Abmelden' sichtbar: "
                  f"{z4['abmelden']}")
        kekse = cdp.rufe("Network.getCookies",
                         urls=[BASIS])["cookies"]
        print("Cookies:", [(k["name"], "httpOnly" if k["httpOnly"]
                            else "lesbar", k.get("sameSite")) for k in kekse])
        # 5
        cdp.lade(lambda: cdp.rufe("Page.reload"))
        z5 = zustand(cdp)
        protokoll(5, "", z5["abmelden"]
                  and f"Angemeldet als {EMAIL}" in z5["text"],
                  "nach Neuladen weiterhin angemeldet")
        # 6
        cdp.lade(lambda: cdp.js(
            "document.querySelector('form[action$=\"/abmelden\"] "
            "button').click()"))
        z6 = zustand(cdp)
        protokoll(6, "", z6["url"] == BASIS + "/" and not z6["abmelden"]
                  and z6["anmeldelink"]
                  and "Angemeldet als" not in z6["text"],
                  "Startseite im Gaststatus, Link 'Anmelden' sichtbar")
        # 7
        cdp.js("history.back()")
        time.sleep(1.0)
        nach_zurueck = zustand(cdp)
        cdp.lade(lambda: cdp.rufe("Page.reload"))
        z7 = zustand(cdp)
        protokoll(7, "", not z7["abmelden"]
                  and "Angemeldet als" not in z7["text"],
                  f"nach Zurück: {nach_zurueck['url'].replace(BASIS, '')}"
                  f" (Abmelden-Schaltfläche sichtbar: "
                  f"{nach_zurueck['abmelden']}); nach Neuladen Gast")
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)

    # 8
    db8 = ARBEIT / "db8" / "hallenbuchung.db"
    umgebung8 = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                     HALLENBUCHUNG_DATENBANK=str(db8))
    umgebung8.pop("HALLENBUCHUNG_SECRET_KEY", None)
    lauf = subprocess.run(
        [str(FLASK), "--app", "hallenbuchung", "run",
         "--port", str(APP_PORT + 1)],
        check=False, cwd=PROJEKT, env=umgebung8, capture_output=True,
        text=True,
        timeout=60)
    ausgabe = (lauf.stdout + lauf.stderr).strip().splitlines()
    meldung = next((z for z in reversed(ausgabe)
                    if "SECRET_KEY" in z), "")
    protokoll(8, "", lauf.returncode != 0
              and "Kein SECRET_KEY gesetzt" in meldung
              and not db8.parent.exists(),
              f"Exitcode {lauf.returncode}; letzte Meldung: "
              f"'{meldung.strip()}'; Datenbankordner angelegt: "
              f"{db8.parent.exists()}")

    print("GESAMT:", "bestanden" if all(ok for _, ok, _ in ergebnisse)
          and len(ergebnisse) == 8 else "nicht bestanden")


if __name__ == "__main__":
    main()
