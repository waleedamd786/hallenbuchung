"""Integrationstests der realen Hallenstandorte (Issue #71).

Prüft die 30 realen Sporthallen in den Startdaten, die Aktualisierung
bestehender Datenbanken, die Anzeige in der Hallenübersicht sowie
Zeitfenster, Buchen und Stornieren für eine reale Halle. Jeder Test
nutzt eine eigene temporäre SQLite-Datenbank (pytest ``tmp_path``).

Die Testorakel stammen aus dem Auftrag zu #71 (30 reale Hallen,
Postleitzahl als fünfstellige Zeichenkette, keine Duplikate,
Bestandsschutz für Daten und Buchungen, Hinweis auf das
Studienprojekt), der dokumentierten Verteilung in
``docs/requirements/hallendaten-quellen.md`` und REQ-02 bis REQ-05.
Einzelne Hallen werden nicht fest im Test genannt: Die erwarteten
Namen und Adressen liest der Test unabhängig vom geprüften Code per
SQL aus der Datenbank. So bleiben die Tests stabil, falls ein
Hallenname später nach einer neuen Quellenprüfung korrigiert wird.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-02.1, REQ-02.2, REQ-03, REQ-04, REQ-05; NFR-06; ADR-01,
ADR-02; Entwurf §5; Issue #71 (nachträgliche, vom
Projektverantwortlichen freigegebene Erweiterung)
Überarbeitet: 07.12.2026, Issue #75: Muster auf Hallenkarten und
Zeitfensterliste umgestellt; Hinweis im Wortlaut von #75, die realen
Standorte prüft TC-144 zusätzlich im Fußbereich.
Überarbeitet: 09.12.2026, Issue #75: Die Startdaten enthalten nur noch
die 30 realen Hallen; die Initialisierung entfernt Demo-Hallen ohne
Buchung (Entscheidung des Projektverantwortlichen). TC-130, TC-135
und TC-145 erwarten deshalb 30 statt 33 Hallen; TC-136, TC-138 und
TC-140 legen die Demo-Hallen als Vorbedingung selbst an und prüfen
zusätzlich, dass eine gebuchte Demo-Halle erhalten bleibt.
Überarbeitet: 09.12.2026, Issue #75 (R75-09, R75-11): Ehemalige
Demo-Hallen erscheinen nicht mehr in der Übersicht; TC-140 prüft die
Kennzeichnung von Hallen ohne Anschrift deshalb mit gleichartigen
Testhallen. TC-144 prüft den einheitlichen Hinweis aus R75-11.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #71. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
import sqlite3
import statistics
import time
from collections import Counter
from datetime import date
from http import HTTPStatus
from pathlib import Path

import pytest
from demo_hallen import fuege_demo_hallen_ein, fuege_testhallen_ein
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
from hallenbuchung.routes import MELDUNG_GEBUCHT, MELDUNG_STORNIERT

TEST_SECRET_KEY = "nur-fuer-tests"
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
NUTZER_A = 1

# Vorgabe aus #71 und dokumentierte Verteilung der geprüften Hallen
# (hallendaten-quellen.md, Abschnitt Verteilung).
ANZAHL_REALE_HALLEN = 30
VERTEILUNG = {
    "Flensburg": 3,
    "Heide": 5,
    "Husum": 1,
    "Kiel": 6,
    "Neumünster": 8,
    "Rendsburg": 7,
}
# Städte, die vor #71 keine Halle hatten (Demo-Hallen nur in
# Flensburg und Heide).
NEUE_STAEDTE = ["Husum", "Kiel", "Neumünster", "Rendsburg"]

# Fiktive Demo-Hallen aus Entwurf §5.2 (ohne Anschrift).
DEMO_HALLEN = [
    (1, "Demo-Halle Nord", "Flensburg", None, None),
    (2, "Demo-Halle Süd", "Flensburg", None, None),
    (3, "Demo-Halle West", "Heide", None, None),
]

# Postleitzahlen in Schleswig-Holstein beginnen mit 2 (Leitzone 2).
PLZ_MUSTER = re.compile(r"2\d{4}")
HAUSNUMMER = re.compile(r"\d")

# Einheitlicher Wortlaut seit R75-11 (Vorgabe des
# Projektverantwortlichen, 09.12.2026) in Hinweisleiste und
# Fußbereich; er nennt auch, dass die Hallen real sind (#71).
HINWEIS = (
    "Diese Anwendung ist ein Studienprojekt. Die in der "
    "Hallenübersicht angezeigten Sporthallen existieren "
    "tatsächlich. Verfügbarkeiten und Buchungen werden "
    "ausschließlich simuliert. Es besteht keine Kooperation "
    "mit den Hallenbetreibern."
)
# Bis R75-11 im Fußbereich; mit nur realen Hallen nicht mehr nötig.
SATZ_FIKTIVE_HALLEN = "ausgenommen die als fiktiv gekennzeichneten"

HEUTE = date(2026, 12, 10)
FENSTER_18_19 = 2

# NFR-01: höchstens 1 s je Anzeige, gemessen wie in TC-85.
NFR01_GRENZE_SEKUNDEN = 1.0
NFR01_MESSUNGEN = 20
ANZAHL_ZEITFENSTER = 5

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
GEWAEHLTE_OPTION = re.compile(r'<option value="([^"]*)" selected>')

# Platzhalter der Übersicht für Demo-Hallen ohne PLZ (Halbgeviert-
# strich); als Escape geschrieben, weil er einem Minus gleicht.
OHNE_PLZ = "\u2013"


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


def _reale_hallen_sql(db: str) -> list[tuple]:
    """Lies nur die realen Hallen (mit Postleitzahl) per SQL."""
    return [halle for halle in _hallen_sql(db) if halle[3] is not None]


def _buchungen_sql(db: str) -> list[tuple]:
    """Lies alle Buchungen direkt per SQL."""
    with verbindung(db) as conn:
        zeilen = conn.execute(
            "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer "
            "FROM buchung ORDER BY id"
        ).fetchall()
    return [tuple(zeile) for zeile in zeilen]


def _spalten(db: str) -> list[str]:
    """Liefere die Spaltennamen der Tabelle halle."""
    with verbindung(db) as conn:
        return [z["name"] for z in conn.execute("PRAGMA table_info(halle)")]


def _speichere_buchung(db: str, halle_id: int, nummer: int) -> None:
    """Lege eine Buchung als Vorbedingung direkt an."""
    with verbindung(db) as conn:
        conn.execute(
            "INSERT INTO buchung (nutzer_id, halle_id, datum, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            (NUTZER_A, halle_id, HEUTE.isoformat(), nummer),
        )


def _setze_auf_stand_vor_71(db: str) -> None:
    """Versetze eine Datenbank in den Zustand vor Issue #71.

    Entfernt die realen Hallen, den Index und die Spalten ``plz`` und
    ``adresse``. Danach entspricht die Tabelle halle dem Schema bis
    Commit f1a2892 (id, name, stadt; nur die Demo-Hallen). Seit #75
    legt die Funktion die Demo-Hallen selbst an, weil die Startdaten
    sie nicht mehr enthalten.
    """
    fuege_demo_hallen_ein(db)
    with verbindung(db) as conn:
        conn.execute("DELETE FROM halle WHERE plz IS NOT NULL")
        conn.execute("DROP INDEX halle_name_stadt")
        conn.execute("ALTER TABLE halle DROP COLUMN plz")
        conn.execute("ALTER TABLE halle DROP COLUMN adresse")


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


# --- Startdaten und Datenbank ---


def test_tc130_dreissig_reale_hallen(db_pfad: str) -> None:
    """TC-130 (#71, #75): genau die 30 realen Hallen.

    Erwartet: genau 30 Hallen mit Anschrift und den festen IDs 4 bis
    33 in der dokumentierten Verteilung auf sechs Städte. Seit #75
    gibt es daneben keine Demo-Halle mehr; die IDs 1 bis 3 bleiben
    frei.
    """
    hallen = _hallen_sql(db_pfad)
    reale = _reale_hallen_sql(db_pfad)

    assert len(reale) == ANZAHL_REALE_HALLEN
    # Feste IDs direkt hinter den früheren Demo-Hallen (Entwurf
    # §5.2): Sie halten die Zuordnung von Buchungen über jede
    # erneute Initialisierung stabil.
    assert [halle[0] for halle in reale] == list(
        range(len(DEMO_HALLEN) + 1, len(DEMO_HALLEN) + len(reale) + 1)
    )
    assert Counter(halle[2] for halle in reale) == Counter(VERTEILUNG)
    assert hallen == reale


def test_tc131_eindeutige_halleneintraege(db_pfad: str) -> None:
    """TC-131 (#71): keine Halle doppelt.

    Erwartet: IDs und die Kombination aus Name und Stadt sind
    eindeutig; die Datenbank weist eine zweite Halle mit gleichem
    Namen in derselben Stadt unter neuer ID ab.
    """
    hallen = _hallen_sql(db_pfad)
    name, stadt = hallen[-1][1], hallen[-1][2]

    assert len({halle[0] for halle in hallen}) == len(hallen)
    assert len({(h[1], h[2]) for h in hallen}) == len(hallen)
    with pytest.raises(sqlite3.IntegrityError), verbindung(db_pfad) as c:
        c.execute(
            "INSERT INTO halle (name, stadt) VALUES (?, ?)", (name, stadt)
        )


def test_tc132_vollstaendige_adressdaten(db_pfad: str) -> None:
    """TC-132 (#71, REQ-02.1): jede reale Halle hat eine Anschrift.

    Erwartet: Name, Stadt, Postleitzahl und Adresse sind nicht leer,
    die Adresse enthält eine Hausnummer, und das Repository liefert
    dieselben Werte wie die direkte Abfrage.
    """
    reale = _reale_hallen_sql(db_pfad)
    geladen = {
        halle.id: halle for halle in SqliteHalleRepository(db_pfad).liste()
    }

    for halle_id, name, stadt, plz, adresse in reale:
        assert name.strip()
        assert stadt.strip()
        assert plz
        assert adresse.strip()
        assert HAUSNUMMER.search(adresse), adresse
        halle = geladen[halle_id]
        assert (halle.name, halle.stadt, halle.plz, halle.adresse) == (
            name, stadt, plz, adresse
        )


def test_tc133_gueltige_postleitzahlen(db_pfad: str) -> None:
    """TC-133 (#71): Postleitzahlen fünfstellig und als Text.

    Erwartet: Jede Postleitzahl ist eine Zeichenkette aus genau fünf
    Ziffern der Leitzone 2 (Schleswig-Holstein); die Demo-Hallen
    haben keine.
    """
    for halle in SqliteHalleRepository(db_pfad).liste():
        if halle.id <= len(DEMO_HALLEN):
            assert halle.plz is None
            continue
        assert isinstance(halle.plz, str)
        assert PLZ_MUSTER.fullmatch(halle.plz), halle.plz


@pytest.mark.parametrize(
    "plz",
    ["2476", "247680", "24a68", " 2476", "24768 ", ""],
    ids=["vier", "sechs", "buchstabe", "leerz-vorn", "leerz-hinten", "leer"],
)
def test_tc134_ungueltige_postleitzahl_abgewiesen(
    db_pfad: str, plz: str
) -> None:
    """TC-134 (#71, Entwurf §5.1): Datenbankregel für die PLZ.

    Je Fall genau eine ungültige Klasse (Länge vier oder sechs,
    Nicht-Ziffer, Leerzeichen, leer). Erwartet: Die Datenbank weist
    den Wert ab; die Halle bleibt unverändert.
    """
    vorher = _hallen_sql(db_pfad)
    halle_id = _reale_hallen_sql(db_pfad)[0][0]

    with pytest.raises(sqlite3.IntegrityError), verbindung(db_pfad) as c:
        c.execute("UPDATE halle SET plz = ? WHERE id = ?", (plz, halle_id))
    assert _hallen_sql(db_pfad) == vorher


def test_tc135_neue_datenbank_initialisiert(tmp_path: Path) -> None:
    """TC-135 (#71): eine neue Datenbank hat das erweiterte Schema.

    Erwartet: Datei und Elternordner entstehen; die Tabelle halle hat
    die Spalten id, name, stadt, plz, adresse und den eindeutigen
    Index auf Name und Stadt; seit #75 genau die 30 realen Hallen.
    """
    pfad = str(tmp_path / "neu" / "hallenbuchung.db")

    initialisiere_datenbank(pfad)

    assert _spalten(pfad) == ["id", "name", "stadt", "plz", "adresse"]
    with verbindung(pfad) as conn:
        index = conn.execute(
            "SELECT \"unique\" FROM pragma_index_list('halle') "
            "WHERE name = 'halle_name_stadt'"
        ).fetchone()
    assert index is not None
    assert index[0] == 1
    assert _hallen_sql(pfad) == _reale_hallen_sql(pfad)
    assert len(_hallen_sql(pfad)) == ANZAHL_REALE_HALLEN


def test_tc136_bestehende_datenbank_aktualisiert(db_pfad: str) -> None:
    """TC-136 (#71): Datenbank von vor #71 wird sicher ergänzt.

    Vorbedingung: Schema und Daten wie vor #71 (nur Demo-Hallen,
    ohne plz/adresse), eine bestehende Buchung in Demo-Halle Nord.
    Erwartet: Spalten und Index werden ergänzt, die 30 realen Hallen
    kommen hinzu, die Buchung und ihre Demo-Halle bleiben
    unverändert, und die PLZ-Regel gilt auch in der aktualisierten
    Datenbank. Seit #75 entfallen die beiden ungebuchten Demo-Hallen.
    """
    _setze_auf_stand_vor_71(db_pfad)
    _speichere_buchung(db_pfad, DEMO_HALLEN[0][0], FENSTER_18_19)
    buchungen_vorher = _buchungen_sql(db_pfad)
    assert _spalten(db_pfad) == ["id", "name", "stadt"]

    initialisiere_datenbank(db_pfad)

    assert _spalten(db_pfad) == ["id", "name", "stadt", "plz", "adresse"]
    assert _hallen_sql(db_pfad) == [
        DEMO_HALLEN[0], *_reale_hallen_sql(db_pfad)
    ]
    assert len(_reale_hallen_sql(db_pfad)) == ANZAHL_REALE_HALLEN
    assert _buchungen_sql(db_pfad) == buchungen_vorher
    # Die Regeln aus HALLE_NEUE_SPALTEN müssen denen in schema.sql
    # entsprechen; beide gelten auch nach der Aktualisierung.
    with pytest.raises(sqlite3.IntegrityError), verbindung(db_pfad) as c:
        c.execute("UPDATE halle SET plz = '123' WHERE id = 1")
    with pytest.raises(sqlite3.IntegrityError), verbindung(db_pfad) as c:
        c.execute("UPDATE halle SET adresse = '  ' WHERE id = 1")


def test_tc137_wiederholte_initialisierung_ohne_duplikate(
    db_pfad: str,
) -> None:
    """TC-137 (#71, Entwurf §5.2): mehrfache Initialisierung.

    Erwartet: Nach zwei weiteren Initialisierungen sind Hallen,
    Zeitfenster und Nutzer unverändert; keine Halle ist doppelt.
    """
    with verbindung(db_pfad) as conn:
        zaehle = "SELECT (SELECT count(*) FROM zeitfenster), "
        zaehle += "(SELECT count(*) FROM nutzer)"
        vorher = tuple(conn.execute(zaehle).fetchone())
    hallen_vorher = _hallen_sql(db_pfad)

    initialisiere_datenbank(db_pfad)
    initialisiere_datenbank(db_pfad)

    assert _hallen_sql(db_pfad) == hallen_vorher
    with verbindung(db_pfad) as conn:
        assert tuple(conn.execute(zaehle).fetchone()) == vorher


def test_tc138_buchungen_bleiben_erhalten(db_pfad: str) -> None:
    """TC-138 (#71): Bestandsschutz für Buchungen beider Hallenarten.

    Vorbedingung: je eine Buchung in einer Demo-Halle und in einer
    realen Halle (Demo-Hallen seit #75 vom Test angelegt).
    Erwartet: Nach erneuter Initialisierung sind beide Buchungen mit
    allen Werten unverändert; die gebuchte Demo-Halle bleibt.
    """
    fuege_demo_hallen_ein(db_pfad)
    _speichere_buchung(db_pfad, DEMO_HALLEN[0][0], FENSTER_18_19)
    _speichere_buchung(
        db_pfad, _reale_hallen_sql(db_pfad)[0][0], FENSTER_18_19
    )
    vorher = _buchungen_sql(db_pfad)
    assert len(vorher) == len(["Demo-Halle", "reale Halle"])

    initialisiere_datenbank(db_pfad)

    assert _buchungen_sql(db_pfad) == vorher
    assert _hallen_sql(db_pfad)[0] == DEMO_HALLEN[0]


# --- Anzeige, Filter, Zeitfenster, Buchen und Stornieren ---


@pytest.mark.parametrize("stadt", NEUE_STAEDTE)
def test_tc139_stadtfilter_neue_staedte(app: Flask, stadt: str) -> None:
    """TC-139 (REQ-02.2, AK-02.2, #71): Filter für neue Städte.

    Erwartet: Die Stadt ist im Auswahlfeld wählbar; gefiltert
    erscheinen genau die Hallen dieser Stadt aus der Datenbank, mit
    Postleitzahl und Adresse.
    """
    client = app.test_client()
    erwartet = [
        (name, s, plz, adresse, str(hid))
        for hid, name, s, plz, adresse in _hallen_sql(
            app.config["DATENBANK"]
        )
        if s == stadt
    ]

    html = client.get(f"/?stadt={stadt}").get_data(as_text=True)

    assert f'<option value="{stadt}"' in client.get("/").get_data(
        as_text=True
    )
    assert HALLENZEILE.findall(html) == erwartet
    assert len(erwartet) == VERTEILUNG[stadt]
    assert GEWAEHLTE_OPTION.findall(html) == [stadt]


def test_tc140_uebersicht_mit_anschrift(app: Flask) -> None:
    """TC-140 (REQ-02.1, AK-02.1, #71): Übersicht aller Hallen.

    Erwartet: Jede Halle erscheint einmal mit Name, Stadt, PLZ,
    Adresse und Link zu ihren Zeitfenstern; Demo-Hallen sind als
    fiktiv ohne Anschrift gekennzeichnet; die Auswahl bietet alle
    sechs Städte an. Seit R75-09 erscheinen ehemalige Demo-Hallen
    nicht mehr in der Übersicht; der Test legt deshalb gleichartige
    Testhallen ohne Anschrift an, um deren Kennzeichnung zu prüfen.
    """
    fuege_testhallen_ein(app.config["DATENBANK"])
    html = app.test_client().get("/").get_data(as_text=True)
    hallen = _hallen_sql(app.config["DATENBANK"])
    erwartet = [
        (
            name,
            stadt,
            plz or OHNE_PLZ,
            adresse or "fiktive Demo-Halle ohne Anschrift",
            str(hid),
        )
        for hid, name, stadt, plz, adresse in hallen
    ]

    assert HALLENZEILE.findall(html) == erwartet
    for stadt in VERTEILUNG:
        assert f'<option value="{stadt}"' in html


def test_tc141_zeitfenster_neuer_hallen(app: Flask) -> None:
    """TC-141 (REQ-03.1, ADR-03, #71): Zeitfenster jeder realen Halle.

    Erwartet: Für jede reale Halle zeigt die Zeitfensteransicht die
    fünf Zeitfenster aus den Startdaten, alle frei.
    """
    client = app.test_client()

    for halle in _reale_hallen_sql(app.config["DATENBANK"]):
        status = _status(client, halle[0])
        assert list(status) == list(range(1, ANZAHL_ZEITFENSTER + 1))
        assert set(status.values()) == {"frei"}


def test_tc142_reale_halle_buchen(app: Flask) -> None:
    """TC-142 (REQ-04.1, AK-04.1, #71): reale Halle buchen.

    Erwartet: Bestätigung, eine Buchung in der Datenbank mit Nutzer,
    Halle, Tag und Zeitfenster; das Zeitfenster ist danach belegt.
    """
    db = app.config["DATENBANK"]
    halle_id = _reale_hallen_sql(db)[-1][0]
    client = _angemeldeter_client(app)

    antwort = client.post(
        f"/hallen/{halle_id}/zeitfenster/{FENSTER_18_19}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": HEUTE.isoformat()},
    )

    assert MELDUNG_GEBUCHT in _folge(client, antwort)
    assert [b[1:] for b in _buchungen_sql(db)] == [
        (HEUTE.isoformat(), NUTZER_A, halle_id, FENSTER_18_19)
    ]
    assert _status(client, halle_id)[FENSTER_18_19] == "belegt"


def test_tc143_reale_halle_stornieren(app: Flask) -> None:
    """TC-143 (REQ-05.1, REQ-05.2, AK-05.2, #71): Buchung stornieren.

    Vorbedingung: Buchung einer realen Halle über das Formular.
    Erwartet: „Meine Buchungen“ zeigt die Halle mit Stadt; nach dem
    Stornieren ist die Buchung entfernt und das Zeitfenster frei.
    """
    db = app.config["DATENBANK"]
    halle_id, name, stadt, _, _ = _reale_hallen_sql(db)[-1]
    client = _angemeldeter_client(app)
    client.post(
        f"/hallen/{halle_id}/zeitfenster/{FENSTER_18_19}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": HEUTE.isoformat()},
    )
    buchung_id = _buchungen_sql(db)[0][0]
    uebersicht = client.get("/buchungen").get_data(as_text=True)

    antwort = client.post(
        f"/buchungen/{buchung_id}/stornieren",
        data={"csrf_token": _csrf_token(client)},
    )

    assert f"{name} ({stadt})" in uebersicht
    assert MELDUNG_STORNIERT in _folge(client, antwort)
    assert _buchungen_sql(db) == []
    assert _status(client, halle_id)[FENSTER_18_19] == "frei"


def test_tc144_hinweis_studienprojekt(app: Flask) -> None:
    """TC-144 (#71): Hinweis auf Studienprojekt auf jeder Seite.

    Erwartet: Startseite, Anmeldung, Zeitfensteransicht und „Meine
    Buchungen“ nennen das Studienprojekt, die realen Hallen und die
    simulierten Buchungen und schließen eine Kooperation mit den
    Betreibern aus; seit R75-11 im einheitlichen Wortlaut ohne den
    Satz zu fiktiven Hallen.
    """
    halle_id = _reale_hallen_sql(app.config["DATENBANK"])[0][0]
    gast = app.test_client()
    client = _angemeldeter_client(app)
    seiten = [
        gast.get("/"),
        gast.get("/anmelden"),
        gast.get(f"/hallen/{halle_id}/zeitfenster"),
        client.get("/buchungen"),
    ]

    for seite in seiten:
        html = " ".join(seite.get_data(as_text=True).split())
        assert seite.status_code == HTTPStatus.OK
        assert HINWEIS in html
        assert SATZ_FIKTIVE_HALLEN not in html


def test_tc145_nfr01_uebersicht_mit_allen_hallen(app: Flask) -> None:
    """TC-145 (NFR-01, QS-01, #71): Antwortzeit der Übersicht.

    Vorbedingung: alle Hallen der Startdaten (seit #75 die 30
    realen). Gemessen wird die
    vollständige Anfrage der ungefilterten Übersicht über den
    Flask-Testclient mit ``time.perf_counter``; ein erster Abruf
    wärmt Caches auf und zählt nicht. Erwartet: jede der 20
    Messungen höchstens 1 Sekunde, alle Hallen angezeigt.
    """
    client = app.test_client()
    client.get("/")

    messwerte = []
    for _ in range(NFR01_MESSUNGEN):
        start = time.perf_counter()
        html = client.get("/").get_data(as_text=True)
        messwerte.append(time.perf_counter() - start)

    assert len(HALLENZEILE.findall(html)) == ANZAHL_REALE_HALLEN
    # Ausgabe der Einzelwerte für den Nachweis (pytest -s).
    print(
        "NFR-01 Übersicht, Messwerte in ms:",
        [round(wert * 1000, 2) for wert in messwerte],
        f"Median {statistics.median(messwerte) * 1000:.2f} ms,",
        f"Maximum {max(messwerte) * 1000:.2f} ms",
    )
    assert max(messwerte) <= NFR01_GRENZE_SEKUNDEN
