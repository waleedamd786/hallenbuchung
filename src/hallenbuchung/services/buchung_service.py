"""Modul buchung_service: Zeitfenster buchen ohne Doppelbuchungen.

Der BuchungService prüft eine Buchungsanfrage fachlich (Halle,
Zeitfenster, aktuelle Belegung) und speichert sie über die abstrakte
Schnittstelle ``BuchungRepository``. Er enthält weder SQL noch
HTTP-Logik (ADR-01); die Nutzer-ID erhält er von der Route aus der
geprüften Session (Entwurf §2.1). Eigene Buchungen anzeigen und
stornieren (REQ-05) folgen mit Issue #30.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-04.1, REQ-04.2; US-04; UC-04, UC-07; AK-04.1, AK-04.2,
AK-04.4; NFR-04, NFR-05, NFR-06; QS-04, QS-05; ADR-01 bis ADR-03;
Entwurf §2, §3; Issue #29
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
Arbeitsauftrag zu #29. Prüfung durch den Projektverantwortlichen
steht aus.
"""

from datetime import date

from hallenbuchung.fehler import (
    UngueltigeAuswahlError,
    ZeitfensterBelegtError,
)
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)


class BuchungService:
    """Bucht freie Zeitfenster für angemeldete Nutzer (REQ-04)."""

    def __init__(
        self,
        halle_repository: HalleRepository,
        zeitfenster_repository: ZeitfensterRepository,
        buchung_repository: BuchungRepository,
    ) -> None:
        """Initialisiere den Service.

        Args:
            halle_repository: Lesender Zugriff auf Hallen.
            zeitfenster_repository: Lesender Zugriff auf die
                hinterlegten Zeitfenster.
            buchung_repository: Belegungsprüfung und atomare
                Speicherung von Buchungen.
        """
        self._halle_repository = halle_repository
        self._zeitfenster_repository = zeitfenster_repository
        self._repository = buchung_repository

    def buche(
        self, nutzer_id: int, halle_id: int, datum: date, nummer: int
    ) -> Buchung:
        """Buche ein freies Zeitfenster einer Halle an einem Tag.

        Vorbedingung: ``nutzer_id`` stammt aus einer gültigen
        Session, nie aus einer Formulareingabe (REQ-04.3).

        Args:
            nutzer_id: ID des angemeldeten Nutzers.
            halle_id: ID der gewählten Halle.
            datum: Gewählter Tag.
            nummer: Nummer des Zeitfensters laut Startdaten.

        Returns:
            Die gespeicherte Buchung mit der vergebenen ID.

        Raises:
            UngueltigeAuswahlError: Wenn Halle oder Zeitfenster
                nicht existieren.
            ZeitfensterBelegtError: Wenn das Zeitfenster schon
                gebucht ist oder eine gleichzeitige Anfrage es
                zuerst gespeichert hat (REQ-04.2, NFR-04).
            sqlite3.Error: Bei technischen Datenbankfehlern; sie
                werden bewusst nicht als Belegung gemeldet.
        """
        if self._halle_repository.finde(halle_id) is None:
            raise UngueltigeAuswahlError(f"Unbekannte Halle {halle_id}")
        # Gültig ist jede Nummer, die in den Startdaten steht; es gibt
        # keinen fest kodierten Bereich 1 bis 5 (ADR-03, NFR-06).
        if self._zeitfenster_repository.finde(nummer) is None:
            raise UngueltigeAuswahlError(f"Unbekanntes Zeitfenster {nummer}")
        # Die Vorprüfung (UC-07) erspart im Normalfall einen
        # vergeblichen Schreibversuch. Sie allein schützt aber nicht:
        # Zwei gleichzeitige Anfragen können beide "frei" sehen. Den
        # Ausschluss garantiert erst die UNIQUE-Regel in speichere,
        # die einen Konflikt ebenfalls als ZeitfensterBelegtError
        # meldet (ADR-02, Entwurf §3).
        if self._repository.ist_belegt(halle_id, datum, nummer):
            raise ZeitfensterBelegtError(
                "Das Zeitfenster ist bereits belegt."
            )
        neue_buchung = Buchung(None, datum, nutzer_id, halle_id, nummer)
        return self._repository.speichere(neue_buchung)
