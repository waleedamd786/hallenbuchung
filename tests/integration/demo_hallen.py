"""Modul demo_hallen: fiktive Demo-Hallen für isolierte Testdatenbanken.

Seit Issue #75 gehören die drei fiktiven Demo-Hallen nicht mehr zu den
Startdaten der Anwendung; angeboten werden nur noch die 30 realen
Hallen. Viele Integrationstests prüfen ihre fachlichen Ziele (Buchen,
Stornieren, Zeitfenster, Stadtfilter) aber mit diesem kleinen, festen
Bestand. Dieses Modul legt die Demo-Hallen deshalb ausschließlich in
der jeweiligen temporären Testdatenbank an, nie in einer regulären
Datenbank. Die Werte stehen hier bewusst als eigenes Testorakel und
werden nicht aus dem geprüften Code übernommen.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 09.12.2026
Bezug: Issue #75 (Entfernen der Demo-Hallen); Entwurf §5.2
KI-Unterstützung: Claude Code (Opus) bei der Implementierung. Prüfung
durch den Projektverantwortlichen steht aus.
"""

from hallenbuchung.repositories.datenbank import verbindung

# (id, name, stadt) der früheren Startdaten, ohne Anschrift (#71).
DEMO_HALLEN = (
    (1, "Demo-Halle Nord", "Flensburg"),
    (2, "Demo-Halle Süd", "Flensburg"),
    (3, "Demo-Halle West", "Heide"),
)


def fuege_demo_hallen_ein(db_pfad: str) -> None:
    """Lege die drei Demo-Hallen in einer Testdatenbank an.

    Vorbedingung: Die Datenbank ist mit ``initialisiere_datenbank``
    bzw. ``create_app`` angelegt. Achtung: Eine erneute
    Initialisierung derselben Datei entfernt Demo-Hallen ohne
    Buchungen wieder (Issue #75).

    Args:
        db_pfad: Pfad zur isolierten Testdatenbank.
    """
    with verbindung(db_pfad) as conn:
        conn.executemany(
            "INSERT INTO halle (id, name, stadt) VALUES (?, ?, ?)",
            DEMO_HALLEN,
        )
