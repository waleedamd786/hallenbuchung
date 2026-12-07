"""Modul schnittstellen: abstrakte Repository-Schnittstellen.

Die abstrakten Klassen trennen die Services von der konkreten
Datenhaltung (ADR-01). Services hängen nur von diesen Schnittstellen
ab und lassen sich daher mit Testattrappen isoliert prüfen (NFR-05).
Die Docstrings beschreiben den Vertrag, den jede Implementierung und
jede Testattrappe einhalten muss.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation nach Review); 06.12.2026
(NutzerRepository.finde für die Anmeldung, #26); 07.12.2026
(HalleRepository.liste mit optionalem Postleitzahlfilter, #73)
Bezug: REQ-01 bis REQ-05; NFR-04, NFR-05; ADR-01;
Issues #25, #26, #31
KI-Unterstützung: ChatGPT bei der Implementierung gemäß
Klassendiagramm; Claude Code (Opus) beim Review und bei der
Überarbeitung der Dokumentation. Prüfung durch den
Projektverantwortlichen steht aus.
"""

from abc import ABC, abstractmethod
from datetime import date

from hallenbuchung.models import Buchung, Halle, Nutzer, Zeitfenster


class NutzerRepository(ABC):
    """Lesender Zugriff auf vorhandene Nutzerkonten (REQ-01)."""

    @abstractmethod
    def finde_nach_email(self, email: str) -> Nutzer | None:
        """Suche ein Konto anhand der E-Mail-Adresse.

        Args:
            email: Exakte E-Mail-Adresse des Kontos.

        Returns:
            Das Konto oder ``None``, wenn keines existiert.
        """

    @abstractmethod
    def finde(self, nutzer_id: int) -> Nutzer | None:
        """Suche ein Konto anhand seiner ID.

        Dient dazu, den angemeldeten Nutzer aus der in der Session
        gespeicherten ID zu laden (Entwurf §2.1, #26).

        Args:
            nutzer_id: ID des Kontos.

        Returns:
            Das Konto oder ``None``, wenn keines existiert.
        """


class HalleRepository(ABC):
    """Lesender Zugriff auf Hallen (REQ-02)."""

    @abstractmethod
    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Liefere alle Hallen oder nur die zu den Filtern passenden.

        Beide Filter sind optional; sind beide gesetzt, muss eine
        Halle beide erfüllen (UND-Verknüpfung). Hallen ohne
        Postleitzahl passen nie zu einem Postleitzahlfilter.

        Args:
            stadt: Exakter Stadtname als Filter; ``None`` filtert
                nicht nach Stadt.
            plz: Exakte, bereits geprüfte Postleitzahl als Filter;
                ``None`` filtert nicht nach Postleitzahl.

        Returns:
            Hallen in stabiler Reihenfolge; eine leere Liste,
            wenn keine Halle zu den Filtern passt.
        """

    @abstractmethod
    def finde(self, halle_id: int) -> Halle | None:
        """Suche eine Halle anhand ihrer ID.

        Args:
            halle_id: ID der Halle.

        Returns:
            Die Halle oder ``None``, wenn keine existiert.
        """


class ZeitfensterRepository(ABC):
    """Lesender Zugriff auf datengetriebene Zeitfenster (ADR-03)."""

    @abstractmethod
    def liste(self) -> list[Zeitfenster]:
        """Liefere alle hinterlegten Zeitfenster.

        Returns:
            Zeitfenster in zeitlicher Reihenfolge. Anzahl und
            Uhrzeiten stammen nur aus den Startdaten.
        """

    @abstractmethod
    def finde(self, nummer: int) -> Zeitfenster | None:
        """Suche ein Zeitfenster anhand seiner Nummer.

        Args:
            nummer: Fachliche Nummer des Zeitfensters.

        Returns:
            Das Zeitfenster oder ``None``, wenn keines existiert.
        """


class BuchungRepository(ABC):
    """Zugriff auf Buchungen mit Integritäts- und Eigentümerregeln."""

    @abstractmethod
    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe, ob die Kombination bereits gebucht ist.

        Das Ergebnis ist nur eine Momentaufnahme und begründet kein
        exklusives Buchungsrecht. Den Schutz vor Doppelbuchungen
        garantiert erst ``speichere``.

        Args:
            halle_id: ID der Halle.
            datum: Tag der Buchung.
            nummer: Nummer des Zeitfensters.

        Returns:
            ``True``, wenn für die Kombination eine Buchung
            existiert, sonst ``False``.
        """

    @abstractmethod
    def speichere(self, buchung: Buchung) -> Buchung:
        """Speichere eine neue Buchung atomar.

        Args:
            buchung: Neue Buchung mit ``id=None``.

        Returns:
            Eine neue Buchung mit der vergebenen ID.

        Raises:
            ValueError: Wenn ``buchung.id`` bereits gesetzt ist.
            ZeitfensterBelegtError: Wenn Halle, Datum und
                Zeitfenster bereits gebucht sind, auch bei
                gleichzeitigem Zugriff (NFR-04).
        """

    @abstractmethod
    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Liefere ausschließlich die Buchungen eines Nutzers.

        Args:
            nutzer_id: ID des angemeldeten Nutzers.

        Returns:
            Eigene Buchungen, sortiert nach Datum und
            Zeitfenster; leer, wenn keine existieren.
        """

    @abstractmethod
    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Lösche atomar eine Buchung, sofern sie dem Nutzer gehört.

        Args:
            buchung_id: ID der zu löschenden Buchung.
            nutzer_id: ID des angemeldeten Nutzers.

        Returns:
            ``True``, wenn genau eine eigene Buchung gelöscht
            wurde; ``False``, wenn die Buchung fehlt oder fremd
            ist. Dann bleibt der Datenbestand unverändert
            (REQ-05.3).
        """
