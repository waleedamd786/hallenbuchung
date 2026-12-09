"""Modul datenbank: SQLite-Verbindungen und Schema-Initialisierung.

Kapselt das Öffnen von Verbindungen mit einheitlichen Einstellungen
(Fremdschlüssel, Transaktion, begrenzte Sperr-Wartezeit) und das
idempotente Anlegen von Schema und Startdaten aus ``schema.sql``.
Nur die Datenzugriffsschicht verwendet dieses Modul (ADR-01).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation, Konstanten nach Review)
Überarbeitet: 07.12.2026, Issue #71: Aktualisierung bestehender
Datenbanken um die Hallenspalten ``plz`` und ``adresse``.
Überarbeitet: 09.12.2026, Issue #75: Entfernen der drei fiktiven
Demo-Hallen aus bestehenden Datenbanken, sofern keine Buchung auf
sie verweist (Entscheidung des Projektverantwortlichen).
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

# Spalten, die Issue #71 der Tabelle halle hinzugefügt hat, mit
# derselben Definition wie in schema.sql. Datenbanken von vor #71
# erhalten sie per ALTER TABLE; ``CREATE TABLE IF NOT EXISTS`` würde
# eine vorhandene Tabelle sonst unverändert lassen, und das Einfügen
# der realen Hallen schlüge fehl. Die Werte sind feste Konstanten,
# keine Eingaben; deshalb ist das Zusammensetzen der Anweisung hier
# unbedenklich (SQLite erlaubt für Spaltennamen keine Parameter).
HALLE_NEUE_SPALTEN = (
    (
        "plz",
        (
            "TEXT CHECK (plz IS NULL OR "
            "plz GLOB '[0-9][0-9][0-9][0-9][0-9]')"
        ),
    ),
    ("adresse", "TEXT CHECK (adresse IS NULL OR trim(adresse) <> '')"),
)

# Die drei fiktiven Demo-Hallen der Startdaten bis #75 (Entwurf §5.2)
# als (id, name, stadt). Seit #75 bietet die Anwendung nur noch die
# 30 realen Hallen an. Nur Einträge, die in allen drei Werten
# übereinstimmen und keine Anschrift haben, gelten als Demo-Halle;
# so bleibt jede andere Halle unberührt.
DEMO_HALLEN = (
    (1, "Demo-Halle Nord", "Flensburg"),
    (2, "Demo-Halle Süd", "Flensburg"),
    (3, "Demo-Halle West", "Heide"),
)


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
    """Lege Schema und Startdaten an, ohne Buchungen zu löschen.

    Das Skript ist idempotent: Tabellen entstehen nur, wenn sie
    fehlen, und vorhandene Startdaten bleiben unverändert. Eine
    Datenbank von vor Issue #71 erhält vorher die neuen
    Hallenspalten; Nutzer und Buchungen bleiben erhalten. Danach
    werden die fiktiven Demo-Hallen aus der Zeit vor #75 entfernt,
    soweit keine Buchung auf sie verweist (``_entferne_demo_hallen``).
    Fehlende Elternverzeichnisse des Datenbankpfads werden angelegt.

    Args:
        db_pfad: Pfad zur SQLite-Datenbankdatei.

    Raises:
        sqlite3.Error: Wenn das Schema nicht angelegt werden kann;
            dann bleiben Tabellen und Daten unverändert. Bereits
            ergänzte leere Spalten bleiben bestehen und stören einen
            erneuten Versuch nicht.
    """
    Path(db_pfad).parent.mkdir(parents=True, exist_ok=True)
    with verbindung(db_pfad) as conn:
        _ergaenze_hallenspalten(conn)
        conn.executescript(SCHEMA_DATEI.read_text(encoding="utf-8"))
        _entferne_demo_hallen(conn)


def _ergaenze_hallenspalten(conn: sqlite3.Connection) -> None:
    """Ergänze fehlende Spalten aus #71 in einer bestehenden Tabelle.

    Bei einer neuen Datenbank gibt es die Tabelle noch nicht; dann
    legt ``schema.sql`` sie vollständig an, und hier geschieht
    nichts. Vorhandene Spalten werden nie verändert, sodass ein
    wiederholter Aufruf wirkungslos bleibt.

    Args:
        conn: Offene Verbindung zur Datenbank.
    """
    vorhanden = {
        zeile["name"] for zeile in conn.execute("PRAGMA table_info(halle)")
    }
    if not vorhanden:
        return
    for spalte, definition in HALLE_NEUE_SPALTEN:
        if spalte not in vorhanden:
            conn.execute(f"ALTER TABLE halle ADD COLUMN {spalte} {definition}")


def _entferne_demo_hallen(conn: sqlite3.Connection) -> None:
    """Entferne die fiktiven Demo-Hallen ohne Buchungen (Issue #75).

    Neue Datenbanken enthalten sie nicht mehr; ältere erhalten sie
    aus den Startdaten bis #75. Eine Demo-Halle, auf die noch eine
    Buchung verweist, bleibt bestehen, damit keine Buchung verloren
    geht: Sie bleibt in "Meine Buchungen" sichtbar und stornierbar
    und wird bei einer späteren Initialisierung ohne Buchung
    entfernt. Ein wiederholter Aufruf ist wirkungslos.

    Args:
        conn: Offene Verbindung zur Datenbank mit angelegtem Schema.
    """
    # Die Bedingung auf Buchungen steht in derselben Anweisung wie
    # das Löschen. Eine getrennte Prüfung vorher wäre nicht atomar;
    # zudem würde der Fremdschlüssel das Löschen einer gebuchten
    # Halle ohnehin mit einem Fehler abbrechen.
    conn.executemany(
        "DELETE FROM halle WHERE id = ? AND name = ? AND stadt = ? "
        "AND plz IS NULL AND adresse IS NULL "
        "AND NOT EXISTS (SELECT 1 FROM buchung "
        "WHERE buchung.halle_id = halle.id)",
        DEMO_HALLEN,
    )
