"""Integrationstests zum Entfernen der fiktiven Demo-Hallen (Issue #75).

Der Projektverantwortliche hat entschieden, dass die Anwendung nur
noch die 30 realen Sporthallen anzeigt und zur simulierten Buchung
anbietet. Neue Datenbanken enthalten die drei Demo-Hallen nicht mehr;
in bestehenden Datenbanken entfernt ``initialisiere_datenbank`` sie,
soweit keine Buchung auf sie verweist. Eine gebuchte Demo-Halle
bleibt, damit keine Buchung verloren geht.

Jeder Test hat eine eigene temporäre SQLite-Datenbank (pytest
``tmp_path``). Routen laufen über den Flask-Testclient mit aktivem
CSRF-Schutz und festem Anwendungsdatum 10.12.2026. Die Orakel stammen
aus der Entscheidung zu #75, REQ-02 bis REQ-05 und den Startdaten;
erwartete Hallenlisten und Zahlen liest der Test per SQL, nicht aus
dem geprüften Code. Einen Bestand „wie vor #75“ (33 Hallen) erzeugt der
Test, indem er die Demo-Hallen in die Testdatenbank schreibt.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 09.12.2026
Bezug: REQ-01 bis REQ-05; AK-02.1, AK-02.2, AK-02.3, AK-02.7;
NFR-06; Entwurf §5.2; Issue #75
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Abschlusskorrekturauftrag zu #75. Prüfung
durch den Projektverantwortlichen steht aus.
"""

import re
from collections.abc import Callable
from datetime import date
from http import HTTPStatus
from pathlib import Path

import pytest
from demo_hallen import DEMO_HALLEN, fuege_demo_hallen_ein
from flask import Flask
from flask.testing import FlaskClient
from werkzeug.test import TestResponse

from hallenbuchung import create_app
from hallenbuchung.repositories.datenbank import (
    initialisiere_datenbank,
    verbindung,
)
from hallenbuchung.routes import (
    MELDUNG_GEBUCHT,
    MELDUNG_STORNIERT,
    MELDUNG_UNBEKANNTE_HALLE,
    MELDUNG_UNGUELTIGE_AUSWAHL,
)

TEST_SECRET_KEY = "nur-fuer-tests"
DEMO1 = ("demo1@example.test", "Demo1-Passwort!")
DEMO2 = ("demo2@example.test", "Demo2-Passwort!")
HEUTE = date(2026, 12, 10)
FENSTER_18_19 = 2

# Entscheidung zu #75: regulär genau die 30 realen Hallen aus #71
# mit den festen IDs 4 bis 33 in sechs Städten.
ANZAHL_REALE_HALLEN = 30
ERSTE_REALE_ID = 4
ANZAHL_STAEDTE = 6
DEMO_IDS = [halle[0] for halle in DEMO_HALLEN]
NORD, SUED, WEST = DEMO_IDS
# Erste reale Halle (Dreifeldhalle Altes Gymnasium, Flensburg).
REALE_HALLE = ERSTE_REALE_ID
PLZ_HEIDE = "25746"

HINWEIS = (
    "Diese Anwendung ist ein Studienprojekt. Verfügbarkeiten und "
    "Buchungen werden ausschließlich simuliert. Es besteht keine "
    "Kooperation mit den Hallenbetreibern."
)
CSRF_FELD = re.compile(r'name="csrf_token" value="([^"]+)"')
HALLENKARTE = re.compile(
    r'<li class="hallenkarte( hallenkarte-demo)?"\s+'
    r'data-halle-id="(\d+)">',
)
TREFFERZAHL = re.compile(
    r'<p id="trefferzahl" class="trefferzahl">(.*?)</p>', re.DOTALL
)
KENNZAHL = re.compile(r"<li><strong>(\d+)</strong> ([^<]+)</li>")
BUCHUNGSKARTE = re.compile(r'data-buchung-id="(\d+)"')
ZEITFENSTER = re.compile(
    r'<li data-nummer="(\d+)"\s+data-status="(frei|belegt)"'
)


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


def _neue_app(db_pfad: str) -> Flask:
    """Erzeuge die Anwendung; initialisiert dabei die Datenbank."""
    return create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": db_pfad,
            "HEUTE": _fester_tag,
        }
    )


@pytest.fixture
def db_pfad(tmp_path: Path) -> str:
    """Liefere den Pfad einer noch nicht angelegten Testdatenbank."""
    return str(tmp_path / "hallenbuchung.db")


@pytest.fixture
def app(db_pfad: str) -> Flask:
    """Erzeuge die Anwendung mit einer neuen regulären Datenbank."""
    return _neue_app(db_pfad)


def _bestand_vor_75(db_pfad: str) -> None:
    """Lege eine Datenbank im Zustand vor #75 an (33 Hallen).

    Die Initialisierung erzeugt die 30 realen Hallen; die drei
    Demo-Hallen schreibt der Test dazu, wie sie bis #75 aus den
    Startdaten entstanden.
    """
    initialisiere_datenbank(db_pfad)
    fuege_demo_hallen_ein(db_pfad)


def _abfrage(db: str, sql: str) -> list[tuple]:
    """Führe eine lesende Abfrage aus und liefere Tupel."""
    with verbindung(db) as conn:
        return [tuple(zeile) for zeile in conn.execute(sql).fetchall()]


def _hallen(db: str) -> list[tuple]:
    """Lies alle Hallen mit allen Spalten per SQL."""
    return _abfrage(
        db, "SELECT id, name, stadt, plz, adresse FROM halle ORDER BY id"
    )


def _buchungen(db: str) -> list[tuple]:
    """Lies alle Buchungen mit allen Spalten per SQL."""
    return _abfrage(
        db,
        "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer "
        "FROM buchung ORDER BY id",
    )


def _speichere_buchung(db: str, nutzer_id: int, halle_id: int) -> None:
    """Lege eine Buchung am Szenariotag als Vorbedingung an."""
    with verbindung(db) as conn:
        conn.execute(
            "INSERT INTO buchung (nutzer_id, halle_id, datum, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            (nutzer_id, halle_id, HEUTE.isoformat(), FENSTER_18_19),
        )


def _csrf_token(client: FlaskClient) -> str:
    """Lies ein gültiges, an die Session gebundenes CSRF-Token."""
    html = client.get("/anmelden").get_data(as_text=True)
    if "csrf_token" not in html:
        html = client.get("/").get_data(as_text=True)
    treffer = CSRF_FELD.search(html)
    assert treffer is not None
    return treffer.group(1)


def _angemeldet(app: Flask, konto: tuple[str, str]) -> FlaskClient:
    """Liefere einen über das Formular angemeldeten Client."""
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


def _buchen(client: FlaskClient, halle_id: int) -> TestResponse:
    """Sende einen gültigen Buchungsversuch für 18 bis 19 Uhr."""
    return client.post(
        f"/hallen/{halle_id}/zeitfenster/{FENSTER_18_19}/buchen",
        data={"csrf_token": _csrf_token(client), "datum": HEUTE.isoformat()},
    )


def _folge(client: FlaskClient, antwort: TestResponse) -> str:
    """Folge einer 303-Weiterleitung per GET und liefere das HTML."""
    assert antwort.status_code == HTTPStatus.SEE_OTHER
    return client.get(antwort.headers["Location"]).get_data(as_text=True)


def _ohne_umbrueche(html: str) -> str:
    """Fasse Zeilenumbrüche und Mehrfachleerzeichen zusammen."""
    return " ".join(html.split())


def _karten_ids(html: str) -> list[int]:
    """Liefere die Hallen-IDs der Karten in Anzeigereihenfolge."""
    return [int(halle_id) for _, halle_id in HALLENKARTE.findall(html)]


def _trefferzahl(html: str) -> str:
    """Liefere den Text der Trefferzahl ohne Mehrfachleerzeichen."""
    treffer = TREFFERZAHL.search(html)
    assert treffer is not None
    return " ".join(treffer.group(1).split())


# --- Startdaten und bestehende Datenbanken ---


def test_tc186_neue_datenbank_nur_reale_hallen(db_pfad: str) -> None:
    """TC-186 (#75, REQ-02.1): neue Datenbank ohne Demo-Hallen.

    Erwartet: genau 30 Hallen, alle mit Postleitzahl und Adresse,
    mit den festen IDs 4 bis 33; keine der IDs 1 bis 3 und kein
    Name einer Demo-Halle.
    """
    initialisiere_datenbank(db_pfad)
    hallen = _hallen(db_pfad)

    assert len(hallen) == ANZAHL_REALE_HALLEN
    assert [halle[0] for halle in hallen] == list(
        range(ERSTE_REALE_ID, ERSTE_REALE_ID + ANZAHL_REALE_HALLEN)
    )
    assert all(halle[3] and halle[4] for halle in hallen)
    demo_namen = {name for _, name, _ in DEMO_HALLEN}
    assert not demo_namen & {halle[1] for halle in hallen}


def test_tc187_bestehende_datenbank_ohne_buchungen(db_pfad: str) -> None:
    """TC-187 (#75, Entwurf §5.2): Bereinigung ohne Datenverlust.

    Vorbedingung: Datenbank wie vor #75 (33 Hallen), keine Buchung.
    Erwartet: Nach der Initialisierung fehlen genau die drei
    Demo-Hallen; die 30 realen Hallen sind in ID, Name, Stadt,
    Postleitzahl und Adresse unverändert, ebenso Nutzer und
    Zeitfenster.
    """
    _bestand_vor_75(db_pfad)
    hallen_vorher = _hallen(db_pfad)
    nutzer_vorher = _abfrage(db_pfad, "SELECT * FROM nutzer ORDER BY id")
    fenster_vorher = _abfrage(
        db_pfad, "SELECT * FROM zeitfenster ORDER BY nummer"
    )
    assert len(hallen_vorher) == len(DEMO_HALLEN) + ANZAHL_REALE_HALLEN

    initialisiere_datenbank(db_pfad)

    assert _hallen(db_pfad) == [
        halle for halle in hallen_vorher if halle[0] not in DEMO_IDS
    ]
    assert _abfrage(db_pfad, "SELECT * FROM nutzer ORDER BY id") == (
        nutzer_vorher
    )
    assert _abfrage(
        db_pfad, "SELECT * FROM zeitfenster ORDER BY nummer"
    ) == fenster_vorher


def test_tc188_gebuchte_demo_halle_bleibt_verwaltbar(db_pfad: str) -> None:
    """TC-188 (#75, REQ-05.1, REQ-05.2): bestehende Buchungen.

    Vorbedingung: Datenbank wie vor #75; demo1 hat eine Buchung in
    Demo-Halle Nord und eine in einer realen Halle.
    Erwartet: Beim Start bleiben beide Buchungen unverändert, Nord
    bleibt bestehen, Süd und West werden entfernt. „Meine Buchungen“
    zeigt beide Buchungen; die Buchung in Nord lässt sich
    stornieren. Bei der nächsten Initialisierung entfällt Nord.
    """
    _bestand_vor_75(db_pfad)
    _speichere_buchung(db_pfad, 1, NORD)
    _speichere_buchung(db_pfad, 1, REALE_HALLE)
    buchungen_vorher = _buchungen(db_pfad)

    app = _neue_app(db_pfad)

    assert _buchungen(db_pfad) == buchungen_vorher
    ids = [halle[0] for halle in _hallen(db_pfad)]
    assert NORD in ids
    assert SUED not in ids
    assert WEST not in ids
    client = _angemeldet(app, DEMO1)
    html = client.get("/buchungen").get_data(as_text=True)
    assert "Demo-Halle Nord (Flensburg)" in html
    buchung_nord = buchungen_vorher[0][0]
    assert BUCHUNGSKARTE.findall(html) == [
        str(buchung[0]) for buchung in buchungen_vorher
    ]

    html = _folge(
        client,
        client.post(
            f"/buchungen/{buchung_nord}/stornieren",
            data={"csrf_token": _csrf_token(client)},
        ),
    )

    assert MELDUNG_STORNIERT in html
    assert _buchungen(db_pfad) == buchungen_vorher[1:]
    initialisiere_datenbank(db_pfad)
    assert NORD not in [halle[0] for halle in _hallen(db_pfad)]
    assert _buchungen(db_pfad) == buchungen_vorher[1:]


def test_tc189_wiederholte_initialisierung(db_pfad: str) -> None:
    """TC-189 (#75, Entwurf §5.2): keine Duplikate, nichts verloren.

    Vorbedingung: Datenbank wie vor #75 mit einer Buchung in Nord.
    Erwartet: Nach drei Initialisierungen ist der Bestand derselbe
    wie nach der ersten: 30 reale Hallen und Nord, jede Halle
    einmal (ID sowie Name und Stadt), die Buchung unverändert.
    """
    _bestand_vor_75(db_pfad)
    _speichere_buchung(db_pfad, 1, NORD)
    buchungen_vorher = _buchungen(db_pfad)

    initialisiere_datenbank(db_pfad)
    nach_erster = _hallen(db_pfad)
    initialisiere_datenbank(db_pfad)
    initialisiere_datenbank(db_pfad)

    hallen = _hallen(db_pfad)
    assert hallen == nach_erster
    assert len(hallen) == ANZAHL_REALE_HALLEN + 1
    assert len({halle[0] for halle in hallen}) == len(hallen)
    assert len({(halle[1], halle[2]) for halle in hallen}) == len(hallen)
    assert _buchungen(db_pfad) == buchungen_vorher


@pytest.mark.parametrize(
    "veraendere",
    [
        lambda conn: conn.execute(
            "UPDATE halle SET name = 'Eigene Halle' WHERE id = 2"
        ),
        lambda conn: conn.execute(
            "UPDATE halle SET plz = '24937', adresse = 'Weg 1' WHERE id = 2"
        ),
        lambda conn: conn.execute("UPDATE halle SET id = 40 WHERE id = 2"),
    ],
    ids=["anderer-name", "mit-anschrift", "andere-id"],
)
def test_tc190_nur_exakte_demo_hallen_entfernt(
    db_pfad: str, veraendere: Callable
) -> None:
    """TC-190 (#75): keine andere Halle wird entfernt.

    Vorbedingung: Datenbank wie vor #75; der Eintrag von Demo-Halle
    Süd weicht in genau einem Merkmal ab (Name, Anschrift oder ID).
    Erwartet: Dieser Eintrag bleibt unverändert; Nord und West ohne
    Buchung werden entfernt.
    """
    _bestand_vor_75(db_pfad)
    with verbindung(db_pfad) as conn:
        veraendere(conn)
    erwartet = [
        halle for halle in _hallen(db_pfad) if halle[0] not in (NORD, WEST)
    ]
    assert len(erwartet) == ANZAHL_REALE_HALLEN + 1

    initialisiere_datenbank(db_pfad)

    assert _hallen(db_pfad) == erwartet


# --- Oberfläche und direkte HTTP-Anfragen ---


@pytest.mark.parametrize("halle_id", DEMO_IDS)
def test_tc191_demo_halle_nicht_buchbar(app: Flask, halle_id: int) -> None:
    """TC-191 (#75, REQ-04.1): direkte Anfragen an Demo-Hallen.

    Vorbedingung: reguläre Datenbank; demo1 angemeldet, gültiges
    CSRF-Token.
    Erwartet: Die Zeitfensteransicht antwortet mit 404 und „Diese
    Halle gibt es nicht.“; ein direkter Buchungsversuch erzeugt
    keine Buchung und den Hinweis auf eine ungültige Auswahl.
    """
    client = _angemeldet(app, DEMO1)
    db = app.config["DATENBANK"]

    ansicht = client.get(
        f"/hallen/{halle_id}/zeitfenster?datum={HEUTE.isoformat()}"
    )
    html = _folge(client, _buchen(client, halle_id))

    assert ansicht.status_code == HTTPStatus.NOT_FOUND
    assert MELDUNG_UNBEKANNTE_HALLE in ansicht.get_data(as_text=True)
    assert MELDUNG_UNGUELTIGE_AUSWAHL in html
    assert MELDUNG_GEBUCHT not in html
    assert _buchungen(db) == []


def test_tc192_uebersicht_mit_dreissig_hallen(app: Flask) -> None:
    """TC-192 (#75, REQ-02.1 bis REQ-02.3, AK-02.7): Übersicht.

    Vorbedingung: reguläre Datenbank.
    Erwartet:
    - genau die 30 Hallen der Datenbank als Karten, ohne
      Demo-Kennzeichnung;
    - Trefferzahl „30 Sporthallen gefunden“;
    - Kennzahlen 30 reale Sporthallen und 6 Städte;
    - Studienprojekt-Hinweis sichtbar;
    - Stadt- und PLZ-Filter liefern genau die Hallen laut SQL;
    - „Filter zurücksetzen“ führt wieder zu allen 30 Hallen.
    """
    db = app.config["DATENBANK"]
    client = app.test_client()
    alle = [halle[0] for halle in _hallen(db)]
    flensburg = [halle[0] for halle in _hallen(db) if halle[2] == "Flensburg"]
    heide_plz = [halle[0] for halle in _hallen(db) if halle[3] == PLZ_HEIDE]

    html = client.get("/").get_data(as_text=True)

    assert _karten_ids(html) == alle
    assert len(alle) == ANZAHL_REALE_HALLEN
    assert "hallenkarte-demo" not in html
    assert "Demo-Halle" not in html
    assert _trefferzahl(html) == f"{ANZAHL_REALE_HALLEN} Sporthallen gefunden"
    assert KENNZAHL.findall(html) == [
        (str(ANZAHL_REALE_HALLEN), "reale Sporthallen"),
        (str(ANZAHL_STAEDTE), "Städte"),
    ]
    assert HINWEIS in _ohne_umbrueche(html)

    gefiltert = client.get("/?stadt=Flensburg").get_data(as_text=True)
    assert _karten_ids(gefiltert) == flensburg
    assert _trefferzahl(gefiltert) == f"{len(flensburg)} Sporthallen gefunden"
    plz = client.get(f"/?plz={PLZ_HEIDE}").get_data(as_text=True)
    assert _karten_ids(plz) == heide_plz
    link = re.search(r'<a id="filter-zuruecksetzen"\s+href="([^"]+)"', plz)
    assert link is not None
    zurueck = client.get(link.group(1)).get_data(as_text=True)
    assert _karten_ids(zurueck) == alle


def test_tc193_ablauf_mit_realer_halle(app: Flask) -> None:
    """TC-193 (#75, REQ-01 bis REQ-05): Ablauf ohne Demo-Hallen.

    Vorbedingung: reguläre Datenbank.
    Erwartet: Beide Demo-Konten melden sich an. demo1 sieht die
    Zeitfenster einer realen Halle, bucht 18 bis 19 Uhr, sieht die
    Buchung unter „Meine Buchungen“ und storniert sie. demo2 sieht
    die Buchung von demo1 nicht. Der Hinweis steht auf jeder Seite.
    """
    db = app.config["DATENBANK"]
    demo1 = _angemeldet(app, DEMO1)
    demo2 = _angemeldet(app, DEMO2)
    pfad = f"/hallen/{REALE_HALLE}/zeitfenster?datum={HEUTE.isoformat()}"

    ansicht = demo1.get(pfad).get_data(as_text=True)
    gebucht = _folge(demo1, _buchen(demo1, REALE_HALLE))
    eigene = demo1.get("/buchungen").get_data(as_text=True)
    fremde = demo2.get("/buchungen").get_data(as_text=True)

    assert all(status == "frei" for _, status in ZEITFENSTER.findall(ansicht))
    assert MELDUNG_GEBUCHT in gebucht
    assert (str(FENSTER_18_19), "belegt") in ZEITFENSTER.findall(gebucht)
    buchung_ids = BUCHUNGSKARTE.findall(eigene)
    assert len(buchung_ids) == 1
    assert BUCHUNGSKARTE.findall(fremde) == []
    for html in (ansicht, gebucht, eigene, fremde):
        assert HINWEIS in _ohne_umbrueche(html)

    storniert = _folge(
        demo1,
        demo1.post(
            f"/buchungen/{buchung_ids[0]}/stornieren",
            data={"csrf_token": _csrf_token(demo1)},
        ),
    )

    assert MELDUNG_STORNIERT in storniert
    assert _buchungen(db) == []
