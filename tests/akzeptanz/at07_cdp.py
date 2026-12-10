"""at07_cdp: Automatisierter Browserlauf zu AT-07 (Postleitzahlsuche).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Erwartete Trefferlisten liest das Skript per SQL aus der
Datenbank, nicht über die Anwendung.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7, UC-09;
Issues #73, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at07_cdp.py <projektpfad> <arbeitsordner>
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
import at04_cdp_v2 as lib
import at05_cdp as at05

PROJEKT, ARBEIT, BASIS = lib.PROJEKT, lib.ARBEIT, lib.BASIS
at05.BILDER = ARBEIT / "bilder"
UNGUELTIG = "Bitte gib eine gültige fünfstellige Postleitzahl ein."
KEINE = "Für deine Suche wurden keine Sporthallen gefunden."
ergebnisse = []


def protokoll(schritt, ok, beobachtet):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append((schritt, ok))
    print(f"Schritt {schritt}: {'OK' if ok else 'ABWEICHUNG'} | {beobachtet}")


def seite(cdp):
    """Lies Treffer, Suchfeld, Meldungen und Filter der Übersicht."""
    return cdp.js(
        "(() => { const f = document.querySelector('#plz');"
        " const nav = performance.getEntriesByType('navigation')[0];"
        " return {url: location.pathname + location.search,"
        " status: nav ? nav.responseStatus : null,"
        " zeilen: [...document.querySelectorAll('#hallen > li')]"
        "  .map(k => [k.querySelector('h3').innerText.trim(),"
        "   ...[...k.querySelectorAll('dd')]"
        "     .map(d => d.innerText.trim()),"
        "   k.querySelector('a').firstChild.textContent.trim()]),"
        " ids: [...document.querySelectorAll('#hallen a.knopf')]"
        "  .map(a => Number(a.getAttribute('href').split('/')[2])),"
        " plz: f.value, stadt: document.querySelector('#stadt').value,"
        " feld: {label: document.querySelector('label[for=plz]').innerText,"
        "  placeholder: f.placeholder, inputmode: f.inputMode,"
        "  autocomplete: f.autocomplete, typ: f.type,"
        "  invalid: f.getAttribute('aria-invalid')},"
        " fehler: (document.querySelector('#plz-fehler') || {}).innerText"
        "  || '',"
        " leer: (document.querySelector('#keine-hallen') || {}).innerText"
        "  || '',"
        " aktiv: [...document.querySelectorAll("
        "  '#aktiver-filter, #aktiver-plz-filter')].map(p => p.innerText),"
        " zuruecksetzen: !!document.querySelector('#filter-zuruecksetzen'),"
        " breite: [document.documentElement.scrollWidth, innerWidth]}; })()")


def ids_db(db, plz=None, stadt=None):
    """Liefere die Hallen-IDs zu ``plz`` und ``stadt`` (SQL-Orakel)."""
    sql = "SELECT id FROM halle WHERE 1 = 1"
    werte = []
    if plz is not None:
        sql += " AND plz = ?"
        werte.append(plz)
    if stadt is not None:
        sql += " AND stadt = ?"
        werte.append(stadt)
    with sqlite3.connect(db) as conn:
        return [r[0] for r in conn.execute(sql + " ORDER BY id", werte)]


def suche(cdp, plz, stadt=""):
    """Stadt wählen, PLZ eintippen und echt auf „Filtern“ klicken."""
    cdp.js(f"document.querySelector('#stadt').value = {json.dumps(stadt)}")
    lib.tippen(cdp, "#plz", plz)
    lib.klicke(cdp, 'form[method="get"] button[type="submit"]')
    return seite(cdp)


def main():
    """Führe AT-07 mit eigener Datenbank aus und gib das Urteil aus."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / "db" / "hallenbuchung.db"
    umgebung = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db),
                    AT04_HEUTE="2026-12-10")
    server = subprocess.Popen(
        [str(lib.PY), str(Path(lib.__file__).with_name("starter.py")),
         str(lib.APP_PORT)], cwd=PROJEKT, env=umgebung,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    chrome = subprocess.Popen(
        [lib.CHROME, "--headless=new",
         f"--remote-debugging-port={lib.CDP_PORT}",
         f"--user-data-dir={ARBEIT / 'chrome-profil'}",
         "--window-size=1280,900", "--no-first-run",
         "--no-default-browser-check", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lib.warte_auf_http(BASIS + "/")
        version = json.loads(lib.warte_auf_http(
            f"http://127.0.0.1:{lib.CDP_PORT}/json/version"))
        print("Browser:", version["Browser"])
        browser = lib.Cdp(lib.WebSocket(version["webSocketDebuggerUrl"]))
        cdp = at05.neue_seite(browser)
        db = str(db)
        alle = ids_db(db)

        # 1 Ungefilterte Übersicht mit Suchfeld
        at05.gehe(cdp, "/")
        s1 = seite(cdp)
        at05.bild(cdp, "at07-1-uebersicht")
        protokoll(1, s1["ids"] == alle and len(alle) == 30
                  and not {1, 2, 3} & set(s1["ids"])
                  and s1["plz"] == "" and s1["feld"] == {
                      "label": "Postleitzahl", "placeholder": "z. B. 25746",
                      "inputmode": "numeric", "autocomplete": "postal-code",
                      "typ": "text", "invalid": None}
                  and not s1["zuruecksetzen"],
                  f"{len(s1['ids'])} Zeilen (SQL {len(alle)}); Feld "
                  f"{s1['feld']}")
        # 2 Suche nach 25746, Vergleich mit den Startdaten
        s2 = suche(cdp, "25746")
        soll2 = ids_db(db, plz="25746")
        at05.bild(cdp, "at07-2-plz-25746")
        protokoll(2, s2["status"] == 200 and s2["ids"] == soll2 and soll2
                  and all(z[2] == "25746" for z in s2["zeilen"])
                  and s2["plz"] == "25746"
                  and s2["aktiv"] == ["Gefiltert nach Postleitzahl: 25746"]
                  and s2["zuruecksetzen"],
                  f"URL {s2['url']}; Status {s2['status']}; IDs {s2['ids']}"
                  f" (SQL {soll2}); aktiv {s2['aktiv']}")
        # 3 Gültige PLZ ohne Treffer
        s3 = suche(cdp, "99999")
        at05.bild(cdp, "at07-3-ohne-treffer")
        protokoll(3, s3["status"] == 200 and s3["ids"] == []
                  and s3["leer"] == KEINE and not s3["fehler"]
                  and ids_db(db, plz="99999") == [],
                  f"Status {s3['status']}; Hinweis '{s3['leer']}'")
        # 4 Ungültige Eingaben
        beobachtet4, ok4 = [], True
        for eingabe in ("2574", "257466", "25a46", "abcde"):
            s4 = suche(cdp, eingabe)
            ok4 &= (s4["status"] == 400 and s4["ids"] == []
                    and s4["fehler"] == UNGUELTIG and not s4["leer"]
                    and s4["plz"] == eingabe
                    and s4["feld"]["invalid"] == "true")
            beobachtet4.append((eingabe, s4["status"], s4["fehler"][:20]))
            if eingabe == "25a46":
                at05.bild(cdp, "at07-4-ungueltig")
        protokoll(4, ok4, f"{beobachtet4}")
        # 5 Stadt und passende PLZ
        s5 = suche(cdp, "24118", "Kiel")
        soll5 = ids_db(db, plz="24118", stadt="Kiel")
        at05.bild(cdp, "at07-5-kiel-24118")
        protokoll(5, s5["ids"] == soll5 and soll5 and s5["stadt"] == "Kiel"
                  and s5["aktiv"] == ["Gefiltert nach Stadt: Kiel",
                                      "Gefiltert nach Postleitzahl: 24118"],
                  f"IDs {s5['ids']} (SQL {soll5}); aktiv {s5['aktiv']}")
        # 6 Stadt und PLZ ohne gemeinsame Treffer
        s6 = suche(cdp, "24768", "Heide")
        protokoll(6, s6["status"] == 200 and s6["ids"] == []
                  and s6["leer"] == KEINE
                  and ids_db(db, plz="24768", stadt="Heide") == []
                  and ids_db(db, plz="24768") != [],
                  f"Status {s6['status']}; Hinweis '{s6['leer']}'")
        # 7 Zurücksetzen hebt beide Filter auf
        lib.klicke(cdp, "#filter-zuruecksetzen")
        s7 = seite(cdp)
        protokoll(7, s7["url"] == "/" and s7["ids"] == alle
                  and s7["plz"] == "" and s7["stadt"] == ""
                  and s7["aktiv"] == [] and not s7["zuruecksetzen"],
                  f"URL {s7['url']}; {len(s7['ids'])} Zeilen")
        # 8 Nach der Suche Zeitfenster einer gefundenen Halle öffnen
        lib.anmelden(cdp, lib.EMAIL, lib.PASSWORT)
        s8 = suche(cdp, "25746")
        halle_id = s8["ids"][0]
        lib.klicke(cdp, f'a[href="/hallen/{halle_id}/zeitfenster"]')
        lib.klicke(cdp, '#schnellauswahl a[href$="datum=2026-12-10"]')
        a8 = lib.ansicht(cdp)
        protokoll(8, list(a8["status"].values()) == ["frei"] * 5
                  and len(a8["buttons"]) == 5,
                  f"URL {a8['url']}; Titel '{a8['titel']}'")
        # 9 Buchen
        lib.klicke(cdp, f'form[action="/hallen/{halle_id}/zeitfenster/'
                        f'2/buchen"] button')
        a9 = lib.ansicht(cdp)
        b9 = lib.buchungen(db)
        protokoll(9, [r[1:] for r in b9] == [("2026-12-10", 1, halle_id, 2)]
                  and a9["status"].get("2") == "belegt",
                  f"Meldungen {a9['meldungen']}; DB {b9}")
        # 10 Stornieren über „Meine Buchungen“
        lib.klicke(cdp, 'header nav a[href="/buchungen"]')
        typ, _text, _ = at05.klicke_mit_dialog(
            cdp, "#buchungen form button", True)
        u10 = at05.uebersicht(cdp)
        protokoll(10, typ == "confirm" and lib.buchungen(db) == []
                  and u10["leer"],
                  f"Dialog {typ}; Meldungen {u10['meldungen']}")
        # Beobachtung: Smartphone-Breite mit PLZ-Suche
        cdp.rufe("Emulation.setDeviceMetricsOverride", width=390,
                 height=844, deviceScaleFactor=2, mobile=True)
        at05.gehe(cdp, "/?plz=25746")
        s11 = seite(cdp)
        at05.bild(cdp, "at07-6-smartphone")
        print(f"   Info Smartphone: scrollWidth {s11['breite'][0]} / "
              f"Breite {s11['breite'][1]} (nur Beobachtung)")
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)
    print("GESAMT:", "bestanden" if all(ok for _, ok in ergebnisse)
          and len(ergebnisse) == 10 else "nicht bestanden")


if __name__ == "__main__":
    main()
