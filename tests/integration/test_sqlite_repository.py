"""Integrationstests der SQLite-Datenzugriffsschicht.

Jeder Test arbeitet mit einer eigenen temporären SQLite-Datenbank
(pytest ``tmp_path``); die Anwendungsdatenbank wird nie berührt.
Die erwarteten Ergebnisse (Testorakel) stammen aus den
Akzeptanzkriterien (04-1), dem Detailentwurf §5 und ADR-02/ADR-03,
nicht aus dem beobachteten Verhalten des Codes. Testfall-IDs und
Ergebnisse sind in ``docs/testing/testfaelle.md`` dokumentiert.

ID-Vergabe: TC-20 und TC-21 stammen aus dem Gesamtplan; TC-22
(Flask-Testclient) und TC-01 bis TC-10 (Service-Unit-Tests) stehen
in eigenen Testdateien (#29, #30). Zusätzliche Repository-Tests sind
fortlaufend ab TC-23 nummeriert.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Testfall-IDs, neue Testfälle nach Review)
Überarbeitet: 07.12.2026, Issue #30: Hinweis zur ID-Vergabe
aktualisiert (nur Kommentar)
Überarbeitet: 07.12.2026, Issue #71: TC-29/TC-30 auf einer
Testdatenbank nur mit den Demo-Hallen; TC-43 vergleicht mit dem
Bestand vor der erneuten Initialisierung (Orakel nicht abgeschwächt)
Überarbeitet: 10.12.2026, Issue #35: TC-205 (Zurückrollen einer
Transaktion bei Fehlern) und TC-206 (bisher ungeprüfte
Datenbankregeln), Lücken aus der Mutationsprobe I37 bis I39
Überarbeitet: 10.12.2026, Issue #35: TC-209 (zeitliche Reihenfolge
bei nicht chronologischen Zeitfensternummern, R35-05)
Bezug: REQ-01 bis REQ-05; NFR-03, NFR-04, NFR-06; ADR-02, ADR-03;
Issues #25, #35
KI-Unterstützung: ChatGPT bei Ableitung und Implementierung der
ersten Tests; Claude Code (Opus) bei Review, Testentwurf und
Implementierung der Ergänzungen. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import sqlite3
from concurrent.futures import ThreadPoolExecutor
from datetime import date, time
from itertools import pairwise
from pathlib import Path
from threading import Barrier

import pytest
from demo_hallen import fuege_demo_hallen_ein
from werkzeug.security import check_password_hash

from hallenbuchung.fehler import ZeitfensterBelegtError
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.repositories.datenbank import (
    initialisiere_datenbank,
    verbindung,
)
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
    SqliteHalleRepository,
    SqliteNutzerRepository,
    SqliteZeitfensterRepository,
)

# Orakel aus der Spezifikation (Entwurf §5.2, 04-1 Ausgangsstand):
# drei Demo-Hallen in zwei Städten, fünf Zeitfenster à 60 Minuten von
# 17 bis 22 Uhr, zwei Testkonten. Die 30 realen Hallen aus #71 prüft
# test_reale_hallen.py; TC-29 und TC-30 arbeiten auf einer
# Testdatenbank nur mit den Demo-Hallen (Fixture demo_db_pfad).
ERWARTETE_HALLEN = [
    Halle(1, "Demo-Halle Nord", "Flensburg"),
    Halle(2, "Demo-Halle Süd", "Flensburg"),
    Halle(3, "Demo-Halle West", "Heide"),
]
ERWARTETE_ZEITFENSTER = [
    Zeitfenster(1, time(17), time(18)),
    Zeitfenster(2, time(18), time(19)),
    Zeitfenster(3, time(19), time(20)),
    Zeitfenster(4, time(20), time(21)),
    Zeitfenster(5, time(21), time(22)),
]

# Fiktive Demo-Zugangsdaten, wie im README dokumentiert.
DEMO_KONTEN = {
    "demo1@example.test": "Demo1-Passwort!",
    "demo2@example.test": "Demo2-Passwort!",
}

NUTZER_A = 1
NUTZER_B = 2
HALLE_A = 1
HALLE_B = 2
SLOT = 1
TAG = date(2030, 1, 1)
UNBEKANNTE_ID = 999


@pytest.fixture
def db_pfad(tmp_path: Path) -> str:
    """Initialisiere eine isolierte Testdatenbank mit Startdaten.

    Zusätzlich entstehen die drei fiktiven Demo-Hallen (seit #75 nicht
    mehr in den Startdaten), auf die sich die Testfälle beziehen.
    """
    pfad = str(tmp_path / "hallenbuchung.db")
    initialisiere_datenbank(pfad)
    fuege_demo_hallen_ein(pfad)
    return pfad


@pytest.fixture
def buchungen(db_pfad: str) -> SqliteBuchungRepository:
    """Liefere ein Buchungs-Repository auf der Testdatenbank."""
    return SqliteBuchungRepository(db_pfad)


def _neu(
    nutzer_id: int = NUTZER_A,
    halle_id: int = HALLE_A,
    datum: date = TAG,
    nummer: int = SLOT,
) -> Buchung:
    """Erzeuge eine neue, noch nicht gespeicherte Buchung."""
    return Buchung(None, datum, nutzer_id, halle_id, nummer)


# --- REQ-04: Buchungen speichern und Doppelbuchungen verhindern ---


def test_tc20_repository_speichert(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-20 (REQ-04.1, AK-04.1): Buchung wird gespeichert.

    Erwartet: eine neue ID, genau eine Buchung des Nutzers und
    das Zeitfenster ist belegt.
    """
    gespeichert = buchungen.speichere(_neu())
    assert gespeichert.id is not None
    assert gespeichert == Buchung(
        gespeichert.id, TAG, NUTZER_A, HALLE_A, SLOT
    )
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [gespeichert]
    assert buchungen.ist_belegt(HALLE_A, TAG, SLOT)


def test_tc21_unique_verhindert_doppelbuchung(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-21 (REQ-04.2, AK-04.2, NFR-04): keine Doppelbuchung.

    Erwartet: Der zweite Versuch eines anderen Nutzers wird mit
    ZeitfensterBelegtError abgelehnt; die erste Buchung bleibt
    unverändert.
    """
    erste = buchungen.speichere(_neu(NUTZER_A))
    with pytest.raises(ZeitfensterBelegtError):
        buchungen.speichere(_neu(NUTZER_B))
    assert buchungen.liste_fuer_nutzer(NUTZER_B) == []
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [erste]


def test_tc23_gleichzeitige_schreibvorgaenge(db_pfad: str) -> None:
    """TC-23 (REQ-04.2, NFR-04, AK-04.4 Repository-Ebene).

    Zwei Threads mit eigenen Verbindungen sehen das Zeitfenster
    als frei und speichern danach gleichzeitig. Erwartet: genau
    ein Erfolg und eine Ablehnung. AK-04.4 auf Service- und
    Request-Ebene bleibt ein offener Nachweis.
    """
    barriere = Barrier(2, timeout=10)

    def buchen(nutzer_id: int) -> bool:
        repo = SqliteBuchungRepository(db_pfad)
        assert not repo.ist_belegt(HALLE_A, TAG, SLOT)
        # Beide Threads warten hier, damit beide Vorprüfungen vor
        # dem ersten INSERT liegen (ungünstigster Fall).
        barriere.wait()
        try:
            repo.speichere(_neu(nutzer_id))
        except ZeitfensterBelegtError:
            return False
        return True

    with ThreadPoolExecutor(max_workers=2) as pool:
        ergebnisse = list(pool.map(buchen, [NUTZER_A, NUTZER_B]))
    assert sorted(ergebnisse) == [False, True]
    repo = SqliteBuchungRepository(db_pfad)
    anzahl = len(repo.liste_fuer_nutzer(NUTZER_A)) + len(
        repo.liste_fuer_nutzer(NUTZER_B)
    )
    assert anzahl == 1


@pytest.mark.parametrize(
    ("halle_id", "datum", "nummer"),
    [
        (HALLE_B, TAG, SLOT),
        (HALLE_A, date(2030, 1, 2), SLOT),
        (HALLE_A, TAG, 2),
    ],
    ids=["andere-halle", "anderer-tag", "anderes-zeitfenster"],
)
def test_tc24_unique_nur_fuer_vollstaendige_kombination(
    buchungen: SqliteBuchungRepository,
    halle_id: int,
    datum: date,
    nummer: int,
) -> None:
    """TC-24 (REQ-04.1, Entwurf §5.1): Kombination entscheidet.

    Äquivalenzklassen: Weicht genau ein Merkmal ab, ist das
    Zeitfenster frei. Erwartet: beide Buchungen gespeichert.
    """
    erste = buchungen.speichere(_neu())
    zweite = buchungen.speichere(
        _neu(halle_id=halle_id, datum=datum, nummer=nummer)
    )
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [erste, zweite]


def test_tc25_speichern_mit_id_abgelehnt(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-25 (Entwurf §2.1): nur neue Buchungen ohne ID speichern.

    Whitebox: Fehlerzweig von ``speichere``. Erwartet: ValueError
    und kein neuer Datensatz.
    """
    with pytest.raises(ValueError):
        buchungen.speichere(Buchung(7, TAG, NUTZER_A, HALLE_A, SLOT))
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == []


@pytest.mark.parametrize(
    ("nutzer_id", "halle_id", "nummer"),
    [
        (UNBEKANNTE_ID, HALLE_A, SLOT),
        (NUTZER_A, UNBEKANNTE_ID, SLOT),
        (NUTZER_A, HALLE_A, 0),
        (NUTZER_A, HALLE_A, 6),
    ],
    ids=[
        "unbekannter-nutzer",
        "unbekannte-halle",
        "zeitfenster-unter-1",
        "zeitfenster-ueber-5",
    ],
)
def test_tc26_fremdschluessel_verhindern_ungueltige_bezuege(
    buchungen: SqliteBuchungRepository,
    nutzer_id: int,
    halle_id: int,
    nummer: int,
) -> None:
    """TC-26 (ADR-02, Entwurf §5.1): gültige Fremdschlüssel.

    Je Fall genau eine ungültige Klasse; die Zeitfenster 0 und 6
    liegen direkt an den Grenzen der Startdaten 1 bis 5.
    Erwartet: technischer IntegrityError, keine fachliche
    Belegt-Meldung, kein Datensatz.
    """
    with pytest.raises(sqlite3.IntegrityError) as fehler:
        buchungen.speichere(_neu(nutzer_id, halle_id, nummer=nummer))
    assert not isinstance(fehler.value, ZeitfensterBelegtError)
    assert buchungen.liste_fuer_nutzer(nutzer_id) == []


@pytest.mark.parametrize(
    "datum",
    [
        "2030-02-29",
        "2030-04-31",
        "2030-01-32",
        "2030-01-00",
        "2030-13-01",
        "2030-00-10",
        "2030-1-01",
        "01.01.2030",
        "0000-01-01",
    ],
)
def test_tc27_ungueltige_kalenderdaten_abgewiesen(
    db_pfad: str, datum: str
) -> None:
    """TC-27 (Entwurf §5.1): nur gültige ISO-Daten speicherbar.

    Grenzwerte: 29.02. außerhalb eines Schaltjahrs, 31. in einem
    Monat mit 30 Tagen, Tag 0/32, Monat 0/13, falsches Format und
    Jahr 0000 (in SQLite gültig, in Python nicht lesbar, S-30).
    Der Weg führt bewusst an Python vorbei, weil ``date`` solche
    Werte nie erzeugt. Erwartet: CHECK-Verletzung.
    """
    with (
        pytest.raises(sqlite3.IntegrityError),
        verbindung(db_pfad) as conn,
    ):
        conn.execute(
            "INSERT INTO buchung (nutzer_id, halle_id, datum, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            (NUTZER_A, HALLE_A, datum, SLOT),
        )


@pytest.mark.parametrize(
    "datum",
    [
        date(2028, 2, 29),
        date(2030, 1, 31),
        date(2030, 12, 31),
        date(1, 1, 1),
        date(9999, 12, 31),
    ],
    ids=[
        "schalttag",
        "monatsende",
        "jahresende",
        "jahr-0001",
        "jahr-9999",
    ],
)
def test_tc28_gueltige_grenzdaten_speicherbar(
    buchungen: SqliteBuchungRepository, datum: date
) -> None:
    """TC-28 (REQ-04.1, Entwurf §5.1): gültige Grenzdaten.

    Erwartet: Schalttag, Monats- und Jahresende sowie das
    kleinste und größte in Python darstellbare Datum werden
    gespeichert und unverändert zurückgelesen.
    """
    gespeichert = buchungen.speichere(_neu(datum=datum))
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [gespeichert]
    assert gespeichert.datum == datum


# --- REQ-02: Hallen und Stadtfilter ---


@pytest.fixture
def demo_db_pfad(db_pfad: str) -> str:
    """Liefere die Testdatenbank nur mit den drei Demo-Hallen.

    Die realen Hallen aus #71 werden entfernt, damit TC-29 und TC-30
    das Filtern mit einem kleinen, festen Bestand prüfen und nicht von
    den realen Startdaten abhängen (Überarbeitung #71).
    """
    with verbindung(db_pfad) as conn:
        conn.execute(
            "DELETE FROM halle WHERE id NOT IN (?, ?, ?)",
            [halle.id for halle in ERWARTETE_HALLEN],
        )
    return db_pfad


def test_tc29_hallen_ungefiltert(demo_db_pfad: str) -> None:
    """TC-29 (REQ-02.1, AK-02.1, Entwurf §5.2): alle Hallen.

    Erwartet: drei Hallen in zwei Städten mit Name und Stadt.
    """
    assert SqliteHalleRepository(demo_db_pfad).liste() == ERWARTETE_HALLEN


@pytest.mark.parametrize(
    ("stadt", "erwartete_ids"),
    [("Flensburg", [1, 2]), ("Heide", [3]), ("Kiel", [])],
    ids=["zwei-treffer", "ein-treffer", "kein-treffer"],
)
def test_tc30_stadtfilter(
    demo_db_pfad: str, stadt: str, erwartete_ids: list[int]
) -> None:
    """TC-30 (REQ-02.2, AK-02.2): nur Hallen der gewählten Stadt.

    Äquivalenzklassen: mehrere, genau ein und kein Treffer.
    """
    hallen = SqliteHalleRepository(demo_db_pfad).liste(stadt)
    assert [halle.id for halle in hallen] == erwartete_ids
    assert all(halle.stadt == stadt for halle in hallen)


def test_tc31_halle_finden(db_pfad: str) -> None:
    """TC-31 (REQ-02, Entwurf §2): Halle per ID finden.

    Erwartet: vorhandene ID liefert die Halle, unbekannte None.
    """
    repo = SqliteHalleRepository(db_pfad)
    assert repo.finde(HALLE_A) == ERWARTETE_HALLEN[0]
    assert repo.finde(UNBEKANNTE_ID) is None


# --- REQ-03 / ADR-03: Zeitfenster aus Startdaten ---


def test_tc32_fuenf_zeitfenster_von_17_bis_22_uhr(db_pfad: str) -> None:
    """TC-32 (REQ-03.1, AK-03.1, ADR-03): exakte Zeitfenster.

    Erwartet: fünf Zeitfenster à 60 Minuten von 17 bis 22 Uhr in
    zeitlicher Reihenfolge.
    """
    repo = SqliteZeitfensterRepository(db_pfad)
    assert repo.liste() == ERWARTETE_ZEITFENSTER


@pytest.mark.parametrize(
    ("nummer", "erwartet"),
    [
        (1, ERWARTETE_ZEITFENSTER[0]),
        (5, ERWARTETE_ZEITFENSTER[4]),
        (0, None),
        (6, None),
    ],
    ids=["untergrenze", "obergrenze", "unter-1", "ueber-5"],
)
def test_tc33_zeitfenster_finden_grenzwerte(
    db_pfad: str, nummer: int, erwartet: Zeitfenster | None
) -> None:
    """TC-33 (REQ-03, Entwurf §5.2): Grenzwerte der Nummern 1 bis 5."""
    assert SqliteZeitfensterRepository(db_pfad).finde(nummer) == erwartet


def test_tc34_startdaten_ueberschneidungsfrei(db_pfad: str) -> None:
    """TC-34 (Entwurf §5.1): Zeitfenster überschneiden sich nicht.

    Erwartet: Jedes Zeitfenster endet spätestens, wenn das
    nächste beginnt.
    """
    zeitfenster = SqliteZeitfensterRepository(db_pfad).liste()
    for vorher, nachher in pairwise(zeitfenster):
        assert vorher.ende <= nachher.beginn


@pytest.mark.parametrize(
    ("beginn", "ende"),
    [
        ("18:00", "18:00"),
        ("19:00", "18:00"),
        ("08.00", "09:00"),
        ("08:00", "09:0"),
        ("17:60", "18:00"),
        ("23:00", "24:00"),
    ],
    ids=[
        "dauer-null",
        "ende-vor-beginn",
        "beginn-falsches-trennzeichen",
        "ende-minute-einstellig",
        "beginn-minute-60",
        "ende-stunde-24",
    ],
)
def test_tc35_ungueltige_zeitfenster_abgewiesen(
    db_pfad: str, beginn: str, ende: str
) -> None:
    """TC-35 (Entwurf §5.1): Uhrzeiten HH:MM, Beginn vor Ende.

    Jeder Fall verletzt genau eine Eigenschaft; alle übrigen
    Regeln sind erfüllt. Reihenfolge: Dauer null (Grenzwert) und
    Ende vor Beginn. Format: falsches Trennzeichen im Beginn,
    einstellige Minute im Ende (Textvergleiche mit Ende und
    "24:00" bleiben jeweils wahr). Wertebereich: Minute 60 im Beginn,
    Stunde 24 im Ende. Erwartet: CHECK-Verletzung beim Einfügen.
    """
    with (
        pytest.raises(sqlite3.IntegrityError),
        verbindung(db_pfad) as conn,
    ):
        conn.execute(
            "INSERT INTO zeitfenster (nummer, beginn, ende) "
            "VALUES (?, ?, ?)",
            (99, beginn, ende),
        )


# --- REQ-01 / NFR-03: Testkonten (nur Daten, keine Anmeldung) ---


@pytest.mark.parametrize("email", sorted(DEMO_KONTEN))
def test_tc36_hash_bestaetigt_korrektes_passwort(
    db_pfad: str, email: str
) -> None:
    """TC-36 (REQ-01.1, AK-01.1, NFR-03): gültiger Werkzeug-Hash.

    Erwartet: Der gespeicherte Wert ist kein Klartext, und
    ``check_password_hash`` bestätigt das dokumentierte Passwort.
    """
    konto = SqliteNutzerRepository(db_pfad).finde_nach_email(email)
    assert konto is not None
    assert konto.passwort_hash != DEMO_KONTEN[email]
    assert check_password_hash(konto.passwort_hash, DEMO_KONTEN[email])


@pytest.mark.parametrize(
    "falsches_passwort",
    ["", "demo1-passwort!", "Demo2-Passwort!", "Demo1-Passwort"],
    ids=["leer", "gross-klein", "fremdes-passwort", "ein-zeichen-fehlt"],
)
def test_tc37_hash_lehnt_falsches_passwort_ab(
    db_pfad: str, falsches_passwort: str
) -> None:
    """TC-37 (REQ-01.2, AK-01.2, NFR-03): falsches Passwort.

    Erwartet: ``check_password_hash`` liefert False für das
    Konto demo1.
    """
    konto = SqliteNutzerRepository(db_pfad).finde_nach_email(
        "demo1@example.test"
    )
    assert konto is not None
    assert not check_password_hash(konto.passwort_hash, falsches_passwort)


def test_tc38_unbekanntes_konto(db_pfad: str) -> None:
    """TC-38 (REQ-01.2): unbekannte E-Mail liefert kein Konto."""
    repo = SqliteNutzerRepository(db_pfad)
    assert repo.finde_nach_email("unbekannt@example.test") is None


# --- REQ-05: eigene Buchungen anzeigen und stornieren ---


def test_tc39_nur_eigene_buchungen_sortiert(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-39 (REQ-05.1, AK-05.1): nur eigene Buchungen.

    Erwartet: Nutzer A sieht nur seine Buchungen, nach Datum
    und Zeitfenster sortiert; Nutzer B nur seine eine.
    """
    spaet = buchungen.speichere(_neu(datum=date(2030, 1, 2)))
    frueh = buchungen.speichere(_neu(nummer=3))
    fremd = buchungen.speichere(_neu(NUTZER_B, nummer=2))
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [frueh, spaet]
    assert buchungen.liste_fuer_nutzer(NUTZER_B) == [fremd]


def test_tc40_eigene_buchung_loeschen(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-40 (REQ-05.2, AK-05.2): eigene Buchung löschen.

    Erwartet: True, Buchung nicht mehr gelistet, Zeitfenster
    wieder frei.
    """
    buchung = buchungen.speichere(_neu())
    assert buchung.id is not None
    assert buchungen.loesche_eigene(buchung.id, NUTZER_A)
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == []
    assert not buchungen.ist_belegt(HALLE_A, TAG, SLOT)


def test_tc41_fremde_buchung_nicht_loeschbar(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-41 (REQ-05.3, AK-05.3): fremde Buchung bleibt erhalten.

    Erwartet: False; die Buchung von B bleibt unverändert und
    belegt weiterhin das Zeitfenster.
    """
    fremd = buchungen.speichere(_neu(NUTZER_B))
    assert fremd.id is not None
    assert not buchungen.loesche_eigene(fremd.id, NUTZER_A)
    assert buchungen.liste_fuer_nutzer(NUTZER_B) == [fremd]
    assert buchungen.ist_belegt(HALLE_A, TAG, SLOT)


def test_tc42_fehlende_buchung_nicht_loeschbar(
    buchungen: SqliteBuchungRepository,
) -> None:
    """TC-42 (REQ-05.3, Entwurf §4): fehlende Buchung.

    Erwartet: False für eine nie vergebene ID und für ein
    zweites Löschen derselben Buchung; andere Daten bleiben.
    """
    andere = buchungen.speichere(_neu(nummer=2))
    buchung = buchungen.speichere(_neu())
    assert buchung.id is not None
    assert not buchungen.loesche_eigene(UNBEKANNTE_ID, NUTZER_A)
    assert buchungen.loesche_eigene(buchung.id, NUTZER_A)
    assert not buchungen.loesche_eigene(buchung.id, NUTZER_A)
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [andere]


# --- Initialisierung und NFR-06 ---


def test_tc43_initialisierung_erhaelt_buchungen(
    db_pfad: str, buchungen: SqliteBuchungRepository
) -> None:
    """TC-43 (Entwurf §5.2): erneute Initialisierung ist sicher.

    Erwartet: vorhandene Buchungen und Startdaten bleiben
    unverändert, nichts wird doppelt angelegt. Seit #71 ist das
    Orakel für die Hallen der Bestand vor der erneuten
    Initialisierung (strenger als eine feste Liste). Seit #75
    entfernt die Initialisierung die Demo-Hallen ohne Buchung; die
    gebuchte Demo-Halle A und alle übrigen Hallen bleiben.
    """
    hallen = SqliteHalleRepository(db_pfad)
    vorher = hallen.liste()
    buchung = buchungen.speichere(_neu())
    initialisiere_datenbank(db_pfad)
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [buchung]
    ungebuchte_demo_hallen = {
        halle.id for halle in ERWARTETE_HALLEN if halle.id != HALLE_A
    }
    assert hallen.liste() == [
        halle for halle in vorher if halle.id not in ungebuchte_demo_hallen
    ]
    assert vorher[: len(ERWARTETE_HALLEN)] == ERWARTETE_HALLEN
    assert (
        SqliteZeitfensterRepository(db_pfad).liste()
        == ERWARTETE_ZEITFENSTER
    )


# Alternative, gültige Startdaten nur für den Änderbarkeitsnachweis
# NFR-06 / QS-06 in einer separaten Testdatenbank. Sie ändern den MVP
# (fünf Zeitfenster à 60 Minuten) nicht.
ALTERNATIVE_ZEITFENSTER = [
    Zeitfenster(1, time(16, 0), time(17, 30)),
    Zeitfenster(2, time(17, 30), time(19, 0)),
    Zeitfenster(3, time(19, 0), time(20, 30)),
    Zeitfenster(4, time(20, 30), time(22, 0)),
]


@pytest.fixture
def alternativer_db_pfad(tmp_path: Path) -> str:
    """Erzeuge eine Testdatenbank mit alternativen Startdaten."""
    pfad = str(tmp_path / "alternativ.db")
    initialisiere_datenbank(pfad)
    fuege_demo_hallen_ein(pfad)
    with verbindung(pfad) as conn:
        conn.execute("DELETE FROM zeitfenster")
        conn.executemany(
            "INSERT INTO zeitfenster (nummer, beginn, ende) "
            "VALUES (?, ?, ?)",
            [
                (z.nummer, z.beginn.strftime("%H:%M"),
                 z.ende.strftime("%H:%M"))
                for z in ALTERNATIVE_ZEITFENSTER
            ],
        )
    return pfad


def test_tc44_alternative_startdaten_ohne_codeaenderung(
    alternativer_db_pfad: str,
) -> None:
    """TC-44 (NFR-06, QS-06, ADR-03): Änderbarkeitsnachweis.

    Vorbedingung: vier Zeitfenster à 90 Minuten statt der fünf
    MVP-Zeitfenster, unveränderte Klassen und Methoden.
    Erwartet: Anzeige liefert die neuen Zeiten, Buchung des
    neuen letzten Zeitfensters gelingt, das alte Zeitfenster 5
    ist ungültig.
    """
    zeiten = SqliteZeitfensterRepository(alternativer_db_pfad)
    buchungen = SqliteBuchungRepository(alternativer_db_pfad)
    assert zeiten.liste() == ALTERNATIVE_ZEITFENSTER
    assert zeiten.finde(5) is None
    gespeichert = buchungen.speichere(_neu(nummer=4))
    assert buchungen.ist_belegt(HALLE_A, TAG, 4)
    assert buchungen.liste_fuer_nutzer(NUTZER_A) == [gespeichert]
    with pytest.raises(sqlite3.IntegrityError):
        buchungen.speichere(_neu(nummer=5))


# --- Atomare Schreibvorgänge und Datenbankregeln (Issue #35) ---


def test_tc205_fehler_rollt_transaktion_zurueck(db_pfad: str) -> None:
    """TC-205 (Entwurf §3, ADR-02): atomare Schreibvorgänge.

    ``verbindung`` bildet eine Transaktion: Bricht der Block nach
    einem Schreibzugriff mit einer Ausnahme ab, darf davon nichts
    gespeichert sein, und die Ausnahme erreicht den Aufrufer.
    Erwartet: Die Ausnahme wird weitergegeben; die Buchung fehlt
    danach, das Zeitfenster ist frei.
    """
    repository = SqliteBuchungRepository(db_pfad)

    with (
        pytest.raises(sqlite3.OperationalError, match="Abbruch"),
        verbindung(db_pfad) as conn,
    ):
        conn.execute(
            "INSERT INTO buchung (nutzer_id, halle_id, datum, "
            "zeitfenster_nummer) VALUES (?, ?, ?, ?)",
            (NUTZER_A, HALLE_A, TAG.isoformat(), SLOT),
        )
        raise sqlite3.OperationalError("Abbruch nach dem Schreiben")

    assert repository.liste_fuer_nutzer(NUTZER_A) == []
    assert not repository.ist_belegt(HALLE_A, TAG, SLOT)


@pytest.mark.parametrize(
    ("anweisung", "werte"),
    [
        (
            "INSERT INTO nutzer (email, passwort_hash) VALUES (?, ?)",
            ("demo1@example.test", "pbkdf2:sha256:1$x$y"),
        ),
        (
            "INSERT INTO zeitfenster (nummer, beginn, ende) VALUES (?, ?, ?)",
            (0, "08:00", "09:00"),
        ),
    ],
    ids=["e-mail-doppelt", "zeitfensternummer-null"],
)
def test_tc206_weitere_datenbankregeln(
    db_pfad: str, anweisung: str, werte: tuple[object, ...]
) -> None:
    """TC-206 (Entwurf §5.1): bisher ungeprüfte Datenbankregeln.

    Je Fall genau eine Verletzung: eine zweite Anmeldung mit
    vorhandener E-Mail-Adresse (``UNIQUE``; die Anmeldung sucht das
    Konto über die Adresse) und die Zeitfensternummer 0 als
    Grenzwert unter der kleinsten zulässigen Nummer 1
    (``CHECK (nummer > 0)``).
    Erwartet: ``IntegrityError``; Konten und Zeitfenster bleiben
    unverändert.
    """
    nutzer_vorher = SqliteNutzerRepository(db_pfad).finde(NUTZER_A)
    zeitfenster_vorher = SqliteZeitfensterRepository(db_pfad).liste()

    with pytest.raises(sqlite3.IntegrityError), verbindung(db_pfad) as c:
        c.execute(anweisung, werte)

    assert SqliteNutzerRepository(db_pfad).finde(NUTZER_A) == nutzer_vorher
    assert SqliteZeitfensterRepository(db_pfad).liste() == (
        zeitfenster_vorher
    )

# Absichtlich nicht chronologisch nummeriert und in einer dritten
# Reihenfolge eingefügt, damit weder die Nummer noch die
# Einfügereihenfolge zufällig die zeitliche Reihenfolge ergibt.
UNSORTIERTE_ZEITFENSTER = [
    Zeitfenster(1, time(20, 0), time(21, 0)),
    Zeitfenster(3, time(18, 0), time(19, 0)),
    Zeitfenster(2, time(17, 0), time(18, 0)),
]


def test_tc209_zeitfenster_in_zeitlicher_reihenfolge(
    db_pfad: str,
) -> None:
    """TC-209 (Schnittstelle ``ZeitfensterRepository.liste``, NFR-06).

    Vorbedingung: isolierte Testdatenbank, deren Zeitfensternummern
    nicht der zeitlichen Reihenfolge entsprechen (R35-05).
    Erwartet: ``liste`` liefert die Zeitfenster nach Beginn
    sortiert (Nummern 2, 3, 1), nicht nach Nummer.
    """
    with verbindung(db_pfad) as conn:
        conn.execute("DELETE FROM zeitfenster")
        conn.executemany(
            "INSERT INTO zeitfenster (nummer, beginn, ende) "
            "VALUES (?, ?, ?)",
            [
                (z.nummer, z.beginn.strftime("%H:%M"),
                 z.ende.strftime("%H:%M"))
                for z in UNSORTIERTE_ZEITFENSTER
            ],
        )

    liste = SqliteZeitfensterRepository(db_pfad).liste()

    assert liste == sorted(UNSORTIERTE_ZEITFENSTER, key=lambda z: z.beginn)
    assert [z.nummer for z in liste] == [2, 3, 1]
