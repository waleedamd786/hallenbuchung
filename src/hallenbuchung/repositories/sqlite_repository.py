"""SQLite-Implementierungen für REQ-01 bis REQ-05, ADR-02 und ADR-03.

KI: ChatGPT unterstützte die Implementierung; SQL bleibt im Datenzugriff.
"""

import sqlite3
from dataclasses import replace
from datetime import date, time

from hallenbuchung.fehler import ZeitfensterBelegtError
from hallenbuchung.models import Buchung, Halle, Nutzer, Zeitfenster
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    NutzerRepository,
    ZeitfensterRepository,
)


def _zeitfenster(row: sqlite3.Row) -> Zeitfenster:
    return Zeitfenster(row["nummer"], time.fromisoformat(row["beginn"]),
                      time.fromisoformat(row["ende"]))


def _buchung(row: sqlite3.Row) -> Buchung:
    return Buchung(row["id"], date.fromisoformat(row["datum"]), row["nutzer_id"],
                   row["halle_id"], row["zeitfenster_nummer"])


class SqliteNutzerRepository(NutzerRepository):
    """Liest Nutzerkonten aus SQLite."""

    def __init__(self, db_pfad: str) -> None:
        self._db_pfad = db_pfad

    def finde_nach_email(self, email: str) -> Nutzer | None:
        """Suche ein vorhandenes Konto anhand seiner E-Mail."""
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT id, email, passwort_hash FROM nutzer WHERE email = ?", (email,)
            ).fetchone()
        return Nutzer(**dict(row)) if row is not None else None


class SqliteHalleRepository(HalleRepository):
    """Liest Hallen und filtert sie nach Stadt."""

    def __init__(self, db_pfad: str) -> None:
        self._db_pfad = db_pfad

    def liste(self, stadt: str | None = None) -> list[Halle]:
        """Liefere die Hallen in stabiler Reihenfolge."""
        with verbindung(self._db_pfad) as conn:
            if stadt is None:
                rows = conn.execute("SELECT id, name, stadt FROM halle ORDER BY id").fetchall()
            else:
                rows = conn.execute(
                    "SELECT id, name, stadt FROM halle WHERE stadt = ? ORDER BY id", (stadt,)
                ).fetchall()
        return [Halle(**dict(row)) for row in rows]

    def finde(self, halle_id: int) -> Halle | None:
        """Liefere die Halle mit der angegebenen ID."""
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT id, name, stadt FROM halle WHERE id = ?", (halle_id,)
            ).fetchone()
        return Halle(**dict(row)) if row is not None else None


class SqliteZeitfensterRepository(ZeitfensterRepository):
    """Liest Zeitfenster ohne fest kodierte Anzahl oder Uhrzeiten."""

    def __init__(self, db_pfad: str) -> None:
        self._db_pfad = db_pfad

    def liste(self) -> list[Zeitfenster]:
        """Liefere alle gespeicherten Zeitfenster."""
        with verbindung(self._db_pfad) as conn:
            rows = conn.execute(
                "SELECT nummer, beginn, ende FROM zeitfenster ORDER BY beginn, nummer"
            ).fetchall()
        return [_zeitfenster(row) for row in rows]

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Liefere das Zeitfenster mit der angegebenen Nummer."""
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT nummer, beginn, ende FROM zeitfenster WHERE nummer = ?", (nummer,)
            ).fetchone()
        return _zeitfenster(row) if row is not None else None


class SqliteBuchungRepository(BuchungRepository):
    """Kapselt transaktionale Schreibvorgänge und Buchungsabfragen."""

    def __init__(self, db_pfad: str) -> None:
        self._db_pfad = db_pfad

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe die Belegung für die angegebene Kombination."""
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT 1 FROM buchung WHERE halle_id = ? AND datum = ? "
                "AND zeitfenster_nummer = ?", (halle_id, datum.isoformat(), nummer)
            ).fetchone()
        return row is not None

    def speichere(self, buchung: Buchung) -> Buchung:
        """Füge eine Buchung ein; übersetze ausschließlich UNIQUE-Konflikte."""
        if buchung.id is not None:
            raise ValueError("Nur neue Buchungen ohne ID können gespeichert werden.")
        try:
            with verbindung(self._db_pfad) as conn:
                # Die Datenbank schützt auch zwischen konkurrierenden Verbindungen.
                cursor = conn.execute(
                    "INSERT INTO buchung (nutzer_id, halle_id, datum, zeitfenster_nummer) "
                    "VALUES (?, ?, ?, ?)",
                    (buchung.nutzer_id, buchung.halle_id, buchung.datum.isoformat(),
                     buchung.zeitfenster_nummer),
                )
                neue_id = cursor.lastrowid
        except sqlite3.IntegrityError as exc:
            if exc.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
                raise ZeitfensterBelegtError("Das Zeitfenster ist bereits belegt.") from exc
            raise
        return replace(buchung, id=neue_id)

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Liefere ausschließlich eigene Buchungen."""
        with verbindung(self._db_pfad) as conn:
            rows = conn.execute(
                "SELECT id, datum, nutzer_id, halle_id, zeitfenster_nummer FROM buchung "
                "WHERE nutzer_id = ? ORDER BY datum, zeitfenster_nummer, id", (nutzer_id,)
            ).fetchall()
        return [_buchung(row) for row in rows]

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Lösche eine Buchung nur bei übereinstimmender Nutzer-ID."""
        with verbindung(self._db_pfad) as conn:
            cursor = conn.execute(
                "DELETE FROM buchung WHERE id = ? AND nutzer_id = ?", (buchung_id, nutzer_id)
            )
            geloescht = cursor.rowcount == 1
        return geloescht
