"""Abstrakte Repository-Schnittstellen für REQ-01 bis REQ-05, ADR-01.

KI: ChatGPT unterstützte die Implementierung gemäß Klassendiagramm.
"""

from abc import ABC, abstractmethod
from datetime import date

from hallenbuchung.models import Buchung, Halle, Nutzer, Zeitfenster


class NutzerRepository(ABC):
    """Zugriff auf vorhandene Nutzerkonten."""

    @abstractmethod
    def finde_nach_email(self, email: str) -> Nutzer | None:
        """Liefere das Konto oder None."""


class HalleRepository(ABC):
    """Zugriff auf Hallen."""

    @abstractmethod
    def liste(self, stadt: str | None = None) -> list[Halle]:
        """Liefere alle Hallen oder filtere nach Stadt."""

    @abstractmethod
    def finde(self, halle_id: int) -> Halle | None:
        """Liefere eine Halle oder None."""


class ZeitfensterRepository(ABC):
    """Zugriff auf datengetriebene Zeitfenster."""

    @abstractmethod
    def liste(self) -> list[Zeitfenster]:
        """Liefere die Zeitfenster in zeitlicher Reihenfolge."""

    @abstractmethod
    def finde(self, nummer: int) -> Zeitfenster | None:
        """Liefere ein Zeitfenster oder None."""


class BuchungRepository(ABC):
    """Zugriff auf Buchungen mit Integritäts- und Eigentümerregeln."""

    @abstractmethod
    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe, ob die Kombination bereits gebucht ist."""

    @abstractmethod
    def speichere(self, buchung: Buchung) -> Buchung:
        """Speichere eine neue Buchung oder melde einen Konflikt."""

    @abstractmethod
    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Liefere nur Buchungen des angegebenen Nutzers."""

    @abstractmethod
    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Lösche atomar eine eigene Buchung und melde den Erfolg."""
