"""at04_cdp_v2: Automatisierter Browserlauf zu AT-04 (Buchen).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Enthält die gemeinsamen CDP-Hilfen der übrigen Skripte.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-04 einschließlich REQ-04.4, AK-04.1 bis AK-04.7,
UC-04, NFR-02; Issues #29, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at04_cdp_v2.py <projektpfad> <arbeitsordner>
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
APP_PORT = 5070
CDP_PORT = 9340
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




import http.cookiejar
import re
import sqlite3
import urllib.parse
from datetime import date

EMAIL2, PASSWORT2 = "demo2@example.test", "Demo2-Passwort!"
# Festes Szenariodatum (AK-04.5 bis AK-04.7), über HEUTE vorgegeben.
SZENARIO_HEUTE = date(2026, 12, 10)
HINWEIS_VERGANGEN = "Vergangene Tage können nicht gebucht werden."
klicks = []


def klicke(cdp, selektor, zaehlen=None):
    """Echter Mausklick (gedrückt/losgelassen) auf die Elementmitte."""
    pos = cdp.js(
        f"(e => {{ e.scrollIntoView({{block: 'center'}});"
        f" const r = e.getBoundingClientRect();"
        f" return [r.x + r.width / 2, r.y + r.height / 2]; }})"
        f"(document.querySelector({json.dumps(selektor)}))")
    if pos is None:
        raise RuntimeError(f"Element nicht gefunden: {selektor} auf "
                           f"{cdp.js('location.href')}")
    x, y = pos

    def aktion():
        for typ in ("mousePressed", "mouseReleased"):
            cdp.rufe("Input.dispatchMouseEvent", type=typ, x=x, y=y,
                     button="left", clickCount=1)
    cdp.lade(aktion)
    if zaehlen:
        klicks.append(zaehlen)


def anmelden(cdp, email, passwort):
    """Öffne das Anmeldeformular und melde ``email`` per Klick an."""
    cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + "/anmelden"))
    tippen(cdp, "#email", email)
    tippen(cdp, "#passwort", passwort)
    klicke(cdp, 'form[action$="/anmelden"] button')


def abmelden(cdp):
    """Melde per echtem Klick auf „Abmelden“ ab."""
    klicke(cdp, 'form[action$="/abmelden"] button')


def ansicht(cdp):
    """Lies Status, Buchen-Formulare, Meldungen und Nutzer der Seite."""
    return cdp.js(
        "({url: location.pathname + location.search,"
        " titel: (document.querySelector('h1')||{}).innerText,"
        " seitentitel: document.title,"
        " status: Object.fromEntries([...document.querySelectorAll("
        "'#zeitfenster li[data-status]')].map(r => "
        "[r.dataset.nummer, r.dataset.status])),"
        " buttons: [...document.querySelectorAll("
        "'form[action$=\"/buchen\"]')].map(f => f.getAttribute('action')),"
        " meldungen: [...document.querySelectorAll('#meldungen p')]"
        "   .map(p => p.className + ':' + p.innerText),"
        " anmeldehinweis: !!document.querySelector('#anmeldehinweis'),"
        " nutzer: (document.querySelector('header nav span')||{})"
        "   .innerText || null})")


def buchungen(db):
    """Liefere alle Buchungen der Testdatenbank (Orakel per SQL)."""
    with sqlite3.connect(db) as conn:
        return conn.execute(
            "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer"
            " FROM buchung ORDER BY id").fetchall()


def http_buchen(email, passwort, halle, nummer, tag):
    """Zweiter, unabhängiger Nutzer bucht über HTTP (echte App)."""
    jar = http.cookiejar.CookieJar()
    oeffner = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(jar))
    html = oeffner.open(BASIS + "/anmelden").read().decode()
    token = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    oeffner.open(BASIS + "/anmelden", urllib.parse.urlencode(
        {"csrf_token": token, "email": email,
         "passwort": passwort}).encode())
    html = oeffner.open(
        f"{BASIS}/hallen/{halle}/zeitfenster?datum={tag}").read().decode()
    token = re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
    antwort = oeffner.open(
        f"{BASIS}/hallen/{halle}/zeitfenster/{nummer}/buchen",
        urllib.parse.urlencode({"csrf_token": token,
                                "datum": tag}).encode())
    return antwort.read().decode()


def main():
    """Führe AT-04 mit eigener Datenbank aus und gib das Urteil aus."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / "db" / "hallenbuchung.db"
    umgebung = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db))
    umgebung["AT04_HEUTE"] = SZENARIO_HEUTE.isoformat()
    server = subprocess.Popen(
        [str(PY), str(Path(__file__).with_name("starter.py")),
         str(APP_PORT)],
        cwd=PROJEKT, env=umgebung,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    chrome = subprocess.Popen(
        [CHROME, "--headless=new", f"--remote-debugging-port={CDP_PORT}",
         f"--user-data-dir={ARBEIT / 'chrome-profil'}",
         "--window-size=1280,900",
         "--no-first-run", "--no-default-browser-check", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        warte_auf_http(BASIS + "/")
        version = json.loads(warte_auf_http(
            f"http://127.0.0.1:{CDP_PORT}/json/version"))
        print("Browser:", version["Browser"])
        ziele = json.loads(warte_auf_http(
            f"http://127.0.0.1:{CDP_PORT}/json"))
        seite = next(z for z in ziele if z["type"] == "page")
        cdp = Cdp(WebSocket(seite["webSocketDebuggerUrl"]))
        cdp.rufe("Page.enable")
        db = str(db)
        heute = SZENARIO_HEUTE
        print("Systemdatum:", date.today().isoformat(),
              "| Anwendungsdatum (HEUTE):", heute.isoformat())

        # 1 Anmeldung demo1 -> Hallenübersicht (Startpunkt NFR-02)
        anmelden(cdp, EMAIL, PASSWORT)
        a1 = ansicht(cdp)
        protokoll(1, "", a1["url"] == "/" and a1["seitentitel"].startswith(
                  "Hallenübersicht") and "demo1" in (a1["nutzer"] or ""),
                  f"URL {a1['url']}; Titel '{a1['titel']}'; "
                  f"'{a1['nutzer']}'")
        # 2 Klick 1: Halle wählen
        klicke(cdp, 'a[href="/hallen/4/zeitfenster"]',
               "Klick 1: Hallenlink 'Zeitfenster anzeigen' (Halle 4)")
        a2 = ansicht(cdp)
        links = cdp.js("[...document.querySelectorAll('#schnellauswahl a')]"
                       ".map(a => a.innerText + '=' + a.getAttribute('href'))")
        protokoll(2, "", a2["url"] == "/hallen/4/zeitfenster"
                  and len(links) == 7 and not a2["buttons"]
                  and links[0].endswith("datum=2026-12-10")
                  and links[-1].endswith("datum=2026-12-16"),
                  f"URL {a2['url']}; Schnellauswahl {links}")
        # 3 Klick 2: Datum per Schnellauswahl (erster Link = heute)
        ziel_tag = heute.isoformat()
        klicke(cdp, f'#schnellauswahl a[href$="datum={ziel_tag}"]',
               f"Klick 2: Datumslink {heute:%d.%m.}")
        a3 = ansicht(cdp)
        protokoll(3, "", a3["url"] == f"/hallen/4/zeitfenster?datum="
                  f"{ziel_tag}" and len(a3["buttons"]) == 5
                  and set(a3["status"].values()) == {"frei"},
                  f"URL {a3['url']}; Status {a3['status']}; "
                  f"{len(a3['buttons'])} Buchen-Buttons")
        # 4 Klick 3: Buchen 18-19 Uhr (Zeitfenster 2)
        vorher = buchungen(db)
        klicke(cdp, 'form[action="/hallen/4/zeitfenster/2/buchen"] button',
               "Klick 3: 'Buchen' bei 18:00-19:00")
        a4 = ansicht(cdp)
        nachher = buchungen(db)
        protokoll(4, "", len(klicks) == 3 and a4["status"]["2"] == "belegt"
                  and any(m.startswith("meldung-erfolg:")
                          for m in a4["meldungen"])
                  and "/hallen/4/zeitfenster/2/buchen" not in a4["buttons"],
                  f"Klicks {len(klicks)}; URL {a4['url']}; Meldungen "
                  f"{a4['meldungen']}; Status 2: {a4['status']['2']}")
        protokoll(5, "", vorher == [] and len(nachher) == 1
                  and nachher[0][1:] == (ziel_tag, 1, 4, 2),
                  f"DB vorher {vorher}; nachher {nachher}")
        # 6 Neuladen (PRG): keine zweite Buchung
        cdp.lade(lambda: cdp.rufe("Page.reload"))
        a6 = ansicht(cdp)
        protokoll(6, "", buchungen(db) == nachher and not a6["meldungen"],
                  f"Nach Reload: DB unverändert {buchungen(db) == nachher};"
                  f" Meldungen {a6['meldungen']}")
        # 7 Wiederholter Versuch auf veralteter Seite (demo2)
        abmelden(cdp)
        anmelden(cdp, EMAIL2, PASSWORT2)
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate",
            url=f"{BASIS}/hallen/4/zeitfenster?datum={ziel_tag}"))
        a7a = ansicht(cdp)
        http_buchen(EMAIL, PASSWORT, 4, 3, ziel_tag)
        stand7 = buchungen(db)
        klicke(cdp, 'form[action="/hallen/4/zeitfenster/3/buchen"] button')
        a7 = ansicht(cdp)
        protokoll(7, "", a7a["status"]["3"] == "frei"
                  and any(m.startswith("meldung-fehler:") and "belegt" in m
                          for m in a7["meldungen"])
                  and a7["status"]["3"] == "belegt"
                  and buchungen(db) == stand7 and len(stand7) == 2
                  and stand7[1][2] == 1,
                  f"vorher Status 3 {a7a['status']['3']}; Meldungen "
                  f"{a7['meldungen']}; Status 3 nachher "
                  f"{a7['status']['3']}; DB {buchungen(db)}")
        # 8 Untergeschobene nutzer_id im Formular (demo2 angemeldet)
        cdp.js("(f => { const i = document.createElement('input');"
               " i.type='hidden'; i.name='nutzer_id'; i.value='1';"
               " f.appendChild(i); })(document.querySelector("
               "'form[action=\"/hallen/4/zeitfenster/4/buchen\"]'))")
        klicke(cdp, 'form[action="/hallen/4/zeitfenster/4/buchen"] button')
        neu = buchungen(db)[-1]
        protokoll(8, "", len(buchungen(db)) == 3 and neu[2] == 2
                  and buchungen(db)[:2] == stand7,
                  f"Neue Buchung {neu} (nutzer_id {neu[2]}); bisherige "
                  f"unverändert {buchungen(db)[:2] == stand7}")
        # 9 Buchung per GET
        stand9 = buchungen(db)
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate", url=f"{BASIS}/hallen/4/zeitfenster/5/buchen"
            f"?datum={ziel_tag}"))
        titel9 = cdp.js("document.title + ' | ' + document.body.innerText"
                        ".slice(0, 60)")
        protokoll(9, "", (buchungen(db) == stand9 and "405" in titel9)
                  or ("Method Not Allowed" in titel9
                      and buchungen(db) == stand9),
                  f"Antwort: {titel9!r}; DB unverändert "
                  f"{buchungen(db) == stand9}")
        # 10 Gast: keine Buttons, Hinweis; Gast-POST abgelehnt
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate",
            url=f"{BASIS}/hallen/4/zeitfenster?datum={ziel_tag}"))
        abmelden(cdp)
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate",
            url=f"{BASIS}/hallen/4/zeitfenster?datum={ziel_tag}"))
        a10 = ansicht(cdp)
        cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + "/anmelden"))
        cdp.js("(() => { const f = document.createElement('form');"
               " f.method='post'; f.action='/hallen/4/zeitfenster/5/buchen';"
               " const t = document.querySelector('[name=csrf_token]')"
               ".cloneNode(); f.appendChild(t);"
               f" const d = document.createElement('input'); d.name='datum';"
               f" d.value='{ziel_tag}'; f.appendChild(d);"
               " const b = document.createElement('button'); b.id='gastpost';"
               " b.textContent='x'; f.appendChild(b);"
               " document.body.appendChild(f); })()")
        klicke(cdp, "#gastpost")
        a10b = ansicht(cdp)
        protokoll(10, "", not a10["buttons"] and a10["anmeldehinweis"]
                  and a10b["url"] == "/anmelden"
                  and any("anmelden" in m for m in a10b["meldungen"])
                  and buchungen(db) == stand9,
                  f"Gast: Buttons {a10['buttons']}, Hinweis "
                  f"{a10['anmeldehinweis']}; Gast-POST -> {a10b['url']} "
                  f"{a10b['meldungen']}; DB unverändert "
                  f"{buchungen(db) == stand9}")
        # 11 AK-04.5 über die Oberfläche: demo1, 09.12.2026, 18-19 Uhr
        anmelden(cdp, EMAIL, PASSWORT)
        gestern = "2026-12-09"
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate",
            url=f"{BASIS}/hallen/4/zeitfenster?datum={gestern}"))
        a11a = ansicht(cdp)
        stand11 = buchungen(db)
        klicke(cdp, 'form[action="/hallen/4/zeitfenster/2/buchen"] button')
        a11 = ansicht(cdp)
        protokoll(11, "", "/hallen/4/zeitfenster/2/buchen" in a11a["buttons"]
                  and a11["url"] == f"/hallen/4/zeitfenster?datum={gestern}"
                  and a11["meldungen"] == [
                      f"meldung-fehler:{HINWEIS_VERGANGEN}"]
                  and a11["status"]["2"] == "frei"
                  and buchungen(db) == stand11,
                  "Formular angeboten "
                  f"{'/hallen/4/zeitfenster/2/buchen' in a11a['buttons']}; "
                  f"URL {a11['url']}; Meldungen {a11['meldungen']}; "
                  f"Status 2 {a11['status']['2']}; DB unverändert "
                  f"{buchungen(db) == stand11} ({len(stand11)} Buchungen)")
        # 12 AK-04.5 als direkte HTTP-Anfrage ohne Zeitfensterseite
        jar = http.cookiejar.CookieJar()
        oeffner = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(jar))
        html = oeffner.open(BASIS + "/anmelden").read().decode()
        token = re.search(r'name="csrf_token" value="([^"]+)"',
                          html).group(1)
        oeffner.open(BASIS + "/anmelden", urllib.parse.urlencode(
            {"csrf_token": token, "email": EMAIL,
             "passwort": PASSWORT}).encode())
        # Die Anmeldung leert die Session; das Token neu lesen.
        html = oeffner.open(BASIS + "/").read().decode()
        token = re.search(r'name="csrf_token" value="([^"]+)"',
                          html).group(1)
        antwort = oeffner.open(
            f"{BASIS}/hallen/4/zeitfenster/2/buchen",
            urllib.parse.urlencode({"csrf_token": token,
                                    "datum": gestern}).encode())
        html12 = antwort.read().decode()
        protokoll(12, "", HINWEIS_VERGANGEN in html12
                  and "wurde für dich gebucht" not in html12
                  and antwort.geturl().endswith(f"datum={gestern}")
                  and buchungen(db) == stand11,
                  f"Ziel {antwort.geturl()}; Hinweis enthalten "
                  f"{HINWEIS_VERGANGEN in html12}; DB unverändert "
                  f"{buchungen(db) == stand11}")
        # 13 AK-04.7 morgen: Datumslink 11.12. und Buchen 18-19 Uhr
        cdp.lade(lambda: cdp.rufe(
            "Page.navigate", url=f"{BASIS}/hallen/4/zeitfenster"))
        klicke(cdp, '#schnellauswahl a[href$="datum=2026-12-11"]')
        klicke(cdp, 'form[action="/hallen/4/zeitfenster/2/buchen"] button')
        a13 = ansicht(cdp)
        neu13 = buchungen(db)
        protokoll(13, "",
                  a13["url"] == "/hallen/4/zeitfenster?datum=2026-12-11"
                  and any(m.startswith("meldung-erfolg:")
                          for m in a13["meldungen"])
                  and a13["status"]["2"] == "belegt"
                  and neu13[:-1] == stand11 and len(neu13) == len(stand11) + 1
                  and neu13[-1][1:] == ("2026-12-11", 1, 4, 2),
                  f"URL {a13['url']}; Meldungen {a13['meldungen']}; "
                  f"Status 2 {a13['status']['2']}; neue Buchung {neu13[-1]}")
        print("NFR-02 Klickpfad:", *klicks, sep="\n  ")
        print("DB-Endstand:", buchungen(db))
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)

    print("GESAMT:", "bestanden" if all(ok for _, ok, _ in ergebnisse)
          and len(ergebnisse) == 13 else "nicht bestanden")


if __name__ == "__main__":
    main()
