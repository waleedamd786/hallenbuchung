"""at08_cdp: Automatisierter Browserlauf zu AT-08 (Webdesign).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
18 Schritte: Navigation, Übersicht, Filter, Suche, Anmeldung,
Zeitfenster, Buchen, Stornieren, 404-Seite, Smartphone, Tablet,
Tastatur, Hinweis. Erwartete Werte liest das Skript per SQL.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 09.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: Issue #75 (Webdesign, R30-12, R30-13, R75-11), NFR-02; Issue #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at08_cdp.py <projektpfad> <arbeitsordner>
"""

import json
import os
import secrets
import sqlite3
import subprocess
import sys
import time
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
# Seit R75-11 entfallen (Auftrag vom 09.12.2026).
ALTER_SATZ = "als fiktiv gekennzeichneten"
KEINE = "Für deine Suche wurden keine Sporthallen gefunden."
UNGUELTIG = "Bitte gib eine gültige fünfstellige Postleitzahl ein."
GEBUCHT = "Das Zeitfenster wurde für dich gebucht."
STORNIERT = "Die Buchung wurde storniert. Das Zeitfenster ist wieder frei."
LEER = "Du hast derzeit keine Buchungen."
TAG = "2026-12-10"
HALLE = 7
ergebnisse = []
hinweise = {}


def protokoll(schritt, ok, beobachtet):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append((schritt, ok))
    print(f"Schritt {schritt}: {'OK' if ok else 'ABWEICHUNG'} | {beobachtet}")


def zustand(cdp):
    """Lies die für AT-08 relevanten Angaben der aktuellen Seite."""
    z = cdp.js(
        "(() => { const nav = performance.getEntriesByType('navigation')[0];"
        " const leiste = document.querySelector('#studienprojekt-hinweis');"
        " const karten = [...document.querySelectorAll('#hallen > li')];"
        " return {url: location.pathname + location.search,"
        " status: nav ? nav.responseStatus : null,"
        " h1: (document.querySelector('h1') || {}).innerText,"
        " ids: karten.map(k => Number(k.dataset.halleId)),"
        " spalten: new Set(karten.map(k => Math.round("
        "  k.getBoundingClientRect().left))).size,"
        " demo: karten.filter(k => k.querySelector('.abzeichen')).map("
        "  k => Number(k.dataset.halleId)),"
        " treffer: (document.querySelector('#trefferzahl') || {}).innerText,"
        " kennzahlen: [...document.querySelectorAll('#kennzahlen li')]"
        "  .map(l => l.innerText.replace(/\\s+/g, ' ').trim()),"
        " chips: [...document.querySelectorAll('.filterchip')]"
        "  .map(c => c.innerText.trim()),"
        " leer: (document.querySelector('#keine-hallen') || {}).innerText,"
        " plzfehler: (document.querySelector('#plz-fehler') || {}).innerText,"
        " meldungen: [...document.querySelectorAll('#meldungen p')]"
        "  .map(p => p.innerText.trim()),"
        " nav: [...document.querySelectorAll('.hauptnavigation a, "
        "  .hauptnavigation button')].map(e => e.innerText.trim()),"
        " aktuell: [...document.querySelectorAll('[aria-current=page]')]"
        "  .map(e => e.innerText.trim()),"
        " hinweis: leiste ? leiste.innerText.replace(/\\s+/g, ' ').trim()"
        "  : '', hinweis_sichtbar: leiste ? leiste.getBoundingClientRect()"
        "  .height > 0 : false,"
        " fuss: (document.querySelector('.fuss') || {}).innerText || '',"
        " css: getComputedStyle(document.body).backgroundColor,"
        " logo: [...document.images].filter(i => i.src.endsWith('logo.svg'))"
        "  .every(i => i.complete && i.naturalWidth > 0),"
        " breite: [document.documentElement.scrollWidth, innerWidth]}; })()")
    for feld in ("h1", "treffer", "leer", "plzfehler"):
        z.setdefault(feld, None)
    fuss = " ".join(z["fuss"].split())
    hinweise[z["url"]] = (HINWEIS in " ".join(z["hinweis"].split())
                          and z["hinweis_sichtbar"]
                          and HINWEIS in fuss and ALTER_SATZ not in fuss)
    return z


def zeitfenster(cdp):
    """Lies je Zeitfenster Status, Text, Symbol, Farbe und Buchen."""
    return cdp.js(
        "[...document.querySelectorAll('#zeitfenster li[data-status]')]"
        ".map(l => ({nr: l.dataset.nummer, status: l.dataset.status,"
        " text: l.querySelector('.status').innerText.trim(),"
        " symbol: !!l.querySelector('.status svg[aria-hidden=true]'),"
        " farbe: getComputedStyle(l).borderLeftColor,"
        " buchen: !!l.querySelector('form[action$=\"/buchen\"]')}))")


def db_ids(db, sql, werte=()):
    """Liefere die erste Spalte der SQL-Abfrage ``sql`` (Orakel)."""
    with sqlite3.connect(db) as conn:
        return [r[0] for r in conn.execute(sql, werte)]


def buchungen(db, nutzer):
    """Liefere die Buchungen von ``nutzer`` aus der Testdatenbank."""
    with sqlite3.connect(db) as conn:
        return conn.execute(
            "SELECT id, halle_id, datum, zeitfenster_nummer FROM buchung "
            "WHERE nutzer_id = ? ORDER BY id", (nutzer,)).fetchall()


def viewport(cdp, breite, hoehe, mobil):
    """Emuliere eine Bildschirmgröße; ``mobil`` für Touch-Geräte."""
    cdp.rufe("Emulation.setDeviceMetricsOverride", width=breite,
             height=hoehe, deviceScaleFactor=1, mobile=mobil)


def taste(cdp, key, code, vk, text=None):
    """Drücke und löse die Taste ``key`` als Tastaturereignis."""
    params = {"type": "keyDown", "key": key, "code": code,
              "windowsVirtualKeyCode": vk}
    if text:
        params["text"] = text
    cdp.rufe("Input.dispatchKeyEvent", **params)
    cdp.rufe("Input.dispatchKeyEvent", type="keyUp", key=key, code=code,
             windowsVirtualKeyCode=vk)


def fokus(cdp):
    """Liefere das fokussierte Element und seinen Fokusrahmen."""
    return cdp.js(
        "(() => { const e = document.activeElement;"
        " const s = getComputedStyle(e);"
        " return {tag: e.tagName, id: e.id, klasse: e.className,"
        " text: (e.innerText || '').trim().slice(0, 40),"
        " outline: s.outlineStyle + ' ' + s.outlineWidth + ' '"
        "  + s.outlineColor}; })()")


def main():
    """Führe AT-08 mit eigener Datenbank aus und gib das Urteil aus."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / "db" / "hallenbuchung.db"
    umgebung = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db),
                    AT04_HEUTE=TAG)
    server = subprocess.Popen(
        [str(lib.PY), str(HIER / "starter.py"), str(lib.APP_PORT)],
        cwd=PROJEKT, env=umgebung,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    chrome = subprocess.Popen(
        [lib.CHROME, "--headless=new",
         f"--remote-debugging-port={lib.CDP_PORT}",
         f"--user-data-dir={ARBEIT / 'chrome-profil'}",
         "--window-size=1440,900", "--no-first-run",
         "--no-default-browser-check", "--hide-scrollbars", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lib.warte_auf_http(BASIS + "/")
        version = json.loads(lib.warte_auf_http(
            f"http://127.0.0.1:{lib.CDP_PORT}/json/version"))
        print("Browser:", version["Browser"])
        browser = lib.Cdp(lib.WebSocket(version["webSocketDebuggerUrl"]))
        cdp = at05.neue_seite(browser)
        cdp.rufe("Network.enable")
        viewport(cdp, 1440, 900, False)
        db = str(db)
        alle = db_ids(db, "SELECT id FROM halle ORDER BY id")
        demo = db_ids(db, "SELECT id FROM halle WHERE plz IS NULL "
                      "ORDER BY id")
        reale = len(alle) - len(demo)
        staedte = len(db_ids(db, "SELECT DISTINCT stadt FROM halle"))

        # 1 Startseite und Navigation (Gast)
        at05.gehe(cdp, "/")
        z = zustand(cdp)
        at05.bild(cdp, "at08-01-start")
        protokoll(1, z["status"] == 200
                  and z["h1"] == "Deine Halle. Deine Trainingszeit."
                  and z["nav"] == ["Sporthallen", "Anmelden"]
                  and z["aktuell"] == ["Sporthallen"] and z["logo"]
                  and z["css"] == "rgb(245, 247, 246)",
                  f"H1 '{z['h1']}'; Navigation {z['nav']}; aktuell "
                  f"{z['aktuell']}; Logo geladen {z['logo']}; "
                  f"Hintergrund {z['css']}")

        # 2 Übersicht: alle Hallen als Karten, drei Spalten
        # Seit #75 regulär nur die 30 realen Hallen, keine Demo-Halle.
        protokoll(2, z["ids"] == alle and z["demo"] == demo == []
                  and len(alle) == 30
                  and z["treffer"] == f"{len(alle)} Sporthallen gefunden"
                  and z["kennzahlen"] == [f"{reale} reale Sporthallen",
                                          f"{staedte} Städte"]
                  and z["spalten"] == 3 and z["breite"][0] <= z["breite"][1],
                  f"{len(z['ids'])} Karten (DB {len(alle)}); Demo {z['demo']};"
                  f" '{z['treffer']}'; Kennzahlen {z['kennzahlen']}; "
                  f"Spalten {z['spalten']}; Breite {z['breite']}")

        # 3 Stadtfilter über Auswahlliste und Knopf „Filtern“
        cdp.js("document.querySelector('#stadt').value = 'Kiel'")
        lib.klicke(cdp, '.suchformular button[type="submit"]')
        z = zustand(cdp)
        kiel = db_ids(db, "SELECT id FROM halle WHERE stadt = 'Kiel' "
                      "ORDER BY id")
        protokoll(3, z["ids"] == kiel
                  and z["chips"] == ["Gefiltert nach Stadt: Kiel"]
                  and z["treffer"] == f"{len(kiel)} Sporthallen gefunden",
                  f"IDs {z['ids']} (DB {kiel}); Chips {z['chips']}; "
                  f"'{z['treffer']}'")

        # 4 PLZ-Suche (Stadt zurück auf alle)
        cdp.js("document.querySelector('#stadt').value = ''")
        lib.tippen(cdp, "#plz", "25746")
        lib.klicke(cdp, '.suchformular button[type="submit"]')
        z = zustand(cdp)
        heide = db_ids(db, "SELECT id FROM halle WHERE plz = '25746' "
                       "ORDER BY id")
        at05.bild(cdp, "at08-04-plz")
        protokoll(4, z["ids"] == heide and z["url"] == "/?stadt=&plz=25746"
                  and z["chips"] == ["Gefiltert nach Postleitzahl: 25746"],
                  f"URL {z['url']}; IDs {z['ids']} (DB {heide}); "
                  f"'{z['treffer']}'")

        # 5 Leere Ergebnisse
        lib.tippen(cdp, "#plz", "99999")
        lib.klicke(cdp, '.suchformular button[type="submit"]')
        z = zustand(cdp)
        protokoll(5, z["ids"] == [] and z["leer"] == KEINE
                  and z["treffer"] == "0 Sporthallen gefunden",
                  f"Hinweis '{z['leer']}'; '{z['treffer']}'")

        # 6 Ungültige Eingabe
        lib.tippen(cdp, "#plz", "25a46")
        lib.klicke(cdp, '.suchformular button[type="submit"]')
        z = zustand(cdp)
        feld = cdp.js("(f => [f.getAttribute('aria-invalid'),"
                      " f.getAttribute('aria-describedby'),"
                      " getComputedStyle(f).borderTopColor])"
                      "(document.querySelector('#plz'))")
        at05.bild(cdp, "at08-06-ungueltig")
        protokoll(6, z["status"] == 400 and z["plzfehler"] == UNGUELTIG
                  and z["ids"] == [] and z["treffer"] is None
                  and feld[:2] == ["true", "plz-fehler"],
                  f"Status {z['status']}; Hinweis '{z['plzfehler']}'; "
                  f"Feld {feld}")
        lib.klicke(cdp, "#filter-zuruecksetzen")

        # 7 Anmeldung: erst falsch, dann richtig
        at05.gehe(cdp, "/anmelden")
        lib.tippen(cdp, "#email", "demo1@example.test")
        lib.tippen(cdp, "#passwort", "falsch")
        lib.klicke(cdp, 'form[action$="/anmelden"] button')
        fehler = cdp.js("(document.querySelector('.anmeldekarte "
                        "[role=alert]') || {}).innerText")
        zustand(cdp)
        lib.anmelden(cdp, "demo1@example.test", "Demo1-Passwort!")
        z = zustand(cdp)
        protokoll(7, fehler == "E-Mail-Adresse oder Passwort ist nicht "
                  "korrekt." and z["url"] == "/"
                  and z["nav"] == ["Sporthallen", "Meine Buchungen",
                                   "Abmelden"],
                  f"Fehlerhinweis '{fehler}'; danach Navigation {z['nav']}")

        # Vorbedingung für 9: demo2 hat 18-19 Uhr gebucht (per SQL)
        with sqlite3.connect(db) as conn:
            conn.execute("INSERT INTO buchung (nutzer_id, halle_id, datum, "
                         "zeitfenster_nummer) VALUES (2, ?, ?, 2)",
                         (HALLE, TAG))

        # 8 Datum wählen: Klick 1 Kartenlink, Klick 2 Datum
        lib.klicks.clear()
        lib.klicke(cdp, f'#hallen a[href="/hallen/{HALLE}/zeitfenster"]',
                   zaehlen="Zeitfenster anzeigen")
        lib.klicke(cdp, f'#schnellauswahl a[href$="datum={TAG}"]',
                   zaehlen="Datum 10.12.")
        z = zustand(cdp)
        markiert = cdp.js("(document.querySelector('#schnellauswahl "
                          "[aria-current=date]') || {}).innerText")
        protokoll(8, z["url"] == f"/hallen/{HALLE}/zeitfenster?datum={TAG}"
                  and " ".join((markiert or "").split()) == "DO 10.12.",
                  f"URL {z['url']}; markiert '{markiert}'")

        # 9 Freie und belegte Zeitfenster
        f9 = zeitfenster(cdp)
        at05.bild(cdp, "at08-09-zeitfenster")
        ok9 = len(f9) == 5 and all(
            f["symbol"] and f["text"] == ("Belegt" if f["nr"] == "2"
                                          else "Frei")
            and f["buchen"] == (f["nr"] != "2") for f in f9)
        farben = {f["status"]: f["farbe"] for f in f9}
        protokoll(9, ok9 and farben["frei"] != farben["belegt"],
                  f"{[(f['nr'], f['text'], f['buchen']) for f in f9]}; "
                  f"Randfarben {farben}")

        # 10 Buchen: Klick 3
        lib.klicke(cdp, 'form[action$="/zeitfenster/4/buchen"] button',
                   zaehlen="Buchen 20-21")
        z = zustand(cdp)
        f10 = {f["nr"]: f["text"] for f in zeitfenster(cdp)}
        eigene = buchungen(db, 1)
        at05.bild(cdp, "at08-10-gebucht")
        protokoll(10, z["meldungen"] == [GEBUCHT] and f10["4"] == "Belegt"
                  and eigene == [(eigene[0][0], HALLE, TAG, 4)]
                  and len(lib.klicks) == 3,
                  f"Meldung {z['meldungen']}; Fenster 4 '{f10['4']}'; DB "
                  f"{eigene}; Klicks nach Anmeldung {lib.klicks}")

        # 11 Meine Buchungen über die Navigation
        lib.klicke(cdp, '.hauptnavigation a[href="/buchungen"]')
        at05.uebersicht(cdp)
        z = zustand(cdp)
        halle_name = db_ids(db, "SELECT name || ' (' || stadt || ')' "
                            "FROM halle WHERE id = ?", (HALLE,))[0]
        karten = cdp.js("[...document.querySelectorAll('#buchungen > li')]"
                        ".map(l => [l.dataset.buchungId,"
                        " l.querySelector('h2').innerText,"
                        " ...[...l.querySelectorAll('dd')].map(d => "
                        "d.innerText)])")
        at05.bild(cdp, "at08-11-buchungen")
        protokoll(11, karten == [[str(eigene[0][0]), halle_name,
                                  "10.12.2026", "20:00–21:00"]]
                  and z["aktuell"] == ["Meine Buchungen"],
                  f"Karten {karten}; aktuell {z['aktuell']}")

        # 12 Stornieren abbrechen
        sel = f'form[action="/buchungen/{eigene[0][0]}/stornieren"] button'
        typ, text, anfragen = at05.klicke_mit_dialog(cdp, sel, False)
        protokoll(12, typ == "confirm" and text == at05.RUECKFRAGE
                  and anfragen == [] and buchungen(db, 1) == eigene,
                  f"Dialog {typ} '{text}'; Anfragen {anfragen}; DB "
                  f"unverändert {buchungen(db, 1) == eigene}")

        # 13 Stornieren bestätigen
        typ, text, anfragen = at05.klicke_mit_dialog(cdp, sel, True)
        z = zustand(cdp)
        leer = cdp.js("(document.querySelector('#keine-buchungen') || {})"
                      ".innerText")
        at05.bild(cdp, "at08-13-storniert")
        protokoll(13, len(anfragen) == 1 and anfragen[0].startswith("POST")
                  and z["meldungen"] == [STORNIERT]
                  and (leer or "").startswith(LEER)
                  and buchungen(db, 1) == [],
                  f"Anfragen {anfragen}; Meldung {z['meldungen']}; "
                  f"Leerzustand '{leer}'")

        # 14 404-Seite
        at05.gehe(cdp, "/gibt-es-nicht")
        z = zustand(cdp)
        link = cdp.js("!!document.querySelector('.fehlerseite a[href=\"/\"]')")
        at05.bild(cdp, "at08-14-404")
        protokoll(14, z["status"] == 404 and z["h1"] == "Seite nicht gefunden"
                  and link and "Not Found" not in cdp.js(
                      "document.body.innerText"),
                  f"Status {z['status']}; H1 '{z['h1']}'; Link {link}")

        # 15 Smartphone (390 und 320 px)
        befunde = []
        for breite in (390, 320):
            viewport(cdp, breite, 844, True)
            for pfad in ("/", f"/hallen/{HALLE}/zeitfenster?datum={TAG}",
                         "/buchungen", "/anmelden"):
                at05.gehe(cdp, pfad)
                z = zustand(cdp)
                if z["breite"][0] > z["breite"][1]:
                    befunde.append((breite, pfad, z["breite"]))
                if pfad == "/" and z["spalten"] != 1:
                    befunde.append((breite, "Spalten", z["spalten"]))
        at05.gehe(cdp, "/")
        at05.bild(cdp, "at08-15-smartphone")
        protokoll(15, befunde == [], f"Befunde {befunde}")

        # 16 Tablet (768 px)
        viewport(cdp, 768, 1024, True)
        at05.gehe(cdp, "/")
        z = zustand(cdp)
        at05.gehe(cdp, f"/hallen/{HALLE}/zeitfenster?datum={TAG}")
        z2 = zustand(cdp)
        protokoll(16, z["spalten"] == 2 and z["breite"][0] <= z["breite"][1]
                  and z2["breite"][0] <= z2["breite"][1],
                  f"Spalten {z['spalten']}; Breiten {z['breite']}, "
                  f"{z2['breite']}")
        viewport(cdp, 1440, 900, False)

        # 17 Tastatur: Sprunglink, sichtbarer Fokus, Suche per Enter
        lib.abmelden(cdp)
        at05.gehe(cdp, "/")
        taste(cdp, "Tab", "Tab", 9)
        erster = fokus(cdp)
        schritte = [erster]
        for _ in range(8):
            taste(cdp, "Tab", "Tab", 9)
            schritte.append(fokus(cdp))
            if schritte[-1]["id"] == "plz":
                break
        cdp.rufe("Input.insertText", text="24118")
        cdp.lade(lambda: taste(cdp, "Enter", "Enter", 13, "\r"))
        z = zustand(cdp)
        kiel_plz = db_ids(db, "SELECT id FROM halle WHERE plz = '24118' "
                          "ORDER BY id")
        protokoll(17, erster["klasse"] == "sprunglink"
                  and all(s["outline"].startswith("solid 3px")
                          for s in schritte)
                  and schritte[-1]["id"] == "plz" and z["ids"] == kiel_plz,
                  "Fokusfolge "
                  f"{[s['klasse'] or s['id'] or s['tag'] for s in schritte]};"
                  f" Rahmen {schritte[0]['outline']}; Ergebnis {z['ids']}")

        # 18 Hinweis auf jeder besuchten Seite
        protokoll(18, len(hinweise) >= 10 and all(hinweise.values()),
                  f"{sum(hinweise.values())} von {len(hinweise)} Seiten mit "
                  "Hinweisleiste und Fußhinweis")
    finally:
        chrome.terminate()
        server.terminate()
        time.sleep(0.5)
    ok = all(o for _, o in ergebnisse) and len(ergebnisse) == 18
    print("GESAMT:", "bestanden" if ok else "nicht bestanden")


if __name__ == "__main__":
    main()
