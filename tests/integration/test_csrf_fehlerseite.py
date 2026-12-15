"""Integrationstests der deutschen CSRF-Fehlerseite (Issue #44, R26-05).

Prüft über den Flask-Testclient mit echter temporärer
SQLite-Datenbank (pytest ``tmp_path``) und **aktivem** CSRF-Schutz,
dass abgelehnte Formulare die deutsche Fehlerseite mit Status 400
erhalten, keine technischen Details zeigen und nichts verändern.
Außerdem wird geprüft, dass gültige Formulare wie bisher wirken und
die 400-Antwort der Postleitzahlprüfung unverändert bleibt.

Die Testorakel stammen aus dem Arbeitsauftrag zu R26-05 (Status 400,
vollständige Ablehnung, keine Zustandsänderung, keine technischen
Details, Rückweg zur Übersicht) und aus REQ-01, REQ-04 und REQ-05.
Den Datenbankzustand liest der Test unabhängig vom geprüften Code per
SQL. Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 14.12.2026
Bezug: REQ-01, REQ-02.4, REQ-04, REQ-05; NFR-03; R26-05;
Checkliste J1; ADR-01; Issue #44
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu R26-05. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
from collections.abc import Callable
from datetime import date
from http import HTTPStatus
from pathlib import Path

import pytest
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import create_app
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.routes import MELDUNG_UNGUELTIGE_PLZ, SESSION_NUTZER_ID

TEST_SECRET_KEY = "nur-fuer-tests"
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
HEUTE = date(2026, 12, 10)
# Reale Halle der Startdaten (Dreifeldhalle Altes Gymnasium,
# Flensburg) und das Zeitfenster 18 bis 19 Uhr.
HALLE = 4
FENSTER = 2
UNGUELTIGES_TOKEN = "kein-gueltiges-token"

TITEL_FEHLERSEITE = '<h1 id="fehler-titel">Anfrage abgelehnt</h1>'
ERKLAERUNG = "aus Sicherheitsgründen nicht ausgeführt"
CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
# Englische Standardtexte von Werkzeug und Gründe aus Flask-WTF, die
# die Seite nicht mehr zeigen darf.
TECHNISCHE_TEXTE = (
    "Bad Request",
    "The CSRF token",
    "CSRF token is missing",
    "CSRF token is invalid",
    "Werkzeug",
    "Traceback",
)


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit Testdatenbank und aktivem CSRF-Schutz.

    ``WTF_CSRF_ENABLED`` wird bewusst nicht gesetzt, damit die Tests
    die Standardkonfiguration der Anwendung prüfen.
    """
    return create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
            "HEUTE": _fester_tag,
        }
    )


def _csrf_token(client: FlaskClient, pfad: str) -> str:
    """Lies ein gültiges, an die Session gebundenes CSRF-Token."""
    treffer = CSRF_FELD.search(client.get(pfad).get_data(as_text=True))
    assert treffer is not None
    return treffer.group(1)


def _angemeldeter_client(app: Flask) -> FlaskClient:
    """Liefere einen über das Formular angemeldeten Client (demo1)."""
    client = app.test_client()
    email, passwort = DEMO1
    antwort = client.post(
        "/anmelden",
        data={
            "csrf_token": _csrf_token(client, "/anmelden"),
            "email": email,
            "passwort": passwort,
        },
    )
    assert antwort.status_code == HTTPStatus.FOUND
    return client


def _buchungen(app: Flask) -> list[int]:
    """Lies die IDs aller Buchungen direkt per SQL (Orakel)."""
    with verbindung(app.config["DATENBANK"]) as conn:
        zeilen = conn.execute("SELECT id FROM buchung ORDER BY id")
        return [zeile["id"] for zeile in zeilen.fetchall()]


def _buche_gueltig(client: FlaskClient) -> TestResponse:
    """Buche ``HALLE``, Zeitfenster ``FENSTER``, mit gültigem Token."""
    return client.post(
        f"/hallen/{HALLE}/zeitfenster/{FENSTER}/buchen",
        data={
            "csrf_token": _csrf_token(client, "/"),
            "datum": HEUTE.isoformat(),
        },
    )


def _angemeldet(client: FlaskClient) -> bool:
    """Prüfe, ob die Session des Clients eine Nutzer-ID enthält."""
    with client.session_transaction() as sitzung:
        return SESSION_NUTZER_ID in sitzung


def _text(html: str) -> str:
    """Liefere den sichtbaren Text ohne Tags und Mehrfachleerzeichen."""
    return " ".join(re.sub(r"<[^>]+>", " ", html).split())


def _pruefe_fehlerseite(antwort: TestResponse) -> str:
    """Prüfe Status, deutsche Inhalte und fehlende Details."""
    html = antwort.get_data(as_text=True)
    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert TITEL_FEHLERSEITE in html
    assert ERKLAERUNG in html
    assert re.search(r'<a class="knopf" href="/">', html)
    for text in TECHNISCHE_TEXTE:
        assert text not in html
    assert "CSRF" not in _text(html)
    return html


# Jeder Fall: Vorbereitung, abzuschickendes Formular und Prüfung, dass
# sich nichts geändert hat. Die Formulare decken alle POST-Routen ab.
Fall = tuple[
    Callable[[Flask], FlaskClient],
    Callable[[list[int]], tuple[str, dict[str, str]]],
    Callable[[Flask, FlaskClient, list[int]], None],
]


def _gast(app: Flask) -> FlaskClient:
    """Liefere einen Client ohne Anmeldung."""
    return app.test_client()


def _mit_buchung(app: Flask) -> FlaskClient:
    """Liefere einen angemeldeten Client mit genau einer Buchung."""
    client = _angemeldeter_client(app)
    assert _buche_gueltig(client).status_code == HTTPStatus.SEE_OTHER
    assert len(_buchungen(app)) == 1
    return client


def _unveraendert_gast(
    app: Flask, client: FlaskClient, _vorher: list[int]
) -> None:
    """Nach abgelehnter Anmeldung: weiterhin Gast, keine Buchung."""
    assert not _angemeldet(client)
    assert _buchungen(app) == []


def _unveraendert_angemeldet(
    app: Flask, client: FlaskClient, vorher: list[int]
) -> None:
    """Nach abgelehnter Aktion: angemeldet, Buchungen wie vorher."""
    assert _angemeldet(client)
    assert _buchungen(app) == vorher


FAELLE: dict[str, Fall] = {
    "anmelden": (
        _gast,
        lambda _: (
            "/anmelden",
            {"email": DEMO1[0], "passwort": DEMO1[1]},
        ),
        _unveraendert_gast,
    ),
    "abmelden": (
        _angemeldeter_client,
        lambda _: ("/abmelden", {}),
        _unveraendert_angemeldet,
    ),
    "buchen": (
        _angemeldeter_client,
        lambda _: (
            f"/hallen/{HALLE}/zeitfenster/{FENSTER}/buchen",
            {"datum": HEUTE.isoformat()},
        ),
        _unveraendert_angemeldet,
    ),
    "stornieren": (
        _mit_buchung,
        lambda vorher: (f"/buchungen/{vorher[0]}/stornieren", {}),
        _unveraendert_angemeldet,
    ),
}


def _abgelehnt_senden(
    app: Flask, fall: str, token: str | None
) -> tuple[FlaskClient, TestResponse, list[int]]:
    """Sende das Formular des Falls ohne bzw. mit ungültigem Token."""
    vorbereiten, formular, _ = FAELLE[fall]
    client = vorbereiten(app)
    vorher = _buchungen(app)
    pfad, daten = formular(vorher)
    if token is not None:
        daten = {**daten, "csrf_token": token}
    return client, client.post(pfad, data=daten), vorher


@pytest.mark.parametrize("fall", list(FAELLE))
def test_tc210_ohne_token_deutsche_fehlerseite(app: Flask, fall: str) -> None:
    """TC-210 (R26-05, J1): POST ohne CSRF-Token wird abgelehnt.

    Je POST-Route (Anmelden, Abmelden, Buchen, Stornieren) eine
    Anfrage ohne Token.
    Erwartet: Status 400, deutsche Fehlerseite mit Erklärung und Link
    zur Hallenübersicht, keine englischen oder technischen Texte;
    Anmeldestatus und Buchungen unverändert. Angemeldete sehen auf
    der Fehlerseite weiterhin ihren Anmeldestatus.
    """
    client, antwort, vorher = _abgelehnt_senden(app, fall, token=None)

    html = _pruefe_fehlerseite(antwort)
    FAELLE[fall][2](app, client, vorher)
    if _angemeldet(client):
        assert "Angemeldet als demo1@example.test" in html


@pytest.mark.parametrize("fall", list(FAELLE))
def test_tc211_ungueltiges_token_deutsche_fehlerseite(
    app: Flask, fall: str
) -> None:
    """TC-211 (R26-05, J1): POST mit ungültigem CSRF-Token abgelehnt.

    Je POST-Route eine Anfrage mit einem nicht signierten Token.
    Erwartet: wie TC-210, Status 400 und keine Zustandsänderung.
    """
    client, antwort, vorher = _abgelehnt_senden(
        app, fall, token=UNGUELTIGES_TOKEN
    )

    _pruefe_fehlerseite(antwort)
    FAELLE[fall][2](app, client, vorher)


def test_tc212_gueltiges_token_unveraendert(app: Flask) -> None:
    """TC-212 (R26-05, REQ-01, REQ-04, REQ-05): gültige Formulare.

    Ablauf mit gültigen Tokens: anmelden, buchen, stornieren,
    abmelden.
    Erwartet: dieselben Antworten wie vor R26-05 (302 bzw. 303), die
    Buchung entsteht und verschwindet wieder, am Ende ist die Session
    leer; die Fehlerseite erscheint nie.
    """
    client = _angemeldeter_client(app)
    assert _angemeldet(client)

    gebucht = _buche_gueltig(client)
    buchungen = _buchungen(app)
    storniert = client.post(
        f"/buchungen/{buchungen[0]}/stornieren",
        data={"csrf_token": _csrf_token(client, "/buchungen")},
    )
    abgemeldet = client.post(
        "/abmelden", data={"csrf_token": _csrf_token(client, "/")}
    )

    assert gebucht.status_code == HTTPStatus.SEE_OTHER
    assert len(buchungen) == 1
    assert storniert.status_code == HTTPStatus.SEE_OTHER
    assert _buchungen(app) == []
    assert abgemeldet.status_code == HTTPStatus.FOUND
    assert not _angemeldet(client)
    for antwort in (gebucht, storniert, abgemeldet):
        assert TITEL_FEHLERSEITE not in antwort.get_data(as_text=True)


def test_tc213_plz_pruefung_unveraendert(app: Flask) -> None:
    """TC-213 (R26-05, REQ-02.4, AK-02.4): PLZ-Fehler bleibt eigene 400.

    Eingabe: ``/?plz=2574`` (vier Ziffern) als Gast.
    Erwartet: Status 400 mit dem Hinweis aus AK-02.4 auf der
    Hallenübersicht, nicht die CSRF-Fehlerseite.
    """
    antwort = app.test_client().get("/?plz=2574")
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert MELDUNG_UNGUELTIGE_PLZ in html
    assert TITEL_FEHLERSEITE not in html
    assert ERKLAERUNG not in html
