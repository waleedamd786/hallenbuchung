"""at05_cdp: Automatisierter Browserlauf zu AT-05 (eigene Buchungen).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Nutzer A und B arbeiten in getrennten Browser-Kontexten
(eigene Cookies und Sessions).

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-05, AK-05.1 bis AK-05.3, UC-05, UC-06; Issues #30, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python at05_cdp.py <projektpfad> <arbeitsordner>
"""

import base64
import json
import os
import secrets
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import at04_cdp_v2 as lib

PROJEKT, ARBEIT = lib.PROJEKT, lib.ARBEIT
BASIS = lib.BASIS
SZENARIO_HEUTE = date(2026, 12, 10)
BILDER = ARBEIT / "bilder"
ergebnisse = []


def protokoll(schritt, ok, beobachtet):
    """Gib einen Prüfschritt mit Urteil aus und merke das Ergebnis."""
    ergebnisse.append((schritt, ok))
    print(f"Schritt {schritt}: {'OK' if ok else 'ABWEICHUNG'} | {beobachtet}")


def neue_seite(browser, kontext=None):
    """Lege einen Tab (optional in eigenem Kontext) an und verbinde."""
    params = {"url": "about:blank"}
    if kontext:
        params["browserContextId"] = kontext
    ziel = browser.rufe("Target.createTarget", **params)["targetId"]
    cdp = lib.Cdp(lib.WebSocket(
        f"ws://127.0.0.1:{lib.CDP_PORT}/devtools/page/{ziel}"))
    cdp.rufe("Page.enable")
    return cdp


RUECKFRAGE = "Möchtest du diese Buchung wirklich stornieren?"


def klicke_mit_dialog(cdp, selektor, annehmen):
    """Echter Mausklick, der einen confirm()-Dialog auslöst.

    mouseReleased kehrt erst zurück, wenn der Dialog geschlossen ist;
    deshalb wird es ohne Warten gesendet, der Dialog über CDP
    beantwortet und erst dann weitergelesen. Liefert den Dialogtext
    und die Liste der danach gesendeten Anfragen an /stornieren.
    """
    x, y = cdp.js(
        f"(e => {{ e.scrollIntoView({{block: 'center'}});"
        f" const r = e.getBoundingClientRect();"
        f" return [r.x + r.width / 2, r.y + r.height / 2]; }})"
        f"(document.querySelector({json.dumps(selektor)}))")
    cdp.ereignisse.clear()
    cdp.rufe("Input.dispatchMouseEvent", type="mousePressed", x=x, y=y,
             button="left", clickCount=1)
    cdp.nr += 1
    cdp.ws.senden(json.dumps({"id": cdp.nr,
                              "method": "Input.dispatchMouseEvent",
                              "params": {"type": "mouseReleased", "x": x,
                                         "y": y, "button": "left",
                                         "clickCount": 1}}))
    dialog = cdp.warte_auf("Page.javascriptDialogOpening")["params"]
    cdp.rufe("Page.handleJavaScriptDialog", accept=annehmen)
    # Nicht lib.warte_auf: es verwirft alle Ereignisse vor dem
    # Ladeereignis und damit auch die zu zählenden Anfragen.
    ende = time.time() + 15
    while annehmen and not any(m.get("method") == "Page.loadEventFired"
                               for m in cdp.ereignisse):
        if time.time() > ende:
            raise TimeoutError("Page.loadEventFired")
        cdp.ereignisse.append(json.loads(cdp.ws.empfangen()))
    time.sleep(0.6)
    cdp.js("1")  # liest bis dahin eingegangene Ereignisse ein
    anfragen = [m["params"]["request"]["method"] + " "
                + m["params"]["request"]["url"]
                for m in cdp.ereignisse
                if m.get("method") == "Network.requestWillBeSent"
                and "/stornieren" in m["params"]["request"]["url"]]
    return dialog["type"], dialog["message"], anfragen


def gehe(cdp, pfad):
    """Öffne ``pfad`` in der Anwendung und warte auf das Laden."""
    cdp.lade(lambda: cdp.rufe("Page.navigate", url=BASIS + pfad))


def bild(cdp, name):
    """Speichere ein Bildschirmfoto der ganzen Seite als PNG."""
    BILDER.mkdir(parents=True, exist_ok=True)
    daten = cdp.rufe("Page.captureScreenshot", format="png",
                     captureBeyondViewport=True)["data"]
    (BILDER / f"{name}.png").write_bytes(base64.b64decode(daten))


def uebersicht(cdp):
    """Lies Buchungskarten, Leerzustand und Meldungen der Übersicht."""
    return cdp.js(
        "({url: location.pathname + location.search,"
        " zeilen: [...document.querySelectorAll('#buchungen > li')]"
        "  .map(r => [r.dataset.buchungId,"
        "   r.querySelector('h2').innerText.trim(),"
        "   ...[...r.querySelectorAll('dd')].map(c => c.innerText.trim())]),"
        " leer: !!document.querySelector('#keine-buchungen'),"
        " meldungen: [...document.querySelectorAll('#meldungen p')]"
        "  .map(p => p.className + ':' + p.innerText),"
        " text: document.body.innerText})")


def main():
    """Führe AT-05 mit eigener Datenbank aus und gib das Urteil aus."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / "db" / "hallenbuchung.db"
    umgebung = dict(os.environ, PYTHONPATH=str(PROJEKT / "src"),
                    HALLENBUCHUNG_SECRET_KEY=secrets.token_hex(32),
                    HALLENBUCHUNG_DATENBANK=str(db),
                    AT04_HEUTE=SZENARIO_HEUTE.isoformat())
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
        kontext_a = browser.rufe("Target.createBrowserContext")[
            "browserContextId"]
        kontext_b = browser.rufe("Target.createBrowserContext")[
            "browserContextId"]
        a = neue_seite(browser, kontext_a)
        b = neue_seite(browser, kontext_b)
        db = str(db)
        print("Anwendungsdatum (HEUTE):", SZENARIO_HEUTE.isoformat())

        # 1 Anmeldung Nutzer A
        lib.anmelden(a, lib.EMAIL, lib.PASSWORT)
        a1 = lib.ansicht(a)
        protokoll(1, a1["url"] == "/" and "demo1" in (a1["nutzer"] or ""),
                  f"URL {a1['url']}; '{a1['nutzer']}'")
        # Vorbedingung AK-05.1: Nutzer B (eigener Kontext) bucht
        # Nord am 11.12. 20-21 Uhr über die Oberfläche.
        lib.anmelden(b, lib.EMAIL2, lib.PASSWORT2)
        gehe(b, "/hallen/4/zeitfenster?datum=2026-12-11")
        lib.klicke(b, 'form[action="/hallen/4/zeitfenster/4/buchen"] button')
        buchung_b = [r for r in lib.buchungen(db) if r[2] == 2]
        # 2 Nutzer A bucht Nord 10.12. 18-19 Uhr (Halle, Datum, Buchen)
        lib.klicke(a, 'a[href="/hallen/4/zeitfenster"]')
        lib.klicke(a, '#schnellauswahl a[href$="datum=2026-12-10"]')
        lib.klicke(a, 'form[action="/hallen/4/zeitfenster/2/buchen"] button')
        a2 = lib.ansicht(a)
        eigene = [r for r in lib.buchungen(db) if r[2] == 1]
        protokoll(2, len(eigene) == 1
                  and eigene[0][1:] == ("2026-12-10", 1, 4, 2)
                  and any(m.startswith("meldung-erfolg:")
                          for m in a2["meldungen"])
                  and len(buchung_b) == 1,
                  f"Meldungen {a2['meldungen']}; DB {lib.buchungen(db)}")
        id_a, id_b = eigene[0][0], buchung_b[0][0]
        # 3 Menüpunkt „Meine Buchungen“
        lib.klicke(a, 'header nav a[href="/buchungen"]')
        u3 = uebersicht(a)
        protokoll(3, u3["url"] == "/buchungen", f"URL {u3['url']}")
        # 4 Darstellung Halle, Datum, Zeitfenster
        protokoll(4, u3["zeilen"] == [[
                      str(id_a), "Dreifeldhalle Altes Gymnasium (Flensburg)",
                                       "10.12.2026", "18:00–19:00"]],
                  f"Zeilen {u3['zeilen']}")
        # 5 Keine Buchung von B sichtbar
        protokoll(5, str(id_b) not in [z[0] for z in u3["zeilen"]]
                  and "11.12.2026" not in u3["text"]
                  and "20:00–21:00" not in u3["text"],
                  f"Buchung B (ID {id_b}, 11.12.2026 20:00–21:00) nicht "
                  f"im Text: {'11.12.2026' not in u3['text']}")
        # 6a Rückfrage erscheint; Abbrechen ändert nichts
        a.rufe("Network.enable")
        knopf = f'form[action="/buchungen/{id_a}/stornieren"] button'
        stand6 = lib.buchungen(db)
        typ, text, anfragen = klicke_mit_dialog(a, knopf, False)
        u6a = uebersicht(a)
        protokoll("6a", typ == "confirm" and text == RUECKFRAGE
                  and anfragen == [] and lib.buchungen(db) == stand6
                  and [z[0] for z in u6a["zeilen"]] == [str(id_a)]
                  and u6a["meldungen"] == [],
                  f"Dialog {typ}: '{text}'; Anfragen {anfragen}; "
                  f"Zeilen {u6a['zeilen']}; DB unverändert "
                  f"{lib.buchungen(db) == stand6}")
        # 6b Rückfrage bestätigen: Stornieren der eigenen Buchung
        typ, text, anfragen = klicke_mit_dialog(a, knopf, True)
        u6 = uebersicht(a)
        protokoll("6b", text == RUECKFRAGE
                  and anfragen == [(f"POST {BASIS}/buchungen/{id_a}"
                                    "/stornieren")]
                  and u6["url"] == "/buchungen"
                  and any(m.startswith("meldung-erfolg:")
                          and "storniert" in m for m in u6["meldungen"])
                  and not any(r[0] == id_a for r in lib.buchungen(db)),
                  f"Anfragen {anfragen}; Meldungen {u6['meldungen']}; "
                  f"DB {lib.buchungen(db)}")
        # 7 Buchung verschwindet aus der Übersicht
        protokoll(7, u6["zeilen"] == [] and u6["leer"],
                  f"Zeilen {u6['zeilen']}; Hinweis leer {u6['leer']}")
        # 8 Zeitfenster wieder frei
        gehe(a, "/hallen/4/zeitfenster?datum=2026-12-10")
        a8 = lib.ansicht(a)
        protokoll(8, a8["status"].get("2") == "frei"
                  and "/hallen/4/zeitfenster/2/buchen" in a8["buttons"],
                  f"Status 2: {a8['status'].get('2')}; Buchen-Button "
                  f"{'/hallen/4/zeitfenster/2/buchen' in a8['buttons']}")
        # 9 Manipulierter Stornierungsversuch der fremden Buchung:
        # Formular mit A's gültigem CSRF-Token und der ID von B.
        stand9 = lib.buchungen(db)
        gehe(a, "/buchungen")
        a.js("(() => { const f = document.createElement('form');"
             f" f.method='post'; f.action='/buchungen/{id_b}/stornieren';"
             " f.appendChild(document.querySelector('[name=csrf_token]')"
             ".cloneNode());"
             " const n = document.createElement('input'); n.type='hidden';"
             " n.name='nutzer_id'; n.value='2'; f.appendChild(n);"
             " const k = document.createElement('button'); k.id='fremd';"
             " k.textContent='x'; f.appendChild(k);"
             " document.body.appendChild(f); })()")
        lib.klicke(a, "#fremd")
        u9 = uebersicht(a)
        protokoll(9, u9["url"] == "/buchungen"
                  and any(m.startswith("meldung-fehler:")
                          and "kann nicht storniert" in m
                          for m in u9["meldungen"])
                  and "Dreifeldhalle Altes Gymnasium" not in u9["text"]
                  and "11.12.2026" not in u9["text"],
                  f"Meldungen {u9['meldungen']}")
        # 10 Fremde Buchung unverändert (DB, Sicht B, Belegung)
        gehe(b, "/buchungen")
        u10 = uebersicht(b)
        gehe(b, "/hallen/4/zeitfenster?datum=2026-12-11")
        b10 = lib.ansicht(b)
        protokoll(10, lib.buchungen(db) == stand9 == buchung_b
                  and [z[0] for z in u10["zeilen"]] == [str(id_b)]
                  and b10["status"].get("4") == "belegt",
                  f"DB {lib.buchungen(db)}; B sieht {u10['zeilen']}; "
                  f"Status 4 am 11.12.: {b10['status'].get('4')}")
        # 11 Gast: Übersicht nicht zugänglich
        gast = neue_seite(browser, browser.rufe(
            "Target.createBrowserContext")["browserContextId"])
        gehe(gast, "/buchungen")
        g11 = lib.ansicht(gast)
        protokoll(11, g11["url"] == "/anmelden"
                  and any("anmelden" in m for m in g11["meldungen"])
                  and not gast.js("!!document.querySelector("
                                  "'a[href=\"/buchungen\"]')"),
                  f"URL {g11['url']}; Meldungen {g11['meldungen']}")
        # 12 Smartphone-Breite (390 px): Übersicht ohne waagerechtes
        # Scrollen bedienbar (Ansicht von B mit einer Buchung).
        b.rufe("Emulation.setDeviceMetricsOverride", width=390,
               height=844, deviceScaleFactor=2, mobile=True)
        gehe(b, "/buchungen")
        masse = b.js("[document.documentElement.scrollWidth, innerWidth,"
                     " (() => { const r = document.querySelector("
                     "'#buchungen button').getBoundingClientRect();"
                     " return r.right <= innerWidth && r.width > 0; })()]")
        bild(b, "at05-meine-buchungen-smartphone")
        protokoll(12, masse[0] <= masse[1] and masse[2],
                  f"scrollWidth {masse[0]} / Breite {masse[1]}; "
                  f"Button sichtbar {masse[2]}")
        print("DB-Endstand:", lib.buchungen(db))
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(10)
        server.wait(10)
    print("GESAMT:", "bestanden" if all(ok for _, ok in ergebnisse)
          and len(ergebnisse) == 13 else "nicht bestanden")


if __name__ == "__main__":
    main()
