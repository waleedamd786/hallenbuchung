"""Unit-Tests des HallenService mit Repository-Testattrappen.

Der Service wird isoliert von SQLite geprüft: Eine Testattrappe des
abstrakten ``HalleRepository`` hält drei Hallen im Speicher, filtert
wie vertraglich festgelegt (exakter Stadtname) und zeichnet jeden an
``liste`` übergebenen Filter auf. Seit #28 kommen Attrappen für
``ZeitfensterRepository`` und ``BuchungRepository`` hinzu; sie
zeichnen ihre Aufrufe auf und schlagen bei jedem Schreibversuch
fehl, damit die rein lesende Anzeige nachgewiesen ist.

Die Testorakel stammen aus REQ-02, AK-02.1/AK-02.2 (04-1),
UC-02/UC-08 (Alternativszenario 3a, leere Ergebnisliste) und der
dokumentierten Entscheidung zu #27, dass eine leere Stadtangabe
keinen Filter bedeutet. Die Orakel zu TC-68 bis TC-72 stammen aus
REQ-03, AK-03.1/AK-03.2, UC-03 und Entwurf §2.1.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-02.1, REQ-02.2; UC-02, UC-08; AK-02.1, AK-02.2; Issue #27
Überarbeitet: 07.12.2026, Issue #28: Konstruktor mit drei
Repositorys; TC-68 bis TC-72 (REQ-03.1, REQ-03.2; UC-03; AK-03.1,
AK-03.2; ADR-03).
Überarbeitet: 07.12.2026, Issue #73: Attrappe an die erweiterte
Signatur ``liste(stadt, plz)`` angepasst; sie filtert auch nach
Postleitzahl und zeichnet diese getrennt auf. Testorakel unverändert.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach den Arbeitsaufträgen zu #27, #28 und #73. Prüfung
durch den Projektverantwortlichen steht aus.
"""

from datetime import date, time

import pytest

from hallenbuchung.fehler import UngueltigeAuswahlError
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)
from hallenbuchung.services.hallen_service import HallenService

HALLE_A = Halle(1, "Halle A", "Flensburg")
HALLE_B = Halle(2, "Halle B", "Heide")
HALLE_C = Halle(3, "Halle C", "Flensburg")

# Bewusst nicht die MVP-Zeiten: Der Service darf weder Anzahl noch
# Uhrzeiten kennen und muss jede Einteilung weitergeben (ADR-03).
FENSTER_1 = Zeitfenster(1, time(16, 0), time(17, 30))
FENSTER_2 = Zeitfenster(2, time(17, 30), time(19, 0))
FENSTER_3 = Zeitfenster(3, time(19, 0), time(20, 30))
TAG = date(2026, 12, 10)


class HalleRepositoryAttrappe(HalleRepository):
    """Speicherbasierte Testattrappe mit Aufzeichnung der Filter."""

    def __init__(self, hallen: list[Halle]) -> None:
        """Lege die Attrappe mit festen Hallen an."""
        self._hallen = hallen
        self.filteraufrufe: list[str | None] = []
        self.plz_aufrufe: list[str | None] = []

    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Filtere exakt nach Stadt und PLZ, wie es der Vertrag will."""
        self.filteraufrufe.append(stadt)
        self.plz_aufrufe.append(plz)
        return [
            halle
            for halle in self._hallen
            if (stadt is None or halle.stadt == stadt)
            and (plz is None or halle.plz == plz)
        ]

    def finde(self, halle_id: int) -> Halle | None:
        """Suche eine Halle anhand ihrer ID (seit #28 benötigt)."""
        for halle in self._hallen:
            if halle.id == halle_id:
                return halle
        return None


class ZeitfensterRepositoryAttrappe(ZeitfensterRepository):
    """Liefert fest vorgegebene Zeitfenster und zählt die Abfragen."""

    def __init__(self, fenster: list[Zeitfenster]) -> None:
        """Lege die Attrappe mit festen Zeitfenstern an."""
        self._fenster = fenster
        self.abfragen = 0

    def liste(self) -> list[Zeitfenster]:
        """Liefere die Zeitfenster in der vorgegebenen Reihenfolge."""
        self.abfragen += 1
        return list(self._fenster)

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Wird für die Anzeige nicht benötigt."""
        raise AssertionError("finde darf hier nicht aufgerufen werden")


class BuchungRepositoryAttrappe(BuchungRepository):
    """Kennt belegte Kombinationen und verbietet jedes Schreiben."""

    def __init__(self, belegt: set[tuple[int, date, int]]) -> None:
        """Lege die Attrappe mit belegten Kombinationen an."""
        self._belegt = belegt
        self.anfragen: list[tuple[int, date, int]] = []

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe die Kombination und zeichne die Anfrage auf."""
        self.anfragen.append((halle_id, datum, nummer))
        return (halle_id, datum, nummer) in self._belegt

    def speichere(self, buchung: Buchung) -> Buchung:
        """Die Anzeige darf keine Buchung anlegen (UC-03)."""
        raise AssertionError("Anzeige darf nicht schreiben")

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Wird für die Anzeige nicht benötigt."""
        raise AssertionError("liste_fuer_nutzer nicht erwartet")

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Die Anzeige darf keine Buchung löschen (UC-03)."""
        raise AssertionError("Anzeige darf nicht schreiben")


@pytest.fixture
def repository() -> HalleRepositoryAttrappe:
    """Liefere eine Attrappe mit drei Hallen in zwei Städten."""
    return HalleRepositoryAttrappe([HALLE_A, HALLE_B, HALLE_C])


@pytest.fixture
def zeiten() -> ZeitfensterRepositoryAttrappe:
    """Liefere drei Zeitfenster in zeitlicher Reihenfolge."""
    return ZeitfensterRepositoryAttrappe([FENSTER_1, FENSTER_2, FENSTER_3])


@pytest.fixture
def buchungen() -> BuchungRepositoryAttrappe:
    """Liefere eine Belegung: Halle A, TAG, Zeitfenster 2."""
    return BuchungRepositoryAttrappe({(HALLE_A.id, TAG, 2)})


@pytest.fixture
def service(
    repository: HalleRepositoryAttrappe,
    zeiten: ZeitfensterRepositoryAttrappe,
    buchungen: BuchungRepositoryAttrappe,
) -> HallenService:
    """Liefere einen Service auf den drei Attrappen."""
    return HallenService(repository, zeiten, buchungen)


def test_tc58_alle_hallen_ohne_filter(
    service: HallenService, repository: HalleRepositoryAttrappe
) -> None:
    """TC-58 (REQ-02.1, AK-02.1): Übersicht ohne Filter.

    Erwartet: alle Hallen in der Reihenfolge des Repositorys; das
    Repository wird genau einmal ohne Filter abgefragt.
    """
    assert service.hallen_anzeigen(None) == [HALLE_A, HALLE_B, HALLE_C]
    assert repository.filteraufrufe == [None]


@pytest.mark.parametrize(
    ("stadt", "erwartet"),
    [("Flensburg", [HALLE_A, HALLE_C]), ("Heide", [HALLE_B])],
    ids=["mehrere_treffer", "ein_treffer"],
)
def test_tc59_filter_wird_weitergegeben(
    service: HallenService,
    repository: HalleRepositoryAttrappe,
    stadt: str,
    erwartet: list[Halle],
) -> None:
    """TC-59 (REQ-02.2, AK-02.2): Stadtfilter mit Treffern.

    Erwartet: nur die Hallen der Stadt; der Stadtname wird
    unverändert an das Repository weitergegeben.
    """
    assert service.hallen_anzeigen(stadt) == erwartet
    assert repository.filteraufrufe == [stadt]


def test_tc60_leeres_ergebnis(
    service: HallenService, repository: HalleRepositoryAttrappe
) -> None:
    """TC-60 (REQ-02.2, UC-08 Alternativszenario 3a): keine Halle.

    Erwartet: leere Liste ohne Ausnahme.
    """
    assert service.hallen_anzeigen("Kiel") == []
    assert repository.filteraufrufe == ["Kiel"]


@pytest.mark.parametrize(
    ("stadt", "erwarteter_filter"),
    [("", None), ("   ", None), (" Heide ", "Heide")],
    ids=["leer", "nur_leerzeichen", "randleerzeichen"],
)
def test_tc61_leere_stadtangabe_ist_kein_filter(
    service: HallenService,
    repository: HalleRepositoryAttrappe,
    stadt: str,
    erwarteter_filter: str | None,
) -> None:
    """TC-61 (Entscheidung zu #27, Grenzwerte): Randfälle der Eingabe.

    Erwartet: leer oder nur Leerzeichen → kein Filter (alle Hallen);
    Leerzeichen am Rand werden vor dem exakten Vergleich entfernt.
    """
    service.hallen_anzeigen(stadt)

    assert repository.filteraufrufe == [erwarteter_filter]


def test_tc68_zeitfenster_aus_dem_repository(
    service: HallenService, zeiten: ZeitfensterRepositoryAttrappe
) -> None:
    """TC-68 (REQ-03.1, ADR-03): alle hinterlegten Zeitfenster.

    Erwartet: genau die Zeitfenster des Repositorys in dessen
    zeitlicher Reihenfolge, ohne eigene Anzahl oder Uhrzeit.
    """
    ergebnis = service.zeitfenster_anzeigen(HALLE_A.id, TAG)

    assert ergebnis == [FENSTER_1, FENSTER_2, FENSTER_3]
    assert zeiten.abfragen == 1


@pytest.mark.parametrize("halle_id", [0, 999], ids=["null", "unbekannt"])
def test_tc69_unbekannte_halle(
    service: HallenService,
    zeiten: ZeitfensterRepositoryAttrappe,
    halle_id: int,
) -> None:
    """TC-69 (UC-03 Vorbedingung): Halle existiert nicht.

    Erwartet: ``UngueltigeAuswahlError`` für Zeitfenster und Halle;
    die Zeitfenster werden gar nicht erst gelesen.
    """
    with pytest.raises(UngueltigeAuswahlError):
        service.zeitfenster_anzeigen(halle_id, TAG)
    with pytest.raises(UngueltigeAuswahlError):
        service.halle_anzeigen(halle_id)
    assert zeiten.abfragen == 0


@pytest.mark.parametrize(
    ("anfrage", "erwartet"),
    [
        ((HALLE_A.id, TAG, 2), True),
        ((HALLE_A.id, TAG, 1), False),
        ((HALLE_B.id, TAG, 2), False),
        ((HALLE_A.id, date(2026, 12, 11), 2), False),
    ],
    ids=["belegt", "anderes_fenster", "andere_halle", "anderer_tag"],
)
def test_tc70_belegungsstatus(
    service: HallenService,
    buchungen: BuchungRepositoryAttrappe,
    anfrage: tuple[int, date, int],
    erwartet: bool,
) -> None:
    """TC-70 (REQ-03.2, AK-03.2): Status frei oder belegt.

    Erwartet: belegt nur für die gebuchte Kombination aus Halle,
    Tag und Zeitfenster; die Anfrage wird unverändert an das
    Repository weitergegeben.
    """
    assert service.ist_belegt(*anfrage) is erwartet
    assert buchungen.anfragen == [anfrage]


def test_tc71_halle_anzeigen(service: HallenService) -> None:
    """TC-71 (UC-03 Schritt 1, Erweiterung #28): gewählte Halle.

    Erwartet: die Halle mit Name und Stadt.
    """
    assert service.halle_anzeigen(HALLE_B.id) == HALLE_B


def test_tc72_keine_zeitfenster_hinterlegt(
    repository: HalleRepositoryAttrappe,
    buchungen: BuchungRepositoryAttrappe,
) -> None:
    """TC-72 (ADR-03, Grenzfall): leere Zeitfenstertabelle.

    Erwartet: leere Liste ohne Ausnahme; der Service ergänzt keine
    eigenen Zeitfenster.
    """
    service = HallenService(
        repository, ZeitfensterRepositoryAttrappe([]), buchungen
    )

    assert service.zeitfenster_anzeigen(HALLE_A.id, TAG) == []
