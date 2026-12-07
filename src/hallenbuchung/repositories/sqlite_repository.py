"""Modul sqlite_repository: SQLite-Implementierungen der Repositorys.

Jede Klasse implementiert eine abstrakte Schnittstelle aus
``schnittstellen`` und enthält das gesamte SQL ihres Bereichs; Routen
und Services bleiben frei von SQL (ADR-01). Alle Anweisungen binden
Parameter, Werte werden nie in SQL-Text eingesetzt. Jeder Aufruf
öffnet eine eigene kurze Verbindung, damit gleichzeitige Anfragen
sich nur so kurz wie nötig gegenseitig sperren (ADR-02).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation, Lesbarkeit nach Review);
06.12.2026 (SqliteNutzerRepository.finde, #26);
07.12.2026 (Postleitzahl und Adresse der Hallen, #71);
07.12.2026 (Postleitzahlfilter in SqliteHalleRepository.liste, #73)
Bezug: REQ-01 bis REQ-05; NFR-04, NFR-06; ADR-01 bis ADR-03;
Issues #25, #26, #31
KI-Unterstützung: ChatGPT bei der Implementierung; Claude Code
(Opus) beim Review und bei der Überarbeitung von Dokumentation,
Zeilenumbrüchen und Hilfsfunktionen. Prüfung durch den
Projektverantwortlichen steht aus.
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

# Spaltenliste der Hallenabfragen. Eine feste Konstante, kein
# Eingabewert: Sie hält die drei SELECT-Anweisungen gleich, und die
# Parameterbindung aller Werte bleibt unberührt.
HALLE_SPALTEN = "id, name, stadt, plz, adresse"

# Die folgenden Hilfsfunktionen wandeln Ergebniszeilen explizit in
# Fachobjekte um. Datum und Uhrzeit liegen in SQLite als ISO-Text
# (YYYY-MM-DD bzw. HH:MM, Entwurf §5.1) und werden hier in date-
# bzw. time-Objekte übersetzt. Die explizite Zuordnung verhindert,
# dass eine Umbenennung im Schema erst spät als TypeError auffällt.


def _nutzer(row: sqlite3.Row) -> Nutzer:
    """Wandle eine Zeile der Tabelle ``nutzer`` in ein Fachobjekt."""
    return Nutzer(row["id"], row["email"], row["passwort_hash"])


def _halle(row: sqlite3.Row) -> Halle:
    """Wandle eine Zeile der Tabelle ``halle`` in ein Fachobjekt."""
    return Halle(
        row["id"], row["name"], row["stadt"], row["plz"], row["adresse"]
    )


def _zeitfenster(row: sqlite3.Row) -> Zeitfenster:
    """Wandle eine Zeile der Tabelle ``zeitfenster`` um."""
    return Zeitfenster(
        row["nummer"],
        time.fromisoformat(row["beginn"]),
        time.fromisoformat(row["ende"]),
    )


def _buchung(row: sqlite3.Row) -> Buchung:
    """Wandle eine Zeile der Tabelle ``buchung`` um."""
    return Buchung(
        row["id"],
        date.fromisoformat(row["datum"]),
        row["nutzer_id"],
        row["halle_id"],
        row["zeitfenster_nummer"],
    )


class SqliteNutzerRepository(NutzerRepository):
    """Liest vorhandene Nutzerkonten aus SQLite (REQ-01)."""

    def __init__(self, db_pfad: str) -> None:
        """Initialisiere das Repository.

        Args:
            db_pfad: Pfad zur initialisierten SQLite-Datenbank.
        """
        self._db_pfad = db_pfad

    def finde_nach_email(self, email: str) -> Nutzer | None:
        """Suche ein Konto anhand der E-Mail-Adresse.

        Args:
            email: Exakte E-Mail-Adresse des Kontos.

        Returns:
            Das Konto oder ``None``, wenn keines existiert.
        """
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT id, email, passwort_hash FROM nutzer "
                "WHERE email = ?",
                (email,),
            ).fetchone()
        return _nutzer(row) if row is not None else None

    def finde(self, nutzer_id: int) -> Nutzer | None:
        """Suche ein Konto anhand seiner ID.

        Args:
            nutzer_id: ID des Kontos.

        Returns:
            Das Konto oder ``None``, wenn keines existiert.
        """
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT id, email, passwort_hash FROM nutzer "
                "WHERE id = ?",
                (nutzer_id,),
            ).fetchone()
        return _nutzer(row) if row is not None else None


class SqliteHalleRepository(HalleRepository):
    """Liest Hallen aus SQLite, filtert nach Stadt und PLZ (REQ-02)."""

    def __init__(self, db_pfad: str) -> None:
        """Initialisiere das Repository.

        Args:
            db_pfad: Pfad zur initialisierten SQLite-Datenbank.
        """
        self._db_pfad = db_pfad

    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Liefere alle Hallen oder nur die zu den Filtern passenden.

        Args:
            stadt: Exakter Stadtname als Filter; ``None`` filtert
                nicht nach Stadt.
            plz: Exakte Postleitzahl als Filter; ``None`` filtert
                nicht nach Postleitzahl.

        Returns:
            Hallen aufsteigend nach ID; leer, wenn keine Halle
            zu den Filtern passt.
        """
        # Die WHERE-Klausel besteht nur aus festen Textbausteinen;
        # Stadt und PLZ gehen ausschließlich als gebundene Parameter
        # an SQLite. Hallen mit plz NULL (Demo-Hallen) schließt der
        # Vergleich "plz = ?" von selbst aus.
        bedingungen: list[str] = []
        werte: list[str] = []
        if stadt is not None:
            bedingungen.append("stadt = ?")
            werte.append(stadt)
        if plz is not None:
            bedingungen.append("plz = ?")
            werte.append(plz)
        filter_sql = (
            " WHERE " + " AND ".join(bedingungen) if bedingungen else ""
        )
        with verbindung(self._db_pfad) as conn:
            rows = conn.execute(
                f"SELECT {HALLE_SPALTEN} FROM halle{filter_sql} ORDER BY id",
                werte,
            ).fetchall()
        return [_halle(row) for row in rows]

    def finde(self, halle_id: int) -> Halle | None:
        """Suche eine Halle anhand ihrer ID.

        Args:
            halle_id: ID der Halle.

        Returns:
            Die Halle oder ``None``, wenn keine existiert.
        """
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                f"SELECT {HALLE_SPALTEN} FROM halle WHERE id = ?",
                (halle_id,),
            ).fetchone()
        return _halle(row) if row is not None else None


class SqliteZeitfensterRepository(ZeitfensterRepository):
    """Liest Zeitfenster ohne fest kodierte Anzahl oder Uhrzeiten.

    Alle Werte stammen aus der Tabelle ``zeitfenster``; andere
    gültige Startdaten erfordern daher keine Codeänderung
    (ADR-03, NFR-06).
    """

    def __init__(self, db_pfad: str) -> None:
        """Initialisiere das Repository.

        Args:
            db_pfad: Pfad zur initialisierten SQLite-Datenbank.
        """
        self._db_pfad = db_pfad

    def liste(self) -> list[Zeitfenster]:
        """Liefere alle hinterlegten Zeitfenster.

        Returns:
            Zeitfenster nach Beginn sortiert, bei gleichem Beginn
            nach Nummer.
        """
        with verbindung(self._db_pfad) as conn:
            # Die Textsortierung von "beginn" entspricht der
            # zeitlichen Reihenfolge, weil schema.sql das Format
            # HH:MM mit führender Null erzwingt.
            rows = conn.execute(
                "SELECT nummer, beginn, ende FROM zeitfenster "
                "ORDER BY beginn, nummer"
            ).fetchall()
        return [_zeitfenster(row) for row in rows]

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Suche ein Zeitfenster anhand seiner Nummer.

        Args:
            nummer: Fachliche Nummer des Zeitfensters.

        Returns:
            Das Zeitfenster oder ``None``, wenn keines existiert.
        """
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT nummer, beginn, ende FROM zeitfenster "
                "WHERE nummer = ?",
                (nummer,),
            ).fetchone()
        return _zeitfenster(row) if row is not None else None


class SqliteBuchungRepository(BuchungRepository):
    """Kapselt Buchungsabfragen und transaktionale Schreibvorgänge.

    Doppelbuchungen verhindert die UNIQUE-Regel der Tabelle
    ``buchung`` (ADR-02); Eigentümerprüfungen stecken direkt in den
    SQL-Bedingungen (REQ-05.3).
    """

    def __init__(self, db_pfad: str) -> None:
        """Initialisiere das Repository.

        Args:
            db_pfad: Pfad zur initialisierten SQLite-Datenbank.
        """
        self._db_pfad = db_pfad

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe, ob die Kombination bereits gebucht ist.

        Args:
            halle_id: ID der Halle.
            datum: Tag der Buchung.
            nummer: Nummer des Zeitfensters.

        Returns:
            ``True``, wenn für die Kombination eine Buchung
            existiert, sonst ``False``.
        """
        with verbindung(self._db_pfad) as conn:
            row = conn.execute(
                "SELECT 1 FROM buchung WHERE halle_id = ? "
                "AND datum = ? AND zeitfenster_nummer = ?",
                (halle_id, datum.isoformat(), nummer),
            ).fetchone()
        return row is not None

    def speichere(self, buchung: Buchung) -> Buchung:
        """Füge eine neue Buchung in einer Transaktion ein.

        Args:
            buchung: Neue Buchung mit ``id=None``.

        Returns:
            Eine neue Buchung mit der von SQLite vergebenen ID.

        Raises:
            ValueError: Wenn ``buchung.id`` bereits gesetzt ist;
                bestehende Buchungen werden nie überschrieben.
            ZeitfensterBelegtError: Wenn die UNIQUE-Regel für
                Halle, Datum und Zeitfenster verletzt ist.
            sqlite3.IntegrityError: Bei anderen Integritäts-
                verletzungen, z. B. unbekannter Halle (technischer
                Fehler, kein fachlicher Konflikt).
        """
        if buchung.id is not None:
            raise ValueError(
                "Nur neue Buchungen ohne ID können gespeichert werden."
            )
        try:
            with verbindung(self._db_pfad) as conn:
                # Kein vorheriges SELECT: Zwischen einer Prüfung
                # mit ist_belegt und diesem INSERT kann eine zweite
                # Anfrage dasselbe Zeitfenster buchen. Nur die
                # UNIQUE-Regel prüft und schreibt atomar und
                # garantiert so NFR-04 auch bei gleichzeitigen
                # Verbindungen (ADR-02, Entwurf §3).
                cursor = conn.execute(
                    "INSERT INTO buchung "
                    "(nutzer_id, halle_id, datum, zeitfenster_nummer) "
                    "VALUES (?, ?, ?, ?)",
                    (
                        buchung.nutzer_id,
                        buchung.halle_id,
                        buchung.datum.isoformat(),
                        buchung.zeitfenster_nummer,
                    ),
                )
                neue_id = cursor.lastrowid
        except sqlite3.IntegrityError as exc:
            # Nur der UNIQUE-Konflikt ist fachlich "belegt".
            # Fremdschlüssel- und CHECK-Verletzungen deuten auf
            # ungültige Eingaben oder Programmfehler und bleiben
            # technische Fehler.
            if exc.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
                raise ZeitfensterBelegtError(
                    "Das Zeitfenster ist bereits belegt."
                ) from exc
            raise
        return replace(buchung, id=neue_id)

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Liefere ausschließlich die Buchungen eines Nutzers.

        Args:
            nutzer_id: ID des angemeldeten Nutzers.

        Returns:
            Eigene Buchungen, sortiert nach Datum, Zeitfenster
            und ID; leer, wenn keine existieren.
        """
        with verbindung(self._db_pfad) as conn:
            rows = conn.execute(
                "SELECT id, datum, nutzer_id, halle_id, "
                "zeitfenster_nummer FROM buchung WHERE nutzer_id = ? "
                "ORDER BY datum, zeitfenster_nummer, id",
                (nutzer_id,),
            ).fetchall()
        return [_buchung(row) for row in rows]

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Lösche eine Buchung nur bei übereinstimmender Nutzer-ID.

        Args:
            buchung_id: ID der zu löschenden Buchung.
            nutzer_id: ID des angemeldeten Nutzers.

        Returns:
            ``True``, wenn genau eine eigene Buchung gelöscht
            wurde; ``False``, wenn sie fehlt oder fremd ist.
        """
        with verbindung(self._db_pfad) as conn:
            # Eigentümerprüfung und Löschen in einer Anweisung:
            # Ein getrenntes SELECT und DELETE wäre nicht atomar
            # (Entwurf §4).
            cursor = conn.execute(
                "DELETE FROM buchung WHERE id = ? AND nutzer_id = ?",
                (buchung_id, nutzer_id),
            )
            geloescht = cursor.rowcount == 1
        return geloescht
