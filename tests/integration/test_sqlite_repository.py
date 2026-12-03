"""SQLite-Integrationstests für die Datenbasis, TC-20 und TC-21.

KI: ChatGPT unterstützte die Ableitung und Implementierung der Tests.
"""

import sqlite3
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from threading import Barrier

import pytest

from hallenbuchung.fehler import ZeitfensterBelegtError
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.datenbank import initialisiere_datenbank
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
    SqliteHalleRepository,
    SqliteNutzerRepository,
    SqliteZeitfensterRepository,
)


@pytest.fixture
def db_pfad(tmp_path: Path) -> str:
    """Initialisiere eine isolierte Testdatenbank."""
    pfad = str(tmp_path / "hallenbuchung.db")
    initialisiere_datenbank(pfad)
    return pfad


def test_tc20_repository_speichert(db_pfad: str) -> None:
    """Eine neue Buchung erhält eine ID und bleibt gespeichert."""
    repo = SqliteBuchungRepository(db_pfad)
    neu = Buchung(None, date(2030, 1, 1), 1, 1, 1)
    gespeichert = repo.speichere(neu)
    assert gespeichert.id is not None
    assert repo.liste_fuer_nutzer(1) == [gespeichert]
    assert repo.ist_belegt(1, neu.datum, 1)


def test_tc21_unique_verhindert_doppelbuchung(db_pfad: str) -> None:
    """Auch unterschiedliche Nutzer können denselben Slot nicht doppelt buchen."""
    repo = SqliteBuchungRepository(db_pfad)
    datum = date(2030, 1, 1)
    repo.speichere(Buchung(None, datum, 1, 1, 1))
    with pytest.raises(ZeitfensterBelegtError):
        repo.speichere(Buchung(None, datum, 2, 1, 1))
    assert repo.liste_fuer_nutzer(2) == []
    assert len(repo.liste_fuer_nutzer(1)) == 1


def test_gleichzeitige_repository_schreibvorgaenge(db_pfad: str) -> None:
    """Zwei konkurrierende Datenbankverbindungen speichern insgesamt einmal."""
    datum = date(2030, 1, 1)
    barriere = Barrier(2, timeout=10)

    def buchen(nutzer_id: int) -> bool:
        repo = SqliteBuchungRepository(db_pfad)
        assert not repo.ist_belegt(1, datum, 1)
        barriere.wait()
        try:
            repo.speichere(Buchung(None, datum, nutzer_id, 1, 1))
        except ZeitfensterBelegtError:
            return False
        return True

    with ThreadPoolExecutor(max_workers=2) as pool:
        ergebnisse = list(pool.map(buchen, [1, 2]))
    assert sorted(ergebnisse) == [False, True]
    repo = SqliteBuchungRepository(db_pfad)
    assert len(repo.liste_fuer_nutzer(1)) + len(repo.liste_fuer_nutzer(2)) == 1


def test_startdaten_und_filter(db_pfad: str) -> None:
    """Die drei Hallen, fünf Slots und zwei Demo-Konten sind vorhanden."""
    hallen = SqliteHalleRepository(db_pfad)
    zeiten = SqliteZeitfensterRepository(db_pfad)
    nutzer = SqliteNutzerRepository(db_pfad)
    assert len(hallen.liste()) == 3
    assert len(hallen.liste("Flensburg")) == 2
    assert hallen.finde(999) is None
    assert [z.nummer for z in zeiten.liste()] == [1, 2, 3, 4, 5]
    assert zeiten.finde(999) is None
    for email in ("demo1@example.test", "demo2@example.test"):
        konto = nutzer.finde_nach_email(email)
        assert konto is not None
        assert konto.passwort_hash.startswith("pbkdf2:sha256:")
    assert nutzer.finde_nach_email("unbekannt@example.test") is None


def test_fremdschluessel_und_eigentuemer(db_pfad: str) -> None:
    """Ungültige Referenzen und fremde Löschversuche werden abgewiesen."""
    repo = SqliteBuchungRepository(db_pfad)
    datum = date(2030, 1, 1)
    with pytest.raises(sqlite3.IntegrityError):
        repo.speichere(Buchung(None, datum, 1, 999, 1))
    b = repo.speichere(Buchung(None, datum, 1, 1, 1))
    assert b.id is not None
    assert not repo.loesche_eigene(b.id, 2)
    assert repo.ist_belegt(1, datum, 1)
    assert repo.loesche_eigene(b.id, 1)
    assert not repo.ist_belegt(1, datum, 1)


def test_initialisierung_erhaelt_buchungen(db_pfad: str) -> None:
    """Erneute Initialisierung löscht keine vorhandenen Buchungen."""
    repo = SqliteBuchungRepository(db_pfad)
    b = repo.speichere(Buchung(None, date(2030, 1, 1), 1, 1, 1))
    initialisiere_datenbank(db_pfad)
    assert repo.liste_fuer_nutzer(1) == [b]


def test_unterschiedliche_hallen_und_tage(db_pfad: str) -> None:
    """Die Eindeutigkeitsregel gilt nur für die vollständige Kombination."""
    repo = SqliteBuchungRepository(db_pfad)
    for tag, halle in [(1, 1), (1, 2), (2, 1)]:
        repo.speichere(Buchung(None, date(2030, 1, tag), 1, halle, 1))
    assert len(repo.liste_fuer_nutzer(1)) == 3
