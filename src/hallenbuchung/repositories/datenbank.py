"""SQLite-Verbindungen und initiales Schema (ADR-02, ADR-03).

KI: ChatGPT unterstützte die Implementierung für REQ-01 bis REQ-05.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def verbindung(db_pfad: str) -> Iterator[sqlite3.Connection]:
    """Öffne eine Verbindung mit Fremdschlüsseln und Transaktionsschutz."""
    conn = sqlite3.connect(db_pfad, timeout=5.0)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        with conn:
            yield conn
    finally:
        conn.close()


def initialisiere_datenbank(db_pfad: str) -> None:
    """Lege das Schema und Demo-Startdaten an, ohne Buchungen zu löschen."""
    Path(db_pfad).parent.mkdir(parents=True, exist_ok=True)
    schema = Path(__file__).resolve().parents[1] / "schema.sql"
    with verbindung(db_pfad) as conn:
        conn.executescript(schema.read_text(encoding="utf-8"))
