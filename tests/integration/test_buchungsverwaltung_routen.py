"""Integrationstests: eigene Buchungen anzeigen und stornieren.

Jeder Test erzeugt die Anwendung mit ``create_app`` und einer eigenen
temporären SQLite-Datenbank (pytest ``tmp_path``) mit den Startdaten aus
``schema.sql`` und drei fiktiven Testhallen. Angemeldet und gebucht wird
über die echten Formulare mit aktivem CSRF-Schutz. Das Anwendungsdatum
gibt jede Testanwendung über ``HEUTE`` fest vor (10.12.2026), weil die
Tests an festen Tagen buchen. Der Datenbankzustand wird als unabhängiges
Orakel direkt per SQL gelesen, nicht über den geprüften Code.

Die Testorakel stammen aus REQ-05.1 bis REQ-05.3, AK-05.1 bis
AK-05.3, UC-05 (Hauptszenario, 2a, 3a, 3b), UC-06 (Hauptszenario,
2a, 2b, 3a), NFR-06 mit ADR-03 und Entwurf §2.1/§4, nicht aus dem
Verhalten des Codes. Testfall-IDs und Ergebnisse:
``docs/testing/testfaelle.md``.

Die Hilfsfunktionen zum Anmelden und Buchen entsprechen denen in
``test_buchung_routen.py``; sie stehen hier erneut, damit jede
Testdatei für sich lesbar und ausführbar bleibt.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-05.1 bis REQ-05.3; US-05; UC-05, UC-06; AK-05.1 bis
AK-05.3; NFR-04, NFR-06; QS-04, QS-06; ADR-01 bis ADR-03; Entwurf
§2.1, §4; Issue #30
Überarbeitet: 07.12.2026, Issue #30 (Abschlusskorrekturen): TC-129
für die Rückfrage vor dem Stornieren (R30-09)
Überarbeitet: 07.12.2026, Issue #75: Muster auf Buchungskarten und
Zeitfensterliste umgestellt; leere Übersicht in Du-Ansprache
(R30-12).
Überarbeitet: 09.12.2026, Issue #75: Die Startdaten enthalten keine
Demo-Hallen mehr; die Fixture legt seit R75-09 gleichartige
Testhallen (gleiche IDs und Städte, andere Namen) in der
Testdatenbank an. Testorakel sonst unverändert.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #30. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from http import HTTPStatus
from pathlib import Path
from threading import Barrier

import pytest
from demo_hallen import fuege_testhallen_ein
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import create_app
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
    SqliteHalleRepository,
    SqliteZeitfensterRepository,
)
from hallenbuchung.routes import (
    BUCHUNG_SERVICE,
    MELDUNG_ANMELDUNG_VERWALTUNG,
    MELDUNG_GEBUCHT,
    MELDUNG_NICHT_VERFUEGBAR,
    MELDUNG_STORNIERT,
)
from hallenbuchung.services.buchung_service import BuchungService

TEST_SECRET_KEY = "nur-fuer-tests"

# Fiktive Demo-Zugangsdaten, wie im README dokumentiert.
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
DEMO2 = ("demo2@example.test", "Demo2-Passwort!")
NUTZER_A = 1
NUTZER_B = 2

# Testhallen der Fixture: Halle 1 „Testhalle Nord“ (Flensburg),
# Halle 3 „Testhalle West“ (Heide); Zeitfenster 2 ist 18 bis 19 Uhr.
HALLE_NORD = 1
HALLE_WEST = 3
FENSTER_17_18 = 1
FENSTER_18_19 = 2
FENSTER_20_21 = 4

HEUTE = date(2026, 12, 10)
TAG = HEUTE
MORGEN = HEUTE + timedelta(days=1)

# Halbgeviertstrich zwischen Beginn und Ende in der Anzeige; als
# Escape geschrieben, weil er im Quelltext einem Minus gleicht.
BIS = "\u2013"

# Größter INTEGER-Wert von SQLite (Grenzwert der Buchungs-ID).
GROESSTE_ID = 2**63 - 1

# Wortlaut der Rückfrage vor dem Stornieren, wie vom
# Projektverantwortlichen vorgegeben (R30-09).
RUECKFRAGE = "Möchtest du diese Buchung wirklich stornieren?"

# NFR-04: Wiederholungen des Tests gleichzeitiger Stornierungen.
WIEDERHOLUNGEN = 30

CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
# Eine Buchungskarte (#75): ID, Halle mit Stadt, Datum, Zeitfenster.
BUCHUNGSZEILE = re.compile(
    r'<li data-buchung-id="(\d+)" class="buchungskarte">\s*'
    r'<h2 class="buchungskarte-halle">([^<]*)</h2>\s*'
    r'<dl class="buchungskarte-daten">\s*'
    r"<div><dt>Datum</dt><dd>([^<]*)</dd></div>\s*"
    r"<div><dt>Zeitfenster</dt><dd>([^<]*)</dd></div>"
)
STORNIEREN_FORMULAR = re.compile(
    r'<form method="post"\s+action="/buchungen/(\d+)/stornieren"\s+'
    r'data-rueckfrage="([^"]*)"\s+onsubmit="([^"]*)">\s*'
    r'<input type="hidden" name="csrf_token"\s+value="[^"]+">'
)
ZEITFENSTERZEILE = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"\s+'
    r'class="slot slot-\2">'
)


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit Testdatenbank und festem Datum.

    Die Testdatenbank erhält zusätzlich drei fiktive Testhallen
    (``fuege_testhallen_ein``), mit denen die Testfälle unverändert
    prüfen. Die exakten Demo-Hallen sind seit R75-09 nicht mehr
    buchbar; die Testhallen haben dieselben IDs und Städte.
    """
    app = create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
            "HEUTE": _fester_tag,
        }
    )
    fuege_testhallen_ein(app.config["DATENBANK"])
    return app


def _csrf_token(client: FlaskClient) -> str:
    """Lies ein gültiges, an die Session gebundenes CSRF-Token."""
    html = client.get("/anmelden").get_data(as_text=True)
    if "csrf_token" not in html:
        # Angemeldete werden von /anmelden weitergeleitet; dann
        # liefert das Abmeldeformular der Startseite das Token.
        html = client.get("/").get_data(as_text=True)
    treffer = CSRF_FELD.search(html)
    assert treffer is not None
    return treffer.group(1)


def _angemeldeter_client(app: Flask, konto: tuple[str, str]) -> FlaskClient:
    """Liefere einen eigenen, über das Formular angemeldeten Client."""
    client = app.test_client()
    email, passwort = konto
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


def _buchen(
    client: FlaskClient, halle_id: int, nummer: int, tag: date
) -> None:
    """Buche über das Formular und prüfe die Bestätigung."""
    antwort = client.post(
        f"/hallen/{halle_id}/zeitfenster/{nummer}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": tag.isoformat()},
    )
    assert MELDUNG_GEBUCHT in _folge(client, antwort)


def _stornieren(
    client: FlaskClient, buchung_id: int | str, **felder: str
) -> TestResponse:
    """Sende das Stornieren-Formular mit gültigem CSRF-Token."""
    return client.post(
        f"/buchungen/{buchung_id}/stornieren",
        data={"csrf_token": _csrf_token(client), **felder},
    )


def _folge(client: FlaskClient, antwort: TestResponse) -> str:
    """Folge einer 303-Weiterleitung per GET und liefere das HTML."""
    assert antwort.status_code == HTTPStatus.SEE_OTHER
    return client.get(antwort.headers["Location"]).get_data(as_text=True)


def _alle_buchungen(app: Flask) -> list[tuple[int, str, int, int, int]]:
    """Lies alle Buchungen direkt aus der Testdatenbank.

    Returns:
        Tupel (ID, Datum, Nutzer-ID, Halle-ID, Zeitfenster-Nummer),
        sortiert nach ID.
    """
    with verbindung(app.config["DATENBANK"]) as conn:
        zeilen = conn.execute(
            "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer "
            "FROM buchung ORDER BY id"
        ).fetchall()
    return [tuple(zeile) for zeile in zeilen]


def _id_von(app: Flask, nutzer_id: int) -> int:
    """Liefere die ID der einzigen Buchung eines Nutzers."""
    ids = [b[0] for b in _alle_buchungen(app) if b[2] == nutzer_id]
    assert len(ids) == 1
    return ids[0]


def _zeilen(html: str) -> list[tuple[int, str, str, str]]:
    """Liefere die Buchungszeilen als (ID, Halle, Datum, Zeit)."""
    return [
        (int(buchung_id), halle, datum, zeit)
        for buchung_id, halle, datum, zeit in BUCHUNGSZEILE.findall(html)
    ]


def _status(client: FlaskClient, halle_id: int, tag: date) -> dict[int, str]:
    """Liefere den Status je Zeitfenster aus der Zeitfensteransicht."""
    html = client.get(
        f"/hallen/{halle_id}/zeitfenster?datum={tag.isoformat()}"
    ).get_data(as_text=True)
    return {int(n): s for n, s in ZEITFENSTERZEILE.findall(html)}


@pytest.fixture
def zwei_buchungen(app: Flask) -> tuple[FlaskClient, FlaskClient]:
    """Lege je eine Buchung von Nutzer A und Nutzer B an.

    A bucht Nord am 10.12. von 18 bis 19 Uhr, B bucht West am 11.12.
    von 20 bis 21 Uhr.

    Returns:
        Die angemeldeten Clients von Nutzer A und Nutzer B.
    """
    client_a = _angemeldeter_client(app, DEMO1)
    client_b = _angemeldeter_client(app, DEMO2)
    _buchen(client_a, HALLE_NORD, FENSTER_18_19, TAG)
    _buchen(client_b, HALLE_WEST, FENSTER_20_21, MORGEN)
    return client_a, client_b


def test_tc110_nur_eigene_buchungen_sichtbar(
    app: Flask, zwei_buchungen: tuple[FlaskClient, FlaskClient]
) -> None:
    """TC-110 (REQ-05.1, AK-05.1, UC-06 Hauptszenario).

    Vorbedingung: Nutzer A und Nutzer B haben je eine Buchung.
    Erwartet: A sieht genau seine Buchung mit Halle, Datum und
    Zeitfenster; Halle, Datum, Zeit und ID der Buchung von B kommen
    in seiner Seite nicht vor. Umgekehrt sieht B nur seine.
    """
    client_a, client_b = zwei_buchungen
    id_a, id_b = _id_von(app, NUTZER_A), _id_von(app, NUTZER_B)

    html_a = client_a.get("/buchungen").get_data(as_text=True)
    html_b = client_b.get("/buchungen").get_data(as_text=True)

    assert _zeilen(html_a) == [
        (id_a, "Testhalle Nord (Flensburg)", "10.12.2026",
         f"18:00{BIS}19:00")
    ]
    for fremd in ("Testhalle West", "11.12.2026", f"20:00{BIS}21:00",
                  f"/buchungen/{id_b}/"):
        assert fremd not in html_a
    assert _zeilen(html_b) == [
        (id_b, "Testhalle West (Heide)", "11.12.2026",
         f"20:00{BIS}21:00")
    ]


def test_tc111_mehrere_eigene_buchungen_sortiert(app: Flask) -> None:
    """TC-111 (REQ-05.1, AK-05.1): mehrere eigene Buchungen.

    Vorbedingung: Nutzer A bucht drei Zeitfenster in der Reihenfolge
    11.12. Nord 17 bis 18 Uhr, 10.12. West 20 bis 21 Uhr, 10.12. Nord
    18 bis 19 Uhr.
    Erwartet: alle drei mit je einem Stornieren-Formular, sortiert
    nach Datum und Zeitfenster.
    """
    client = _angemeldeter_client(app, DEMO1)
    _buchen(client, HALLE_NORD, FENSTER_17_18, MORGEN)
    _buchen(client, HALLE_WEST, FENSTER_20_21, TAG)
    _buchen(client, HALLE_NORD, FENSTER_18_19, TAG)

    html = client.get("/buchungen").get_data(as_text=True)

    assert [zeile[1:] for zeile in _zeilen(html)] == [
        ("Testhalle Nord (Flensburg)", "10.12.2026",
         f"18:00{BIS}19:00"),
        ("Testhalle West (Heide)", "10.12.2026", f"20:00{BIS}21:00"),
        ("Testhalle Nord (Flensburg)", "11.12.2026",
         f"17:00{BIS}18:00"),
    ]
    assert html.count('action="/buchungen/') == len(_alle_buchungen(app))


def test_tc112_leere_buchungsuebersicht(app: Flask) -> None:
    """TC-112 (REQ-05.1, UC-06 3a): keine eigenen Buchungen.

    Vorbedingung: Nur Nutzer B hat eine Buchung; A ist angemeldet.
    Erwartet: 200, verständlicher Hinweis, keine Buchungsliste und kein
    Stornieren-Formular.
    """
    _buchen(_angemeldeter_client(app, DEMO2), HALLE_NORD, 1, TAG)
    client = _angemeldeter_client(app, DEMO1)

    antwort = client.get("/buchungen")

    html = antwort.get_data(as_text=True)
    assert antwort.status_code == HTTPStatus.OK
    assert "Du hast derzeit keine Buchungen." in html
    assert 'id="buchungen"' not in html
    assert "/stornieren" not in html


@pytest.mark.parametrize("aktion", ["anzeigen", "stornieren"])
def test_tc113_gast_wird_abgewiesen(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    aktion: str,
) -> None:
    """TC-113 (REQ-05.3, UC-05 2a, UC-06 2a): ohne Anmeldung.

    Ein Gast ruft die Übersicht auf bzw. sendet einen formal
    gültigen POST (mit Gast-CSRF-Token) zum Stornieren der Buchung
    von A.
    Erwartet: Weiterleitung (303) zur Anmeldung mit Hinweis; keine
    Buchungsdaten in der Antwort; Datenbank unverändert.
    """
    gast = app.test_client()
    vorher = _alle_buchungen(app)
    if aktion == "anzeigen":
        antwort = gast.get("/buchungen")
    else:
        antwort = _stornieren(gast, _id_von(app, NUTZER_A))

    assert antwort.headers["Location"] == "/anmelden"
    html = _folge(gast, antwort)
    assert MELDUNG_ANMELDUNG_VERWALTUNG in html
    assert "Testhalle" not in html
    assert _alle_buchungen(app) == vorher


def test_tc114_eigene_buchung_stornieren(
    app: Flask, zwei_buchungen: tuple[FlaskClient, FlaskClient]
) -> None:
    """TC-114 (REQ-05.2, AK-05.2, UC-05 Hauptszenario).

    Erwartet: Weiterleitung (303) zur Übersicht mit Bestätigung;
    die Buchung fehlt in Übersicht und Datenbank; das Zeitfenster
    ist wieder frei; die Buchung von B ist unverändert. Neuladen
    (GET) wiederholt nichts (PRG).
    """
    client_a, _ = zwei_buchungen
    buchung_b = [b for b in _alle_buchungen(app) if b[2] == NUTZER_B]

    antwort = _stornieren(client_a, _id_von(app, NUTZER_A))

    assert antwort.headers["Location"] == "/buchungen"
    html = _folge(client_a, antwort)
    assert MELDUNG_STORNIERT in html
    assert _zeilen(html) == []
    assert _alle_buchungen(app) == buchung_b
    assert _status(client_a, HALLE_NORD, TAG)[FENSTER_18_19] == "frei"
    neu_geladen = client_a.get("/buchungen").get_data(as_text=True)
    assert MELDUNG_STORNIERT not in neu_geladen


def test_tc115_nach_stornierung_wieder_buchbar(
    app: Flask, zwei_buchungen: tuple[FlaskClient, FlaskClient]
) -> None:
    """TC-115 (REQ-05.2, AK-05.2, REQ-04.1): Zeitfenster wieder frei.

    Nach der Stornierung durch A bucht B dasselbe Zeitfenster.
    Erwartet: Bestätigung für B; genau eine Buchung für Nord,
    10.12., 18 bis 19 Uhr, die nun B gehört.
    """
    client_a, client_b = zwei_buchungen
    _stornieren(client_a, _id_von(app, NUTZER_A))

    _buchen(client_b, HALLE_NORD, FENSTER_18_19, TAG)

    am_slot = [
        b for b in _alle_buchungen(app)
        if b[1:] == (TAG.isoformat(), NUTZER_B, HALLE_NORD, FENSTER_18_19)
    ]
    assert len(am_slot) == 1
    assert not any(b[2] == NUTZER_A for b in _alle_buchungen(app))


@pytest.mark.parametrize(
    "felder",
    [{}, {"nutzer_id": str(NUTZER_B)}],
    ids=["direkt", "mit-formular-nutzer-id"],
)
def test_tc116_fremde_buchung_nicht_stornierbar(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    felder: dict[str, str],
) -> None:
    """TC-116 (REQ-05.3, AK-05.3, UC-05 3a, UC-06 2b).

    A sendet direkt einen POST zum Stornieren der Buchung von B,
    einmal zusätzlich mit untergeschobenem Feld ``nutzer_id`` von B.
    Erwartet: Weiterleitung zur eigenen Übersicht mit dem neutralen
    Hinweis; keine Bestätigung; Datenbank unverändert; das
    Zeitfenster von B bleibt belegt; keine Daten von B in der
    Antwort.
    """
    client_a, _ = zwei_buchungen
    vorher = _alle_buchungen(app)

    antwort = _stornieren(client_a, _id_von(app, NUTZER_B), **felder)

    html = _folge(client_a, antwort)
    assert MELDUNG_NICHT_VERFUEGBAR in html
    assert MELDUNG_STORNIERT not in html
    assert "Testhalle West" not in html
    assert _alle_buchungen(app) == vorher
    assert _status(client_a, HALLE_WEST, MORGEN)[FENSTER_20_21] == "belegt"


@pytest.mark.parametrize(
    "fall", ["nie-vergeben", "bereits-storniert", "null", "groesste-id"]
)
def test_tc117_fehlende_buchung_neutral_abgelehnt(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    fall: str,
) -> None:
    """TC-117 (REQ-05.3, UC-05 3b): Buchung existiert nicht (mehr).

    Fälle: nie vergebene ID, bereits stornierte eigene Buchung,
    ID 0 und Grenzwert 2^63 - 1 (größte gültige Pfad-ID).
    Erwartet: derselbe neutrale Hinweis wie bei einer fremden
    Buchung (TC-116), sodass fehlend und fremd nicht unterscheidbar
    sind; die übrigen Buchungen bleiben unverändert.
    """
    client_a, _ = zwei_buchungen
    buchung_id = {
        "nie-vergeben": 999,
        "bereits-storniert": _id_von(app, NUTZER_A),
        "null": 0,
        "groesste-id": GROESSTE_ID,
    }[fall]
    if fall == "bereits-storniert":
        _stornieren(client_a, buchung_id)
    vorher = _alle_buchungen(app)

    html = _folge(client_a, _stornieren(client_a, buchung_id))

    assert MELDUNG_NICHT_VERFUEGBAR in html
    assert MELDUNG_STORNIERT not in html
    assert _alle_buchungen(app) == vorher


@pytest.mark.parametrize(
    "pfad_id",
    ["abc", "-1", "1.5", str(GROESSTE_ID + 1)],
    ids=["text", "negativ", "dezimal", "ueber-groesster-id"],
)
def test_tc118_ungueltige_buchungs_id(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    pfad_id: str,
) -> None:
    """TC-118 (REQ-05.3, Entwurf §2.1): ungültige Form der ID.

    Je eine ungültige Klasse: keine Zahl, negativ, Dezimalzahl,
    größer als der größte SQLite-INTEGER.
    Erwartet: 404 ohne Serverfehler; Datenbank unverändert.
    """
    client_a, _ = zwei_buchungen
    vorher = _alle_buchungen(app)

    antwort = _stornieren(client_a, pfad_id)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    assert _alle_buchungen(app) == vorher


@pytest.mark.parametrize(
    "token", [None, "ungueltig"], ids=["ohne-token", "falsches-token"]
)
def test_tc119_stornieren_ohne_gueltiges_csrf_token(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    token: str | None,
) -> None:
    """TC-119 (CSRF, Entwurf §2.1): fehlendes oder falsches Token.

    Erwartet: 400; die eigene Buchung von A bleibt bestehen.
    """
    client_a, _ = zwei_buchungen
    vorher = _alle_buchungen(app)
    daten = {} if token is None else {"csrf_token": token}

    antwort = client_a.post(
        f"/buchungen/{_id_von(app, NUTZER_A)}/stornieren", data=daten
    )

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert _alle_buchungen(app) == vorher


def test_tc120_stornieren_per_get_nicht_erlaubt(
    app: Flask, zwei_buchungen: tuple[FlaskClient, FlaskClient]
) -> None:
    """TC-120 (REQ-05.3, UC-06 2b): keine zustandsändernde GET-Route.

    A ruft die Stornieren-URL der eigenen und der fremden Buchung
    per GET auf.
    Erwartet: jeweils 405; keine Buchungsdaten; Datenbank
    unverändert.
    """
    client_a, _ = zwei_buchungen
    vorher = _alle_buchungen(app)

    for nutzer_id in (NUTZER_A, NUTZER_B):
        antwort = client_a.get(
            f"/buchungen/{_id_von(app, nutzer_id)}/stornieren"
        )
        assert antwort.status_code == HTTPStatus.METHOD_NOT_ALLOWED
        assert "Testhalle" not in antwort.get_data(as_text=True)
    assert _alle_buchungen(app) == vorher


class _DefektesBuchungRepository(SqliteBuchungRepository):
    """Stellt technische Datenbankfehler beim Lesen und Löschen nach."""

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Löse einen technischen Fehler mit internen Details aus."""
        raise sqlite3.OperationalError("disk I/O error: intern-xyz")

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Löse einen technischen Fehler mit internen Details aus."""
        raise sqlite3.OperationalError("database is locked: intern-xyz")


@pytest.mark.parametrize("aktion", ["anzeigen", "stornieren"])
def test_tc121_technischer_fehler_allgemeiner_hinweis(
    app: Flask,
    zwei_buchungen: tuple[FlaskClient, FlaskClient],
    aktion: str,
) -> None:
    """TC-121 (Entwurf §2.1, §4): technischer Datenbankfehler.

    Erwartet: 500 mit allgemeinem Hinweis; weder Bestätigung noch
    der Hinweis für fehlende Buchungen; keine internen Details;
    Datenbank unverändert.
    """
    client_a, _ = zwei_buchungen
    buchung_id = _id_von(app, NUTZER_A)
    vorher = _alle_buchungen(app)
    db_pfad = app.config["DATENBANK"]
    app.extensions[BUCHUNG_SERVICE] = BuchungService(
        SqliteHalleRepository(db_pfad),
        SqliteZeitfensterRepository(db_pfad),
        _DefektesBuchungRepository(db_pfad),
        heute=_fester_tag,
    )

    if aktion == "anzeigen":
        antwort = client_a.get("/buchungen")
    else:
        antwort = _stornieren(client_a, buchung_id)

    html = antwort.get_data(as_text=True)
    assert antwort.status_code == HTTPStatus.INTERNAL_SERVER_ERROR
    assert "Technischer Fehler" in html
    for verboten in ("intern-xyz", "OperationalError", "Traceback",
                     MELDUNG_STORNIERT, MELDUNG_NICHT_VERFUEGBAR):
        assert verboten not in html
    assert _alle_buchungen(app) == vorher


def test_tc122_gleichzeitige_stornierungen(app: Flask) -> None:
    """TC-122 (REQ-05.2, Entwurf §4, NFR-04): doppelt stornieren.

    Aufbau: zwei Testclients mit eigenen Sessions desselben Nutzers
    A. Je Wiederholung bucht A ein Zeitfenster an einem neuen Tag;
    eine ``threading.Barrier`` gibt dann beide Stornierungen dieser
    Buchung gleichzeitig frei. Jede Anfrage nutzt eigene
    Datenbankverbindungen.
    Erwartet je Wiederholung: genau eine Bestätigung, genau ein
    neutraler Hinweis, kein Serverfehler; die Buchung ist gelöscht.
    """
    clients = [
        _angemeldeter_client(app, DEMO1),
        _angemeldeter_client(app, DEMO1),
    ]
    tokens = [_csrf_token(client) for client in clients]
    erfolge_je_client = [0, 0]

    for wiederholung in range(WIEDERHOLUNGEN):
        tag = TAG + timedelta(days=wiederholung)
        _buchen(clients[0], HALLE_NORD, FENSTER_18_19, tag)
        buchung_id = _id_von(app, NUTZER_A)
        barriere = Barrier(len(clients), timeout=10)

        def stornieren(index: int, buchung_id: int = buchung_id,
                       barriere: Barrier = barriere) -> TestResponse:
            barriere.wait()
            return clients[index].post(
                f"/buchungen/{buchung_id}/stornieren",
                data={"csrf_token": tokens[index]},
            )

        with ThreadPoolExecutor(max_workers=len(clients)) as pool:
            antworten = list(pool.map(stornieren, range(len(clients))))

        bestaetigt = []
        for index, antwort in enumerate(antworten):
            html = _folge(clients[index], antwort)
            assert (MELDUNG_STORNIERT in html) != (
                MELDUNG_NICHT_VERFUEGBAR in html
            )
            if MELDUNG_STORNIERT in html:
                bestaetigt.append(index)
        assert len(bestaetigt) == 1
        assert _alle_buchungen(app) == []
        erfolge_je_client[bestaetigt[0]] += 1

    # Protokoll für das Reviewprotokoll #30 (sichtbar mit -s).
    print(
        f"\nTC-122: {WIEDERHOLUNGEN} Wiederholungen, je 1 Bestätigung "
        f"und 1 Ablehnung; Erfolge Client 1/2: {erfolge_je_client}"
    )


def test_tc123_menuepunkt_nur_fuer_angemeldete(app: Flask) -> None:
    """TC-123 (REQ-05.1, UC-06 Auslöser): Menüpunkt „Meine Buchungen“.

    Erwartet: Gäste sehen keinen Link auf /buchungen, Angemeldete
    sehen ihn auf jeder Seite (hier Start- und Zeitfensterseite).
    """
    link = '<a href="/buchungen">Meine Buchungen</a>'
    gast = app.test_client()
    client = _angemeldeter_client(app, DEMO1)

    assert link not in gast.get("/").get_data(as_text=True)
    for seite in ("/", f"/hallen/{HALLE_NORD}/zeitfenster"):
        assert link in client.get(seite).get_data(as_text=True)


def test_tc129_rueckfrage_vor_dem_stornieren(
    app: Flask, zwei_buchungen: tuple[FlaskClient, FlaskClient]
) -> None:
    """TC-129 (REQ-05.2, UC-05, R30-09): Rückfrage vor dem Stornieren.

    Vorbedingung: A hat zwei Buchungen, B eine.
    Erwartet: Jedes Stornieren-Formular von A fragt vor dem Absenden
    mit dem vorgegebenen Wortlaut nach (``confirm``) und sendet
    weiterhin per POST mit CSRF-Token an die bisherige Route. Das
    Anzeigen ändert keine Buchung. Bestätigen und Abbrechen im
    Browser weist AT-05 nach (Schritte 6a und 6b).
    """
    client_a, _ = zwei_buchungen
    _buchen(client_a, HALLE_NORD, FENSTER_17_18, MORGEN)
    vorher = _alle_buchungen(app)

    html = client_a.get("/buchungen").get_data(as_text=True)
    formulare = STORNIEREN_FORMULAR.findall(html)

    eigene = sorted(b[0] for b in vorher if b[2] == NUTZER_A)
    assert sorted(int(f[0]) for f in formulare) == eigene
    for _, rueckfrage, onsubmit in formulare:
        assert rueckfrage == RUECKFRAGE
        assert onsubmit == "return confirm(this.dataset.rueckfrage)"
    assert _alle_buchungen(app) == vorher


def test_tc124_alternative_zeitfenster_in_uebersicht(app: Flask) -> None:
    """TC-124 (NFR-06, QS-06, ADR-03): andere Zeitfenstereinteilung.

    Vorbedingung: vier Zeitfenster à 90 Minuten (wie TC-95) nach
    ``create_app``; Klassen, Methoden, Routen und Templates
    unverändert. A bucht Nummer 4.
    Erwartet: Die Übersicht zeigt 20:30 bis 22:00 aus den Daten; nach
    dem Stornieren ist Nummer 4 wieder frei.
    """
    with verbindung(app.config["DATENBANK"]) as conn:
        conn.execute("DELETE FROM zeitfenster")
        conn.executemany(
            "INSERT INTO zeitfenster (nummer, beginn, ende) "
            "VALUES (?, ?, ?)",
            [
                (1, "16:00", "17:30"),
                (2, "17:30", "19:00"),
                (3, "19:00", "20:30"),
                (4, "20:30", "22:00"),
            ],
        )
    client = _angemeldeter_client(app, DEMO1)
    _buchen(client, HALLE_NORD, 4, TAG)

    html = client.get("/buchungen").get_data(as_text=True)
    assert [zeile[3] for zeile in _zeilen(html)] == [f"20:30{BIS}22:00"]

    _stornieren(client, _id_von(app, NUTZER_A))
    assert _status(client, HALLE_NORD, TAG) == {
        1: "frei", 2: "frei", 3: "frei", 4: "frei"
    }
