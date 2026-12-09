"""Integrationstests der Zeitfensteransicht über den Flask-Testclient.

Jeder Test erzeugt die Anwendung mit ``create_app`` und einer eigenen
temporären SQLite-Datenbank (pytest ``tmp_path``) mit den Startdaten aus
``schema.sql`` und drei fiktiven Testhallen. Vorhandene Buchungen werden
über das echte ``SqliteBuchungRepository`` angelegt. Die Testorakel
stammen aus REQ-03, AK-03.1/AK-03.2, UC-03 (Besucher ohne Anmeldung,
Alternativszenario 3a, keine Buchung durch Anzeige), NFR-01 mit QS-01,
NFR-06 mit ADR-03 und den Startdaten, nicht aus dem Verhalten des Codes.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-03.1, REQ-03.2; US-03; UC-03; AK-03.1, AK-03.2; NFR-01,
NFR-06; QS-01, QS-06; ADR-02, ADR-03; Issue #28
Überarbeitet: 07.12.2026, Issue #30: TC-125 und TC-126 für zu große
Hallen-IDs (R30-03, vorbestehender Fehler aus #28)
Überarbeitet: 07.12.2026, Issue #75: Muster auf die Zeitfensterliste
umgestellt; Hallenname als Überschrift, Stadt in der Ortszeile.
Überarbeitet: 09.12.2026, Issue #75: Die Startdaten enthalten keine
Demo-Hallen mehr; die Fixture legt seit R75-09 gleichartige
Testhallen (gleiche IDs und Städte, andere Namen) in der
Testdatenbank an. Testorakel sonst unverändert.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #28. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
import statistics
import time
from datetime import date, timedelta
from http import HTTPStatus
from pathlib import Path

import pytest
from demo_hallen import fuege_testhallen_ein
from flask import Flask
from flask.testing import FlaskClient

from hallenbuchung import create_app
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
)
from hallenbuchung.routes import SESSION_NUTZER_ID

TEST_SECRET_KEY = "nur-fuer-tests"

# Halle A und Datum aus AK-03.1/AK-03.2; Halle A ist hier die
# Testhalle Nord (ID 1) aus der Fixture.
HALLE_A = 1
HALLE_B = 2
TAG = date(2026, 12, 10)
NUTZER = 1

# Größter INTEGER-Wert von SQLite (64 Bit mit Vorzeichen); als
# unabhängiges Orakel aus der SQLite-Dokumentation, nicht aus dem
# geprüften Code importiert.
GROESSTE_ID = 2**63 - 1

# Hinweise auf technische Details, die nie im Browser erscheinen
# dürfen (Entwurf §3).
TECHNISCHE_DETAILS = ("OverflowError", "Traceback", "sqlite")

# Halbgeviertstrich zwischen Beginn und Ende in der Anzeige; als
# Escape geschrieben, weil er im Quelltext einem Minus gleicht.
BIS = "\u2013"

# Die fünf MVP-Zeitfenster laut Startdaten (schema.sql, ADR-03).
MVP_ZEITEN = [
    f"17:00{BIS}18:00",
    f"18:00{BIS}19:00",
    f"19:00{BIS}20:00",
    f"20:00{BIS}21:00",
    f"21:00{BIS}22:00",
]
ALLE_FREI = ["frei"] * len(MVP_ZEITEN)

ZEILE = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"\s+'
    r'class="slot slot-\2">\s*<span class="slot-zeit">([^<]*)</span>'
)
MELDUNG = re.compile(r'<p role="alert">([^<]*)</p>')

# NFR-01: Grenzwert und Messbedingungen (Arbeitsauftrag zu #28).
NFR01_GRENZE_SEKUNDEN = 1.0
NFR01_ANZAHL_BUCHUNGEN = 1000
NFR01_MESSUNGEN = 20


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit isolierter Testdatenbank.

    Die Testdatenbank erhält zusätzlich drei fiktive Testhallen
    (``fuege_testhallen_ein``), mit denen die Testfälle unverändert
    prüfen. Die exakten Demo-Hallen sind seit R75-09 nicht mehr
    buchbar; die Testhallen haben dieselben IDs und Städte.
    """
    app = create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
        }
    )
    fuege_testhallen_ein(app.config["DATENBANK"])
    return app


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Liefere einen Testclient mit eigener Cookie-Session."""
    return app.test_client()


@pytest.fixture
def buchungen(app: Flask) -> SqliteBuchungRepository:
    """Liefere das echte Buchungs-Repository der Testdatenbank."""
    return SqliteBuchungRepository(app.config["DATENBANK"])


def _buche(
    buchungen: SqliteBuchungRepository,
    nummer: int,
    halle_id: int = HALLE_A,
    tag: date = TAG,
) -> Buchung:
    """Lege eine vorhandene Buchung als Vorbedingung an."""
    return buchungen.speichere(Buchung(None, tag, NUTZER, halle_id, nummer))


def _pfad(halle_id: int = HALLE_A, tag: date | str = TAG) -> str:
    """Bilde den Pfad der Zeitfensteransicht."""
    datum = tag.isoformat() if isinstance(tag, date) else tag
    return f"/hallen/{halle_id}/zeitfenster?datum={datum}"


def _ansicht(
    client: FlaskClient, pfad: str
) -> tuple[list[str], list[str], str]:
    """Rufe die Ansicht mit Status 200 ab.

    Returns:
        Uhrzeiten und Status der Zeilen in Anzeigereihenfolge sowie
        das vollständige HTML.
    """
    antwort = client.get(pfad)
    assert antwort.status_code == HTTPStatus.OK
    html = antwort.get_data(as_text=True)
    zeilen = ZEILE.findall(html)
    return [z[2] for z in zeilen], [z[1] for z in zeilen], html


def test_tc73_alle_zeitfenster_frei(client: FlaskClient) -> None:
    """TC-73 (REQ-03.1, AK-03.1, UC-03): keine Buchungen am Tag.

    Erwartet: Gast ohne Anmeldung sieht Hallenname, Datum und alle
    fünf Zeitfenster von 17 bis 22 Uhr in zeitlicher Reihenfolge,
    jeweils frei.
    """
    zeiten, status, html = _ansicht(client, _pfad())

    assert zeiten == MVP_ZEITEN
    assert status == ALLE_FREI
    # Seit #75 Name als Überschrift, Stadt in der Ortszeile darunter.
    assert "<h1>Testhalle Nord</h1>" in html
    assert "<span>Flensburg \u2013 fiktive Demo-Halle" in html
    assert "Datum: 10.12.2026" in html


def test_tc74_ein_zeitfenster_belegt(
    client: FlaskClient, buchungen: SqliteBuchungRepository
) -> None:
    """TC-74 (REQ-03.2, AK-03.2): 18 bis 19 Uhr ist gebucht.

    Erwartet: 18 bis 19 Uhr belegt, die übrigen vier frei.
    """
    _buche(buchungen, nummer=2)

    zeiten, status, _ = _ansicht(client, _pfad())

    assert zeiten == MVP_ZEITEN
    assert status == ["frei", "belegt", "frei", "frei", "frei"]


def test_tc75_mehrere_zeitfenster_belegt(
    client: FlaskClient, buchungen: SqliteBuchungRepository
) -> None:
    """TC-75 (REQ-03.2): Zeitfenster 1, 3 und 5 sind gebucht.

    Erwartet: genau diese drei belegt, 2 und 4 frei.
    """
    for nummer in (1, 3, 5):
        _buche(buchungen, nummer=nummer)

    _, status, _ = _ansicht(client, _pfad())

    assert status == ["belegt", "frei", "belegt", "frei", "belegt"]


def test_tc76_alle_zeitfenster_belegt(
    client: FlaskClient, buchungen: SqliteBuchungRepository
) -> None:
    """TC-76 (REQ-03.2, UC-03 Alternativszenario 3a): ausgebucht.

    Erwartet: Status 200 und alle fünf belegt; kein Fehlerhinweis.
    """
    for nummer in range(1, len(MVP_ZEITEN) + 1):
        _buche(buchungen, nummer=nummer)

    _, status, html = _ansicht(client, _pfad())

    assert status == ["belegt"] * len(MVP_ZEITEN)
    assert MELDUNG.search(html) is None


@pytest.mark.parametrize(
    ("halle_id", "tag"),
    [(HALLE_B, TAG), (HALLE_A, TAG + timedelta(days=1))],
    ids=["andere_halle", "anderer_tag"],
)
def test_tc77_belegung_gilt_nur_fuer_halle_und_tag(
    client: FlaskClient,
    buchungen: SqliteBuchungRepository,
    halle_id: int,
    tag: date,
) -> None:
    """TC-77 (REQ-03.2, Entwurf §5.1): Belegung je Halle und Tag.

    Vorbedingung: Halle A ist am 10.12.2026 vollständig gebucht.
    Erwartet: Eine andere Halle am selben Tag bzw. dieselbe Halle am
    Folgetag zeigt alle fünf Zeitfenster frei.
    """
    for nummer in range(1, len(MVP_ZEITEN) + 1):
        _buche(buchungen, nummer=nummer)

    _, status, _ = _ansicht(client, _pfad(halle_id, tag))

    assert status == ALLE_FREI


def test_tc78_ansicht_fuer_angemeldete(
    client: FlaskClient, buchungen: SqliteBuchungRepository
) -> None:
    """TC-78 (REQ-03, UC-03 Akteur Nutzer): angemeldeter Nutzer.

    Erwartet: dieselbe Belegung wie für Gäste; Anmeldestatus sichtbar.
    """
    _buche(buchungen, nummer=2)
    with client.session_transaction() as sitzung:
        sitzung[SESSION_NUTZER_ID] = NUTZER

    _, status, html = _ansicht(client, _pfad())

    assert status == ["frei", "belegt", "frei", "frei", "frei"]
    assert "Angemeldet als demo1@example.test" in html


@pytest.mark.parametrize("halle_id", [0, 999], ids=["null", "unbekannt"])
def test_tc79_unbekannte_halle(client: FlaskClient, halle_id: int) -> None:
    """TC-79 (UC-03 Vorbedingung): Halle existiert nicht.

    Erwartet: 404 mit verständlicher Meldung und ohne Zeitfenster.
    """
    antwort = client.get(_pfad(halle_id))
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    assert MELDUNG.findall(html) == ["Diese Halle gibt es nicht."]
    assert ZEILE.findall(html) == []


@pytest.mark.parametrize(
    "datum",
    [
        "2026-02-30",
        "10.12.2026",
        "2026-1-05",
        "20261210",
        "morgen",
        "<b>x</b>",
    ],
    ids=[
        "kein_kalendertag",
        "deutsches_format",
        "einstelliger_monat",
        "ohne_trennzeichen",
        "kein_datum",
        "html",
    ],
)
def test_tc80_ungueltiges_datum(client: FlaskClient, datum: str) -> None:
    """TC-80 (UC-03 Vorbedingung): Datum ist ungültig.

    Je Fall genau eine ungültige Klasse. Erwartet: 400 mit
    verständlicher Meldung, ohne Zeitfenster; die Eingabe erscheint
    nie unmaskiert im HTML.
    """
    antwort = client.get(_pfad(tag=datum))
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert len(MELDUNG.findall(html)) == 1
    assert "Ungültiges Datum" in html
    assert ZEILE.findall(html) == []
    assert "<b>x</b>" not in html


@pytest.mark.parametrize(
    "pfad",
    [
        f"/hallen/{GROESSTE_ID + 1}/zeitfenster",
        _pfad(GROESSTE_ID + 1),
        _pfad(10**30),
    ],
    ids=["ohne-datum", "mit-datum", "sehr-gross"],
)
def test_tc125_zu_grosse_hallen_id(client: FlaskClient, pfad: str) -> None:
    """TC-125 (UC-03 Vorbedingung, R30-03): Halle-ID über 2^63 - 1.

    Vorbestehender Fehler aus #28: sqlite3 meldete einen
    OverflowError, die Anwendung HTTP 500. Erwartet: kontrollierte
    Ablehnung mit 404, ohne Zeitfenster und ohne technische Details.
    """
    antwort = client.get(pfad)
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    assert ZEILE.findall(html) == []
    for detail in TECHNISCHE_DETAILS:
        assert detail not in html


def test_tc126_groesste_zulaessige_hallen_id(client: FlaskClient) -> None:
    """TC-126 (UC-03 Vorbedingung, R30-03): Grenzwert 2^63 - 1.

    Die größte speicherbare ID ist zulässig, aber keiner Halle
    zugeordnet. Erwartet: dieselbe Antwort wie bei jeder anderen
    unbekannten Halle (TC-79): 404 mit verständlicher Meldung.
    """
    antwort = client.get(_pfad(GROESSTE_ID))
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.NOT_FOUND
    assert MELDUNG.findall(html) == ["Diese Halle gibt es nicht."]
    assert ZEILE.findall(html) == []


def test_tc81_ohne_datum_nur_auswahl(client: FlaskClient) -> None:
    """TC-81 (UC-03 Schritt 1): Halle gewählt, Datum noch nicht.

    Erwartet: 200 mit Hallenname, Datumsfeld und Hinweis, aber ohne
    Zeitfenster und ohne Fehlermeldung.
    """
    _, status, html = _ansicht(client, f"/hallen/{HALLE_A}/zeitfenster")

    assert status == []
    assert 'type="date"' in html
    assert "Bitte ein Datum wählen." in html
    assert MELDUNG.search(html) is None


def test_tc82_anzeige_veraendert_keine_buchung(
    client: FlaskClient, buchungen: SqliteBuchungRepository
) -> None:
    """TC-82 (UC-03 Nachbedingung): Anzeigen ist rein lesend.

    Vorbedingung: zwei Buchungen. Erwartet: Nach mehreren Abrufen
    (frei, belegt, ungültig, unbekannt) sind die Buchungen und ihre
    Anzahl unverändert; ein POST auf die Ansicht ist nicht erlaubt.
    """
    vorher = [_buche(buchungen, nummer=2), _buche(buchungen, nummer=4)]

    for pfad in (
        _pfad(),
        _pfad(tag=TAG + timedelta(days=1)),
        _pfad(tag="ungueltig"),
        _pfad(999),
    ):
        client.get(pfad)
    post = client.post(_pfad())

    assert post.status_code == HTTPStatus.METHOD_NOT_ALLOWED
    assert buchungen.liste_fuer_nutzer(NUTZER) == vorher
    assert buchungen.liste_fuer_nutzer(2) == []


def test_tc83_link_aus_der_hallenuebersicht(client: FlaskClient) -> None:
    """TC-83 (UC-03 Schritt 1): Halle in der Übersicht auswählen.

    Erwartet: Jede Halle der Übersicht verlinkt ihre Zeitfenster.
    """
    html = client.get("/").get_data(as_text=True)

    for halle_id in (1, 2, 3):
        assert f'href="/hallen/{halle_id}/zeitfenster"' in html


def test_tc84_alternative_zeitfenster_ohne_codeaenderung(
    app: Flask, client: FlaskClient
) -> None:
    """TC-84 (NFR-06, QS-06, ADR-03): andere Einteilung anzeigen.

    Vorbedingung: Testdatenbank mit vier Zeitfenstern à 90 Minuten
    (16 bis 22 Uhr, wie TC-44) statt der fünf MVP-Zeitfenster; Klassen,
    Methoden, Routen und Templates unverändert.
    Erwartet: Die Ansicht zeigt genau die vier neuen Zeitfenster.
    """
    alternative = [
        (1, "16:00", "17:30"),
        (2, "17:30", "19:00"),
        (3, "19:00", "20:30"),
        (4, "20:30", "22:00"),
    ]
    # Testvorbereitung direkt in der isolierten Testdatenbank, wie
    # bei TC-44; die Produktionsstartdaten bleiben unverändert.
    with verbindung(app.config["DATENBANK"]) as conn:
        conn.execute("DELETE FROM zeitfenster")
        conn.executemany(
            "INSERT INTO zeitfenster (nummer, beginn, ende) "
            "VALUES (?, ?, ?)",
            alternative,
        )

    zeiten, status, _ = _ansicht(client, _pfad())

    assert zeiten == [
        f"{beginn}{BIS}{ende}" for _, beginn, ende in alternative
    ]
    assert status == ["frei"] * len(alternative)


def _lege_1000_buchungen_an(db_pfad: str) -> None:
    """Fülle die Testdatenbank mit genau 1.000 Buchungen.

    Zwei davon liegen in der gemessenen Auswahl (Halle A, TAG,
    Zeitfenster 2 und 4), die übrigen 998 auf drei Hallen, fünf
    Zeitfenster und die Tage ab dem 11.12.2026 verteilt.
    """
    zeilen = [
        (TAG.isoformat(), NUTZER, HALLE_A, 2),
        (TAG.isoformat(), NUTZER, HALLE_A, 4),
    ]
    tag = TAG
    while len(zeilen) < NFR01_ANZAHL_BUCHUNGEN:
        tag += timedelta(days=1)
        for halle_id in (1, 2, 3):
            for nummer in range(1, len(MVP_ZEITEN) + 1):
                zeilen.append((tag.isoformat(), 1 + nummer % 2,
                               halle_id, nummer))
    with verbindung(db_pfad) as conn:
        conn.executemany(
            "INSERT INTO buchung (datum, nutzer_id, halle_id, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            zeilen[:NFR01_ANZAHL_BUCHUNGEN],
        )
        anzahl = conn.execute("SELECT COUNT(*) FROM buchung").fetchone()
    assert anzahl[0] == NFR01_ANZAHL_BUCHUNGEN


def test_tc85_nfr01_anzeige_bei_1000_buchungen(
    app: Flask, client: FlaskClient
) -> None:
    """TC-85 (NFR-01, QS-01, ADR-02): Antwortzeit der Anzeige.

    Vorbedingung: genau 1.000 gespeicherte Buchungen. Gemessen wird
    jeweils die vollständige Anfrage über den Flask-Testclient
    (Routing, Service, Repositorys, SQLite, Template-Rendering) mit
    ``time.perf_counter``; ein erster Abruf wärmt Caches auf und
    zählt nicht. Erwartet: korrekte Belegung und jede der 20
    Messungen höchstens 1 Sekunde.
    """
    _lege_1000_buchungen_an(app.config["DATENBANK"])
    _ansicht(client, _pfad())

    messwerte = []
    for _ in range(NFR01_MESSUNGEN):
        start = time.perf_counter()
        _, status, _ = _ansicht(client, _pfad())
        messwerte.append(time.perf_counter() - start)

    assert status == ["frei", "belegt", "frei", "belegt", "frei"]
    # Ausgabe der Einzelwerte für den Nachweis (pytest -s).
    print(
        "NFR-01 Messwerte in ms:",
        [round(wert * 1000, 2) for wert in messwerte],
        f"Median {statistics.median(messwerte) * 1000:.2f} ms,",
        f"Maximum {max(messwerte) * 1000:.2f} ms",
    )
    assert max(messwerte) <= NFR01_GRENZE_SEKUNDEN
