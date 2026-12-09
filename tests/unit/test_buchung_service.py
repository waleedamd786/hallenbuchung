"""Unit-Tests des BuchungService mit Repository-Testattrappen.

Der Service wird isoliert von SQLite geprüft (NFR-05, QS-05).
Testattrappen der drei abstrakten Repositorys halten Hallen,
Zeitfenster und belegte Kombinationen im Speicher. Die Attrappe des
``BuchungRepository`` zeichnet jeden Schreibversuch auf und kann beim
Speichern einen vorgegebenen Fehler auslösen, um den UNIQUE-Konflikt
gleichzeitiger Anfragen und technische Datenbankfehler nachzustellen.

Die Zeitfenster der Attrappe sind bewusst nicht die MVP-Zeiten,
sondern vier Fenster à 90 Minuten: Gültig ist, was hinterlegt ist,
nicht ein fest kodierter Bereich 1 bis 5 (ADR-03, NFR-06).

Das Anwendungsdatum gibt jeder Test über den Datumsgeber fest vor
(``HEUTE`` = 10.12.2026, Szenariodatum aus AK-04.5 bis AK-04.7). Die
Tests hängen damit nicht von der Systemuhr ab und schlagen auch nach
diesem Tag nicht fehl.

Testorakel aus REQ-04.1/REQ-04.2/REQ-04.4, AK-04.1/AK-04.2/AK-04.4
bis AK-04.7, UC-04 (Hauptszenario, 3a, 4a, 5a), UC-07 und Entwurf
§2.1/§2.2/§3 (fachliche Fehler getrennt von technischen Fehlern).
Äquivalenzklassen und Grenzwerte: ``docs/testing/testfaelle.md``,
Abschnitte zu TC-01 bis TC-08 und TC-99 bis TC-105.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-04.1, REQ-04.2; US-04; UC-04, UC-07; AK-04.1, AK-04.2,
AK-04.4; NFR-04, NFR-05, NFR-06; QS-05; ADR-02, ADR-03; Issue #29
Überarbeitet: 07.12.2026, Issue #29: festes Anwendungsdatum, TC-99
bis TC-101 und TC-105 (REQ-04.4; UC-04 3a; AK-04.5 bis AK-04.7)
Überarbeitet: 09.12.2026, Issue #75 (R75-09): TC-194 und TC-195 zur
Fachregel, dass ehemalige Demo-Hallen nicht mehr buchbar sind.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach den Arbeitsaufträgen zu #29. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import sqlite3
from dataclasses import replace
from datetime import UTC, date, datetime, time, timedelta, tzinfo
from zoneinfo import ZoneInfoNotFoundError

import pytest

from hallenbuchung.fehler import (
    UngueltigeAuswahlError,
    VergangenerTagError,
    ZeitfensterBelegtError,
)
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)
from hallenbuchung.services import buchung_service
from hallenbuchung.services.buchung_service import (
    BuchungService,
    anwendungszeitzone,
    heute_in_anwendungszeitzone,
)

HALLE_A = Halle(1, "Halle A", "Flensburg")
HALLE_B = Halle(2, "Halle B", "Heide")
UNBEKANNTE_HALLE_ID = 99

# Vier Zeitfenster à 90 Minuten (wie TC-44): erste Nummer 1, letzte
# Nummer 4. Nummer 5 wäre im MVP gültig, ist hier aber ungültig.
FENSTER = [
    Zeitfenster(1, time(16, 0), time(17, 30)),
    Zeitfenster(2, time(17, 30), time(19, 0)),
    Zeitfenster(3, time(19, 0), time(20, 30)),
    Zeitfenster(4, time(20, 30), time(22, 0)),
]
ERSTE_NUMMER = FENSTER[0].nummer
LETZTE_NUMMER = FENSTER[-1].nummer

# Szenariodatum aus AK-04.5 bis AK-04.7: „heute“ ist in Europe/Berlin
# der 10.12.2026. Gebucht wird in TC-01 bis TC-08 an genau diesem Tag.
HEUTE = date(2026, 12, 10)
TAG = HEUTE
GESTERN = HEUTE - timedelta(days=1)
MORGEN = HEUTE + timedelta(days=1)
NUTZER_A = 1
NUTZER_B = 2
ERSTE_NEUE_ID = 41


class HalleRepositoryAttrappe(HalleRepository):
    """Hält feste Hallen im Speicher und zeichnet Abfragen auf."""

    def __init__(self, hallen: list[Halle]) -> None:
        """Lege die Attrappe mit festen Hallen an."""
        self._hallen = hallen
        self.abfragen: list[int] = []

    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Wird beim Buchen nicht benötigt (Signatur seit #73)."""
        raise AssertionError("liste ist beim Buchen nicht erwartet")

    def finde(self, halle_id: int) -> Halle | None:
        """Suche eine Halle anhand ihrer ID und zeichne sie auf."""
        self.abfragen.append(halle_id)
        for halle in self._hallen:
            if halle.id == halle_id:
                return halle
        return None


class ZeitfensterRepositoryAttrappe(ZeitfensterRepository):
    """Hält feste Zeitfenster im Speicher."""

    def __init__(self, fenster: list[Zeitfenster]) -> None:
        """Lege die Attrappe mit festen Zeitfenstern an."""
        self._fenster = fenster

    def liste(self) -> list[Zeitfenster]:
        """Wird beim Buchen nicht benötigt."""
        raise AssertionError("liste ist beim Buchen nicht erwartet")

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Suche ein Zeitfenster anhand seiner Nummer."""
        for fenster in self._fenster:
            if fenster.nummer == nummer:
                return fenster
        return None


class BuchungRepositoryAttrappe(BuchungRepository):
    """Kennt belegte Kombinationen und zeichnet Schreibversuche auf.

    ``fehler_beim_speichern`` stellt nach, was die Datenbank in
    ``speichere`` melden kann: ``ZeitfensterBelegtError`` für einen
    UNIQUE-Konflikt oder ``sqlite3.Error`` für technische Fehler.
    """

    def __init__(self, belegt: set[tuple[int, date, int]]) -> None:
        """Lege die Attrappe mit belegten Kombinationen an."""
        self._belegt = belegt
        self.fehler_beim_speichern: Exception | None = None
        self.fehler_beim_pruefen: Exception | None = None
        self.pruefungen: list[tuple[int, date, int]] = []
        self.speicherversuche: list[Buchung] = []

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Prüfe die Kombination und zeichne die Anfrage auf."""
        self.pruefungen.append((halle_id, datum, nummer))
        if self.fehler_beim_pruefen is not None:
            raise self.fehler_beim_pruefen
        return (halle_id, datum, nummer) in self._belegt

    def speichere(self, buchung: Buchung) -> Buchung:
        """Speichere wie das Repository oder löse den Fehler aus."""
        self.speicherversuche.append(buchung)
        if self.fehler_beim_speichern is not None:
            raise self.fehler_beim_speichern
        self._belegt.add(
            (buchung.halle_id, buchung.datum, buchung.zeitfenster_nummer)
        )
        neue_id = ERSTE_NEUE_ID + len(self.speicherversuche) - 1
        return replace(buchung, id=neue_id)

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Gehört zu REQ-05 (#30) und wird hier nicht benötigt."""
        raise AssertionError("liste_fuer_nutzer nicht erwartet")

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Buchen darf keine Buchung löschen."""
        raise AssertionError("Buchen darf nicht löschen")


def _fester_tag() -> date:
    """Datumsgeber der Tests: liefert immer das Szenariodatum."""
    return HEUTE


def _service(
    hallen: list[Halle], buchungen: BuchungRepositoryAttrappe
) -> BuchungService:
    """Baue den Service mit Attrappen und festem Anwendungsdatum."""
    return BuchungService(
        HalleRepositoryAttrappe(hallen),
        ZeitfensterRepositoryAttrappe(FENSTER),
        buchungen,
        heute=_fester_tag,
    )


@pytest.fixture
def buchungen() -> BuchungRepositoryAttrappe:
    """Liefere eine Buchungs-Attrappe ohne belegte Zeitfenster."""
    return BuchungRepositoryAttrappe(set())


@pytest.fixture
def service(buchungen: BuchungRepositoryAttrappe) -> BuchungService:
    """Liefere den Service mit den drei Testattrappen."""
    return _service([HALLE_A, HALLE_B], buchungen)


def test_tc01_freies_zeitfenster_buchen(
    service: BuchungService, buchungen: BuchungRepositoryAttrappe
) -> None:
    """TC-01 (REQ-04.1, AK-04.1, UC-04 Hauptszenario): gültig, frei.

    Erwartet: genau ein Speicherversuch mit ``id=None`` und genau den
    übergebenen Werten; Rückgabe ist die gespeicherte Buchung mit ID;
    die Verfügbarkeit wurde vorher geprüft (UC-07).
    """
    ergebnis = service.buche(NUTZER_A, HALLE_A.id, TAG, 2)

    erwartet = Buchung(None, TAG, NUTZER_A, HALLE_A.id, 2)
    assert buchungen.pruefungen == [(HALLE_A.id, TAG, 2)]
    assert buchungen.speicherversuche == [erwartet]
    assert ergebnis == replace(erwartet, id=ERSTE_NEUE_ID)


def test_tc02_unbekannte_halle(
    service: BuchungService, buchungen: BuchungRepositoryAttrappe
) -> None:
    """TC-02 (UC-04 Vorbedingung, Entwurf §2.1): Halle unbekannt.

    Erwartet: ``UngueltigeAuswahlError``; weder Prüfung noch
    Speicherversuch.
    """
    with pytest.raises(UngueltigeAuswahlError):
        service.buche(NUTZER_A, UNBEKANNTE_HALLE_ID, TAG, 2)

    assert buchungen.pruefungen == []
    assert buchungen.speicherversuche == []


@pytest.mark.parametrize(
    "nummer",
    [ERSTE_NUMMER, LETZTE_NUMMER],
    ids=["erste-nummer", "letzte-nummer"],
)
def test_tc03_grenzwerte_gueltiger_nummern(
    service: BuchungService,
    buchungen: BuchungRepositoryAttrappe,
    nummer: int,
) -> None:
    """TC-03 (REQ-04.1, ADR-03, NFR-06): Grenzwerte innen.

    Erwartet: erste und letzte hinterlegte Nummer sind buchbar.
    """
    ergebnis = service.buche(NUTZER_A, HALLE_A.id, TAG, nummer)

    assert ergebnis.zeitfenster_nummer == nummer
    assert len(buchungen.speicherversuche) == 1


@pytest.mark.parametrize(
    "nummer",
    [ERSTE_NUMMER - 1, LETZTE_NUMMER + 1, -1],
    ids=["unter-erster", "ueber-letzter", "negativ"],
)
def test_tc04_ungueltige_nummer(
    service: BuchungService,
    buchungen: BuchungRepositoryAttrappe,
    nummer: int,
) -> None:
    """TC-04 (UC-04 Vorbedingung, ADR-03, NFR-06): Grenzwerte außen.

    ``LETZTE_NUMMER + 1`` ist 5 und wäre im MVP gültig; hier fehlt
    sie in den hinterlegten Daten.
    Erwartet: ``UngueltigeAuswahlError``; weder Prüfung noch
    Speicherversuch.
    """
    with pytest.raises(UngueltigeAuswahlError):
        service.buche(NUTZER_A, HALLE_A.id, TAG, nummer)

    assert buchungen.pruefungen == []
    assert buchungen.speicherversuche == []


def test_tc05_bereits_belegt() -> None:
    """TC-05 (REQ-04.2, AK-04.2, UC-04 4a, UC-07): schon gebucht.

    Erwartet: ``ZeitfensterBelegtError``; kein Speicherversuch, die
    vorhandene Belegung bleibt bestehen.
    """
    buchungen = BuchungRepositoryAttrappe({(HALLE_A.id, TAG, 2)})
    service = _service([HALLE_A], buchungen)

    with pytest.raises(ZeitfensterBelegtError):
        service.buche(NUTZER_B, HALLE_A.id, TAG, 2)

    assert buchungen.speicherversuche == []
    assert buchungen.ist_belegt(HALLE_A.id, TAG, 2)


def test_tc06_unique_konflikt_beim_speichern(
    service: BuchungService, buchungen: BuchungRepositoryAttrappe
) -> None:
    """TC-06 (REQ-04.2, AK-04.4, NFR-04, UC-04 5a): Wettlauf.

    Vorbedingung: Die Vorprüfung meldet frei, eine gleichzeitige
    Anfrage hat aber zuerst gespeichert; das Repository meldet den
    UNIQUE-Konflikt als ``ZeitfensterBelegtError``.
    Erwartet: derselbe fachliche Fehler erreicht den Aufrufer.
    """
    buchungen.fehler_beim_speichern = ZeitfensterBelegtError("UNIQUE")

    with pytest.raises(ZeitfensterBelegtError):
        service.buche(NUTZER_B, HALLE_A.id, TAG, 2)

    assert len(buchungen.speicherversuche) == 1


@pytest.mark.parametrize(
    "ort", ["pruefen", "speichern"], ids=["bei-pruefung", "beim-speichern"]
)
def test_tc07_technischer_fehler_bleibt_getrennt(
    service: BuchungService,
    buchungen: BuchungRepositoryAttrappe,
    ort: str,
) -> None:
    """TC-07 (Entwurf §2.1, §3): technischer Datenbankfehler.

    Erwartet: der ``sqlite3.OperationalError`` erreicht unverändert
    den Aufrufer; er wird weder als Belegung noch als ungültige
    Auswahl gemeldet und nicht als Erfolg verschluckt.
    """
    fehler = sqlite3.OperationalError("database is locked")
    if ort == "pruefen":
        buchungen.fehler_beim_pruefen = fehler
    else:
        buchungen.fehler_beim_speichern = fehler

    with pytest.raises(sqlite3.OperationalError) as info:
        service.buche(NUTZER_A, HALLE_A.id, TAG, 2)

    assert info.value is fehler


@pytest.mark.parametrize(
    "anfrage",
    [
        (NUTZER_B, HALLE_A.id, TAG + timedelta(days=1), 2),
        (NUTZER_B, HALLE_B.id, TAG, 2),
        (NUTZER_B, HALLE_A.id, TAG, 3),
        (NUTZER_A, HALLE_A.id, TAG, 3),
    ],
    ids=["anderer-tag", "andere-halle", "anderes-fenster", "gleicher-nutzer"],
)
def test_tc08_belegung_gilt_nur_fuer_die_kombination(
    anfrage: tuple[int, int, date, int],
) -> None:
    """TC-08 (REQ-04.2, ADR-02): Abgrenzung der Belegung.

    Vorbedingung: Nutzer A hat Halle A, TAG, Zeitfenster 2 gebucht.
    Erwartet: Jede Anfrage, die sich in Tag, Halle oder Zeitfenster
    unterscheidet, wird gebucht, und zwar für die übergebene
    Nutzer-ID; dieselbe Person darf weitere Zeitfenster buchen.
    """
    buchungen = BuchungRepositoryAttrappe({(HALLE_A.id, TAG, 2)})
    service = _service([HALLE_A, HALLE_B], buchungen)
    nutzer_id, halle_id, datum, nummer = anfrage

    ergebnis = service.buche(nutzer_id, halle_id, datum, nummer)

    assert ergebnis == Buchung(
        ERSTE_NEUE_ID, datum, nutzer_id, halle_id, nummer
    )


@pytest.mark.parametrize(
    "datum",
    [GESTERN, HEUTE - timedelta(days=365)],
    ids=["gestern-grenzwert", "vor-einem-jahr"],
)
def test_tc99_vergangener_tag_abgelehnt(datum: date) -> None:
    """TC-99 (REQ-04.4, AK-04.5, UC-04 3a): vergangener Tag.

    Vorbedingung: Anwendungsdatum 10.12.2026; Halle, Zeitfenster und
    Belegung wären sonst gültig und frei.
    Erwartet: ``VergangenerTagError`` (eine ``UngueltigeAuswahlError``);
    kein Repository wird abgefragt, kein Speicherversuch.
    """
    hallen = HalleRepositoryAttrappe([HALLE_A])
    buchungen = BuchungRepositoryAttrappe(set())
    service = BuchungService(
        hallen,
        ZeitfensterRepositoryAttrappe(FENSTER),
        buchungen,
        heute=_fester_tag,
    )

    with pytest.raises(VergangenerTagError):
        service.buche(NUTZER_A, HALLE_A.id, datum, 2)

    assert issubclass(VergangenerTagError, UngueltigeAuswahlError)
    assert hallen.abfragen == []
    assert buchungen.pruefungen == []
    assert buchungen.speicherversuche == []


@pytest.mark.parametrize(
    "datum", [HEUTE, MORGEN], ids=["heute-grenzwert", "morgen"]
)
def test_tc100_heute_und_morgen_buchbar(
    service: BuchungService,
    buchungen: BuchungRepositoryAttrappe,
    datum: date,
) -> None:
    """TC-100 (REQ-04.4, AK-04.6, AK-04.7): heute und morgen.

    Vorbedingung: Anwendungsdatum 10.12.2026.
    Erwartet: Der Service meldet dieses Datum über ``heute()``; die
    Buchung am 10.12. (Grenzwert) und am 11.12.2026 wird nach der
    Vorprüfung genau einmal gespeichert.
    """
    ergebnis = service.buche(NUTZER_A, HALLE_A.id, datum, 2)

    assert service.heute() == HEUTE
    assert buchungen.pruefungen == [(HALLE_A.id, datum, 2)]
    assert buchungen.speicherversuche == [
        Buchung(None, datum, NUTZER_A, HALLE_A.id, 2)
    ]
    assert ergebnis.id == ERSTE_NEUE_ID


def _feste_uhr(zeitpunkt_utc: datetime) -> type[datetime]:
    """Liefere eine ``datetime``-Klasse mit festem ``now``."""

    class FesteUhr(datetime):
        """Ersetzt die Systemuhr durch einen festen UTC-Zeitpunkt."""

        @classmethod
        def now(cls, tz: tzinfo | None = None) -> datetime:
            """Liefere den festen Zeitpunkt in der Zeitzone ``tz``."""
            return zeitpunkt_utc.astimezone(tz)

    return FesteUhr


@pytest.mark.parametrize(
    ("zeitpunkt_utc", "erwartet"),
    [
        (datetime(2026, 12, 9, 23, 30, tzinfo=UTC), date(2026, 12, 10)),
        (datetime(2026, 12, 10, 22, 59, tzinfo=UTC), date(2026, 12, 10)),
        (datetime(2026, 6, 30, 22, 30, tzinfo=UTC), date(2026, 7, 1)),
    ],
    ids=["winter-0-30-uhr", "winter-23-59-uhr", "sommer-0-30-uhr"],
)
def test_tc101_standard_datumsgeber_europe_berlin(
    monkeypatch: pytest.MonkeyPatch,
    zeitpunkt_utc: datetime,
    erwartet: date,
) -> None:
    """TC-101 (REQ-04.4, Entwurf §2.2): Kalenderdatum in Europe/Berlin.

    Eingabe: feste Uhr kurz nach bzw. vor Mitternacht in Berlin,
    im Winter (UTC+1) und im Sommer (UTC+2). In den Fällen nach
    Mitternacht ist das UTC-Datum noch der Vortag.
    Erwartet: Standardfunktion und ein ohne ``heute`` erzeugter
    Service liefern das Berliner Kalenderdatum, nicht das UTC-Datum.
    """
    monkeypatch.setattr(
        buchung_service, "datetime", _feste_uhr(zeitpunkt_utc)
    )
    service = BuchungService(
        HalleRepositoryAttrappe([HALLE_A]),
        ZeitfensterRepositoryAttrappe(FENSTER),
        BuchungRepositoryAttrappe(set()),
    )

    assert heute_in_anwendungszeitzone() == erwartet
    assert service.heute() == erwartet


def test_tc105_fehlende_zeitzonendaten_verstaendlich(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """TC-105 (REQ-04.4, Entwurf §2.2): Zeitzone nicht verfügbar.

    Vorbedingung: Die Zeitzonendatenbank kennt die
    Anwendungszeitzone nicht (nachgestellt durch einen unbekannten
    Namen, wie ohne ``tzdata`` unter Windows).
    Erwartet: ``RuntimeError`` mit Hinweis auf ``tzdata``; der
    ursprüngliche ``ZoneInfoNotFoundError`` bleibt als Ursache
    erhalten.
    """
    monkeypatch.setattr(
        buchung_service, "ANWENDUNGSZEITZONE", "Nirgendwo/Unbekannt"
    )

    with pytest.raises(RuntimeError, match="tzdata") as info:
        anwendungszeitzone()

    assert isinstance(info.value.__cause__, ZoneInfoNotFoundError)


# --- Ehemalige Demo-Hallen (R75-09, Issue #75) ---

# Eigenes Orakel aus der Entscheidung zu R75-09 (Entwurf §5.2), nicht
# aus dem geprüften Code übernommen.
EHEMALIGE_DEMO_HALLEN = [
    Halle(1, "Demo-Halle Nord", "Flensburg"),
    Halle(2, "Demo-Halle Süd", "Flensburg"),
    Halle(3, "Demo-Halle West", "Heide"),
]


@pytest.mark.parametrize(
    "halle", EHEMALIGE_DEMO_HALLEN, ids=["nord", "sued", "west"]
)
def test_tc194_ehemalige_demo_halle_nicht_buchbar(
    buchungen: BuchungRepositoryAttrappe, halle: Halle
) -> None:
    """TC-194 (R75-09, REQ-04.1): Buchung einer ehemaligen Demo-Halle.

    Vorbedingung: Die Halle existiert noch (Altbestand mit Buchung).
    Erwartet: ``UngueltigeAuswahlError``; weder Belegungsprüfung noch
    Speicherversuch, auch nicht bei direkter Anfrage an den Service.
    """
    service = _service([halle, HALLE_B], buchungen)

    with pytest.raises(UngueltigeAuswahlError):
        service.buche(NUTZER_A, halle.id, TAG, 2)

    assert buchungen.pruefungen == []
    assert buchungen.speicherversuche == []


@pytest.mark.parametrize(
    "halle",
    [
        Halle(1, "Demo-Halle Nord", "Flensburg", "24937", "Weg 1"),
        Halle(1, "Demo-Halle Nord", "Flensburg", None, "Weg 1"),
        Halle(1, "Testhalle Nord", "Flensburg"),
        Halle(4, "Demo-Halle Nord", "Flensburg"),
        Halle(1, "Demo-Halle Nord", "Heide"),
    ],
    ids=[
        "mit-plz",
        "mit-adresse",
        "anderer-name",
        "andere-id",
        "andere-stadt",
    ],
)
def test_tc195_aehnliche_halle_bleibt_buchbar(
    buchungen: BuchungRepositoryAttrappe, halle: Halle
) -> None:
    """TC-195 (R75-09, Grenzfälle): nur die exakte Demo-Halle gesperrt.

    Je Fall weicht genau ein Merkmal von einer ehemaligen
    Demo-Halle ab.
    Erwartet: Die Buchung gelingt wie in TC-01; reale und sonstige
    Hallen sind von der Regel nicht betroffen.
    """
    service = _service([halle], buchungen)

    ergebnis = service.buche(NUTZER_A, halle.id, TAG, 2)

    assert ergebnis == Buchung(ERSTE_NEUE_ID, TAG, NUTZER_A, halle.id, 2)
    assert buchungen.speicherversuche == [
        Buchung(None, TAG, NUTZER_A, halle.id, 2)
    ]
