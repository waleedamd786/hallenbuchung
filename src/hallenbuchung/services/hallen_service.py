"""Modul hallen_service: Hallenübersicht und Stadtfilter.

Der HallenService liefert die vorhandenen Hallen, auf Wunsch nur die
Hallen einer Stadt. Er kennt nur die abstrakte Schnittstelle
``HalleRepository`` und enthält weder SQL noch HTTP-Logik (ADR-01).
Zeitfenster und Belegungsstatus (REQ-03) folgen mit Issue #28; erst
dann erhält der Service die weiteren Repositorys aus Entwurf §2.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-02.1, REQ-02.2; US-02; UC-02, UC-08; AK-02.1, AK-02.2;
NFR-01 (Rahmen, Nachweis mit #28); ADR-01; Entwurf §2; Issue #27
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
Arbeitsauftrag zu Issue #27. Prüfung durch den
Projektverantwortlichen steht aus.
"""

from hallenbuchung.models import Halle
from hallenbuchung.repositories.schnittstellen import HalleRepository


class HallenService:
    """Zeigt Hallen an und filtert sie nach Stadt (REQ-02)."""

    def __init__(self, halle_repository: HalleRepository) -> None:
        """Initialisiere den Service.

        Args:
            halle_repository: Lesender Zugriff auf Hallen.
        """
        self._halle_repository = halle_repository

    def hallen_anzeigen(self, stadt: str | None) -> list[Halle]:
        """Liefere alle Hallen oder nur die Hallen einer Stadt.

        Args:
            stadt: Gewählter Stadtname. ``None``, eine leere oder nur
                aus Leerzeichen bestehende Angabe bedeutet „kein
                Filter“. Sonst wird der Name ohne Randleerzeichen
                exakt verglichen.

        Returns:
            Hallen in der stabilen Reihenfolge des Repositorys; eine
            leere Liste, wenn keine Halle in der Stadt liegt.
        """
        # Ein leeres Auswahlfeld ("Alle Städte") kommt als leerer
        # Text an. Als Filter auf "" ergäbe es eine leere Liste statt
        # der Gesamtübersicht, deshalb gilt es als "kein Filter".
        stadtfilter = stadt.strip() if stadt is not None else ""
        return self._halle_repository.liste(stadtfilter or None)
