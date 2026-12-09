"""Modul demo_hallen: fiktive Hallen für isolierte Testdatenbanken.

Seit Issue #75 gehören die drei fiktiven Demo-Hallen nicht mehr zu den
Startdaten der Anwendung; angeboten werden nur noch die 30 realen
Hallen. Viele Integrationstests prüfen ihre fachlichen Ziele (Buchen,
Stornieren, Zeitfenster, Stadtfilter) aber mit diesem kleinen, festen
Bestand. Dieses Modul legt die Demo-Hallen deshalb ausschließlich in
der jeweiligen temporären Testdatenbank an, nie in einer regulären
Datenbank. Die Werte stehen hier bewusst als eigenes Testorakel und
werden nicht aus dem geprüften Code übernommen.

Seit R75-09 sind die exakten Demo-Hallen als ehemalige Demo-Hallen
weder sichtbar noch buchbar. Tests, die eine kleine, gewöhnliche
Hallenauswahl brauchen, legen deshalb ``TESTHALLEN`` an: gleiche
IDs und Städte, ohne Anschrift, aber mit anderen Namen. Die exakten
``DEMO_HALLEN`` nutzen nur noch Tests für Altbestände.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 09.12.2026
Überarbeitet: 09.12.2026, Issue #75 (R75-09): ``TESTHALLEN`` und
``fuege_testhallen_ein`` ergänzt.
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

# Gewöhnliche fiktive Hallen für Tests ohne Altbestandsbezug. Sie
# unterscheiden sich von den Demo-Hallen nur im Namen und gelten
# deshalb nicht als ehemalige Demo-Hallen.
TESTHALLEN = (
    (1, "Testhalle Nord", "Flensburg"),
    (2, "Testhalle Süd", "Flensburg"),
    (3, "Testhalle West", "Heide"),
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
    _fuege_hallen_ein(db_pfad, DEMO_HALLEN)


def fuege_testhallen_ein(db_pfad: str) -> None:
    """Lege die drei gewöhnlichen Testhallen in einer Testdatenbank an.

    Vorbedingung wie bei ``fuege_demo_hallen_ein``. Die Testhallen
    sind sichtbar und buchbar; eine erneute Initialisierung lässt
    sie unverändert.

    Args:
        db_pfad: Pfad zur isolierten Testdatenbank.
    """
    _fuege_hallen_ein(db_pfad, TESTHALLEN)


def _fuege_hallen_ein(
    db_pfad: str, hallen: tuple[tuple[int, str, str], ...]
) -> None:
    """Füge Hallen ohne Anschrift als (id, name, stadt) ein."""
    with verbindung(db_pfad) as conn:
        conn.executemany(
            "INSERT INTO halle (id, name, stadt) VALUES (?, ?, ?)",
            hallen,
        )
