"""Unit-Tests des BuchungService: eigene Buchungen und Stornieren.

Der Service wird isoliert von SQLite geprüft (NFR-05, QS-05). Die
Testattrappe des ``BuchungRepository`` hält Buchungen im Speicher,
löscht wie der Vertrag von ``loesche_eigene`` nur bei passender
Nutzer-ID und zeichnet jeden Aufruf auf. Sie kann einen technischen
Datenbankfehler auslösen. Hallen- und Zeitfenster-Repository sowie
der Datumsgeber sind Attrappen, die jeden Aufruf als Fehler werten:
Anzeigen und Stornieren brauchen sie nicht, und die Datumsregel aus
REQ-04.4 gilt nur für neue Buchungen, nicht für Stornierungen.

Testorakel aus REQ-05.1 bis REQ-05.3, AK-05.1 bis AK-05.3, UC-05
(Hauptszenario, 3a, 3b), UC-06 (Hauptszenario, 3a) und Entwurf
§2.1/§4 (fehlend und fremd gleich behandelt, technische Fehler
getrennt, keine Stornierungsfrist). Testfälle:
``docs/testing/testfaelle.md``, Abschnitt zu TC-09, TC-10 und
TC-106 bis TC-109.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-05.1 bis REQ-05.3; US-05; UC-05, UC-06; AK-05.1 bis
AK-05.3; NFR-05; QS-05; ADR-01; Entwurf §2.1, §4; Issue #30
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #30. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import sqlite3
from collections.abc import Callable
from datetime import date

import pytest

from hallenbuchung.fehler import BuchungNichtVerfuegbarError
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)
from hallenbuchung.services.buchung_service import BuchungService

NUTZER_A = 1
NUTZER_B = 2
NUTZER_OHNE_BUCHUNG = 3
HALLE_A = 1
HALLE_B = 2

# Szenariodatum der Buchungstests (10.12.2026); GESTERN liegt davor
# und wäre nach REQ-04.4 nicht mehr buchbar.
TAG = date(2026, 12, 10)
MORGEN = date(2026, 12, 11)
GESTERN = date(2026, 12, 9)

# Feste Buchungen: zwei von Nutzer A (bewusst nicht nach Datum
# angelegt), eine von Nutzer B.
BUCHUNG_A_SPAET = Buchung(10, MORGEN, NUTZER_A, HALLE_A, 1)
BUCHUNG_A_FRUEH = Buchung(11, TAG, NUTZER_A, HALLE_B, 3)
BUCHUNG_B = Buchung(12, TAG, NUTZER_B, HALLE_A, 2)
BUCHUNG_A_VERGANGEN = Buchung(13, GESTERN, NUTZER_A, HALLE_A, 4)
NIE_VERGEBENE_ID = 999


class NichtErwartetHalleRepository(HalleRepository):
    """Jeder Zugriff ist ein Testfehler; Verwaltung braucht keine."""

    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Bei der Verwaltung nicht benötigt (Signatur seit #73)."""
        raise AssertionError("HalleRepository.liste nicht erwartet")

    def finde(self, halle_id: int) -> Halle | None:
        """Wird bei der Buchungsverwaltung nicht benötigt."""
        raise AssertionError("HalleRepository.finde nicht erwartet")


class NichtErwartetZeitfensterRepository(ZeitfensterRepository):
    """Jeder Zugriff ist ein Testfehler."""

    def liste(self) -> list[Zeitfenster]:
        """Wird bei der Buchungsverwaltung nicht benötigt."""
        raise AssertionError("ZeitfensterRepository.liste nicht erwartet")

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Wird bei der Buchungsverwaltung nicht benötigt."""
        raise AssertionError("ZeitfensterRepository.finde nicht erwartet")


class BuchungVerwaltungAttrappe(BuchungRepository):
    """Hält Buchungen im Speicher und zeichnet Aufrufe auf.

    ``loesche_eigene`` löscht wie vertraglich festgelegt nur bei
    passender Nutzer-ID. ``technischer_fehler`` stellt einen
    Datenbankfehler beim Lesen und Löschen nach.
    """

    def __init__(self, buchungen: list[Buchung]) -> None:
        """Lege die Attrappe mit festen Buchungen an."""
        self.buchungen = {b.id: b for b in buchungen}
        self.technischer_fehler: Exception | None = None
        self.listenabfragen: list[int] = []
        self.loeschversuche: list[tuple[int, int]] = []

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Verwaltung prüft keine Belegung."""
        raise AssertionError("ist_belegt nicht erwartet")

    def speichere(self, buchung: Buchung) -> Buchung:
        """Verwaltung legt keine Buchung an."""
        raise AssertionError("speichere nicht erwartet")

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Liefere die Buchungen des Nutzers nach Datum und Nummer."""
        self.listenabfragen.append(nutzer_id)
        if self.technischer_fehler is not None:
            raise self.technischer_fehler
        eigene = [
            b for b in self.buchungen.values() if b.nutzer_id == nutzer_id
        ]
        return sorted(eigene, key=lambda b: (b.datum, b.zeitfenster_nummer))

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Lösche nur eine eigene Buchung; zeichne den Versuch auf."""
        self.loeschversuche.append((buchung_id, nutzer_id))
        if self.technischer_fehler is not None:
            raise self.technischer_fehler
        buchung = self.buchungen.get(buchung_id)
        if buchung is None or buchung.nutzer_id != nutzer_id:
            return False
        del self.buchungen[buchung_id]
        return True


def _datumsgeber_nicht_erwartet() -> date:
    """Datumsgeber, der nicht aufgerufen werden darf (REQ-04.4)."""
    raise AssertionError("Datumsregel gilt nicht für die Verwaltung")


@pytest.fixture
def buchungen() -> BuchungVerwaltungAttrappe:
    """Liefere die Attrappe mit Buchungen von Nutzer A und B."""
    return BuchungVerwaltungAttrappe(
        [BUCHUNG_A_SPAET, BUCHUNG_A_FRUEH, BUCHUNG_B, BUCHUNG_A_VERGANGEN]
    )


@pytest.fixture
def service(buchungen: BuchungVerwaltungAttrappe) -> BuchungService:
    """Baue den Service; nur das Buchungs-Repository ist nutzbar."""
    return BuchungService(
        NichtErwartetHalleRepository(),
        NichtErwartetZeitfensterRepository(),
        buchungen,
        heute=_datumsgeber_nicht_erwartet,
    )


def test_tc09_eigene_buchung_stornieren(
    service: BuchungService, buchungen: BuchungVerwaltungAttrappe
) -> None:
    """TC-09 (REQ-05.2, AK-05.2, UC-05 Hauptszenario): eigene Buchung.

    Erwartet: keine Ausnahme; genau ein Löschversuch mit Buchungs-ID
    und Nutzer-ID; die Buchung fehlt danach in der eigenen
    Übersicht; die Buchung von Nutzer B bleibt erhalten.
    """
    service.storniere(BUCHUNG_A_FRUEH.id, NUTZER_A)

    assert buchungen.loeschversuche == [(BUCHUNG_A_FRUEH.id, NUTZER_A)]
    assert BUCHUNG_A_FRUEH not in service.eigene_buchungen(NUTZER_A)
    assert buchungen.buchungen[BUCHUNG_B.id] == BUCHUNG_B


def test_tc10_fremde_buchung_nicht_stornierbar(
    service: BuchungService, buchungen: BuchungVerwaltungAttrappe
) -> None:
    """TC-10 (REQ-05.3, AK-05.3, UC-05 3a): fremde Buchung.

    Nutzer A versucht, die Buchung von Nutzer B zu stornieren.
    Erwartet: ``BuchungNichtVerfuegbarError``; die Buchung von B
    besteht unverändert, B sieht sie weiterhin.
    """
    with pytest.raises(BuchungNichtVerfuegbarError):
        service.storniere(BUCHUNG_B.id, NUTZER_A)

    assert buchungen.loeschversuche == [(BUCHUNG_B.id, NUTZER_A)]
    assert buchungen.buchungen[BUCHUNG_B.id] == BUCHUNG_B
    assert service.eigene_buchungen(NUTZER_B) == [BUCHUNG_B]


@pytest.mark.parametrize(
    ("nutzer_id", "erwartet"),
    [
        (NUTZER_OHNE_BUCHUNG, []),
        (NUTZER_B, [BUCHUNG_B]),
        (
            NUTZER_A,
            [BUCHUNG_A_VERGANGEN, BUCHUNG_A_FRUEH, BUCHUNG_A_SPAET],
        ),
    ],
    ids=["keine", "eine", "mehrere"],
)
def test_tc106_eigene_buchungen_anzeigen(
    service: BuchungService,
    buchungen: BuchungVerwaltungAttrappe,
    nutzer_id: int,
    erwartet: list[Buchung],
) -> None:
    """TC-106 (REQ-05.1, AK-05.1, UC-06 Hauptszenario und 3a).

    Grenzwerte der Anzahl: keine, eine, mehrere eigene Buchungen.
    Erwartet: genau eine Abfrage mit der übergebenen Nutzer-ID;
    Rückgabe sind nur eigene Buchungen in der Reihenfolge des
    Repositorys (nach Datum und Zeitfenster), keine fremden.
    """
    ergebnis = service.eigene_buchungen(nutzer_id)

    assert buchungen.listenabfragen == [nutzer_id]
    assert ergebnis == erwartet
    assert all(b.nutzer_id == nutzer_id for b in ergebnis)


@pytest.mark.parametrize(
    "zweimal_stornieren",
    [False, True],
    ids=["nie-vergeben", "bereits-storniert"],
)
def test_tc107_fehlende_buchung_nicht_stornierbar(
    service: BuchungService,
    buchungen: BuchungVerwaltungAttrappe,
    zweimal_stornieren: bool,
) -> None:
    """TC-107 (REQ-05.3, UC-05 3b): Buchung existiert nicht (mehr).

    Erwartet: ``BuchungNichtVerfuegbarError`` wie bei einer fremden
    Buchung (TC-10), damit fehlend und fremd nicht unterscheidbar
    sind; die übrigen Buchungen bleiben unverändert.
    """
    if zweimal_stornieren:
        service.storniere(BUCHUNG_A_FRUEH.id, NUTZER_A)
        buchung_id = BUCHUNG_A_FRUEH.id
    else:
        buchung_id = NIE_VERGEBENE_ID
    uebrige = dict(buchungen.buchungen)

    with pytest.raises(BuchungNichtVerfuegbarError):
        service.storniere(buchung_id, NUTZER_A)

    assert buchungen.buchungen == uebrige


@pytest.mark.parametrize(
    "aufruf",
    [
        lambda s: s.eigene_buchungen(NUTZER_A),
        lambda s: s.storniere(BUCHUNG_A_FRUEH.id, NUTZER_A),
    ],
    ids=["anzeigen", "stornieren"],
)
def test_tc108_technischer_fehler_wird_weitergegeben(
    service: BuchungService,
    buchungen: BuchungVerwaltungAttrappe,
    aufruf: Callable[[BuchungService], object],
) -> None:
    """TC-108 (Entwurf §2.1, §4): technischer Datenbankfehler.

    Erwartet: Der ``sqlite3.Error`` erreicht den Aufrufer unverändert
    und wird nicht als ``BuchungNichtVerfuegbarError`` gemeldet; es
    wird keine Buchung entfernt.
    """
    fehler = sqlite3.OperationalError("database is locked")
    buchungen.technischer_fehler = fehler
    vorher = dict(buchungen.buchungen)

    with pytest.raises(sqlite3.OperationalError) as ausnahme:
        aufruf(service)

    assert ausnahme.value is fehler
    assert buchungen.buchungen == vorher


def test_tc109_vergangene_eigene_buchung_ohne_frist_stornierbar(
    service: BuchungService, buchungen: BuchungVerwaltungAttrappe
) -> None:
    """TC-109 (REQ-05.2, Entwurf §4): keine Stornierungsfrist.

    Eine eigene Buchung vom 09.12.2026 (vor dem Szenariodatum) wird
    storniert. Erwartet: Erfolg; weder der Datumsgeber noch Hallen-
    oder Zeitfenster-Repository werden befragt (die Attrappen
    würden sonst einen Fehler auslösen). REQ-04.4 gilt nur für neue
    Buchungen und wird nicht auf Stornierungen übertragen.
    """
    service.storniere(BUCHUNG_A_VERGANGEN.id, NUTZER_A)

    assert BUCHUNG_A_VERGANGEN.id not in buchungen.buchungen
