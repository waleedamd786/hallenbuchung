"""Integrationstests der Postleitzahlsuche (Issue #73).

Prüft den Postleitzahlfilter im SQLite-Repository und in der
Hallenübersicht mit echter temporärer Datenbank (pytest ``tmp_path``)
und dem Flask-Testclient: exakte Suche, Kombination mit dem
Stadtfilter, gültige Eingaben ohne Treffer, ungültige Eingaben,
führende Nullen, Zurücksetzen sowie Zeitfenster, Buchen und
Stornieren nach einer Suche.

Die Testorakel stammen aus REQ-02.3 bis REQ-02.5 und AK-02.3 bis
AK-02.7 (Wortlaute der Hinweise, exakte Suche, UND-Verknüpfung).
Erwartete Trefferlisten liest der Test unabhängig vom geprüften Code
per SQL aus der Datenbank; feste Anzahlen stehen nur dort, wo sie an
den Startdaten geprüft sind. Eine Halle mit führender Null gibt es in
den realen Daten nicht; sie wird nur in der jeweiligen
Testdatenbank synthetisch angelegt. Testfall-IDs und Ergebnisse:
``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-02.3, REQ-02.4, REQ-02.5; AK-02.3 bis AK-02.7; UC-09;
NFR-01; ADR-01, ADR-02; Issue #73 (nachträgliche, vom
Projektverantwortlichen freigegebene Erweiterung)
Überarbeitet: 07.12.2026, Issue #75: Muster auf Hallenkarten und
Zeitfensterliste umgestellt; Testorakel unverändert.
Überarbeitet: 09.12.2026, Issue #75: Die Startdaten enthalten nur noch
die 30 realen Hallen (Entscheidung des Projektverantwortlichen).
TC-169 erwartet deshalb 30 statt 33 Hallen; TC-165 und TC-168 legen
die Demo-Hallen in ihrer Testdatenbank an, damit sie weiterhin
prüfen, dass Hallen ohne Postleitzahl ohne PLZ-Filter erscheinen.
Seit R75-09 erscheinen die exakten Demo-Hallen nicht mehr in der
Übersicht; TC-165 und TC-168 legen deshalb gleichartige Testhallen
ohne Postleitzahl an (gleiche IDs und Städte, andere Namen).
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #73. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
import statistics
import time
from datetime import date
from http import HTTPStatus
from pathlib import Path

import pytest
from demo_hallen import fuege_testhallen_ein
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import create_app
from hallenbuchung.repositories.datenbank import (
    initialisiere_datenbank,
    verbindung,
)
from hallenbuchung.repositories.sqlite_repository import (
    SqliteHalleRepository,
)
from hallenbuchung.routes import (
    MELDUNG_GEBUCHT,
    MELDUNG_KEINE_TREFFER,
    MELDUNG_STORNIERT,
    MELDUNG_UNGUELTIGE_PLZ,
)

TEST_SECRET_KEY = "nur-fuer-tests"
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
HEUTE = date(2026, 12, 10)
FENSTER_18_19 = 2

# Postleitzahlen aus den Startdaten (#71); die Anzahlen sind an
# schema.sql geprüft und werden im Test zusätzlich per SQL bestätigt.
PLZ_HEIDE = "25746"
PLZ_EIN_TREFFER = "25813"
PLZ_KIEL = "24118"
PLZ_RENDSBURG = "24768"
# Gültig aufgebaut, aber in den Startdaten nicht vorhanden.
PLZ_OHNE_TREFFER = "99999"
# Seit #75 regulär nur die 30 realen Hallen (vorher 33 mit Demo-Hallen).
ANZAHL_HALLEN = 30
# IDs der Testhallen ohne PLZ (TC-165, TC-168).
TESTHALLEN_IDS = {"1", "2", "3"}

# Synthetische Halle nur für die Testdatenbank (führende Null).
TESTHALLE_NULL = ("Testhalle Null", "Teststadt", "01067", "Testweg 1")

# Alter Hinweis für eine leere Liste ohne Postleitzahl (AT-02).
HINWEIS_NUR_STADT = "Keine Halle gefunden."

# NFR-01: höchstens 1 s je Anzeige, gemessen wie in TC-145.
NFR01_GRENZE_SEKUNDEN = 1.0
NFR01_MESSUNGEN = 20

CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
# Eine Hallenkarte der Übersicht (#75): Name, Stadt, PLZ, Adresse und
# Link zu den Zeitfenstern, in dieser Reihenfolge und ohne Lücken.
HALLENZEILE = re.compile(
    r'<h3 class="hallenkarte-name">([^<]*)</h3>\s*'
    r'<dl class="hallenkarte-daten">\s*'
    r"<div><dt>Stadt</dt><dd>([^<]*)</dd></div>\s*"
    r"<div><dt>PLZ</dt><dd>([^<]*)</dd></div>\s*"
    r"<div><dt>Adresse</dt><dd>([^<]*)</dd></div>\s*"
    r'</dl>\s*<a class="knopf knopf-voll"\s+'
    r'href="/hallen/(\d+)/zeitfenster"'
)
ZEITFENSTERZEILE = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"\s+'
    r'class="slot slot-\2">'
)
PLZ_FELDWERT = re.compile(r'<input id="plz"[^>]*value="([^"]*)"')


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


@pytest.fixture
def db_pfad(tmp_path: Path) -> str:
    """Lege eine neue, initialisierte Testdatenbank an."""
    pfad = str(tmp_path / "hallenbuchung.db")
    initialisiere_datenbank(pfad)
    return pfad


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


def _hallen_sql(db: str) -> list[tuple]:
    """Lies alle Hallen direkt per SQL (unabhängiges Orakel)."""
    with verbindung(db) as conn:
        zeilen = conn.execute(
            "SELECT id, name, stadt, plz, adresse FROM halle ORDER BY id"
        ).fetchall()
    return [tuple(zeile) for zeile in zeilen]


def _erwartete_zeilen(
    db: str, plz: str, stadt: str | None = None
) -> list[tuple]:
    """Erwartete Hallenkarten der Übersicht für einen Filter."""
    return [
        (name, s, p, adresse, str(hid))
        for hid, name, s, p, adresse in _hallen_sql(db)
        if p == plz and (stadt is None or s == stadt)
    ]


def _lege_testhalle_an(db: str) -> int:
    """Lege die synthetische Halle mit führender Null an."""
    with verbindung(db) as conn:
        cursor = conn.execute(
            "INSERT INTO halle (name, stadt, plz, adresse) "
            "VALUES (?, ?, ?, ?)",
            TESTHALLE_NULL,
        )
    return int(cursor.lastrowid)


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


def _folge(client: FlaskClient, antwort: TestResponse) -> str:
    """Folge einer 303-Weiterleitung per GET und liefere das HTML."""
    assert antwort.status_code == HTTPStatus.SEE_OTHER
    return client.get(antwort.headers["Location"]).get_data(as_text=True)


def _status(client: FlaskClient, halle_id: int) -> dict[int, str]:
    """Liefere den Belegungsstatus je Zeitfenster am Szenariotag."""
    antwort = client.get(
        f"/hallen/{halle_id}/zeitfenster?datum={HEUTE.isoformat()}"
    )
    assert antwort.status_code == HTTPStatus.OK
    html = antwort.get_data(as_text=True)
    return {int(n): s for n, s in ZEITFENSTERZEILE.findall(html)}


# --- Repository mit echter SQLite-Datenbank ---


def test_tc154_repository_exakte_postleitzahl(db_pfad: str) -> None:
    """TC-154 (REQ-02.3, AK-02.3): exakter PLZ-Filter im Repository.

    Erwartet: genau die Hallen mit dieser Postleitzahl laut SQL,
    aufsteigend nach ID; Demo-Hallen ohne PLZ (NULL) nie enthalten.
    """
    repository = SqliteHalleRepository(db_pfad)
    erwartet = [h[0] for h in _hallen_sql(db_pfad) if h[3] == PLZ_HEIDE]

    hallen = repository.liste(plz=PLZ_HEIDE)

    assert [halle.id for halle in hallen] == erwartet
    assert erwartet
    assert all(halle.plz == PLZ_HEIDE for halle in hallen)
    assert all(halle.plz is not None for halle in hallen)


@pytest.mark.parametrize(
    ("stadt", "plz", "treffer_erwartet"),
    [("Kiel", PLZ_KIEL, True), ("Heide", PLZ_RENDSBURG, False)],
)
def test_tc155_repository_stadt_und_plz(
    db_pfad: str, stadt: str, plz: str, treffer_erwartet: bool
) -> None:
    """TC-155 (REQ-02.3, AK-02.6): UND-Verknüpfung im Repository.

    Erwartet: nur Hallen, die Stadt und PLZ zugleich erfüllen; bei
    einer PLZ aus einer anderen Stadt eine leere Liste.
    """
    repository = SqliteHalleRepository(db_pfad)
    erwartet = [
        h[0] for h in _hallen_sql(db_pfad) if h[2] == stadt and h[3] == plz
    ]

    hallen = repository.liste(stadt, plz)

    assert [halle.id for halle in hallen] == erwartet
    assert bool(erwartet) is treffer_erwartet


def test_tc156_repository_fuehrende_null(db_pfad: str) -> None:
    """TC-156 (REQ-02.4, AK-02.3): führende Null bleibt erhalten.

    Vorbedingung: synthetische Halle mit PLZ 01067 nur in der
    Testdatenbank. Erwartet: Treffer mit PLZ als Text "01067"; die
    Suche nach "1067" (ohne Null) findet sie nicht.
    """
    halle_id = _lege_testhalle_an(db_pfad)
    repository = SqliteHalleRepository(db_pfad)

    hallen = repository.liste(plz=TESTHALLE_NULL[2])

    assert [(h.id, h.plz) for h in hallen] == [(halle_id, "01067")]
    assert repository.liste(plz="1067") == []


def test_tc157_repository_parameterbindung(db_pfad: str) -> None:
    """TC-157 (Entwurf §2.1, #73): Filterwerte als SQL-Parameter.

    Erwartet: Ein Text mit SQL-Syntax wird als Wert verglichen,
    liefert keine Halle und verändert die Tabelle nicht.
    """
    repository = SqliteHalleRepository(db_pfad)
    vorher = _hallen_sql(db_pfad)

    hallen = repository.liste("x' OR '1'='1", "' OR 1=1 --")

    assert hallen == []
    assert _hallen_sql(db_pfad) == vorher


# --- Hallenübersicht über den Flask-Testclient ---


def test_tc158_plz_suche_mehrere_treffer(app: Flask) -> None:
    """TC-158 (REQ-02.3, AK-02.3, AK-02.7): Suche nach 25746.

    Erwartet: Status 200; genau die Hallen mit dieser PLZ laut SQL
    in ID-Reihenfolge, keine Demo-Halle; Suchfeld behält den Wert;
    aktiver Filter und Link zum Zurücksetzen werden angezeigt.
    """
    antwort = app.test_client().get(f"/?plz={PLZ_HEIDE}")
    html = antwort.get_data(as_text=True)
    zeilen = HALLENZEILE.findall(html)

    assert antwort.status_code == HTTPStatus.OK
    assert zeilen == _erwartete_zeilen(app.config["DATENBANK"], PLZ_HEIDE)
    assert len(zeilen) > 1
    assert not TESTHALLEN_IDS & {zeile[4] for zeile in zeilen}
    assert PLZ_FELDWERT.findall(html) == [PLZ_HEIDE]
    assert f"Gefiltert nach Postleitzahl: {PLZ_HEIDE}" in html
    assert 'id="filter-zuruecksetzen"' in html


def test_tc159_plz_suche_ein_treffer(app: Flask) -> None:
    """TC-159 (REQ-02.3, AK-02.3): Postleitzahl mit genau einer Halle.

    Erwartet: Status 200 und genau die eine Halle laut SQL.
    """
    html = app.test_client().get(f"/?plz={PLZ_EIN_TREFFER}").get_data(
        as_text=True
    )
    erwartet = _erwartete_zeilen(app.config["DATENBANK"], PLZ_EIN_TREFFER)

    assert HALLENZEILE.findall(html) == erwartet
    assert len(erwartet) == 1


def test_tc160_gueltige_plz_ohne_treffer(app: Flask) -> None:
    """TC-160 (REQ-02.5, AK-02.5): gültige PLZ ohne passende Halle.

    Erwartet: Status 200, keine Hallenzeile, der Hinweis aus AK-02.5,
    kein Hinweis auf eine ungültige Eingabe.
    """
    antwort = app.test_client().get(f"/?plz={PLZ_OHNE_TREFFER}")
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.OK
    assert HALLENZEILE.findall(html) == []
    assert MELDUNG_KEINE_TREFFER in html
    assert MELDUNG_UNGUELTIGE_PLZ not in html


@pytest.mark.parametrize(
    "eingabe",
    [
        "2574",  # vier Ziffern (Grenzwert unterhalb)
        "257466",  # sechs Ziffern (Grenzwert oberhalb)
        "25a46",  # Buchstabe
        "25 746",  # Leerzeichen im Inneren
        "-2574",  # Vorzeichen
        "' OR 1=1 --",  # SQL-Syntax
        "\uff12\uff15\uff17\uff14\uff16",  # vollbreite Ziffern
    ],
)
def test_tc161_ungueltige_plz(app: Flask, eingabe: str) -> None:
    """TC-161 (REQ-02.4, AK-02.4): ungültige Eingabe in der Übersicht.

    Erwartet: Status 400 statt 500, der Hinweis aus AK-02.4, keine
    Hallenzeile, kein Hinweis auf leere Treffer, kein Traceback; die
    Eingabe bleibt im Suchfeld stehen.
    """
    antwort = app.test_client().get("/", query_string={"plz": eingabe})
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert MELDUNG_UNGUELTIGE_PLZ in html
    assert MELDUNG_KEINE_TREFFER not in html
    assert HALLENZEILE.findall(html) == []
    assert "Traceback" not in html
    assert len(PLZ_FELDWERT.findall(html)) == 1
    assert 'aria-invalid="true"' in html


def test_tc162_eingabe_wird_maskiert(app: Flask) -> None:
    """TC-162 (REQ-02.4, Entwurf §2.1): Eingabe sicher ausgegeben.

    Erwartet: Eine Eingabe mit HTML wird abgelehnt und nur
    maskiert in das Suchfeld zurückgeschrieben, nie als Markup.
    """
    eingabe = '"><script>alert(1)</script>'

    antwort = app.test_client().get("/", query_string={"plz": eingabe})
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.BAD_REQUEST
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;" in html


def test_tc163_fuehrende_null_in_der_uebersicht(app: Flask) -> None:
    """TC-163 (REQ-02.4, AK-02.3): PLZ mit führender Null suchen.

    Vorbedingung: synthetische Halle mit PLZ 01067 in der
    Testdatenbank. Erwartet: genau diese Halle mit "01067".
    """
    db = app.config["DATENBANK"]
    halle_id = _lege_testhalle_an(db)

    html = app.test_client().get("/?plz=01067").get_data(as_text=True)

    name, stadt, plz, adresse = TESTHALLE_NULL
    assert HALLENZEILE.findall(html) == [
        (name, stadt, plz, adresse, str(halle_id))
    ]


@pytest.mark.parametrize("eingabe", [f" {PLZ_HEIDE} ", f"\t{PLZ_HEIDE}\n"])
def test_tc164_randleerzeichen(app: Flask, eingabe: str) -> None:
    """TC-164 (REQ-02.4, AK-02.3): Randleerzeichen werden entfernt.

    Erwartet: dasselbe Ergebnis wie ohne Leerzeichen; das Suchfeld
    zeigt die bereinigte Postleitzahl.
    """
    client = app.test_client()
    html = client.get("/", query_string={"plz": eingabe}).get_data(
        as_text=True
    )

    assert HALLENZEILE.findall(html) == _erwartete_zeilen(
        app.config["DATENBANK"], PLZ_HEIDE
    )
    assert PLZ_FELDWERT.findall(html) == [PLZ_HEIDE]


@pytest.mark.parametrize("eingabe", ["", "   "])
def test_tc165_leeres_feld_ohne_filter(app: Flask, eingabe: str) -> None:
    """TC-165 (REQ-02.4, AK-02.3): leeres Feld bedeutet kein Filter.

    Erwartet: Status 200, alle Hallen einschließlich der Hallen ohne
    Postleitzahl, kein Hinweis und kein aktiver PLZ-Filter. Seit #75
    legt der Test drei Testhallen ohne PLZ selbst an (R75-09).
    """
    fuege_testhallen_ein(app.config["DATENBANK"])
    antwort = app.test_client().get("/", query_string={"plz": eingabe})
    html = antwort.get_data(as_text=True)
    zeilen = HALLENZEILE.findall(html)

    assert antwort.status_code == HTTPStatus.OK
    assert len(zeilen) == len(_hallen_sql(app.config["DATENBANK"]))
    assert len(zeilen) == ANZAHL_HALLEN + len(TESTHALLEN_IDS)
    assert TESTHALLEN_IDS.issubset(zeile[4] for zeile in zeilen)
    assert MELDUNG_UNGUELTIGE_PLZ not in html
    assert "Gefiltert nach Postleitzahl" not in html


def test_tc166_stadt_und_plz_mit_treffern(app: Flask) -> None:
    """TC-166 (REQ-02.3, AK-02.6): Stadt und passende PLZ.

    Erwartet: nur Hallen, die beide Bedingungen erfüllen; beide
    aktiven Filter werden angezeigt.
    """
    html = app.test_client().get(
        "/", query_string={"stadt": "Kiel", "plz": PLZ_KIEL}
    ).get_data(as_text=True)
    erwartet = _erwartete_zeilen(app.config["DATENBANK"], PLZ_KIEL, "Kiel")

    assert HALLENZEILE.findall(html) == erwartet
    assert erwartet
    assert "Gefiltert nach Stadt: Kiel" in html
    assert f"Gefiltert nach Postleitzahl: {PLZ_KIEL}" in html


def test_tc167_stadt_und_plz_ohne_treffer(app: Flask) -> None:
    """TC-167 (REQ-02.3, REQ-02.5, AK-02.6): widersprüchliche Filter.

    Erwartet: Stadt Heide mit einer Rendsburger PLZ ergibt keine
    Halle und den Hinweis aus AK-02.5 (Status 200).
    """
    antwort = app.test_client().get(
        "/", query_string={"stadt": "Heide", "plz": PLZ_RENDSBURG}
    )
    html = antwort.get_data(as_text=True)

    assert antwort.status_code == HTTPStatus.OK
    assert HALLENZEILE.findall(html) == []
    assert MELDUNG_KEINE_TREFFER in html


def test_tc168_stadtfilter_unveraendert(app: Flask) -> None:
    """TC-168 (REQ-02.2, AK-02.2, Regression #73): nur Stadtfilter.

    Erwartet: Ohne PLZ filtert die Übersicht wie bisher nach Stadt,
    Hallen der Stadt ohne Postleitzahl eingeschlossen; kein
    PLZ-Filter aktiv. Seit #75 legt der Test Testhallen ohne PLZ
    selbst an (R75-09).
    """
    db = app.config["DATENBANK"]
    fuege_testhallen_ein(db)
    html = app.test_client().get("/?stadt=Heide").get_data(as_text=True)
    erwartet = [str(h[0]) for h in _hallen_sql(db) if h[2] == "Heide"]

    assert [zeile[4] for zeile in HALLENZEILE.findall(html)] == erwartet
    assert "3" in erwartet
    assert "Gefiltert nach Postleitzahl" not in html
    assert HINWEIS_NUR_STADT not in html


def test_tc169_filter_zuruecksetzen(app: Flask) -> None:
    """TC-169 (REQ-02.3, AK-02.7): Zurücksetzen hebt beide Filter auf.

    Erwartet: Der Link führt zur ungefilterten Übersicht mit allen
    Hallen (seit #75 die 30 realen), leerem Suchfeld und ohne
    aktiven Filter.
    """
    client = app.test_client()
    gefiltert = client.get(
        "/", query_string={"stadt": "Kiel", "plz": PLZ_KIEL}
    ).get_data(as_text=True)
    link = re.search(
        r'<a id="filter-zuruecksetzen"\s+href="([^"]+)"', gefiltert
    )
    assert link is not None

    html = client.get(link.group(1)).get_data(as_text=True)

    assert len(HALLENZEILE.findall(html)) == ANZAHL_HALLEN
    assert PLZ_FELDWERT.findall(html) == [""]
    assert "Gefiltert nach" not in html
    assert 'id="filter-zuruecksetzen"' not in html


def test_tc170_buchen_und_stornieren_nach_suche(app: Flask) -> None:
    """TC-170 (REQ-03, REQ-04, REQ-05, #73): Ablauf nach der Suche.

    Erwartet: Der Link einer gefundenen Halle öffnet ihre
    Zeitfenster; Buchen und Stornieren funktionieren unverändert.
    """
    db = app.config["DATENBANK"]
    client = _angemeldeter_client(app)
    html = client.get(f"/?plz={PLZ_HEIDE}").get_data(as_text=True)
    halle_id = int(HALLENZEILE.findall(html)[0][4])
    assert set(_status(client, halle_id).values()) == {"frei"}

    gebucht = client.post(
        f"/hallen/{halle_id}/zeitfenster/{FENSTER_18_19}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": HEUTE.isoformat()},
    )
    assert MELDUNG_GEBUCHT in _folge(client, gebucht)
    assert _status(client, halle_id)[FENSTER_18_19] == "belegt"
    with verbindung(db) as conn:
        buchung_id = conn.execute("SELECT id FROM buchung").fetchone()[0]

    storniert = client.post(
        f"/buchungen/{buchung_id}/stornieren",
        data={"csrf_token": _csrf_token(client)},
    )

    assert MELDUNG_STORNIERT in _folge(client, storniert)
    assert _status(client, halle_id)[FENSTER_18_19] == "frei"


def test_tc171_nfr01_plz_suche(app: Flask) -> None:
    """TC-171 (NFR-01, QS-01, #73): Antwortzeit der PLZ-Suche.

    Gemessen wie in TC-145: vollständige Anfrage über den
    Flask-Testclient mit ``time.perf_counter``, ein Aufwärmabruf.
    Erwartet: jede der 20 Messungen höchstens 1 Sekunde.
    """
    client = app.test_client()
    url = f"/?stadt=Heide&plz={PLZ_HEIDE}"
    client.get(url)

    messwerte = []
    for _ in range(NFR01_MESSUNGEN):
        start = time.perf_counter()
        html = client.get(url).get_data(as_text=True)
        messwerte.append(time.perf_counter() - start)

    assert HALLENZEILE.findall(html)
    # Ausgabe der Einzelwerte für den Nachweis (pytest -s).
    print(
        "NFR-01 PLZ-Suche, Messwerte in ms:",
        [round(wert * 1000, 2) for wert in messwerte],
        f"Median {statistics.median(messwerte) * 1000:.2f} ms,",
        f"Maximum {max(messwerte) * 1000:.2f} ms",
    )
    assert max(messwerte) <= NFR01_GRENZE_SEKUNDEN
