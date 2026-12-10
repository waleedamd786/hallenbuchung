"""at03_cdp: Automatisierter Browserlauf zu AT-03 (Zeitfenster).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-03, AK-03.1, AK-03.2, UC-03, NFR-01, NFR-06; Issues #28, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at03_cdp.py <projektpfad> <arbeitsordner>
"""

import base64
import json
import os
import secrets
import socket
import sqlite3
import statistics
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
APP_PORT = 5059
CDP_PORT = 9339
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



TAG = "2026-12-10"
# Seit #75 nur reale Hallen: Halle A = 4 (Dreifeldhalle Altes
# Gymnasium, Flensburg), Halle B = 5 (Eineinhalbfeldhalle
# Auguste-Viktoria-Schule, Flensburg); vorher Demo-Halle Nord/Süd.
A, B = 4, 5
NAME_A = "Dreifeldhalle Altes Gymnasium"
NAME_B = "Eineinhalbfeldhalle Auguste-Viktoria-Schule"
ZEITEN = ["17:00\u201318:00", "18:00\u201319:00", "19:00\u201320:00",
          "20:00\u201321:00", "21:00\u201322:00"]


def ansicht(cdp):
    """Lies Datum, Zeiten, Status und Hinweise der Zeitfensterseite."""
    return cdp.js(
        "({url: location.pathname + location.search,"
        " titel: (document.querySelector('h1')||{}).innerText,"
        " seitentitel: document.title,"
        " datum: (document.querySelector('#gewaehltes-datum')||{})"
        "   .innerText || null,"
        " zeiten: [...document.querySelectorAll('#zeitfenster li"
        "[data-status]')].map(r => r.querySelector('.slot-zeit').innerText),"
        " status: [...document.querySelectorAll('#zeitfenster li"
        "[data-status]')].map(r => r.querySelector('.status')"
        "   .innerText.trim().toLowerCase()),"
        " hinweis: (document.querySelector('[role=alert]')||{})"
        "   .innerText || null,"
        " gast: !!document.querySelector('a[href$=\"/anmelden\"]')})")


def buchungen(db):
    """Liefere alle Buchungen der Testdatenbank (Orakel per SQL)."""
    with sqlite3.connect(db) as conn:
        return conn.execute(
            "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer"
            " FROM buchung ORDER BY id").fetchall()


def buche(db, zeilen):
    """Schreibe ``zeilen`` als Testbuchungen direkt in die Datenbank."""
    conn = sqlite3.connect(db)
    with conn:
        conn.executemany(
            "INSERT INTO buchung (datum, nutzer_id, halle_id,"
            " zeitfenster_nummer) VALUES (?, ?, ?, ?)", zeilen)
    conn.close()


def oeffne(cdp, pfad):
    """Öffne ``pfad`` und liefere die Ansicht der Zeitfensterseite."""
    cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + pfad))
    return ansicht(cdp)


def main():
    """Führe AT-03 mit eigener Datenbank aus und gib das Urteil aus."""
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
        db = str(db)

        # 1 Hallenübersicht als Gast
        a1 = oeffne(cdp, "/")
        links = cdp.js("[...document.querySelectorAll('#hallen a')]"
                       ".map(a => a.getAttribute('href'))")
        with sqlite3.connect(db) as conn:
            ids = [z[0] for z in conn.execute(
                "SELECT id FROM halle ORDER BY id")]
        protokoll(1, "", a1["gast"]
                  and a1["seitentitel"].startswith("Hallenübersicht")
                  and links == [f"/hallen/{i}/zeitfenster" for i in ids]
                  and len(ids) == 30,
                  f"Gast: {a1['gast']}; Seitentitel '{a1['seitentitel']}'; "
                  f"{len(links)} Links, je Halle laut SQL einer: "
                  f"{links == [f'/hallen/{i}/zeitfenster' for i in ids]}")
        # 2 Halle wählen (Link anklicken)
        cdp.lade(lambda: cdp.js(
            f"document.querySelector('a[href=\"/hallen/{A}/zeitfenster\"]')"
            ".click()"))
        a2 = ansicht(cdp)
        hinweis2 = cdp.js("(document.querySelector('#datum-waehlen')||{})"
                          ".innerText || null")
        protokoll(2, "", a2["url"] == f"/hallen/{A}/zeitfenster"
                  and NAME_A in a2["titel"] and not a2["zeiten"],
                  f"URL {a2['url']}; Titel '{a2['titel']}'; "
                  f"Hinweis '{hinweis2}'")
        # 3 Datum ohne Buchungen wählen
        vorher = buchungen(db)
        cdp.js(f"document.querySelector('#datum').value = '{TAG}'")
        cdp.lade(lambda: cdp.js(
            "document.querySelector('form[method=get] button').click()"))
        a3 = ansicht(cdp)
        protokoll(3, "", a3["url"] == f"/hallen/{A}/zeitfenster?datum={TAG}"
                  and a3["datum"] == "Datum: 10.12.2026",
                  f"URL {a3['url']}; '{a3['datum']}'; Buchungen vorher: "
                  f"{len(vorher)}")
        # 4 Alle frei
        protokoll(4, "", a3["zeiten"] == ZEITEN
                  and a3["status"] == ["frei"] * 5,
                  f"Zeiten {a3['zeiten']}; Status {a3['status']}")
        # 5 Isolierte Testbuchung 18-19 Uhr bereitstellen
        buche(db, [(TAG, 1, A, 2)])
        protokoll(5, "", len(buchungen(db)) == 1,
                  f"Testbuchung Halle {A}, 10.12.2026, Zeitfenster 2 "
                  "direkt in die isolierte Datenbank geschrieben")
        # 6 Erneut öffnen: 18-19 belegt
        cdp.lade(lambda: cdp.rufe("Page.reload"))
        a6 = ansicht(cdp)
        protokoll(6, "", a6["status"][1] == "belegt",
                  f"18:00-19:00: {a6['status'][1]}")
        # 7 Übrige frei
        protokoll(7, "", a6["status"] == ["frei", "belegt", "frei",
                                          "frei", "frei"],
                  f"Status {a6['status']}")
        # 8 Alle belegt
        buche(db, [(TAG, 1, A, n) for n in (1, 3, 4, 5)])
        cdp.lade(lambda: cdp.rufe("Page.reload"))
        a8 = ansicht(cdp)
        protokoll(8, "", a8["status"] == ["belegt"] * 5
                  and a8["hinweis"] is None,
                  f"Status {a8['status']}; Fehlermeldung: {a8['hinweis']}")
        # 9 Andere Halle bzw. anderes Datum
        a9a = oeffne(cdp, f"/hallen/{B}/zeitfenster?datum={TAG}")
        a9b = oeffne(cdp, f"/hallen/{A}/zeitfenster?datum=2026-12-11")
        protokoll(9, "", a9a["status"] == ["frei"] * 5
                  and a9b["status"] == ["frei"] * 5
                  and NAME_B in a9a["titel"],
                  f"Halle {B} am 10.12.: {a9a['status']}; Halle {A} am "
                  f"11.12.: {a9b['status']}")
        # 10 Anzeigen verändert keine Buchung
        stand = buchungen(db)
        for pfad in (f"/hallen/{A}/zeitfenster?datum={TAG}",
                     f"/hallen/{A}/zeitfenster?datum=2026-02-30",
                     "/hallen/999/zeitfenster?datum=2026-12-10"):
            oeffne(cdp, pfad)
        protokoll(10, "", buchungen(db) == stand and len(stand) == 5,
                  f"5 Buchungen vor und nach drei weiteren Abrufen "
                  f"identisch: {buchungen(db) == stand}")
        # Zusatz: Fehlermeldungen im Browser
        f1 = oeffne(cdp, f"/hallen/{A}/zeitfenster?datum=2026-02-30")
        f2 = oeffne(cdp, "/hallen/999/zeitfenster?datum=2026-12-10")
        print("Zusatz ungültiges Datum:", f1["hinweis"], "| Zeilen:",
              len(f1["zeiten"]))
        print("Zusatz unbekannte Halle:", f2["hinweis"], "| Zeilen:",
              len(f2["zeiten"]))

        # Zusatz NFR-01 im Browser: auf 1.000 Buchungen auffüllen
        zeilen = []
        tag_nr = 12
        while len(stand) + len(zeilen) < 1000:
            for halle in (A, B, 6):
                for n in range(1, 6):
                    zeilen.append(("2027-01-01", 1, halle, n)
                                  if False else
                                  ((f"{2026 + (tag_nr // 400)}-"
                                    f"{1 + (tag_nr // 28) % 12:02d}-"
                                    f"{1 + tag_nr % 28:02d}"),
                                   1, halle, n))
            tag_nr += 1
        zeilen = list(dict.fromkeys(zeilen))
        buche(db, zeilen[: 1000 - len(stand)])
        anzahl = len(buchungen(db))
        pfad = f"/hallen/{A}/zeitfenster?datum={TAG}"
        oeffne(cdp, pfad)
        werte = []
        for _ in range(10):
            cdp.lade(lambda: cdp.rufe("Page.reload"))
            werte.append(cdp.js(
                "(e => e.loadEventEnd - e.startTime)"
                "(performance.getEntriesByType('navigation')[0])"))
        print(f"NFR-01 Browser ({anzahl} Buchungen), Navigation bis "
              f"loadEventEnd in ms: {[round(w, 1) for w in werte]} | "
              f"Median {statistics.median(werte):.1f} | "
              f"Maximum {max(werte):.1f}")
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)

    print("GESAMT:", "bestanden" if all(ok for _, ok, _ in ergebnisse)
          and len(ergebnisse) == 10 else "nicht bestanden")


if __name__ == "__main__":
    main()
