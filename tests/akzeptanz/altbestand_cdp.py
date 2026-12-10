"""altbestand_cdp: Browserlauf mit Altbestand (ehemalige Demo-Buchung).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Legt vor dem Serverstart eine Datenbank wie vor #75 an (30 reale
Hallen, drei Demo-Hallen, zwei Buchungen von demo1: Demo-Halle
Nord und Halle 4). Der Start entfernt Süd und West; Nord bleibt.
Prüft Übersicht, Zeitfensteransicht von Nord, Abzeichen unter
„Meine Buchungen“ und das Stornieren.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 09.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: R75-09, R75-11, REQ-05; Issues #75, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python altbestand_cdp.py <projektpfad> <arbeitsordner> [kennung]
"""

import json
import os
import secrets
import sqlite3
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import bilder as b

lib, at05 = b.lib, b.at05
HINWEIS = ("Diese Anwendung ist ein Studienprojekt. Die in der "
           "Hallenübersicht angezeigten Sporthallen existieren "
           "tatsächlich. Verfügbarkeiten und Buchungen werden "
           "ausschließlich simuliert. Es besteht keine Kooperation "
           "mit den Hallenbetreibern.")
ABZEICHEN = "Ehemalige fiktive Demo-Halle – nicht mehr buchbar"
ergebnisse = []


def protokoll(name, ok, text):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append(ok)
    print(f"{name}: {'OK' if ok else 'ABWEICHUNG'} | {text}")


def bereite_db_vor(db):
    """Lege eine Datenbank mit Altbestand wie vor #75 an."""
    db.parent.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(b.PROJEKT / "src"))
    from hallenbuchung.repositories.datenbank import initialisiere_datenbank
    initialisiere_datenbank(str(db))
    con = sqlite3.connect(db)
    con.executemany("INSERT INTO halle (id, name, stadt) VALUES (?, ?, ?)",
                    [(1, "Demo-Halle Nord", "Flensburg"),
                     (2, "Demo-Halle Süd", "Flensburg"),
                     (3, "Demo-Halle West", "Heide")])
    con.executemany(
        "INSERT INTO buchung (nutzer_id, halle_id, datum, zeitfenster_nummer)"
        " VALUES (?, ?, ?, ?)",
        [(1, 1, "2026-12-11", 2), (1, 4, "2026-12-11", 3)])
    con.commit()
    con.close()


def sql(db, abfrage):
    """Führe ``abfrage`` auf der Testdatenbank aus (Orakel)."""
    con = sqlite3.connect(db)
    try:
        return con.execute(abfrage).fetchall()
    finally:
        con.close()


def main():
    """Führe den Lauf mit Altbestand aus und gib das Urteil aus."""
    b.ARBEIT.mkdir(parents=True, exist_ok=True)
    db = b.ARBEIT / f"db-{b.KENNUNG}" / "hallenbuchung.db"
    bereite_db_vor(db)
    umgebung = dict(os.environ, PYTHONPATH=str(b.PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db),
                    AT04_HEUTE="2026-12-10")
    server = subprocess.Popen(
        [str(lib.PY), str(Path(lib.__file__).with_name("starter.py")),
         str(lib.APP_PORT)], cwd=b.PROJEKT, env=umgebung,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    chrome = subprocess.Popen(
        [lib.CHROME, "--headless=new",
         f"--remote-debugging-port={lib.CDP_PORT}",
         f"--user-data-dir={b.ARBEIT / ('chrome-' + b.KENNUNG)}",
         "--window-size=1440,900", "--no-first-run",
         "--no-default-browser-check", "--hide-scrollbars", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lib.warte_auf_http(b.BASIS + "/")
        version = json.loads(lib.warte_auf_http(
            f"http://127.0.0.1:{lib.CDP_PORT}/json/version"))
        print("Browser:", version["Browser"])
        browser = lib.Cdp(lib.WebSocket(version["webSocketDebuggerUrl"]))
        cdp = at05.neue_seite(browser)
        hallen = [z[0] for z in sql(db, "SELECT id FROM halle ORDER BY id")]
        protokoll("Start", hallen[0] == 1 and 2 not in hallen
                  and 3 not in hallen and len(hallen) == 31,
                  f"Hallen in der DB: {len(hallen)}, erste {hallen[:2]}")

        b.viewport(cdp, 1440, 900, False)
        at05.gehe(cdp, "/")
        ueb = cdp.js(
            "({ids: [...document.querySelectorAll('[data-halle-id]')]"
            ".map(e => e.dataset.halleId), text: document.body.innerText})")
        protokoll("Uebersicht", "1" not in ueb["ids"] and len(ueb["ids"]) == 30
                  and "Demo-Halle" not in ueb["text"]
                  and "30 Sporthallen gefunden" in ueb["text"],
                  f"{len(ueb['ids'])} Karten, Demo-Halle sichtbar: "
                  f"{'Demo-Halle' in ueb['text']}")
        b.foto(cdp, "altbestand-desktop-uebersicht")

        lib.anmelden(cdp, "demo1@example.test", "Demo1-Passwort!")
        at05.gehe(cdp, "/hallen/1/zeitfenster?datum=2026-12-11")
        z = cdp.js("({h1: document.querySelector('h1').innerText,"
                   " text: document.body.innerText})")
        protokoll("Zeitfenster Nord", "Diese Halle gibt es nicht." in z["text"]
                  and "Buchen" not in z["text"], f"H1 '{z['h1']}'")
        b.foto(cdp, "altbestand-desktop-zeitfenster-nord")

        at05.gehe(cdp, "/buchungen")
        karten = cdp.js(
            "[...document.querySelectorAll('.buchungskarte')].map(k =>"
            " k.innerText.replace(/\\s+/g, ' ').trim())")
        hinweis = cdp.js("document.body.innerText.replace(/\\s+/g, ' ')")
        nord = [k for k in karten if "Demo-Halle Nord" in k]
        real = [k for k in karten if "Demo-Halle Nord" not in k]
        protokoll("Meine Buchungen", len(karten) == 2 and len(nord) == 1
                  and ABZEICHEN in nord[0] and ABZEICHEN not in real[0]
                  and hinweis.count(HINWEIS) == 2,
                  f"Karten {karten}")
        b.foto(cdp, "altbestand-desktop-meine-buchungen")
        b.viewport(cdp, 390, 844, True)
        at05.gehe(cdp, "/buchungen")
        b.abschnitte(cdp, "altbestand-smartphone-meine-buchungen", 2)
        b.viewport(cdp, 1440, 900, False)

        # Stornieren per Mausklick; die echte Rückfrage wird bestätigt.
        buchung_nord = sql(db, "SELECT id FROM buchung WHERE halle_id = 1")
        at05.gehe(cdp, "/buchungen")
        _, frage, anfragen = at05.klicke_mit_dialog(
            cdp, f'form[action$="/buchungen/{buchung_nord[0][0]}'
                 f'/stornieren"] button', True)
        print("  Rückfrage:", frage, "| Anfragen:", anfragen)
        text = cdp.js("document.body.innerText")
        rest = sql(db, "SELECT halle_id FROM buchung ORDER BY id")
        protokoll("Stornieren", "storniert" in text and rest == [(4,)]
                  and ABZEICHEN not in text, f"Buchungen danach {rest}")
        b.foto(cdp, "altbestand-desktop-nach-storno")
    finally:
        chrome.terminate()
        server.terminate()
    print("GESAMT:", "bestanden" if all(ergebnisse) else "ABWEICHUNG",
          f"({sum(ergebnisse)}/{len(ergebnisse)})")


if __name__ == "__main__":
    main()
