"""Integrationstests der Gestaltung und der Fehlerseiten (Issue #75).

Prüft über den Flask-Testclient mit echter temporärer SQLite-Datenbank
(pytest ``tmp_path``), dass das zentrale Stylesheet und die lokalen
Grafiken ausgeliefert werden, die Seiten keine externen Ressourcen
laden, Navigation, Hallenkarten, Trefferzahl und Kennzahlen stimmen,
der Hinweis auf das Studienprojekt auch auf Fehlerseiten steht, die
deutsche 404-Seite den Status 404 behält, der Belegungsstatus als Text
erscheint, die Du-Ansprache durchgehend gilt (R30-12) und die
Sicherheitsmerkmale der Formulare erhalten bleiben.

Die Testorakel stammen aus dem Auftrag zu #75 (Farben, Navigation,
Karten, 404-Seite, Status nicht nur über Farbe, Du-Ansprache, keine
externen Ressourcen) und aus REQ-02 bis REQ-05. Erwartete Anzahlen
liest der Test unabhängig vom geprüften Code per SQL aus der
Datenbank. Die Darstellung in echten Bildschirmbreiten prüft AT-08 im
Browser; dieser Test ersetzt sie nicht.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-01 bis REQ-05; NFR-02, NFR-03; R30-12, R30-13, R71-06;
ADR-01; Issue #75
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #75. Prüfung durch den
Projektverantwortlichen steht aus.
Überarbeitet: 09.12.2026, Issue #75: Seitenaufrufe und Buchungen
nutzen eine reale Halle, weil die Startdaten keine Demo-Hallen mehr
enthalten; Testorakel unverändert.
Überarbeitet: 09.12.2026, Issue #75 (R75-11): TC-179 prüft den
einheitlichen Hinweis in Hinweisleiste und Fußbereich und das Fehlen
des früheren Satzes zu fiktiven Hallen.
"""

import re
import sqlite3
from datetime import date
from http import HTTPStatus
from pathlib import Path

import pytest
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import create_app
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.routes import (
    MELDUNG_BELEGT,
    MELDUNG_GEBUCHT,
    MELDUNG_KEINE_TREFFER,
    MELDUNG_NICHT_VERFUEGBAR,
    MELDUNG_STORNIERT,
    MELDUNG_UNGUELTIG,
    MELDUNG_UNGUELTIGE_PLZ,
)

TEST_SECRET_KEY = "nur-fuer-tests"
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
HEUTE = date(2026, 12, 10)
FENSTER_18_19 = 2
PLZ_HEIDE = "25746"
PLZ_OHNE_HALLE = "99999"
# Reale Halle der Startdaten (Dreifeldhalle Altes Gymnasium,
# Flensburg); seit #75 gibt es regulär keine Demo-Halle mehr.
HALLE = 4
# Fünf Zeitfenster laut Startdaten (Entwurf §5.2); die Anzahl prüft
# TC-182 nur als Vorbedingung, die Zeiten selbst kommen aus den Daten.
ANZAHL_ZEITFENSTER = 5
# Der Hinweis steht in der Hinweisleiste und im Fußbereich (#75).
HINWEIS_STELLEN = 2

STYLESHEET = "/static/css/hallenbuchung.css"
GRAFIKEN = [
    "/static/img/logo.svg",
    "/static/img/spielfeld.svg",
    "/static/img/sporthalle.svg",
]
# Einzige erlaubte Adresse mit Schema: der SVG-Namensraum. Er wird
# nicht geladen, sondern kennzeichnet nur das Format.
SVG_NAMENSRAUM = "http://www.w3.org/2000/svg"

CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
HALLENKARTE = re.compile(
    r'<li class="hallenkarte( hallenkarte-demo)?"\s+'
    r'data-halle-id="(\d+)">(.*?)</li>',
    re.DOTALL,
)
ZEITFENSTER = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"\s+'
    r'class="slot slot-\2">(.*?)</li>',
    re.DOTALL,
)
TREFFERZAHL = re.compile(
    r'<p id="trefferzahl" class="trefferzahl">(.*?)</p>', re.DOTALL
)
KENNZAHL = re.compile(r"<li><strong>(\d+)</strong> ([^<]+)</li>")
POST_FORMULAR = re.compile(
    r'<form\b[^>]*\bmethod="post"[^>]*>(.*?)</form>', re.DOTALL
)
H1 = re.compile(r"<h1[\s>]")
EXTERNE_ADRESSE = re.compile(r'(?:src|href|action)="(?:https?:)?//')
BILD = re.compile(r"<img\b[^>]*>")
INLINE_SVG = re.compile(r"<svg\b[^>]*>")
EINGABEFELD = re.compile(r'<(?:input|select)\b(?![^>]*type="hidden")[^>]*>')
FELD_ID = re.compile(r'\bid="([^"]+)"')
# Formen der Sie-Anrede, die in der Oberfläche nicht mehr vorkommen
# dürfen (R30-12). Bewusst streng: Auch ein großes „Sie“ am
# Satzanfang gilt als Treffer, weil es als Anrede gelesen werden kann.
SIE_ANREDE = re.compile(r"\b(?:Sie|Ihr|Ihre|Ihren|Ihrem|Ihnen)\b")


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit Testdatenbank und festem Datum."""
    return create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
            "HEUTE": _fester_tag,
        }
    )


def _hallen_sql(db: str) -> list[sqlite3.Row]:
    """Lies alle Hallen direkt per SQL (unabhängiges Orakel)."""
    with verbindung(db) as conn:
        return conn.execute(
            "SELECT id, name, stadt, plz FROM halle ORDER BY id"
        ).fetchall()


def _csrf_token(client: FlaskClient) -> str:
    """Lies ein gültiges, an die Session gebundenes CSRF-Token."""
    html = client.get("/anmelden").get_data(as_text=True)
    if "csrf_token" not in html:
        html = client.get("/").get_data(as_text=True)
    treffer = CSRF_FELD.search(html)
    assert treffer is not None
    return treffer.group(1)


def _angemeldeter_client(app: Flask) -> FlaskClient:
    """Liefere einen über das Formular angemeldeten Client (demo1)."""
    client = app.test_client()
    email, passwort = DEMO1
    antwort = client.post(
        "/anmelden",
        data={
            "csrf_token": _csrf_token(client),
            "email": email,
            "passwort": passwort,
        },
    )
    assert antwort.status_code == HTTPStatus.FOUND
    return client


def _buchen(client: FlaskClient, halle_id: int, nummer: int) -> TestResponse:
    """Sende das Buchen-Formular für das Szenariodatum."""
    return client.post(
        f"/hallen/{halle_id}/zeitfenster/{nummer}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": HEUTE.isoformat()},
    )


def _folge(client: FlaskClient, antwort: TestResponse) -> str:
    """Folge einer 303-Weiterleitung per GET und liefere das HTML."""
    assert antwort.status_code == HTTPStatus.SEE_OTHER
    return client.get(antwort.headers["Location"]).get_data(as_text=True)


def _text(html: str) -> str:
    """Liefere den sichtbaren Text ohne Tags und Mehrfachleerzeichen."""
    ohne_kommentare = re.sub(r"<!--.*?-->", " ", html, flags=re.DOTALL)
    return " ".join(re.sub(r"<[^>]+>", " ", ohne_kommentare).split())


def _seiten(app: Flask) -> dict[str, str]:
    """Rufe jede Seitenart einmal auf und liefere ihr HTML.

    Enthält Gast- und Nutzersicht, Hinweise nach Aktionen sowie die
    Fehlerseiten, damit Prüfungen über alle Oberflächentexte laufen.
    """
    gast = app.test_client()
    nutzer = _angemeldeter_client(app)
    tag = HEUTE.isoformat()
    zeitfenster = f"/hallen/{HALLE}/zeitfenster"
    seiten = {
        "start": gast.get("/"),
        "plz-ungueltig": gast.get("/?plz=2574"),
        "plz-ohne-treffer": gast.get(f"/?plz={PLZ_OHNE_HALLE}"),
        "anmelden": gast.get("/anmelden"),
        "anmelden-fehler": gast.post(
            "/anmelden",
            data={
                "csrf_token": _csrf_token(gast),
                "email": "unbekannt@example.test",
                "passwort": "falsch",
            },
        ),
        "zeitfenster-gast": gast.get(f"{zeitfenster}?datum={tag}"),
        "zeitfenster-ohne-datum": gast.get(zeitfenster),
        "buchungen-leer": nutzer.get("/buchungen"),
        "nicht-gefunden": gast.get("/gibt-es-nicht"),
    }
    html = {name: antwort.get_data(as_text=True)
            for name, antwort in seiten.items()}
    html["gebucht"] = _folge(nutzer, _buchen(nutzer, HALLE, FENSTER_18_19))
    html["belegt"] = _folge(nutzer, _buchen(nutzer, HALLE, FENSTER_18_19))
    html["buchungen"] = nutzer.get("/buchungen").get_data(as_text=True)
    buchung_id = re.findall(r'data-buchung-id="(\d+)"', html["buchungen"])[0]
    stornieren = f"/buchungen/{buchung_id}/stornieren"
    html["storniert"] = _folge(
        nutzer, nutzer.post(stornieren,
                            data={"csrf_token": _csrf_token(nutzer)})
    )
    html["nicht-verfuegbar"] = _folge(
        nutzer, nutzer.post(stornieren,
                            data={"csrf_token": _csrf_token(nutzer)})
    )
    return html


# --- Stylesheet, Grafiken und lokale Ressourcen ---


def test_tc172_stylesheet_eingebunden(app: Flask) -> None:
    """TC-172 (#75): zentrales Stylesheet erreichbar und eingebunden.

    Erwartet: Das Stylesheet liefert 200 als CSS mit den Markenfarben
    aus dem Auftrag als CSS-Variablen, Umbruchregeln für schmale
    Bildschirme und Rücksicht auf reduzierte Bewegung; jede Seite
    bindet es ein und setzt den Viewport für Mobilgeräte.
    """
    client = app.test_client()

    antwort = client.get(STYLESHEET)
    css = antwort.get_data(as_text=True)
    antwort.close()

    assert antwort.status_code == HTTPStatus.OK
    assert antwort.mimetype == "text/css"
    for variable in (
        "--farbe-primaer: #103c31",
        "--farbe-sekundaer: #287b60",
        "--farbe-hintergrund: #f5f7f6",
        "--farbe-karte: #ffffff",
        "--farbe-text: #172b24",
        "--farbe-text-zweit: #52665d",
    ):
        assert variable in css
    assert "@media (prefers-reduced-motion: reduce)" in css
    for name, html in _seiten(app).items():
        assert f'href="{STYLESHEET}"' in html, name
        assert 'name="viewport" content="width=device-width' in html, name


def test_tc173_grafiken_lokal_und_ohne_externe_ressourcen(
    app: Flask,
) -> None:
    """TC-173 (#75): Logo und Grafiken lokal, keine externen Ressourcen.

    Erwartet: Logo und beide Grafiken liefern 200 als SVG und
    enthalten weder Skripte noch Verweise auf andere Adressen als den
    SVG-Namensraum. Keine Seite lädt Stylesheets, Bilder, Skripte oder
    Formularziele von fremden Servern (Offline-Betrieb, kein CDN).
    """
    client = app.test_client()

    for pfad in GRAFIKEN:
        antwort = client.get(pfad)
        svg = antwort.get_data(as_text=True)
        antwort.close()
        assert antwort.status_code == HTTPStatus.OK, pfad
        assert antwort.mimetype == "image/svg+xml", pfad
        assert "<script" not in svg, pfad
        assert "http" not in svg.replace(SVG_NAMENSRAUM, ""), pfad
    for name, html in _seiten(app).items():
        assert EXTERNE_ADRESSE.search(html) is None, name
        assert "<script" not in html, name


# --- Navigation, Hallenkarten und Kennzahlen ---


def test_tc174_navigation_nach_anmeldestatus(app: Flask) -> None:
    """TC-174 (#75, REQ-01, REQ-05.1): Navigation für Gast und Nutzer.

    Erwartet: Gäste sehen Logo-Link, „Sporthallen“ und „Anmelden“,
    aber weder „Meine Buchungen“ noch „Abmelden“. Angemeldete sehen
    „Sporthallen“, „Meine Buchungen“, ihre E-Mail-Adresse und das
    Abmelden-Formular (POST mit CSRF-Token). Die aktuelle Seite ist
    mit ``aria-current="page"`` markiert.
    """
    gast = app.test_client()
    nutzer = _angemeldeter_client(app)

    start_gast = gast.get("/").get_data(as_text=True)
    start_nutzer = nutzer.get("/").get_data(as_text=True)
    buchungen = nutzer.get("/buchungen").get_data(as_text=True)

    assert 'class="marke" href="/"' in start_gast
    assert 'aria-current="page">Sporthallen</a>' in start_gast
    assert 'href="/anmelden">' in start_gast
    assert 'href="/buchungen"' not in start_gast
    assert 'action="/abmelden"' not in start_gast
    assert '<a href="/buchungen">Meine Buchungen</a>' in start_nutzer
    assert "Angemeldet als demo1@example.test" in start_nutzer
    abmelden = re.search(
        r'<form method="post" action="/abmelden">(.*?)</form>',
        start_nutzer,
        re.DOTALL,
    )
    assert abmelden is not None
    assert 'name="csrf_token"' in abmelden.group(1)
    assert 'aria-current="page">Meine Buchungen</a>' in buchungen
    assert 'aria-current="page">Sporthallen</a>' not in buchungen


def test_tc175_hallenkarten_vollstaendig(app: Flask) -> None:
    """TC-175 (#75, REQ-02.1, #71): je Halle eine vollständige Karte.

    Erwartet: Die Startseite zeigt ohne Seitenaufteilung für jede Halle
    der Datenbank genau eine Karte in derselben Reihenfolge, mit Name,
    Stadt und Link zu ihren Zeitfenstern. Genau die Hallen ohne
    Postleitzahl sind als „Demo-Halle“ gekennzeichnet; reale Hallen
    zeigen Postleitzahl und Adresse. Seit #75 enthält die reguläre
    Datenbank nur reale Hallen; die Kennzeichnung prüft TC-140.
    """
    hallen = _hallen_sql(app.config["DATENBANK"])

    html = app.test_client().get("/").get_data(as_text=True)
    karten = HALLENKARTE.findall(html)

    assert [int(halle_id) for _, halle_id, _ in karten] == [
        halle["id"] for halle in hallen
    ]
    for (demo, halle_id, inhalt), halle in zip(karten, hallen, strict=True):
        assert f'<h3 class="hallenkarte-name">{halle["name"]}</h3>' in inhalt
        assert f"<dd>{halle['stadt']}</dd>" in inhalt
        assert f'href="/hallen/{halle_id}/zeitfenster"' in inhalt
        ist_demo = halle["plz"] is None
        assert bool(demo) == ist_demo
        assert ("Demo-Halle</p>" in inhalt) == ist_demo
        if not ist_demo:
            assert f"<dd>{halle['plz']}</dd>" in inhalt


@pytest.mark.parametrize(
    ("abfrage", "bedingung"),
    [
        ("", ""),
        (f"plz={PLZ_HEIDE}", f"plz = '{PLZ_HEIDE}'"),
        ("stadt=Husum", "stadt = 'Husum'"),
        (f"plz={PLZ_OHNE_HALLE}", f"plz = '{PLZ_OHNE_HALLE}'"),
    ],
    ids=["alle", "plz-mehrere", "stadt-eine", "keine"],
)
def test_tc176_trefferzahl(app: Flask, abfrage: str, bedingung: str) -> None:
    """TC-176 (#75, REQ-02.1 bis REQ-02.5): angezeigte Trefferzahl.

    Erwartet: Die Trefferzahl nennt genau die Anzahl der Hallen, die
    der Filter laut Datenbank liefert, mit Einzahl bei einem Treffer,
    und stimmt mit der Zahl der Karten überein.
    """
    sql = "SELECT COUNT(*) FROM halle"
    if bedingung:
        sql += f" WHERE {bedingung}"
    with verbindung(app.config["DATENBANK"]) as conn:
        anzahl = conn.execute(sql).fetchone()[0]

    html = app.test_client().get(f"/?{abfrage}").get_data(as_text=True)
    treffer = TREFFERZAHL.search(html)

    wort = "Sporthalle" if anzahl == 1 else "Sporthallen"
    assert treffer is not None
    assert " ".join(treffer.group(1).split()) == f"{anzahl} {wort} gefunden"
    assert len(HALLENKARTE.findall(html)) == anzahl


def test_tc177_trefferzahl_fehlt_bei_ungueltiger_plz(app: Flask) -> None:
    """TC-177 (#75, AK-02.4): keine Trefferzahl ohne gültige Suche.

    Erwartet: Bei ungültiger Postleitzahl Status 400, der Hinweis aus
    AK-02.4 beim Suchfeld, keine Trefferzahl und keine Karte.
    """
    antwort = app.test_client().get("/?plz=25a46")
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert MELDUNG_UNGUELTIGE_PLZ in html
    assert TREFFERZAHL.search(html) is None
    assert HALLENKARTE.findall(html) == []


def test_tc178_kennzahlen_aus_den_daten(app: Flask) -> None:
    """TC-178 (#75): Kennzahlen der Startseite stammen aus den Daten.

    Vorbedingung: Startdaten, danach eine reale Halle per SQL entfernt.
    Erwartet: Die Startseite nennt jeweils so viele reale Hallen (mit
    Postleitzahl) und Städte, wie die Datenbank enthält; nach dem
    Entfernen sinkt die Zahl der realen Hallen um eins. Es gibt keine
    fest eingetragene Zahl.
    """
    db = app.config["DATENBANK"]

    def erwartet() -> list[tuple[str, str]]:
        with verbindung(db) as conn:
            reale = conn.execute(
                "SELECT COUNT(*) FROM halle WHERE plz IS NOT NULL"
            ).fetchone()[0]
            staedte = conn.execute(
                "SELECT COUNT(DISTINCT stadt) FROM halle"
            ).fetchone()[0]
        return [(str(reale), "reale Sporthallen"), (str(staedte), "Städte")]

    client = app.test_client()
    vorher = erwartet()
    assert KENNZAHL.findall(client.get("/").get_data(as_text=True)) == vorher

    with verbindung(db) as conn:
        conn.execute(
            "DELETE FROM halle WHERE id = (SELECT MAX(id) FROM halle)"
        )
    nachher = erwartet()

    assert int(nachher[0][0]) == int(vorher[0][0]) - 1
    assert KENNZAHL.findall(client.get("/").get_data(as_text=True)) == nachher


# --- Hinweise, Fehlerseiten und Status ---


def test_tc179_hinweis_auch_auf_fehlerseiten(app: Flask) -> None:
    """TC-179 (#75, #71): Studienprojekt-Hinweis auf allen Seitenarten.

    Ergänzt TC-144 um Fehlerseiten und Hinweise nach Aktionen.
    Erwartet: Hinweisleiste und Fußbereich jeder Seite enthalten
    denselben Wortlaut aus dem Auftrag; seit R75-11 einheitlich und
    ohne den früheren Satz zu fiktiven Hallen.
    """
    hinweis = (
        "Diese Anwendung ist ein Studienprojekt. Die in der "
        "Hallenübersicht angezeigten Sporthallen existieren "
        "tatsächlich. Verfügbarkeiten und Buchungen werden "
        "ausschließlich simuliert. Es besteht keine Kooperation "
        "mit den Hallenbetreibern."
    )

    for name, html in _seiten(app).items():
        text = " ".join(html.split())
        assert 'id="studienprojekt-hinweis" class="hinweisleiste"' in text
        assert text.count(hinweis) == HINWEIS_STELLEN, name
        assert "als fiktiv gekennzeichneten" not in text, name


@pytest.mark.parametrize(
    "pfad",
    ["/gibt-es-nicht", f"/hallen/{2**63}/zeitfenster", "/buchungen/abc"],
    ids=["unbekannte-adresse", "zu-grosse-id", "keine-zahl"],
)
def test_tc180_deutsche_404_seite(app: Flask, pfad: str) -> None:
    """TC-180 (#75, R30-13): deutsche Seite für unbekannte Adressen.

    Erwartet: Status 404, deutsche Überschrift und Erklärung, Link zur
    Hallenübersicht, Navigation und Hinweis wie auf jeder Seite; keine
    englische Standardseite und keine technischen Details.
    """
    antwort = app.test_client().get(pfad)
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    assert '<h1 id="fehler-titel">Seite nicht gefunden</h1>' in html
    assert "Diese Seite gibt es in HallenBuchung nicht." in html
    assert re.search(r'<a class="knopf" href="/">', html)
    assert 'aria-label="Hauptnavigation"' in html
    for intern in ("Not Found", "Werkzeug", "Traceback", "requested URL"):
        assert intern not in html


def test_tc181_andere_fehlerarten_unveraendert(app: Flask) -> None:
    """TC-181 (#75, R30-13): nur 404 erhält die neue Seite.

    Erwartet: Eine unbekannte Halle behält ihren eigenen Hinweis mit
    Status 404; eine falsche Methode bleibt 405 und ein POST ohne
    CSRF-Token bleibt 400, jeweils ohne die 404-Seite.
    """
    client = app.test_client()

    unbekannt = client.get("/hallen/999/zeitfenster")
    methode = client.get("/abmelden")
    ohne_token = client.post("/anmelden", data={"email": "x", "passwort": "y"})

    assert unbekannt.status_code == HTTPStatus.NOT_FOUND
    assert "Diese Halle gibt es nicht." in unbekannt.get_data(as_text=True)
    assert methode.status_code == HTTPStatus.METHOD_NOT_ALLOWED
    assert ohne_token.status_code == HTTPStatus.BAD_REQUEST
    for antwort in (unbekannt, methode, ohne_token):
        assert "Seite nicht gefunden" not in antwort.get_data(as_text=True)


def test_tc182_status_als_text_und_symbol(app: Flask) -> None:
    """TC-182 (#75, REQ-03.2, REQ-04.1): Status nicht nur über Farbe.

    Vorbedingung: 18 bis 19 Uhr in Halle ``HALLE`` am Szenariotag
    gebucht.
    Erwartet: Jedes freie Zeitfenster zeigt den Text „Frei“, jedes
    belegte den Text „Belegt“, jeweils mit Symbol. Angemeldete sehen
    genau bei freien Zeitfenstern einen Buchen-Button; belegte haben
    keinen. Gäste sehen keinen Button, aber den Anmeldehinweis.
    """
    nutzer = _angemeldeter_client(app)
    _buchen(nutzer, HALLE, FENSTER_18_19)
    pfad = f"/hallen/{HALLE}/zeitfenster?datum={HEUTE.isoformat()}"

    ansicht_nutzer = nutzer.get(pfad).get_data(as_text=True)
    ansicht_gast = app.test_client().get(pfad).get_data(as_text=True)

    for html, angemeldet in ((ansicht_nutzer, True), (ansicht_gast, False)):
        fenster = ZEITFENSTER.findall(html)
        assert len(fenster) == ANZAHL_ZEITFENSTER
        for nummer, status, inhalt in fenster:
            text = _text(inhalt)
            frei = int(nummer) != FENSTER_18_19
            assert status == ("frei" if frei else "belegt")
            assert ("Frei" in text) == frei
            assert ("Belegt" in text) == (not frei)
            assert 'class="symbol' in inhalt
            assert ("/buchen" in inhalt) == (frei and angemeldet)
        assert ('id="anmeldehinweis"' in html) == (not angemeldet)


def test_tc183_du_ansprache_in_allen_texten(app: Flask) -> None:
    """TC-183 (#75, R30-12): einheitliche Du-Ansprache.

    Erwartet: Keine Seite und kein Hinweis nach einer Aktion enthält
    eine Sie-Anrede. Die geänderten Hinweise erscheinen mit ihrem
    neuen Wortlaut an der jeweiligen Stelle.
    """
    seiten = _seiten(app)

    for name, html in seiten.items():
        assert SIE_ANREDE.search(_text(html)) is None, name
    assert MELDUNG_UNGUELTIGE_PLZ in seiten["plz-ungueltig"]
    assert MELDUNG_KEINE_TREFFER in seiten["plz-ohne-treffer"]
    assert MELDUNG_UNGUELTIG in seiten["anmelden-fehler"]
    assert MELDUNG_GEBUCHT in seiten["gebucht"]
    assert MELDUNG_BELEGT in seiten["belegt"]
    assert MELDUNG_STORNIERT in seiten["storniert"]
    assert MELDUNG_NICHT_VERFUEGBAR in seiten["nicht-verfuegbar"]
    assert "Du hast derzeit keine Buchungen." in seiten["buchungen-leer"]


# --- Sicherheit und Barrierearmut im Markup ---


def test_tc184_formulare_behalten_sicherheitsmerkmale(app: Flask) -> None:
    """TC-184 (#75, REQ-04.3, REQ-05.3, NFR-03): Formulare unverändert.

    Erwartet: Jedes POST-Formular der Oberfläche (Anmelden, Abmelden,
    Buchen, Stornieren) enthält ein CSRF-Token und kein Feld für eine
    Nutzer-ID oder einen Passwort-Hash.
    """
    nutzer = _angemeldeter_client(app)
    _buchen(nutzer, HALLE, FENSTER_18_19)
    seiten = [
        app.test_client().get("/anmelden"),
        nutzer.get(f"/hallen/{HALLE}/zeitfenster?datum={HEUTE.isoformat()}"),
        nutzer.get("/buchungen"),
    ]

    ziele = set()
    for antwort in seiten:
        html = antwort.get_data(as_text=True)
        for formular in POST_FORMULAR.finditer(html):
            kopf, inhalt = formular.group(0), formular.group(1)
            ziele.add(re.search(r'action="/([a-z]+)', kopf).group(1))
            assert 'name="csrf_token"' in inhalt
            assert "nutzer_id" not in inhalt
            assert "passwort_hash" not in inhalt
    assert ziele == {"anmelden", "abmelden", "hallen", "buchungen"}


def test_tc185_grundlagen_der_barrierearmut(app: Flask) -> None:
    """TC-185 (#75): prüfbare Grundlagen der Barrierearmut im Markup.

    Erwartet je Seite: Sprache Deutsch, genau eine Überschrift erster
    Ebene, Sprunglink zum Hauptinhalt, alle Bilder mit Attribut
    ``alt``, alle Inline-Symbole vor Screenreadern verborgen und jedes
    sichtbare Eingabefeld mit zugeordnetem Label. Ersetzt keine
    Prüfung mit Hilfstechnik; Kontraste und Tastaturbedienung prüft
    AT-08.
    """
    for name, html in _seiten(app).items():
        assert '<html lang="de">' in html, name
        assert len(H1.findall(html)) == 1, name
        assert '<a class="sprunglink" href="#inhalt">' in html, name
        assert '<main id="inhalt"' in html, name
        for bild in BILD.findall(html):
            assert " alt=" in bild, (name, bild)
        for symbol in INLINE_SVG.findall(html):
            assert 'aria-hidden="true"' in symbol, (name, symbol)
        for feld in EINGABEFELD.findall(html):
            feld_id = FELD_ID.search(feld)
            assert feld_id is not None, (name, feld)
            assert f'<label for="{feld_id.group(1)}">' in html, (name, feld)
