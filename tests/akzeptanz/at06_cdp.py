"""at06_cdp: Automatisierter Browserlauf zu AT-06 (reale Hallen).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Prüft Übersicht, Stadtfilter für neue Städte sowie Buchen und
Stornieren einer realen Halle.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-02, REQ-03, REQ-04, REQ-05 mit realen Hallen; Issues #71, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at06_cdp.py <projektpfad> <arbeitsordner>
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
HINWEIS = ("Diese Anwendung ist ein Studienprojekt. Die in der "
           "Hallenübersicht angezeigten Sporthallen "
           "existieren tatsächlich. Verfügbarkeiten und Buchungen werden "
           "ausschließlich simuliert. Es besteht keine Kooperation mit den "
           "Hallenbetreibern.")
ergebnisse = []


def protokoll(schritt, ok, beobachtet):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append((schritt, ok))
    print(f"Schritt {schritt}: {'OK' if ok else 'ABWEICHUNG'} | {beobachtet}")


def tabelle(cdp):
    """Lies Hallenkarten, Links, Städte, Hinweis und Seitenbreite."""
    return cdp.js(
        "({url: location.pathname + location.search,"
        " zeilen: [...document.querySelectorAll('#hallen > li')]"
        "  .map(k => [k.querySelector('h3').innerText.trim(),"
        "   ...[...k.querySelectorAll('dd')]"
        "     .map(d => d.innerText.trim()),"
        "   k.querySelector('a').firstChild.textContent.trim()]),"
        " links: [...document.querySelectorAll('#hallen a.knopf')]"
        "  .map(a => a.getAttribute('href')),"
        " staedte: [...document.querySelectorAll('#stadt option')]"
        "  .map(o => o.value).filter(Boolean),"
        " hinweis: (document.querySelector('#studienprojekt-hinweis')"
        "  || {}).innerText || '',"
        " breite: [document.documentElement.scrollWidth, innerWidth]})")


def hallen_db(db, stadt=None):
    """Liefere die Hallen der Testdatenbank, optional aus ``stadt``."""
    with sqlite3.connect(db) as conn:
        sql = "SELECT id, name, stadt, plz, adresse FROM halle"
        if stadt:
            return conn.execute(sql + " WHERE stadt = ? ORDER BY id",
                                (stadt,)).fetchall()
        return conn.execute(sql + " ORDER BY id").fetchall()


def filtere(cdp, stadt):
    """Stadt im Auswahlfeld wählen und echten Klick auf „Filtern“."""
    cdp.js(f"document.querySelector('#stadt').value = {json.dumps(stadt)}")
    lib.klicke(cdp, 'form[method="get"] button[type="submit"]')


def main():
    """Führe AT-06 mit eigener Datenbank aus und gib das Urteil aus."""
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
        cdp.rufe("Network.enable")
        db = str(db)

        # 1 Gast öffnet die Übersicht: seit #75 30 Zeilen (nur reale
        # Hallen), Anschrift, Hinweis
        at05.gehe(cdp, "/")
        t1 = tabelle(cdp)
        erwartet = [[n, s, p or "–",
                     a or "fiktive Demo-Halle ohne Anschrift",
                     "Zeitfenster anzeigen"]
                    for _, n, s, p, a in hallen_db(db)]
        at05.bild(cdp, "at06-1-uebersicht")
        protokoll(1, t1["zeilen"] == erwartet and len(erwartet) == 30
                  and HINWEIS in " ".join(t1["hinweis"].split())
                  and "keine Kooperation" in t1["hinweis"],
                  f"{len(t1['zeilen'])} Zeilen; erste reale Zeile "
                  f"{t1['zeilen'][0]}; Hinweis '{t1['hinweis'][:60]}…'")
        # 2 Auswahl enthält alle sechs Städte
        protokoll(2, sorted(t1["staedte"]) == sorted(
            {"Flensburg", "Heide", "Husum", "Kiel", "Neumünster",
             "Rendsburg"}) and len(t1["staedte"]) == 6,
                  f"Städte {t1['staedte']}")
        # 3 Filter je neue Stadt über das Formular
        abweichend = []
        for stadt in ("Husum", "Kiel", "Neumünster", "Rendsburg"):
            filtere(cdp, stadt)
            t = tabelle(cdp)
            soll = [[n, s, p, a, "Zeitfenster anzeigen"]
                    for _, n, s, p, a in hallen_db(db, stadt)]
            if t["zeilen"] != soll or not soll:
                abweichend.append((stadt, t["zeilen"]))
            print(f"   Filter {stadt}: URL {t['url']}, "
                  f"{len(t['zeilen'])} Zeilen")
            if stadt == "Kiel":
                at05.bild(cdp, "at06-2-filter-kiel")
        protokoll(3, not abweichend, f"Abweichungen {abweichend}")
        # 4 Anmeldung, Filter Rendsburg, reale Halle wählen
        lib.anmelden(cdp, lib.EMAIL, lib.PASSWORT)
        filtere(cdp, "Rendsburg")
        halle_id, name = hallen_db(db, "Rendsburg")[0][:2]
        lib.klicke(cdp, f'a[href="/hallen/{halle_id}/zeitfenster"]')
        lib.klicke(cdp, '#schnellauswahl a[href$="datum=2026-12-10"]')
        a4 = lib.ansicht(cdp)
        protokoll(4, list(a4["status"].values()) == ["frei"] * 5
                  and len(a4["buttons"]) == 5 and name in a4["titel"],
                  f"URL {a4['url']}; Titel '{a4['titel']}'; "
                  f"Status {a4['status']}")
        # 5 Zeitfenster 2 (18–19 Uhr) buchen
        lib.klicke(cdp, f'form[action="/hallen/{halle_id}/zeitfenster/'
                        f'2/buchen"] button')
        a5 = lib.ansicht(cdp)
        at05.bild(cdp, "at06-3-gebucht")
        b5 = lib.buchungen(db)
        protokoll(5, [r[1:] for r in b5] == [("2026-12-10", 1, halle_id,
                                                2)]
                  and a5["status"].get("2") == "belegt"
                  and any(m.startswith("meldung-erfolg:")
                          for m in a5["meldungen"]),
                  f"Meldungen {a5['meldungen']}; DB {b5}")
        # 6 Meine Buchungen zeigt die reale Halle
        lib.klicke(cdp, 'header nav a[href="/buchungen"]')
        u6 = at05.uebersicht(cdp)
        protokoll(6, len(u6["zeilen"]) == 1 and name in u6["zeilen"][0][1],
                  f"Zeilen {u6['zeilen']}")
        # 7 Stornieren mit Rückfrage (annehmen)
        typ, text, anfragen = at05.klicke_mit_dialog(
            cdp, "#buchungen form button", True)
        u7 = at05.uebersicht(cdp)
        at05.bild(cdp, "at06-4-storniert")
        protokoll(7, typ == "confirm" and text == at05.RUECKFRAGE
                  and lib.buchungen(db) == [] and u7["leer"]
                  and any(m.startswith("meldung-erfolg:")
                          for m in u7["meldungen"]),
                  f"Dialog {typ} '{text}'; Anfragen {anfragen}; "
                  f"Meldungen {u7['meldungen']}; DB {lib.buchungen(db)}")
        # 8 Zeitfenster wieder frei
        at05.gehe(cdp, f"/hallen/{halle_id}/zeitfenster?datum=2026-12-10")
        a8 = lib.ansicht(cdp)
        protokoll(8, a8["status"].get("2") == "frei",
                  f"Status {a8['status']}")
        # 9 Smartphone-Breite: Übersicht ohne Seiten-Überlauf?
        cdp.rufe("Emulation.setDeviceMetricsOverride", width=390,
                 height=844, deviceScaleFactor=2, mobile=True)
        at05.gehe(cdp, "/")
        t9 = tabelle(cdp)
        at05.bild(cdp, "at06-5-uebersicht-smartphone")
        print(f"   Info Smartphone: scrollWidth {t9['breite'][0]} / "
              f"Breite {t9['breite'][1]} (nur Beobachtung)")
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)
    print("GESAMT:", "bestanden" if all(ok for _, ok in ergebnisse)
          and len(ergebnisse) == 8 else "nicht bestanden")


if __name__ == "__main__":
    main()
