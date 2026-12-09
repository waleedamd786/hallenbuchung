"""Integrationstests des Buchens über den Flask-Testclient.

Jeder Test erzeugt die Anwendung mit ``create_app`` und einer eigenen
temporären SQLite-Datenbank (pytest ``tmp_path``) mit den Startdaten aus
``schema.sql`` und drei fiktiven Testhallen. Angemeldet wird über das
echte Formular mit aktivem CSRF-Schutz. Der Datenbankzustand wird als
unabhängiges Orakel direkt per SQL gelesen, nicht über den geprüften
Code.

Das Anwendungsdatum gibt jede Testanwendung über ``HEUTE`` fest vor
(10.12.2026 in Europe/Berlin, Szenariodatum aus AK-04.5 bis
AK-04.7). Die Tests buchen feste Tage ab diesem Datum und hängen
deshalb nicht von der Systemuhr ab.

Die Testorakel stammen aus REQ-04.1 bis REQ-04.4, AK-04.1 bis
AK-04.7, UC-04 (Hauptszenario, 2a, 3a, 4a, 5a), UC-07, NFR-02,
NFR-04, NFR-06 mit ADR-02/ADR-03 und Entwurf §2.1/§2.2/§3, nicht aus
dem Verhalten des Codes. Testfall-IDs und Ergebnisse:
``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-04.1, REQ-04.2, REQ-04.3; US-04; UC-04, UC-07; AK-04.1
bis AK-04.4; NFR-02, NFR-04, NFR-06; QS-02, QS-04, QS-06; ADR-01 bis
ADR-03; Issue #29
Überarbeitet: 07.12.2026, Issue #29: festes Anwendungsdatum über
``HEUTE``, TC-102 bis TC-104 (REQ-04.4; UC-04 3a; AK-04.5 bis
AK-04.7)
Überarbeitet: 07.12.2026, Issue #30: TC-127 und TC-128 für zu große
Hallen-IDs und Zeitfensternummern (R30-03, vorbestehender Fehler aus
#29)
Überarbeitet: 07.12.2026, Issue #75: Muster auf die Zeitfensterliste
umgestellt; Testorakel unverändert.
Überarbeitet: 09.12.2026, Issue #75: Die Startdaten enthalten keine
Demo-Hallen mehr; die Fixture legt seit R75-09 gleichartige
Testhallen (gleiche IDs und Städte, andere Namen) in der
Testdatenbank an. Testorakel sonst unverändert.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach den Arbeitsaufträgen zu #29. Prüfung durch den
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
from hallenbuchung.fehler import ZeitfensterBelegtError
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
    SqliteHalleRepository,
    SqliteZeitfensterRepository,
)
from hallenbuchung.routes import (
    BUCHUNG_SERVICE,
    MELDUNG_ANMELDUNG_ERFORDERLICH,
    MELDUNG_BELEGT,
    MELDUNG_GEBUCHT,
    MELDUNG_UNGUELTIGE_AUSWAHL,
    MELDUNG_UNGUELTIGES_DATUM,
    MELDUNG_VERGANGENER_TAG,
    SCHNELLAUSWAHL_TAGE,
    SESSION_NUTZER_ID,
)
from hallenbuchung.services import buchung_service
from hallenbuchung.services.buchung_service import BuchungService

TEST_SECRET_KEY = "nur-fuer-tests"

# Fiktive Demo-Zugangsdaten, wie im README dokumentiert.
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
DEMO2 = ("demo2@example.test", "Demo2-Passwort!")
NUTZER_A = 1
NUTZER_B = 2

# AK-04.1: Halle A am 10.12.2026 von 18 bis 19 Uhr; Halle A ist die
# Testhalle Nord (ID 1), 18 bis 19 Uhr ist Zeitfenster 2.
HALLE_A = 1
HALLE_B = 2
TAG = date(2026, 12, 10)
FENSTER_18_19 = 2

# AK-04.5 bis AK-04.7: „heute“ ist in Europe/Berlin der 10.12.2026.
HEUTE = TAG

# Größter INTEGER-Wert von SQLite (64 Bit mit Vorzeichen); als
# unabhängiges Orakel aus der SQLite-Dokumentation, nicht aus dem
# geprüften Code importiert.
GROESSTE_ID = 2**63 - 1
GESTERN = HEUTE - timedelta(days=1)
MORGEN = HEUTE + timedelta(days=1)

# NFR-04 / AK-04.4: Wiederholungen des Gleichzeitigkeitstests, je
# auf einem eigenen, noch freien Tag.
WIEDERHOLUNGEN = 30

CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
ZEILE = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"\s+'
    r'class="slot slot-\2">'
)
BUCHEN_FORMULAR = re.compile(
    r'<form method="post"\s+action="/hallen/(\d+)/zeitfenster/(\d+)/buchen"'
)
FORMULARINHALT = re.compile(
    r'<form method="post"\s+action="[^"]*/buchen">(.*?)</form>', re.DOTALL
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


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Liefere einen Testclient mit eigener Cookie-Session."""
    return app.test_client()


def _csrf_token(client: FlaskClient) -> str:
    """Lies ein gültiges CSRF-Token aus dem Anmeldeformular.

    Das Token ist an die Session gebunden, nicht an das Formular;
    es gilt deshalb auch für das Buchungsformular.
    """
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
    client: FlaskClient,
    halle_id: int = HALLE_A,
    nummer: int = FENSTER_18_19,
    datum: str = TAG.isoformat(),
    **weitere_felder: str,
) -> TestResponse:
    """Sende das Buchungsformular mit gültigem CSRF-Token."""
    return client.post(
        f"/hallen/{halle_id}/zeitfenster/{nummer}/buchen",
        data={
            "csrf_token": _csrf_token(client),
            "datum": datum,
            **weitere_felder,
        },
    )


def _alle_buchungen(app: Flask) -> list[tuple[str, int, int, int]]:
    """Lies alle Buchungen direkt aus der Testdatenbank.

    Returns:
        Tupel (Datum, Nutzer-ID, Halle-ID, Zeitfenster-Nummer),
        sortiert nach ID.
    """
    with verbindung(app.config["DATENBANK"]) as conn:
        zeilen = conn.execute(
            "SELECT datum, nutzer_id, halle_id, zeitfenster_nummer "
            "FROM buchung ORDER BY id"
        ).fetchall()
    return [tuple(zeile) for zeile in zeilen]


def _status(html: str) -> dict[int, str]:
    """Liefere den angezeigten Status je Zeitfenster-Nummer."""
    return {int(nummer): status for nummer, status in ZEILE.findall(html)}


def _folge(client: FlaskClient, antwort: TestResponse) -> str:
    """Folge einer 303-Weiterleitung per GET und liefere das HTML."""
    assert antwort.status_code == HTTPStatus.SEE_OTHER
    seite = client.get(antwort.headers["Location"])
    return seite.get_data(as_text=True)


def test_tc22_freies_zeitfenster_buchen(
    app: Flask, client: FlaskClient
) -> None:
    """TC-22 (REQ-04.1, AK-04.1, UC-04 Hauptszenario): Buchungsseite.

    Vorbedingung: Nutzer A angemeldet; Halle A am 10.12.2026 von 18
    bis 19 Uhr frei.
    Erwartet: Weiterleitung (303) zur Zeitfensteransicht desselben
    Tages; Bestätigung; 18 bis 19 Uhr ist belegt und hat keinen
    Buchen-Button mehr; genau eine Buchung für Nutzer A. Neuladen
    der Zielseite (GET) legt keine weitere Buchung an (PRG).
    """
    client = _angemeldeter_client(app, DEMO1)

    antwort = _buchen(client)

    assert antwort.headers["Location"] == (
        f"/hallen/{HALLE_A}/zeitfenster?datum={TAG.isoformat()}"
    )
    html = _folge(client, antwort)
    assert MELDUNG_GEBUCHT in html
    assert _status(html)[FENSTER_18_19] == "belegt"
    buttons = {int(n) for _, n in BUCHEN_FORMULAR.findall(html)}
    assert buttons == {1, 3, 4, 5}
    assert _alle_buchungen(app) == [
        (TAG.isoformat(), NUTZER_A, HALLE_A, FENSTER_18_19)
    ]
    neu_geladen = client.get(antwort.headers["Location"])
    assert MELDUNG_GEBUCHT not in neu_geladen.get_data(as_text=True)
    assert len(_alle_buchungen(app)) == 1


def test_tc86_zweite_buchung_abgelehnt(app: Flask) -> None:
    """TC-86 (REQ-04.2, AK-04.2, UC-04 4a): bereits gebucht.

    Vorbedingung: Nutzer A hat das Zeitfenster gebucht; Nutzer B
    hatte die Seite noch mit Status frei geöffnet.
    Erwartet: Ablehnung mit verständlichem Hinweis, aktualisierte
    Ansicht zeigt belegt; die erste Buchung bleibt unverändert.
    """
    client_a = _angemeldeter_client(app, DEMO1)
    client_b = _angemeldeter_client(app, DEMO2)
    _buchen(client_a)

    html = _folge(client_b, _buchen(client_b))

    assert MELDUNG_BELEGT in html
    assert MELDUNG_GEBUCHT not in html
    assert _status(html)[FENSTER_18_19] == "belegt"
    assert _alle_buchungen(app) == [
        (TAG.isoformat(), NUTZER_A, HALLE_A, FENSTER_18_19)
    ]


@pytest.mark.parametrize(
    "session_nutzer_id", [None, 999], ids=["gast", "ungueltige-session"]
)
def test_tc87_gast_kann_nicht_buchen(
    app: Flask, client: FlaskClient, session_nutzer_id: int | None
) -> None:
    """TC-87 (REQ-04.3, AK-04.3, UC-04 2a): keine gültige Anmeldung.

    Varianten: Gast ohne Session-Eintrag; Session verweist auf ein
    nicht vorhandenes Konto. Das CSRF-Token ist gültig, damit allein
    die fehlende Anmeldung geprüft wird.
    Erwartet: Weiterleitung (303) zur Anmeldung mit Hinweis; keine
    Buchung.
    """
    if session_nutzer_id is not None:
        with client.session_transaction() as sitzung:
            sitzung[SESSION_NUTZER_ID] = session_nutzer_id

    antwort = _buchen(client)

    assert antwort.headers["Location"] == "/anmelden"
    assert MELDUNG_ANMELDUNG_ERFORDERLICH in _folge(client, antwort)
    assert _alle_buchungen(app) == []


def test_tc88_buchen_ohne_csrf_token(app: Flask) -> None:
    """TC-88 (Entwurf §2.2, Checkliste J1): CSRF-Token fehlt.

    Erwartet: 400 Bad Request; keine Buchung.
    """
    client = _angemeldeter_client(app, DEMO1)

    antwort = client.post(
        f"/hallen/{HALLE_A}/zeitfenster/{FENSTER_18_19}/buchen",
        data={"datum": TAG.isoformat()},
    )

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert _alle_buchungen(app) == []


def test_tc89_buchen_per_get_nicht_erlaubt(app: Flask) -> None:
    """TC-89 (Arbeitsauftrag #29: keine Buchung über GET).

    Erwartet: 405 Method Not Allowed; keine Buchung.
    """
    client = _angemeldeter_client(app, DEMO1)

    antwort = client.get(
        f"/hallen/{HALLE_A}/zeitfenster/{FENSTER_18_19}/buchen"
        f"?datum={TAG.isoformat()}"
    )

    assert antwort.status_code == HTTPStatus.METHOD_NOT_ALLOWED
    assert _alle_buchungen(app) == []


def test_tc90_formular_nutzer_id_wird_ignoriert(app: Flask) -> None:
    """TC-90 (REQ-04.3, Entwurf §2.1): untergeschobene Nutzer-ID.

    Vorbedingung: Nutzer A angemeldet; das Formular enthält
    zusätzlich ``nutzer_id`` von Nutzer B.
    Erwartet: Die Buchung gehört Nutzer A.
    """
    client = _angemeldeter_client(app, DEMO1)

    _buchen(client, nutzer_id=str(NUTZER_B))

    assert _alle_buchungen(app) == [
        (TAG.isoformat(), NUTZER_A, HALLE_A, FENSTER_18_19)
    ]


@pytest.mark.parametrize(
    ("halle_id", "nummer"),
    [
        (GROESSTE_ID + 1, FENSTER_18_19),
        (10**30, FENSTER_18_19),
        (HALLE_A, GROESSTE_ID + 1),
    ],
    ids=["halle-ueber-grenze", "halle-sehr-gross", "nummer-ueber-grenze"],
)
def test_tc127_zu_grosse_id_beim_buchen(
    app: Flask, halle_id: int, nummer: int
) -> None:
    """TC-127 (UC-04 Vorbedingung, R30-03): ID über 2^63 - 1.

    Vorbestehender Fehler aus #29: sqlite3 meldete einen
    OverflowError, die Anwendung HTTP 500. Je Variante genau eine
    ungültige Klasse. Erwartet: kontrollierte Ablehnung mit 404,
    keine Buchung und keine technischen Details.
    """
    client = _angemeldeter_client(app, DEMO1)

    antwort = _buchen(client, halle_id, nummer)
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    for detail in ("OverflowError", "Traceback", "sqlite"):
        assert detail not in html
    assert _alle_buchungen(app) == []


@pytest.mark.parametrize(
    ("halle_id", "nummer"),
    [(GROESSTE_ID, FENSTER_18_19), (HALLE_A, GROESSTE_ID)],
    ids=["halle-grenzwert", "nummer-grenzwert"],
)
def test_tc128_groesste_zulaessige_id_beim_buchen(
    app: Flask, halle_id: int, nummer: int
) -> None:
    """TC-128 (UC-04 Vorbedingung, R30-03): Grenzwert 2^63 - 1.

    Die größte speicherbare ID ist zulässig, aber keiner Halle bzw.
    keinem Zeitfenster zugeordnet. Erwartet: wie TC-91 der Hinweis
    auf eine ungültige Auswahl und keine Buchung.
    """
    client = _angemeldeter_client(app, DEMO1)

    html = _folge(client, _buchen(client, halle_id, nummer))

    assert MELDUNG_UNGUELTIGE_AUSWAHL in html
    assert MELDUNG_GEBUCHT not in html
    assert _alle_buchungen(app) == []


@pytest.mark.parametrize(
    ("halle_id", "nummer", "datum", "meldung"),
    [
        (99, FENSTER_18_19, "2026-12-10", MELDUNG_UNGUELTIGE_AUSWAHL),
        (HALLE_A, 0, "2026-12-10", MELDUNG_UNGUELTIGE_AUSWAHL),
        (HALLE_A, 6, "2026-12-10", MELDUNG_UNGUELTIGE_AUSWAHL),
        (HALLE_A, FENSTER_18_19, "", MELDUNG_UNGUELTIGES_DATUM),
        (HALLE_A, FENSTER_18_19, "2026-02-30", MELDUNG_UNGUELTIGES_DATUM),
        (HALLE_A, FENSTER_18_19, "20261210", MELDUNG_UNGUELTIGES_DATUM),
    ],
    ids=[
        "halle-unbekannt",
        "nummer-unter-erster",
        "nummer-ueber-letzter",
        "datum-leer",
        "datum-kein-kalendertag",
        "datum-nicht-kanonisch",
    ],
)
def test_tc91_ungueltige_auswahl(
    app: Flask, halle_id: int, nummer: int, datum: str, meldung: str
) -> None:
    """TC-91 (UC-04 Vorbedingung, Entwurf §2.1): ungültige Auswahl.

    Je Variante genau eine ungültige Äquivalenzklasse.
    Erwartet: Ablehnung mit verständlichem Hinweis; keine Buchung,
    keine Bestätigung.
    """
    client = _angemeldeter_client(app, DEMO1)

    html = _folge(client, _buchen(client, halle_id, nummer, datum))

    assert meldung in html
    assert MELDUNG_GEBUCHT not in html
    assert _alle_buchungen(app) == []


@pytest.mark.parametrize(
    ("halle_id", "nummer", "datum"),
    [
        (HALLE_B, FENSTER_18_19, TAG),
        (HALLE_A, FENSTER_18_19, TAG + timedelta(days=1)),
        (HALLE_A, FENSTER_18_19 + 1, TAG),
    ],
    ids=["andere-halle", "anderer-tag", "anderes-fenster"],
)
def test_tc92_belegung_gilt_nur_fuer_die_kombination(
    app: Flask, halle_id: int, nummer: int, datum: date
) -> None:
    """TC-92 (REQ-04.2, ADR-02): Abgrenzung mit echter Datenbank.

    Vorbedingung: Nutzer A hat Halle A, TAG, 18 bis 19 Uhr gebucht.
    Erwartet: Nutzer B kann eine Kombination buchen, die sich in
    Halle, Tag oder Zeitfenster unterscheidet; die Buchung von
    Nutzer A bleibt unverändert.
    """
    _buchen(_angemeldeter_client(app, DEMO1))
    client_b = _angemeldeter_client(app, DEMO2)

    html = _folge(
        client_b, _buchen(client_b, halle_id, nummer, datum.isoformat())
    )

    assert MELDUNG_GEBUCHT in html
    assert _alle_buchungen(app) == [
        (TAG.isoformat(), NUTZER_A, HALLE_A, FENSTER_18_19),
        (datum.isoformat(), NUTZER_B, halle_id, nummer),
    ]


def test_tc93_gleichzeitige_buchungen_ueber_http(app: Flask) -> None:
    """TC-93 (REQ-04.2, AK-04.4, NFR-04, UC-04 5a): Gleichzeitigkeit.

    Aufbau: zwei Testclients mit eigenen Sessions (Nutzer A und B),
    je ein Thread. Eine ``threading.Barrier`` gibt beide POST-Anfragen
    für dasselbe freie Zeitfenster gleichzeitig frei. Jede Anfrage
    öffnet über die Repositorys eigene Datenbankverbindungen. Der
    Versuch wird ``WIEDERHOLUNGEN``-mal auf je einem neuen Tag
    wiederholt.
    Erwartet je Wiederholung: genau eine Bestätigung, genau ein
    Hinweis „belegt“, kein Serverfehler und genau ein Datensatz, der
    dem bestätigten Nutzer gehört.
    """
    clients = {
        NUTZER_A: _angemeldeter_client(app, DEMO1),
        NUTZER_B: _angemeldeter_client(app, DEMO2),
    }
    tokens = {nr: _csrf_token(c) for nr, c in clients.items()}
    gewinner: list[int] = []
    protokoll: list[str] = []

    for wiederholung in range(WIEDERHOLUNGEN):
        tag = TAG + timedelta(days=wiederholung)
        barriere = Barrier(len(clients), timeout=10)

        def buchen(nutzer_id: int, tag: date = tag,
                   barriere: Barrier = barriere) -> TestResponse:
            barriere.wait()
            return clients[nutzer_id].post(
                f"/hallen/{HALLE_A}/zeitfenster/{FENSTER_18_19}/buchen",
                data={"csrf_token": tokens[nutzer_id],
                      "datum": tag.isoformat()},
            )

        with ThreadPoolExecutor(max_workers=len(clients)) as pool:
            antworten = dict(
                zip(clients, pool.map(buchen, clients), strict=True)
            )

        bestaetigt = []
        for nutzer_id, antwort in antworten.items():
            html = _folge(clients[nutzer_id], antwort)
            assert (MELDUNG_GEBUCHT in html) != (MELDUNG_BELEGT in html)
            if MELDUNG_GEBUCHT in html:
                bestaetigt.append(nutzer_id)
        datensaetze = [
            b for b in _alle_buchungen(app) if b[0] == tag.isoformat()
        ]
        assert len(bestaetigt) == 1
        assert datensaetze == [
            (tag.isoformat(), bestaetigt[0], HALLE_A, FENSTER_18_19)
        ]
        gewinner.append(bestaetigt[0])
        protokoll.append(_zustand(app, wiederholung, tag, bestaetigt[0]))

    assert len(_alle_buchungen(app)) == WIEDERHOLUNGEN
    # Protokoll für das Reviewprotokoll #29 (sichtbar mit -s).
    print(
        f"\nTC-93: {WIEDERHOLUNGEN} Wiederholungen, je 1 Erfolg und "
        f"1 Ablehnung; Erfolge Nutzer A: {gewinner.count(NUTZER_A)}, "
        f"Nutzer B: {gewinner.count(NUTZER_B)}",
        *protokoll,
        sep="\n",
    )


def _zustand(app: Flask, wiederholung: int, tag: date, nutzer_id: int) -> str:
    """Beschreibe den Datenbankzustand nach einer Wiederholung."""
    am_tag = [b for b in _alle_buchungen(app) if b[0] == tag.isoformat()]
    return (
        f"  Wdh. {wiederholung + 1:2d} ({tag.isoformat()}): Erfolg "
        f"Nutzer {nutzer_id}; Datensätze am Tag {len(am_tag)}, "
        f"insgesamt {len(_alle_buchungen(app))}"
    )


class _WartendesBuchungRepository(SqliteBuchungRepository):
    """Echtes Repository mit Wartepunkt nach der Vorprüfung.

    So liegen beide Vorprüfungen sicher vor dem ersten INSERT; die
    Entscheidung fällt allein durch die UNIQUE-Regel (ungünstigster
    Fall aus Entwurf §3).
    """

    def __init__(self, db_pfad: str, barriere: Barrier) -> None:
        """Lege das Repository mit gemeinsamer Barriere an."""
        super().__init__(db_pfad)
        self._barriere = barriere
        self.vorpruefung_frei: bool | None = None

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe wie das Original und warte danach auf den anderen."""
        belegt = super().ist_belegt(halle_id, datum, nummer)
        self.vorpruefung_frei = not belegt
        self._barriere.wait()
        return belegt


def test_tc94_wettlauf_nach_vorpruefung(app: Flask) -> None:
    """TC-94 (REQ-04.2, AK-04.4, NFR-04, ADR-02): UNIQUE entscheidet.

    Aufbau: zwei BuchungService-Instanzen mit eigenen echten
    SQLite-Repositorys (eigene Verbindungen je Aufruf), je ein
    Thread. Beide Vorprüfungen melden „frei“, bevor einer speichert.
    ``WIEDERHOLUNGEN``-mal auf je einem neuen Tag.
    Erwartet je Wiederholung: beide Vorprüfungen frei; genau ein
    Erfolg, genau ein ``ZeitfensterBelegtError`` aus ``speichere``;
    genau ein Datensatz, der dem erfolgreichen Nutzer gehört.
    """
    db_pfad = app.config["DATENBANK"]
    protokoll: list[str] = []

    for wiederholung in range(WIEDERHOLUNGEN):
        tag = TAG + timedelta(days=wiederholung)
        barriere = Barrier(2, timeout=10)
        repositorys = {
            nutzer_id: _WartendesBuchungRepository(db_pfad, barriere)
            for nutzer_id in (NUTZER_A, NUTZER_B)
        }

        def buchen(
            nutzer_id: int,
            tag: date = tag,
            repositorys: dict[int, _WartendesBuchungRepository] = repositorys,
        ) -> Buchung | None:
            service = BuchungService(
                SqliteHalleRepository(db_pfad),
                SqliteZeitfensterRepository(db_pfad),
                repositorys[nutzer_id],
                heute=_fester_tag,
            )
            try:
                return service.buche(nutzer_id, HALLE_A, tag, FENSTER_18_19)
            except ZeitfensterBelegtError:
                return None

        with ThreadPoolExecutor(max_workers=2) as pool:
            ergebnisse = list(pool.map(buchen, repositorys))

        assert all(r.vorpruefung_frei for r in repositorys.values())
        erfolge = [b for b in ergebnisse if b is not None]
        assert len(erfolge) == 1
        datensaetze = [
            b for b in _alle_buchungen(app) if b[0] == tag.isoformat()
        ]
        assert datensaetze == [
            (tag.isoformat(), erfolge[0].nutzer_id, HALLE_A, FENSTER_18_19)
        ]
        protokoll.append(
            _zustand(app, wiederholung, tag, erfolge[0].nutzer_id)
        )

    assert len(_alle_buchungen(app)) == WIEDERHOLUNGEN
    print(f"\nTC-94: {WIEDERHOLUNGEN} Wiederholungen", *protokoll, sep="\n")


def test_tc95_alternative_zeitfenster_buchen(app: Flask) -> None:
    """TC-95 (NFR-06, QS-06, ADR-03): Buchen mit anderer Einteilung.

    Vorbedingung: Testdatenbank mit vier Zeitfenstern à 90 Minuten
    (wie TC-44, TC-84) nach ``create_app``; eine erneute
    Initialisierung würde Nummer 5 wieder einfügen (R28-09) und
    unterbleibt deshalb. Klassen, Methoden, Routen und Templates
    unverändert.
    Erwartet: Die letzte neue Nummer 4 (20:30 bis 22:00) ist buchbar;
    Nummer 5 existiert dort nicht und wird ohne Buchung abgelehnt.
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

    html_4 = _folge(client, _buchen(client, nummer=4))
    html_5 = _folge(client, _buchen(client, nummer=5))

    assert MELDUNG_GEBUCHT in html_4
    assert _status(html_4) == {1: "frei", 2: "frei", 3: "frei", 4: "belegt"}
    assert MELDUNG_UNGUELTIGE_AUSWAHL in html_5
    assert _alle_buchungen(app) == [(TAG.isoformat(), NUTZER_A, HALLE_A, 4)]


class _DefektesBuchungRepository(SqliteBuchungRepository):
    """Stellt einen technischen Datenbankfehler beim Speichern nach."""

    def speichere(self, buchung: Buchung) -> Buchung:
        """Löse einen technischen Fehler mit internen Details aus."""
        raise sqlite3.OperationalError("database is locked: intern-xyz")


def test_tc96_technischer_fehler_allgemeiner_hinweis(app: Flask) -> None:
    """TC-96 (Entwurf §2.1, §3): technischer Fehler beim Speichern.

    Erwartet: 500 mit allgemeinem Hinweis; keine Bestätigung, kein
    Hinweis „belegt“, keine internen Details; keine Buchung.
    """
    db_pfad = app.config["DATENBANK"]
    app.extensions[BUCHUNG_SERVICE] = BuchungService(
        SqliteHalleRepository(db_pfad),
        SqliteZeitfensterRepository(db_pfad),
        _DefektesBuchungRepository(db_pfad),
        heute=_fester_tag,
    )
    client = _angemeldeter_client(app, DEMO1)

    antwort = _buchen(client)

    html = antwort.get_data(as_text=True)
    assert antwort.status_code == HTTPStatus.INTERNAL_SERVER_ERROR
    assert "Technischer Fehler" in html
    for verboten in ("intern-xyz", "OperationalError", "Traceback",
                     MELDUNG_GEBUCHT, MELDUNG_BELEGT):
        assert verboten not in html
    assert _alle_buchungen(app) == []


def test_tc97_buchen_button_nur_fuer_angemeldete_und_freie(
    app: Flask, client: FlaskClient
) -> None:
    """TC-97 (REQ-04.1, REQ-04.3, UC-04 Auslöser): Buchen-Button.

    Vorbedingung: 18 bis 19 Uhr ist belegt.
    Erwartet: Gäste sehen keinen Buchen-Button, aber einen
    Anmeldehinweis. Angemeldete sehen je freiem Zeitfenster genau
    ein POST-Formular mit CSRF-Token und Datum, ohne Nutzer-ID; am
    belegten Zeitfenster keines.
    """
    _buchen(_angemeldeter_client(app, DEMO2))
    pfad = f"/hallen/{HALLE_A}/zeitfenster?datum={TAG.isoformat()}"

    html_gast = client.get(pfad).get_data(as_text=True)
    html_nutzer = (
        _angemeldeter_client(app, DEMO1).get(pfad).get_data(as_text=True)
    )

    assert BUCHEN_FORMULAR.findall(html_gast) == []
    assert 'id="anmeldehinweis"' in html_gast
    formulare = [int(n) for _, n in BUCHEN_FORMULAR.findall(html_nutzer)]
    assert formulare == [1, 3, 4, 5]
    inhalte = FORMULARINHALT.findall(html_nutzer)
    assert len(inhalte) == len(formulare)
    for inhalt in inhalte:
        assert 'name="csrf_token"' in inhalt
        assert re.search(
            rf'name="datum"\s+value="{TAG.isoformat()}"', inhalt
        )
    assert "nutzer_id" not in html_nutzer
    assert 'id="anmeldehinweis"' not in html_nutzer


def test_tc98_datums_schnellauswahl(app: Flask) -> None:
    """TC-98 (NFR-02, QS-02, REQ-04.4, Entwurf §2.2, §7): Datumslinks.

    Vorbedingung: Anwendungsdatum über ``HEUTE`` fest 10.12.2026;
    dieselbe Quelle nutzt die Buchungsregel.
    Erwartet: Ohne gewähltes Datum bietet die Seite
    ``SCHNELLAUSWAHL_TAGE`` Links ab dem Anwendungsdatum an, also
    10.12. bis 16.12.2026; ein Link führt mit einem Klick zur Ansicht
    mit Buchen-Buttons.
    """
    client = _angemeldeter_client(app, DEMO1)

    html = client.get(f"/hallen/{HALLE_A}/zeitfenster").get_data(
        as_text=True
    )

    links = re.findall(
        rf'href="/hallen/{HALLE_A}/zeitfenster\?datum=([0-9-]+)"', html
    )
    assert links == [
        (TAG + timedelta(days=abstand)).isoformat()
        for abstand in range(SCHNELLAUSWAHL_TAGE)
    ]
    ziel = client.get(f"/hallen/{HALLE_A}/zeitfenster?datum={links[0]}")
    formulare = BUCHEN_FORMULAR.findall(ziel.get_data(as_text=True))
    assert [int(n) for _, n in formulare] == [1, 2, 3, 4, 5]


def test_tc102_fehlende_zeitzonendaten_beim_start(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-102 (REQ-04.4, Entwurf §2.2): Zeitzone beim Start prüfen.

    Vorbedingung: Die Zeitzonendatenbank kennt die
    Anwendungszeitzone nicht (nachgestellt durch einen unbekannten
    Zeitzonennamen, wie ohne ``tzdata`` unter Windows).
    Erwartet: ``create_app`` bricht mit einer verständlichen
    ``RuntimeError`` ab, die ``tzdata`` nennt; die Datenbankdatei
    wird nicht angelegt.
    """
    monkeypatch.setattr(
        buchung_service, "ANWENDUNGSZEITZONE", "Nirgendwo/Unbekannt"
    )
    db_datei = tmp_path / "hallenbuchung.db"

    with pytest.raises(RuntimeError, match="tzdata"):
        create_app(
            {"SECRET_KEY": TEST_SECRET_KEY, "DATENBANK": str(db_datei)}
        )

    assert not db_datei.exists()


def test_tc103_vergangener_tag_oberflaeche_und_direkt(app: Flask) -> None:
    """TC-103 (REQ-04.4, AK-04.5, UC-04 3a): vergangener Tag.

    Vorbedingung: Anwendungsdatum 10.12.2026; Nutzer A angemeldet;
    eine bestehende Buchung von Nutzer B am 09.12.2026, 19 bis 20
    Uhr (direkt in die Datenbank geschrieben).
    Eingabe 1 (Oberfläche): Ansicht von Halle A am 09.12.2026 öffnen
    und das dort angebotene Formular für 18 bis 19 Uhr unverändert
    absenden. Eingabe 2 (direkte Anfrage): POST mit gültigem
    CSRF-Token und ``datum=2026-12-09`` ohne vorherigen Seitenaufruf.
    Erwartet in beiden Fällen: Hinweis „Vergangene Tage können nicht
    gebucht werden.“, keine Bestätigung; 18 bis 19 Uhr bleibt frei;
    in der Datenbank steht unverändert nur die bestehende Buchung.
    """
    bestehend = (GESTERN.isoformat(), NUTZER_B, HALLE_A, FENSTER_18_19 + 1)
    with verbindung(app.config["DATENBANK"]) as conn:
        conn.execute(
            "INSERT INTO buchung (datum, nutzer_id, halle_id, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            bestehend,
        )
    client = _angemeldeter_client(app, DEMO1)

    ansicht = client.get(
        f"/hallen/{HALLE_A}/zeitfenster?datum={GESTERN.isoformat()}"
    ).get_data(as_text=True)
    formular = next(
        inhalt
        for (halle, nummer), inhalt in zip(
            BUCHEN_FORMULAR.findall(ansicht),
            FORMULARINHALT.findall(ansicht),
            strict=True,
        )
        if (int(halle), int(nummer)) == (HALLE_A, FENSTER_18_19)
    )
    felder = dict(re.findall(r'name="([^"]+)"\s+value="([^"]*)"', formular))
    ueber_oberflaeche = client.post(
        f"/hallen/{HALLE_A}/zeitfenster/{FENSTER_18_19}/buchen", data=felder
    )
    html_oberflaeche = _folge(client, ueber_oberflaeche)
    html_direkt = _folge(client, _buchen(client, datum=GESTERN.isoformat()))

    assert felder["datum"] == GESTERN.isoformat()
    for html in (html_oberflaeche, html_direkt):
        assert MELDUNG_VERGANGENER_TAG in html
        assert MELDUNG_GEBUCHT not in html
        assert MELDUNG_UNGUELTIGE_AUSWAHL not in html
        assert _status(html)[FENSTER_18_19] == "frei"
    assert _alle_buchungen(app) == [bestehend]


@pytest.mark.parametrize(
    "tag", [HEUTE, MORGEN], ids=["heute-ak-04-6", "morgen-ak-04-7"]
)
def test_tc104_heute_und_morgen_buchbar(app: Flask, tag: date) -> None:
    """TC-104 (REQ-04.4, AK-04.6, AK-04.7, UC-04 Hauptszenario).

    Vorbedingung: Anwendungsdatum 10.12.2026; Nutzer A angemeldet;
    Halle A, 18 bis 19 Uhr frei.
    Eingabe: Buchung am 10.12.2026 (heute) bzw. 11.12.2026 (morgen).
    Erwartet: Bestätigung, kein Hinweis auf vergangene Tage; das
    Zeitfenster ist anschließend belegt; genau eine Buchung für
    Nutzer A an diesem Tag.
    """
    client = _angemeldeter_client(app, DEMO1)

    html = _folge(client, _buchen(client, datum=tag.isoformat()))

    assert MELDUNG_GEBUCHT in html
    assert MELDUNG_VERGANGENER_TAG not in html
    assert _status(html)[FENSTER_18_19] == "belegt"
    assert _alle_buchungen(app) == [
        (tag.isoformat(), NUTZER_A, HALLE_A, FENSTER_18_19)
    ]
