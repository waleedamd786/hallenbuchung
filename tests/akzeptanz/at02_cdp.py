"""at02_cdp: Automatisierter Browserlauf zu AT-02 (Hallenübersicht).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 06.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-02.1, REQ-02.2, AK-02.1, AK-02.2, UC-02; Issues #27, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at02_cdp.py <projektpfad> <arbeitsordner>
"""

import base64
import json
import os
import secrets
import socket
import sqlite3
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
APP_PORT = 5058
CDP_PORT = 9338
BASIS = f"http://127.0.0.1:{APP_PORT}"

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



def ansicht(cdp):
    """Lies Hallenliste, Filterzustand und Hinweise der Übersicht."""
    return cdp.js(
        "({url: location.href.replace(location.origin, ''),"
        " zeilen: [...document.querySelectorAll('#hallen > li')]"
        "  .map(k => [k.querySelector('h3').innerText.trim(),"
        "   ...[...k.querySelectorAll('dd')].slice(0, 1)"
        "     .map(d => d.innerText.trim())]),"
        " auswahl: document.querySelector('#stadt').value,"
        " optionen: [...document.querySelectorAll('#stadt option')]"
        "   .map(o => o.value),"
        " leer: (document.querySelector('#keine-hallen')||{}).innerText"
        "   || null,"
        " zuruecksetzen: !!document.querySelector('#filter-zuruecksetzen'),"
        " chip: (document.querySelector('#aktiver-filter')||{}).innerText"
        "   || null,"
        " demo: document.body.innerText.includes('Demo-Halle'),"
        " gast: !!document.querySelector('a[href$=\"/anmelden\"]')"
        "   && !document.body.innerText.includes('Angemeldet als')})")


def waehle_stadt(cdp, stadt):
    """Wähle ``stadt`` im Stadtfilter und sende das Formular ab."""
    cdp.js(f"document.querySelector('#stadt').value = '{stadt}'")
    cdp.lade(lambda: cdp.js(
        "document.querySelector('form[method=get] button').click()"))


# Seit #75 (Entscheidung des Projektverantwortlichen) nur noch die
# 30 realen Hallen. Erwartete Listen liest der Test per SQL aus der
# isolierten Datenbank, nicht aus der Anwendung.
ANZAHL_HALLEN = 30
STADT_OHNE_HALLE = "Hamburg"


def hallen_sql(db, stadt=None):
    """Liefere [Name, Stadt] der Hallen, optional nur aus ``stadt``."""
    with sqlite3.connect(db) as conn:
        zeilen = conn.execute(
            "SELECT name, stadt FROM halle ORDER BY id").fetchall()
    return [[n, s] for n, s in zeilen if stadt is None or s == stadt]


def main():
    """Führe AT-02 mit eigener Datenbank aus und gib das Urteil aus."""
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

        alle = hallen_sql(str(db))
        staedte = sorted({s for _, s in alle})
        # 1 Als Gast öffnen
        cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + "/"))
        a1 = ansicht(cdp)
        protokoll(1, "", a1["url"] == "/" and a1["gast"],
                  f"URL {a1['url']}, Gaststatus (Link 'Anmelden', kein "
                  f"Anmeldestatus): {a1['gast']}; keine Weiterleitung")
        # 2 Alle Hallen
        protokoll(2, "", a1["zeilen"] == alle
                  and len(alle) == ANZAHL_HALLEN and not a1["demo"]
                  and a1["optionen"] == ["", *staedte]
                  and a1["auswahl"] == "" and not a1["zuruecksetzen"],
                  f"{len(a1['zeilen'])} Karten wie SQL ({len(alle)}), keine "
                  f"Demo-Halle: {not a1['demo']}; Auswahl '{a1['auswahl']}' "
                  f"(Alle Städte); Optionen {a1['optionen']}")
        # 3 Flensburg wählen
        waehle_stadt(cdp, "Flensburg")
        a3 = ansicht(cdp)
        protokoll(3, "", a3["url"] == "/?stadt=Flensburg&plz="
                  and a3["auswahl"] == "Flensburg",
                  f"URL {a3['url']}; Auswahl bleibt '{a3['auswahl']}'")
        # 4 Nur Flensburg
        protokoll(4, "", a3["zeilen"] == hallen_sql(str(db), "Flensburg")
                  and a3["zuruecksetzen"],
                  f"Zeilen {a3['zeilen']}; Link 'Filter zurücksetzen' "
                  f"sichtbar: {a3['zuruecksetzen']}")
        # 5 Heide wählen
        waehle_stadt(cdp, "Heide")
        a5 = ansicht(cdp)
        protokoll(5, "", a5["url"] == "/?stadt=Heide&plz="
                  and a5["auswahl"] == "Heide",
                  f"URL {a5['url']}; Auswahl bleibt '{a5['auswahl']}'")
        # 6 Nur Heide
        protokoll(6, "", a5["zeilen"] == hallen_sql(str(db), "Heide")
                  and a5["zuruecksetzen"],
                  f"Zeilen {a5['zeilen']}")
        # 7 Filter zurücksetzen
        cdp.lade(lambda: cdp.js(
            "document.querySelector('#filter-zuruecksetzen').click()"))
        a7 = ansicht(cdp)
        protokoll(7, "", a7["url"] == "/" and a7["auswahl"] == ""
                  and a7["zeilen"] == alle
                  and not a7["zuruecksetzen"],
                  f"URL {a7['url']}; Auswahl '{a7['auswahl']}'; "
                  f"{len(a7['zeilen'])} Hallen")
        # 8 Leeres Ergebnis (Stadt ohne Halle, per URL)
        cdp.lade(lambda: cdp.rufe("Page.navigate",
                                  url=BASIS + f"/?stadt={STADT_OHNE_HALLE}"))
        a8 = ansicht(cdp)
        protokoll(8, "", a8["zeilen"] == []
                  and STADT_OHNE_HALLE not in staedte
                  and (a8["leer"] or "").startswith("Keine Halle gefunden")
                  and STADT_OHNE_HALLE in (a8["chip"] or "")
                  and a8["zuruecksetzen"],
                  f"URL {a8['url']}; keine Hallenzeile; Hinweis "
                  f"'{a8['leer']}'; Filter genannt: '{a8['chip']}'; "
                  f"Zurücksetzen sichtbar: "
                  f"{a8['zuruecksetzen']}")
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)

    print("GESAMT:", "bestanden" if all(ok for _, ok, _ in ergebnisse)
          and len(ergebnisse) == 8 else "nicht bestanden")


if __name__ == "__main__":
    main()
