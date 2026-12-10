"""bilder: Bildschirmfotos und Breitenprüfung (Hilfsmodul).

Startet die echte Anwendung mit eigener, neuer SQLite-Datenbank im
Arbeitsordner und steuert Headless Chrome über das
DevTools-Protokoll (nur Standardbibliothek). Port 5000 bleibt frei.
Fotografiert Seiten in Desktop-, Tablet- und Smartphone-Breite
und misst horizontalen Überlauf; von altbestand_cdp.py genutzt.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 09.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: Issue #75 (responsives Webdesign); Issue #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
Aufruf: python bilder.py <projektpfad> <arbeitsordner> [kennung]
"""

import base64
import json
import os
import secrets
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import at04_cdp_v2 as lib
import at05_cdp as at05

PROJEKT, ARBEIT, BASIS = lib.PROJEKT, lib.ARBEIT, lib.BASIS
KENNUNG = sys.argv[3] if len(sys.argv) > 3 else "v1"
BILDER = ARBEIT / f"bilder-{KENNUNG}"
BREITEN = [320, 375, 390, 768, 1024, 1440, 1920]
GERAETE = {"desktop": (1440, 900, False), "tablet": (768, 1024, True),
           "smartphone": (390, 844, True)}


def viewport(cdp, breite, hoehe, mobil):
    """Emuliere eine Bildschirmgröße; ``mobil`` für Touch-Geräte."""
    cdp.rufe("Emulation.setDeviceMetricsOverride", width=breite,
             height=hoehe, deviceScaleFactor=1, mobile=mobil)


def foto(cdp, name, ganz=True):
    """Speichere ein Bildschirmfoto; bei ``ganz`` die ganze Seite."""
    BILDER.mkdir(parents=True, exist_ok=True)
    params = {"format": "png"}
    if ganz:
        m = cdp.rufe("Page.getLayoutMetrics")["cssContentSize"]
        params.update(captureBeyondViewport=True, clip={
            "x": 0, "y": 0, "width": m["width"],
            "height": min(m["height"], 6000), "scale": 1})
    daten = cdp.rufe("Page.captureScreenshot", **params)["data"]
    (BILDER / f"{name}.png").write_bytes(base64.b64decode(daten))


def abschnitte(cdp, name, anzahl=3, hoehe=844):
    """Fotografiere die Seite abschnittsweise in Bildschirmhöhe."""
    BILDER.mkdir(parents=True, exist_ok=True)
    m = cdp.rufe("Page.getLayoutMetrics")["cssContentSize"]
    for i in range(anzahl):
        y = i * hoehe
        if y >= m["height"]:
            break
        daten = cdp.rufe("Page.captureScreenshot", format="png",
                         captureBeyondViewport=True, clip={
                             "x": 0, "y": y, "width": m["width"],
                             "height": min(hoehe, m["height"] - y),
                             "scale": 1})["data"]
        (BILDER / f"{name}-{i + 1}.png").write_bytes(
            base64.b64decode(daten))


def ueberlauf(cdp):
    """Miss waagerechten Überlauf und nenne zu breite Elemente."""
    return cdp.js(
        "({scroll: document.documentElement.scrollWidth, inner: innerWidth,"
        " breit: [...document.querySelectorAll('body *')].filter(e => "
        "e.getBoundingClientRect().right > innerWidth + 1).slice(0, 5)"
        ".map(e => e.tagName + '.' + e.className)})")


def main():
    """Fotografiere die Seiten in allen Breiten und prüfe Überlauf."""
    ARBEIT.mkdir(parents=True, exist_ok=True)
    db = ARBEIT / f"db-{KENNUNG}" / "hallenbuchung.db"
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
         f"--user-data-dir={ARBEIT / ('chrome-' + KENNUNG)}",
         "--window-size=1440,900", "--no-first-run",
         "--no-default-browser-check", "--hide-scrollbars",
         "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lib.warte_auf_http(BASIS + "/")
        version = json.loads(lib.warte_auf_http(
            f"http://127.0.0.1:{lib.CDP_PORT}/json/version"))
        print("Browser:", version["Browser"])
        browser = lib.Cdp(lib.WebSocket(version["webSocketDebuggerUrl"]))
        cdp = at05.neue_seite(browser)
        cdp.rufe("Network.enable")
        tag = "2026-12-10"

        # Vorbedingung über die Oberfläche: demo2 bucht 18-19 Uhr in
        # Halle 7, damit die Zeitfensteransicht belegt und frei zeigt.
        viewport(cdp, 1440, 900, False)
        lib.anmelden(cdp, "demo2@example.test", "Demo2-Passwort!")
        at05.gehe(cdp, f"/hallen/7/zeitfenster?datum={tag}")
        lib.klicke(cdp, 'form[action$="/zeitfenster/2/buchen"] button')
        lib.abmelden(cdp)

        seiten = {
            "start": "/",
            "stadtfilter-flensburg": "/?stadt=Flensburg&plz=",
            "suche-25746": "/?plz=25746",
            "suche-ungueltig": "/?plz=25a46",
            "suche-leer": "/?plz=99999",
            "anmelden": "/anmelden",
            "zeitfenster-gast": f"/hallen/7/zeitfenster?datum={tag}",
            "zeitfenster-ohne-datum": "/hallen/4/zeitfenster",
            "nicht-gefunden": "/gibt-es-nicht",
        }
        for geraet, (b, h, mobil) in GERAETE.items():
            viewport(cdp, b, h, mobil)
            for name, pfad in seiten.items():
                at05.gehe(cdp, pfad)
                foto(cdp, f"{geraet}-{name}")
                if geraet == "smartphone":
                    abschnitte(cdp, f"{geraet}-{name}-abschnitt")
        # Anmeldefehler
        viewport(cdp, 1440, 900, False)
        at05.gehe(cdp, "/anmelden")
        lib.tippen(cdp, "#email", "demo1@example.test")
        lib.tippen(cdp, "#passwort", "falsch")
        lib.klicke(cdp, 'form[action$="/anmelden"] button')
        foto(cdp, "desktop-anmelden-fehler")

        # Angemeldet: buchen, Bestätigung, Meine Buchungen
        lib.anmelden(cdp, "demo1@example.test", "Demo1-Passwort!")
        foto(cdp, "desktop-start-angemeldet", ganz=False)
        at05.gehe(cdp, f"/hallen/7/zeitfenster?datum={tag}")
        foto(cdp, "desktop-zeitfenster-angemeldet")
        lib.klicke(cdp, 'form[action$="/zeitfenster/4/buchen"] button')
        foto(cdp, "desktop-buchung-bestaetigt")
        at05.gehe(cdp, "/hallen/14/zeitfenster?datum=2026-12-11")
        lib.klicke(cdp, 'form[action$="/zeitfenster/1/buchen"] button')
        at05.gehe(cdp, "/buchungen")
        foto(cdp, "desktop-meine-buchungen")
        for geraet in ("tablet", "smartphone"):
            viewport(cdp, *GERAETE[geraet])
            for name, pfad in (("zeitfenster-angemeldet",
                                f"/hallen/7/zeitfenster?datum={tag}"),
                               ("meine-buchungen", "/buchungen"),
                               ("start-angemeldet", "/")):
                at05.gehe(cdp, pfad)
                foto(cdp, f"{geraet}-{name}", ganz=name != "start-angemeldet")
                if geraet == "smartphone":
                    abschnitte(cdp, f"{geraet}-{name}-abschnitt")
        viewport(cdp, 1440, 900, False)

        # Breitenprüfung über alle Seitenarten (angemeldet + Gast)
        pfade = [*seiten.values(),
                 "/buchungen", f"/hallen/7/zeitfenster?datum={tag}"]
        befunde = []
        for breite in BREITEN:
            viewport(cdp, breite, 900, breite < 1024)
            for pfad in pfade:
                at05.gehe(cdp, pfad)
                u = ueberlauf(cdp)
                if u["scroll"] > u["inner"] or u["breit"]:
                    befunde.append((breite, pfad, u))
        print("Ueberlauf-Befunde:", json.dumps(befunde, ensure_ascii=False))
        print("Breiten geprueft:", BREITEN, "Seiten:", len(pfade))
    finally:
        chrome.terminate()
        server.terminate()


if __name__ == "__main__":
    main()
