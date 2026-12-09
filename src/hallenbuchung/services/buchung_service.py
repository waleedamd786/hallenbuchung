"""Modul buchung_service: Zeitfenster buchen und Buchungen verwalten.

Der BuchungService prüft eine Buchungsanfrage fachlich (Datum,
Halle, Zeitfenster, aktuelle Belegung) und speichert sie über die
abstrakte Schnittstelle ``BuchungRepository``. Er enthält weder SQL
noch HTTP-Logik (ADR-01); die Nutzer-ID erhält er von der Route aus
der geprüften Session (Entwurf §2.1). Außerdem liefert er die
eigenen Buchungen und storniert eine eigene Buchung (REQ-05).

Das Modul ist zugleich die zentrale Datumsquelle der Anwendung
(Entwurf §2.2): Es legt die Anwendungszeitzone Europe/Berlin fest
und liefert das heutige Kalenderdatum für die Buchungsregel
(REQ-04.4) und für die Datumslinks der Zeitfensterseite (NFR-02).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-04.1, REQ-04.2; US-04; UC-04, UC-07; AK-04.1, AK-04.2,
AK-04.4; NFR-04, NFR-05, NFR-06; QS-04, QS-05; ADR-01 bis ADR-03;
Entwurf §2, §3; Issue #29
Überarbeitet: 07.12.2026, Issue #29: vergangene Tage ablehnen,
Datumsgeber in Europe/Berlin (REQ-04.4; UC-04 3a; AK-04.5 bis
AK-04.7; Entwurf §2.1, §2.2)
Überarbeitet: 07.12.2026, Issue #30: eigene Buchungen anzeigen und
stornieren (REQ-05.1 bis REQ-05.3; US-05; UC-05, UC-06; AK-05.1 bis
AK-05.3; Entwurf §2, §2.1, §4)
Überarbeitet: 09.12.2026, Issue #75 (R75-09, vom
Projektverantwortlichen freigegebene Korrektur): ehemalige
Demo-Hallen sind nicht mehr buchbar; Anzeigen und Stornieren
bestehender Buchungen bleiben unverändert.
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach den
Arbeitsaufträgen zu #29, #30 und #75. Prüfung durch den
Projektverantwortlichen steht aus.
"""

from collections.abc import Callable
from datetime import date, datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from hallenbuchung.fehler import (
    BuchungNichtVerfuegbarError,
    UngueltigeAuswahlError,
    VergangenerTagError,
    ZeitfensterBelegtError,
)
from hallenbuchung.models import Buchung
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)

# Verbindliche Anwendungszeitzone (REQ-04.4). Ein fester UTC-Versatz
# wäre falsch, weil er die Sommerzeit nicht abbildet.
ANWENDUNGSZEITZONE = "Europe/Berlin"

# Liefert das heutige Kalenderdatum; Tests übergeben eine Funktion
# mit festem Datum und sind so unabhängig von der Systemuhr.
Datumsgeber = Callable[[], date]


def anwendungszeitzone() -> ZoneInfo:
    """Lade die Anwendungszeitzone Europe/Berlin.

    Returns:
        Die Zeitzone aus der Zeitzonendatenbank.

    Raises:
        RuntimeError: Wenn die Zeitzonendaten fehlen, etwa unter
            Windows ohne das Paket ``tzdata``.
    """
    try:
        return ZoneInfo(ANWENDUNGSZEITZONE)
    except ZoneInfoNotFoundError as fehler:
        raise RuntimeError(
            f"Zeitzonendaten für {ANWENDUNGSZEITZONE} fehlen. Bitte die "
            "Abhängigkeiten aus requirements.txt installieren (tzdata)."
        ) from fehler


def heute_in_anwendungszeitzone() -> date:
    """Liefere das heutige Kalenderdatum in Europe/Berlin.

    Standard-Datumsgeber des BuchungService. Die Uhrzeit wird
    bewusst verworfen: REQ-04.4 vergleicht nur Kalenderdaten.

    Raises:
        RuntimeError: Wenn die Zeitzonendaten fehlen.
    """
    return datetime.now(anwendungszeitzone()).date()


class BuchungService:
    """Bucht Zeitfenster und verwaltet eigene Buchungen.

    Buchen gemäß REQ-04, Anzeigen und Stornieren gemäß REQ-05.
    """

    def __init__(
        self,
        halle_repository: HalleRepository,
        zeitfenster_repository: ZeitfensterRepository,
        buchung_repository: BuchungRepository,
        heute: Datumsgeber = heute_in_anwendungszeitzone,
    ) -> None:
        """Initialisiere den Service.

        Args:
            halle_repository: Lesender Zugriff auf Hallen.
            zeitfenster_repository: Lesender Zugriff auf die
                hinterlegten Zeitfenster.
            buchung_repository: Belegungsprüfung und atomare
                Speicherung von Buchungen.
            heute: Liefert das heutige Kalenderdatum; Standard ist
                das Datum in Europe/Berlin, Tests geben es fest vor.
        """
        self._halle_repository = halle_repository
        self._zeitfenster_repository = zeitfenster_repository
        self._repository = buchung_repository
        self._heute = heute

    def heute(self) -> date:
        """Liefere das heutige Anwendungsdatum.

        Dieselbe Quelle nutzt die Route für die Datumslinks, damit
        Links und Buchungsregel nie voneinander abweichen.

        Returns:
            Das Kalenderdatum des Datumsgebers.
        """
        return self._heute()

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
            VergangenerTagError: Wenn ``datum`` vor dem heutigen
                Kalenderdatum liegt (REQ-04.4); dann wird kein
                Repository abgefragt.
            UngueltigeAuswahlError: Wenn Halle oder Zeitfenster
                nicht existieren oder die Halle eine ehemalige
                Demo-Halle ist (R75-09).
            ZeitfensterBelegtError: Wenn das Zeitfenster schon
                gebucht ist oder eine gleichzeitige Anfrage es
                zuerst gespeichert hat (REQ-04.2, NFR-04).
            sqlite3.Error: Bei technischen Datenbankfehlern; sie
                werden bewusst nicht als Belegung gemeldet.
        """
        # REQ-04.4, UC-04 Schritt 3: Die Regel steht hier und nicht
        # in der Route oder im HTML, damit auch direkt gesendete
        # POST-Anfragen sie nicht umgehen. Sie steht vor allen
        # Repository-Zugriffen: Für einen vergangenen Tag wird weder
        # die Belegung geprüft noch gespeichert. Heute bleibt
        # buchbar, auch wenn die Uhrzeit eines Fensters vorbei ist.
        if datum < self.heute():
            raise VergangenerTagError(f"Vergangener Tag {datum}")
        halle = self._halle_repository.finde(halle_id)
        # R75-09: Ehemalige Demo-Hallen erscheinen nicht mehr in der
        # Übersicht. Die Regel steht trotzdem hier, damit auch direkt
        # gesendete POST-Anfragen keine neue Buchung anlegen; alte
        # Buchungen bleiben davon unberührt.
        if halle is None or halle.ist_ehemalige_demo_halle:
            raise UngueltigeAuswahlError(f"Halle {halle_id} nicht buchbar")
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

    def eigene_buchungen(self, nutzer_id: int) -> list[Buchung]:
        """Liefere ausschließlich die Buchungen des Nutzers (REQ-05.1).

        Vorbedingung: ``nutzer_id`` stammt aus einer gültigen
        Session; fremde Buchungen gibt das Repository nicht zurück
        (REQ-05.3).

        Args:
            nutzer_id: ID des angemeldeten Nutzers.

        Returns:
            Die eigenen Buchungen, sortiert nach Datum und
            Zeitfenster; leer, wenn keine existieren.

        Raises:
            sqlite3.Error: Bei technischen Datenbankfehlern.
        """
        return self._repository.liste_fuer_nutzer(nutzer_id)

    def storniere(self, buchung_id: int, nutzer_id: int) -> None:
        """Storniere eine eigene Buchung (REQ-05.2, REQ-05.3).

        Nebenwirkung bei Erfolg: Die Buchung ist gelöscht und das
        Zeitfenster wieder frei. Es gilt keine Stornierungsfrist;
        die Datumsregel aus REQ-04.4 betrifft nur neue Buchungen.

        Args:
            buchung_id: ID der zu stornierenden Buchung.
            nutzer_id: ID des angemeldeten Nutzers aus der Session.

        Raises:
            BuchungNichtVerfuegbarError: Wenn die Buchung nicht
                (mehr) existiert oder einem anderen Nutzer gehört;
                dann bleibt der Datenbestand unverändert.
            sqlite3.Error: Bei technischen Datenbankfehlern; sie
                werden bewusst nicht als fehlende Buchung gemeldet.
        """
        # Kein vorheriges Laden der Buchung: Eigentümerprüfung und
        # Löschen geschehen in loesche_eigene in einer Anweisung
        # (Entwurf §4). Ein getrenntes Prüfen und Löschen wäre nicht
        # atomar; zwei gleichzeitige Stornierungen könnten sonst
        # beide als erfolgreich gemeldet werden. Fehlend und fremd
        # sind bewusst ein Fall, damit niemand erkennt, ob eine
        # fremde Buchungs-ID existiert.
        if not self._repository.loesche_eigene(buchung_id, nutzer_id):
            raise BuchungNichtVerfuegbarError(
                f"Buchung {buchung_id} nicht verfügbar"
            )
