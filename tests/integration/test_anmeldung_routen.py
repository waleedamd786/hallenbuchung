"""Integrationstests der Anmeldung über den Flask-Testclient.

Jeder Test erzeugt die Anwendung mit ``create_app`` und einer eigenen
temporären SQLite-Datenbank (pytest ``tmp_path``) mit den echten
Demo-Konten aus ``schema.sql``. Der CSRF-Schutz bleibt aktiv; das
Token wird wie im Browser aus dem ausgelieferten Formular gelesen.
Die Testorakel stammen aus AK-01.1/AK-01.2 (04-1), UC-01, Entwurf
§2.1 und den Entscheidungen des Projektverantwortlichen zu #26.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01.1, REQ-01.2; UC-01; AK-01.1, AK-01.2; NFR-03;
Issue #26
Überarbeitet: 10.12.2026, Issue #35: TC-207 (Attribute des
Session-Cookies) und TC-208 (keine Gastdaten nach der Anmeldung),
Lücken aus der Mutationsprobe I12 und I17
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem freigegebenen Plan. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
from http import HTTPStatus
from pathlib import Path
from typing import Any

import pytest
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import (
    UMGEBUNG_DATENBANK,
    UMGEBUNG_SECRET_KEY,
    create_app,
)
from hallenbuchung.routes import MELDUNG_UNGUELTIG

# Fiktive Demo-Zugangsdaten, wie im README dokumentiert.
DEMO_EMAIL = "demo1@example.test"
DEMO_PASSWORT = "Demo1-Passwort!"
TEST_SECRET_KEY = "nur-fuer-tests"

# Werkzeug-Hashes beginnen mit dem Verfahrensnamen; taucht er in
# einer Antwort auf, wurde ein Hash an die Oberfläche gegeben.
HASH_PRAEFIX = "pbkdf2:"

CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit isolierter Testdatenbank."""
    return create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
        }
    )


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Liefere einen Testclient mit eigener Cookie-Session."""
    return app.test_client()


def _csrf_token(client: FlaskClient, pfad: str) -> str:
    """Lies das CSRF-Token aus dem Formular der angegebenen Seite."""
    treffer = CSRF_FELD.search(client.get(pfad).get_data(as_text=True))
    assert treffer is not None, f"Kein CSRF-Token auf {pfad}"
    return treffer.group(1)


def _anmelden(
    client: FlaskClient,
    email: str = DEMO_EMAIL,
    passwort: str = DEMO_PASSWORT,
    pfad: str = "/anmelden",
) -> TestResponse:
    """Sende das Anmeldeformular mit gültigem CSRF-Token."""
    return client.post(
        pfad,
        data={
            "csrf_token": _csrf_token(client, "/anmelden"),
            "email": email,
            "passwort": passwort,
        },
    )


def _session(client: FlaskClient) -> dict[str, Any]:
    """Liefere eine Kopie der aktuellen Session des Testclients."""
    with client.session_transaction() as sitzung:
        return dict(sitzung)


def test_tc51_anmeldeformular_fuer_gaeste(client: FlaskClient) -> None:
    """TC-51 (UC-01 Schritt 1): Gast öffnet das Anmeldeformular.

    Erwartet: 200 mit Feldern für E-Mail, Passwort und CSRF-Token.
    """
    antwort = client.get("/anmelden")
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.OK
    assert 'name="email"' in html
    assert 'name="passwort"' in html
    assert CSRF_FELD.search(html) is not None


def test_tc52_gueltige_anmeldung(client: FlaskClient) -> None:
    """TC-52 (REQ-01.1, AK-01.1 teilweise): gültige Anmeldung.

    Erwartet: Weiterleitung auf "/" trotz fremdem "next"-Parameter;
    die Session enthält die Nutzer-ID, aber weder E-Mail noch Hash;
    die Startseite zeigt den Nutzer; das Formular leitet weiter.
    """
    antwort = _anmelden(client, pfad="/anmelden?next=https://example.org")

    assert antwort.status_code == HTTPStatus.FOUND
    assert antwort.headers["Location"] == "/"
    sitzung = _session(client)
    assert sitzung["nutzer_id"] == 1
    assert DEMO_EMAIL not in map(str, sitzung.values())
    assert not any(HASH_PRAEFIX in str(wert) for wert in sitzung.values())
    assert f"Angemeldet als {DEMO_EMAIL}" in client.get("/").get_data(
        as_text=True
    )
    erneut = client.get("/anmelden")
    assert erneut.status_code == HTTPStatus.FOUND
    assert erneut.headers["Location"] == "/"


@pytest.mark.parametrize(
    ("email", "passwort"),
    [
        (DEMO_EMAIL, "Falsches-Passwort!"),
        ("unbekannt@example.test", DEMO_PASSWORT),
    ],
    ids=["falsches_passwort", "unbekannte_email"],
)
def test_tc53_abgelehnte_anmeldung(
    client: FlaskClient, email: str, passwort: str
) -> None:
    """TC-53 (REQ-01.2, AK-01.2, NFR-03): Anmeldung abgelehnt.

    Erwartet: 200 mit derselben neutralen Meldung in beiden Fällen,
    weiterhin Gast, kein Passwort-Hash in der Antwort.
    """
    antwort = _anmelden(client, email, passwort)
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.OK
    assert MELDUNG_UNGUELTIG in html
    assert HASH_PRAEFIX not in html
    assert "nutzer_id" not in _session(client)


@pytest.mark.parametrize(
    ("methode", "pfad", "angemeldet", "erwarteter_status"),
    [
        ("post", "/anmelden", False, HTTPStatus.BAD_REQUEST),
        ("post", "/abmelden", True, HTTPStatus.BAD_REQUEST),
        ("get", "/abmelden", True, HTTPStatus.METHOD_NOT_ALLOWED),
    ],
    ids=[
        "anmelden_ohne_token",
        "abmelden_ohne_token",
        "abmelden_per_get",
    ],
)
def test_tc54_csrf_und_methode(
    client: FlaskClient,
    methode: str,
    pfad: str,
    angemeldet: bool,
    erwarteter_status: HTTPStatus,
) -> None:
    """TC-54 (CSRF, Entscheidung 1): Anfragen ohne Token abgewiesen.

    Erwartet: 400 ohne CSRF-Token bzw. 405 für GET auf die
    Abmeldung; der Anmeldestatus bleibt jeweils unverändert.
    """
    if angemeldet:
        _anmelden(client)
    daten = {"email": DEMO_EMAIL, "passwort": DEMO_PASSWORT}

    antwort = getattr(client, methode)(pfad, data=daten)

    assert antwort.status_code == erwarteter_status
    assert ("nutzer_id" in _session(client)) is angemeldet


def test_tc55_abmelden(client: FlaskClient) -> None:
    """TC-55 (Entscheidung 2): Abmelden leert die Session.

    Erwartet: Weiterleitung auf "/", keine Nutzer-ID mehr, die
    Startseite zeigt wieder den Gaststatus.
    """
    _anmelden(client)

    antwort = client.post(
        "/abmelden", data={"csrf_token": _csrf_token(client, "/")}
    )

    assert antwort.status_code == HTTPStatus.FOUND
    assert antwort.headers["Location"] == "/"
    assert _session(client) == {}
    html = client.get("/").get_data(as_text=True)
    assert "Angemeldet als" not in html
    assert 'href="/anmelden"' in html


def test_tc56_unbekannte_nutzer_id_wird_bereinigt(
    client: FlaskClient,
) -> None:
    """TC-56 (Entwurf §2.1, #26): Session mit unbekannter Nutzer-ID.

    Erwartet: Gaststatus; die ungültige Nutzer-ID wird entfernt.
    """
    with client.session_transaction() as sitzung:
        sitzung["nutzer_id"] = 999

    html = client.get("/").get_data(as_text=True)

    assert "Angemeldet als" not in html
    assert "nutzer_id" not in _session(client)


def test_tc57_ohne_secret_key_kein_start(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-57 (Entscheidung 5): kein Start ohne SECRET_KEY.

    Erwartet: ``RuntimeError``; die Prüfung erfolgt vor der
    Datenbankinitialisierung, daher entsteht keine Datenbankdatei.
    """
    db_datei = tmp_path / "neu" / "hallenbuchung.db"
    monkeypatch.delenv(UMGEBUNG_SECRET_KEY, raising=False)
    monkeypatch.setenv(UMGEBUNG_DATENBANK, str(db_datei))

    with pytest.raises(RuntimeError, match=UMGEBUNG_SECRET_KEY):
        create_app()

    assert not db_datei.exists()
    assert not db_datei.parent.exists()


def test_tc207_session_cookie_attribute(client: FlaskClient) -> None:
    """TC-207 (Entscheidung zu #26, AT-01 Schritt 4): Session-Cookie.

    Das Cookie ist für Skripte der Seite unlesbar und wird bei
    Anfragen von fremden Seiten nicht mitgesendet; das ergänzt den
    CSRF-Schutz. Bisher nur im Browserlauf AT-01 geprüft.
    Erwartet: Die Anmeldung setzt das Cookie ``session`` mit
    ``HttpOnly`` und ``SameSite=Lax``.
    """
    antwort = _anmelden(client)

    cookies = [
        eintrag
        for eintrag in antwort.headers.getlist("Set-Cookie")
        if eintrag.startswith("session=")
    ]
    assert len(cookies) == 1, cookies
    assert "HttpOnly" in cookies[0]
    assert "SameSite=Lax" in cookies[0]


def test_tc208_keine_gastdaten_nach_anmeldung(client: FlaskClient) -> None:
    """TC-208 (Entwurf §2.1, Checkliste J2): Session nach Anmeldung.

    Vorbedingung: Die Gast-Session enthält bereits einen Eintrag,
    etwa von einem anderen Gerätebenutzer oder einer untergeschobenen
    Session. Die Anmeldung leert die Session vor dem Setzen der
    Nutzer-ID.
    Erwartet: Der Gasteintrag fehlt; die Nutzer-ID ist gesetzt.
    """
    with client.session_transaction() as sitzung:
        sitzung["gasteintrag"] = "vor der Anmeldung"

    _anmelden(client)

    sitzung = _session(client)
    assert "gasteintrag" not in sitzung
    assert sitzung["nutzer_id"] == 1
