"""Modul hallen_service: Hallenübersicht, Zeitfenster und Belegung.

Der HallenService liefert die vorhandenen Hallen, auf Wunsch nur die
Hallen einer Stadt (REQ-02), und für eine Halle und ein Datum die
hinterlegten Zeitfenster mit ihrem Belegungsstatus (REQ-03). Er
kennt nur die abstrakten Repository-Schnittstellen und enthält weder
SQL noch HTTP-Logik (ADR-01). Anzahl und Uhrzeiten der Zeitfenster
stammen ausschließlich aus den Startdaten (ADR-03, NFR-06).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-02.1, REQ-02.2; US-02; UC-02, UC-08; AK-02.1, AK-02.2;
ADR-01; Entwurf §2; Issue #27
Überarbeitet: 07.12.2026, Issue #28: Zeitfenster und Belegungsstatus
(REQ-03.1, REQ-03.2; US-03; UC-03; AK-03.1, AK-03.2; NFR-01, NFR-06;
ADR-02, ADR-03); Konstruktor um ZeitfensterRepository und
BuchungRepository ergänzt (freigegebener Umsetzungsschritt R27-04).
Überarbeitet: 07.12.2026, Issue #73: optionaler Postleitzahlfilter in
``hallen_anzeigen`` mit fachlicher Prüfung der Eingabe (REQ-02.3,
REQ-02.4; AK-02.3 bis AK-02.6; nachträgliche, vom
Projektverantwortlichen freigegebene Erweiterung).
Überarbeitet: 09.12.2026, Issue #75 (R75-09, vom
Projektverantwortlichen freigegebene Korrektur): ehemalige
Demo-Hallen erscheinen nicht in der Übersicht und haben keine
Zeitfensteransicht; ``halle_einer_buchung`` liefert sie weiter für
die Anzeige bestehender Buchungen.
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach den
Arbeitsaufträgen zu #27, #28, #73 und #75. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
from datetime import date

from hallenbuchung.fehler import (
    UngueltigeAuswahlError,
    UngueltigePostleitzahlError,
)
from hallenbuchung.models import Halle, Zeitfenster
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)

# Genau fünf ASCII-Ziffern (REQ-02.4). Bewusst [0-9] statt \d: \d
# erkennt in Python auch andere Unicode-Ziffern, etwa vollbreite
# oder arabisch-indische, die keine deutsche Postleitzahl bilden.
POSTLEITZAHL_MUSTER = re.compile(r"[0-9]{5}")


def pruefe_postleitzahl(eingabe: str | None) -> str | None:
    """Prüfe eine Postleitzahleingabe und bereinige sie (REQ-02.4).

    Args:
        eingabe: Text aus dem Suchfeld oder ``None``.

    Returns:
        Die Postleitzahl ohne Randleerzeichen als Zeichenkette,
        damit führende Nullen erhalten bleiben; ``None``, wenn die
        Eingabe fehlt oder leer ist (kein Postleitzahlfilter).

    Raises:
        UngueltigePostleitzahlError: Wenn die Eingabe nicht leer ist
            und nicht aus genau fünf ASCII-Ziffern besteht.
    """
    text = eingabe.strip() if eingabe is not None else ""
    if not text:
        return None
    if POSTLEITZAHL_MUSTER.fullmatch(text) is None:
        raise UngueltigePostleitzahlError(
            "Postleitzahl muss aus genau fünf Ziffern bestehen"
        )
    return text


class HallenService:
    """Zeigt Hallen, Zeitfenster und deren Belegung an (REQ-02, 03).

    Alle Operationen sind rein lesend; der Service legt keine
    Buchung an und verändert keine (UC-03, Nachbedingung).
    """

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
            buchung_repository: Zugriff auf Buchungen; hier nur
                für die lesende Belegungsprüfung genutzt.
        """
        self._halle_repository = halle_repository
        self._zeitfenster_repository = zeitfenster_repository
        self._buchung_repository = buchung_repository

    def hallen_anzeigen(
        self, stadt: str | None, plz: str | None = None
    ) -> list[Halle]:
        """Liefere alle Hallen oder nur die zu den Filtern passenden.

        Sind Stadt und Postleitzahl angegeben, muss eine Halle beide
        Bedingungen erfüllen (REQ-02.3). Ohne Postleitzahl verhält
        sich die Methode wie vor #73.

        Args:
            stadt: Gewählter Stadtname. ``None``, eine leere oder nur
                aus Leerzeichen bestehende Angabe bedeutet „kein
                Filter“. Sonst wird der Name ohne Randleerzeichen
                exakt verglichen.
            plz: Eingegebene Postleitzahl; Regeln wie in
                ``pruefe_postleitzahl``. Eine gültige Postleitzahl
                wird exakt verglichen, ohne Teilwort- oder
                Umkreissuche.

        Returns:
            Hallen in der stabilen Reihenfolge des Repositorys, ohne
            ehemalige Demo-Hallen (R75-09); eine leere Liste, wenn
            keine Halle zu den Filtern passt.

        Raises:
            UngueltigePostleitzahlError: Bei einer nicht leeren,
                ungültigen Postleitzahl; das Repository wird dann
                nicht abgefragt.
        """
        plzfilter = pruefe_postleitzahl(plz)
        # Ein leeres Auswahlfeld ("Alle Städte") kommt als leerer
        # Text an. Als Filter auf "" ergäbe es eine leere Liste statt
        # der Gesamtübersicht, deshalb gilt es als "kein Filter".
        stadtfilter = stadt.strip() if stadt is not None else ""
        hallen = self._halle_repository.liste(stadtfilter or None, plzfilter)
        # R75-09: Ehemalige Demo-Hallen bleiben nur wegen alter
        # Buchungen in der Datenbank und gehören nicht zum Angebot.
        # Der Ausschluss hier wirkt auf Übersicht, Stadt- und PLZ-
        # Suche, Trefferzahl und Kennzahlen zugleich.
        return [
            halle for halle in hallen if not halle.ist_ehemalige_demo_halle
        ]

    def halle_anzeigen(self, halle_id: int) -> Halle:
        """Liefere die gewählte Halle für die Zeitfensteransicht.

        Args:
            halle_id: ID der gewählten Halle.

        Returns:
            Die Halle mit Name und Stadt.

        Raises:
            UngueltigeAuswahlError: Wenn keine Halle mit dieser ID
                existiert (Vorbedingung von UC-03) oder sie eine
                ehemalige Demo-Halle ist (R75-09); diese wird wie
                eine unbekannte Halle behandelt.
        """
        halle = self.halle_einer_buchung(halle_id)
        if halle.ist_ehemalige_demo_halle:
            raise UngueltigeAuswahlError(f"Ehemalige Demo-Halle {halle_id}")
        return halle

    def halle_einer_buchung(self, halle_id: int) -> Halle:
        """Liefere die Halle zu einer bestehenden Buchung.

        Anders als ``halle_anzeigen`` liefert die Methode auch eine
        ehemalige Demo-Halle, damit ihre Altbuchungen unter „Meine
        Buchungen“ benannt und storniert werden können (R75-09).

        Args:
            halle_id: ID der Halle aus einer Buchung.

        Returns:
            Die Halle mit Name, Stadt und gegebenenfalls Anschrift.

        Raises:
            UngueltigeAuswahlError: Wenn keine Halle mit dieser ID
                existiert.
        """
        halle = self._halle_repository.finde(halle_id)
        if halle is None:
            raise UngueltigeAuswahlError(f"Unbekannte Halle {halle_id}")
        return halle

    def zeitfenster_anzeigen(
        self, halle_id: int, datum: date
    ) -> list[Zeitfenster]:
        """Liefere die Zeitfenster einer Halle für ein Datum.

        Die Zeitfenster gelten für alle Hallen und Tage gleich; das
        Datum ist Teil der Auswahl aus UC-03 und wird für die
        Belegung mit ``ist_belegt`` gebraucht.

        Args:
            halle_id: ID der gewählten Halle.
            datum: Gewählter Tag.

        Returns:
            Alle hinterlegten Zeitfenster in zeitlicher Reihenfolge,
            ohne fest kodierte Anzahl oder Uhrzeit (ADR-03).

        Raises:
            UngueltigeAuswahlError: Wenn die Halle nicht existiert.
        """
        # Nur die Existenz zählt: Die Uhrzeiten braucht auch die
        # Anzeige von Altbuchungen ehemaliger Demo-Hallen (R75-09).
        # Die Zeitfensteransicht lehnt solche Hallen vorher über
        # halle_anzeigen ab.
        self.halle_einer_buchung(halle_id)
        return self._zeitfenster_repository.liste()

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe, ob ein Zeitfenster an einem Tag gebucht ist.

        Vorbedingung: Halle und Nummer stammen aus einer gültigen
        Auswahl, z. B. aus ``zeitfenster_anzeigen``. Das Ergebnis
        ist eine Momentaufnahme für die Anzeige und kein
        exklusives Buchungsrecht (Entwurf §2.1).

        Args:
            halle_id: ID der Halle.
            datum: Gewählter Tag.
            nummer: Nummer des Zeitfensters.

        Returns:
            ``True``, wenn eine Buchung existiert, sonst ``False``.
        """
        return self._buchung_repository.ist_belegt(halle_id, datum, nummer)
