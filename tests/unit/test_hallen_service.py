"""Unit-Tests des HallenService mit einer Repository-Testattrappe.

Der Service wird isoliert von SQLite geprüft: Eine Testattrappe des
abstrakten ``HalleRepository`` hält drei Hallen im Speicher, filtert
wie vertraglich festgelegt (exakter Stadtname) und zeichnet jeden an
``liste`` übergebenen Filter auf. Die Testorakel stammen aus REQ-02,
AK-02.1/AK-02.2 (04-1), UC-02/UC-08 (Alternativszenario 3a, leere
Ergebnisliste) und der dokumentierten Entscheidung zu #27, dass eine
leere Stadtangabe keinen Filter bedeutet.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-02.1, REQ-02.2; UC-02, UC-08; AK-02.1, AK-02.2; Issue #27
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #27. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import pytest

from hallenbuchung.models import Halle
from hallenbuchung.repositories.schnittstellen import HalleRepository
from hallenbuchung.services.hallen_service import HallenService

HALLE_A = Halle(1, "Halle A", "Flensburg")
HALLE_B = Halle(2, "Halle B", "Heide")
HALLE_C = Halle(3, "Halle C", "Flensburg")


class HalleRepositoryAttrappe(HalleRepository):
    """Speicherbasierte Testattrappe mit Aufzeichnung der Filter."""

    def __init__(self, hallen: list[Halle]) -> None:
        """Lege die Attrappe mit festen Hallen an."""
        self._hallen = hallen
        self.filteraufrufe: list[str | None] = []

    def liste(self, stadt: str | None = None) -> list[Halle]:
        """Filtere exakt nach Stadt, wie es der Vertrag verlangt."""
        self.filteraufrufe.append(stadt)
        if stadt is None:
            return list(self._hallen)
        return [halle for halle in self._hallen if halle.stadt == stadt]

    def finde(self, halle_id: int) -> Halle | None:
        """Wird vom HallenService für REQ-02 nicht benötigt."""
        raise AssertionError("finde darf hier nicht aufgerufen werden")


@pytest.fixture
def repository() -> HalleRepositoryAttrappe:
    """Liefere eine Attrappe mit drei Hallen in zwei Städten."""
    return HalleRepositoryAttrappe([HALLE_A, HALLE_B, HALLE_C])


@pytest.fixture
def service(repository: HalleRepositoryAttrappe) -> HallenService:
    """Liefere einen Service auf der Attrappe."""
    return HallenService(repository)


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
