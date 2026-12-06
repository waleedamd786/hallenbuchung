"""Modul datenbank: SQLite-Verbindungen und Schema-Initialisierung.

Kapselt das Öffnen von Verbindungen mit einheitlichen Einstellungen
(Fremdschlüssel, Transaktion, begrenzte Sperr-Wartezeit) und das
idempotente Anlegen von Schema und Startdaten aus ``schema.sql``.
Nur die Datenzugriffsschicht verwendet dieses Modul (ADR-01).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation, Konstanten nach Review)
Bezug: REQ-01 bis REQ-05; NFR-04, NFR-06; ADR-02, ADR-03;
Issues #25, #31
KI-Unterstützung: ChatGPT bei der Implementierung; Claude Code
(Opus) beim Review und bei der Überarbeitung von Dokumentation und
Konstanten. Prüfung durch den Projektverantwortlichen steht aus.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

# Begrenzte Wartezeit, falls eine andere Verbindung gerade schreibt
# (Entwurf §3). Danach meldet SQLite "database is locked" als
# technischen Fehler. Eine automatische Wiederholung ist bewusst
# nicht vorgesehen: Ein endgültiger Fehler darf nie als erfolgreiche
# Buchung erscheinen, und fünf Sekunden decken die kurzen
# Schreibvorgänge dieser Anwendung reichlich ab.
SPERR_WARTEZEIT_SEKUNDEN = 5.0

# Das Schema liegt im Paket neben den Modulen, damit es unabhängig
# vom Arbeitsverzeichnis gefunden wird.
SCHEMA_DATEI = Path(__file__).resolve().parents[1] / "schema.sql"


@contextmanager
def verbindung(db_pfad: str) -> Iterator[sqlite3.Connection]:
    """Öffne eine SQLite-Verbindung als atomare Transaktion.

    Alle Anweisungen im ``with``-Block bilden eine Transaktion:
    Commit bei normalem Ende, Rollback bei einer Ausnahme. Die
    Verbindung wird in jedem Fall geschlossen.

    Args:
        db_pfad: Pfad zur SQLite-Datenbankdatei.

    Yields:
        Verbindung mit aktivierten Fremdschlüsseln und
        ``sqlite3.Row`` als Zeilentyp (Zugriff per Spaltenname).

    Raises:
        sqlite3.Error: Bei technischen Datenbankfehlern; die
            Transaktion ist dann zurückgerollt.
    """
    conn = sqlite3.connect(db_pfad, timeout=SPERR_WARTEZEIT_SEKUNDEN)
    try:
        conn.row_factory = sqlite3.Row
        # SQLite prüft Fremdschlüssel nur, wenn dies für jede
        # Verbindung einzeln eingeschaltet wird (ADR-02).
        conn.execute("PRAGMA foreign_keys = ON")
        # "with conn" steuert nur Commit und Rollback, schließt die
        # Verbindung aber nicht. Das übernimmt der finally-Block,
        # damit auch nach Fehlern keine Dateisperre offen bleibt.
        with conn:
            yield conn
    finally:
        conn.close()


def initialisiere_datenbank(db_pfad: str) -> None:
    """Lege Schema und Demo-Startdaten an, ohne Buchungen zu löschen.

    Das Skript ist idempotent: Tabellen entstehen nur, wenn sie
    fehlen, und vorhandene Startdaten bleiben unverändert. Fehlende
    Elternverzeichnisse des Datenbankpfads werden angelegt.

    Args:
        db_pfad: Pfad zur SQLite-Datenbankdatei.

    Raises:
        sqlite3.Error: Wenn das Schema nicht angelegt werden kann;
            dann bleibt die Datenbank unverändert.
    """
    Path(db_pfad).parent.mkdir(parents=True, exist_ok=True)
    with verbindung(db_pfad) as conn:
        conn.executescript(SCHEMA_DATEI.read_text(encoding="utf-8"))
