"""Unit-Tests der Postleitzahlsuche im HallenService (Issue #73).

Geprüft werden die Prüfregel ``pruefe_postleitzahl`` und
``HallenService.hallen_anzeigen`` mit Postleitzahlfilter, isoliert
von SQLite: Eine Testattrappe des ``HalleRepository`` hält
synthetische Hallen im Speicher, filtert wie vertraglich festgelegt
(exakte Stadt, exakte PLZ, UND-Verknüpfung) und zeichnet jeden
Aufruf auf. Die synthetischen Hallen, darunter eine mit führender
Null, sind keine realen Standorte.

Testorakel: REQ-02.3 bis REQ-02.5 und AK-02.3 bis AK-02.7 (04-1),
UC-09 (04-2) und die Suchregeln aus dem Implementierungsauftrag zu
#73: genau fünf ASCII-Ziffern, Randleerzeichen entfernt, leer
bedeutet kein Filter, exakter Vergleich ohne Teilwortsuche.
Negativfälle enthalten je Variante genau eine ungültige Klasse.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 07.12.2026
Bezug: REQ-02.3, REQ-02.4, REQ-02.5; UC-09; AK-02.3 bis AK-02.7;
ADR-01; NFR-05 (Isolation über abstrakte Schnittstellen); Issue #73
(nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung)
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Implementierungsauftrag zu #73. Prüfung
durch den Projektverantwortlichen steht aus.
"""

from datetime import date

import pytest

from hallenbuchung.fehler import UngueltigePostleitzahlError
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.repositories.schnittstellen import (
    BuchungRepository,
    HalleRepository,
    ZeitfensterRepository,
)
from hallenbuchung.services.hallen_service import (
    HallenService,
    pruefe_postleitzahl,
)

# Synthetische Hallen: zwei mit derselben PLZ in Stadt X, eine in
# Stadt Y mit führender Null, eine fiktive Demo-Halle ohne PLZ.
HALLE_X1 = Halle(1, "Halle X1", "Stadt X", "12345", "Weg 1")
HALLE_X2 = Halle(2, "Halle X2", "Stadt X", "12345", "Weg 2")
HALLE_X3 = Halle(3, "Halle X3", "Stadt X", "12346", "Weg 3")
HALLE_Y = Halle(4, "Halle Y", "Stadt Y", "01067", "Weg 4")
DEMO = Halle(5, "Demo-Halle", "Stadt X")
ALLE = [HALLE_X1, HALLE_X2, HALLE_X3, HALLE_Y, DEMO]


class HalleRepositoryAttrappe(HalleRepository):
    """Attrappe im Speicher; zeichnet (Stadt, PLZ) je Aufruf auf."""

    def __init__(self, hallen: list[Halle]) -> None:
        """Lege die Attrappe mit festen Hallen an."""
        self._hallen = hallen
        self.aufrufe: list[tuple[str | None, str | None]] = []

    def liste(
        self, stadt: str | None = None, plz: str | None = None
    ) -> list[Halle]:
        """Filtere exakt nach Stadt und PLZ (UND), wie vereinbart."""
        self.aufrufe.append((stadt, plz))
        return [
            halle
            for halle in self._hallen
            if (stadt is None or halle.stadt == stadt)
            and (plz is None or halle.plz == plz)
        ]

    def finde(self, halle_id: int) -> Halle | None:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("finde ist bei der Suche nicht erwartet")


class NichtErwartetZeitfensterRepository(ZeitfensterRepository):
    """Jeder Zugriff ist ein Testfehler; die Suche braucht keinen."""

    def liste(self) -> list[Zeitfenster]:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("ZeitfensterRepository nicht erwartet")

    def finde(self, nummer: int) -> Zeitfenster | None:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("ZeitfensterRepository nicht erwartet")


class NichtErwartetBuchungRepository(BuchungRepository):
    """Jeder Zugriff ist ein Testfehler; die Suche ist rein lesend."""

    def speichere(self, buchung: Buchung) -> Buchung:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("BuchungRepository nicht erwartet")

    def ist_belegt(self, halle_id: int, datum: date, nummer: int) -> bool:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("BuchungRepository nicht erwartet")

    def liste_fuer_nutzer(self, nutzer_id: int) -> list[Buchung]:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("BuchungRepository nicht erwartet")

    def loesche_eigene(self, buchung_id: int, nutzer_id: int) -> bool:
        """Wird bei der Suche nicht benötigt."""
        raise AssertionError("BuchungRepository nicht erwartet")


def _service() -> tuple[HallenService, HalleRepositoryAttrappe]:
    """Liefere Service und Attrappe mit den synthetischen Hallen."""
    repository = HalleRepositoryAttrappe(ALLE)
    service = HallenService(
        repository,
        NichtErwartetZeitfensterRepository(),
        NichtErwartetBuchungRepository(),
    )
    return service, repository


# --- Prüfregel pruefe_postleitzahl (REQ-02.4) ---


@pytest.mark.parametrize(
    ("eingabe", "erwartet"),
    [
        ("25746", "25746"),
        ("01067", "01067"),
        ("00000", "00000"),
        ("99999", "99999"),
        (" 25746 ", "25746"),
        ("\t24768\n", "24768"),
    ],
    ids=["gueltig", "fuehrende-null", "untergrenze", "obergrenze",
         "leerzeichen", "tab-zeilenende"],
)
def test_tc146_gueltige_postleitzahl(eingabe: str, erwartet: str) -> None:
    """TC-146 (REQ-02.4, AK-02.3): gültige Postleitzahlen.

    Äquivalenzklasse „fünf ASCII-Ziffern“ mit Grenzwerten 00000 und
    99999, führender Null und Randleerzeichen. Erwartet: dieselbe
    Ziffernfolge als ``str`` ohne Randleerzeichen; die führende
    Null bleibt erhalten.
    """
    ergebnis = pruefe_postleitzahl(eingabe)

    assert ergebnis == erwartet
    assert isinstance(ergebnis, str)


@pytest.mark.parametrize(
    "eingabe", [None, "", "   ", "\t\n"], ids=["none", "leer", "leerzeichen",
                                              "whitespace"]
)
def test_tc147_leere_postleitzahl_ist_kein_filter(
    eingabe: str | None,
) -> None:
    """TC-147 (REQ-02.4, AK-02.3): leeres Feld bedeutet kein Filter.

    Erwartet: ``None`` ohne Ausnahme.
    """
    assert pruefe_postleitzahl(eingabe) is None


@pytest.mark.parametrize(
    "eingabe",
    [
        "2574",
        "257466",
        "2574a",
        "25-46",
        "25 46",
        "\uff12\uff15\uff17\uff14\uff16",
        "\u0662\u0665\u0667\u0664\u0666",
        "' OR '1'='1",
        "25746; DROP TABLE halle",
        "+2574",
    ],
    ids=["vier-ziffern", "sechs-ziffern", "buchstabe", "bindestrich",
         "leerzeichen-innen", "vollbreite-ziffern",
         "arabisch-indische-ziffern", "sql-injektion",
         "sql-anhang", "vorzeichen"],
)
def test_tc148_ungueltige_postleitzahl(eingabe: str) -> None:
    """TC-148 (REQ-02.4, AK-02.4): ungültige Eingaben abgewiesen.

    Je Fall genau eine ungültige Klasse: zu kurz, zu lang, Buchstabe,
    Sonderzeichen, inneres Leerzeichen, Nicht-ASCII-Ziffern
    (vollbreit, arabisch-indisch), manipulierte Eingaben mit SQL und
    Vorzeichen. Erwartet: ``UngueltigePostleitzahlError``.
    """
    with pytest.raises(UngueltigePostleitzahlError):
        pruefe_postleitzahl(eingabe)


# --- HallenService.hallen_anzeigen mit PLZ (REQ-02.3, REQ-02.5) ---


def test_tc149_plz_mit_mehreren_treffern() -> None:
    """TC-149 (REQ-02.3, AK-02.3): PLZ mit mehreren Hallen.

    Erwartet: genau die Hallen mit exakt dieser PLZ in der Reihenfolge
    des Repositorys; keine Halle mit ähnlicher PLZ (12346), keine
    Demo-Halle ohne PLZ. Das Repository erhält die PLZ ohne Stadt.
    """
    service, repository = _service()

    hallen = service.hallen_anzeigen(None, " 12345 ")

    assert hallen == [HALLE_X1, HALLE_X2]
    assert repository.aufrufe == [(None, "12345")]


def test_tc150_plz_mit_einem_und_ohne_treffer() -> None:
    """TC-150 (REQ-02.3, AK-02.3, AK-02.5): genau ein bzw. kein Treffer.

    Erwartet: Bei 01067 genau die Halle mit führender Null; bei einer
    gültigen, nicht vergebenen PLZ eine leere Liste ohne Ausnahme.
    Ein Teilwort (0106 bzw. 1067) wird nicht als Präfix gesucht,
    sondern als ungültig abgewiesen.
    """
    service, _ = _service()

    assert service.hallen_anzeigen(None, "01067") == [HALLE_Y]
    assert service.hallen_anzeigen(None, "54321") == []
    for teilwort in ("0106", "1067"):
        with pytest.raises(UngueltigePostleitzahlError):
            service.hallen_anzeigen(None, teilwort)


def test_tc151_ungueltige_plz_fragt_repository_nicht_ab() -> None:
    """TC-151 (REQ-02.4, AK-02.4, ADR-01): Prüfung vor dem Zugriff.

    Erwartet: Bei ungültiger PLZ, auch zusammen mit einer Stadt,
    ``UngueltigePostleitzahlError``; das Repository wird nicht
    abgefragt, die Eingabe erreicht also keine Datenbank.
    """
    service, repository = _service()

    with pytest.raises(UngueltigePostleitzahlError):
        service.hallen_anzeigen("Stadt X", "' OR 1=1 --")

    assert repository.aufrufe == []


@pytest.mark.parametrize(
    ("stadt", "plz", "erwartet"),
    [
        ("Stadt X", "12345", [HALLE_X1, HALLE_X2]),
        ("Stadt X", "01067", []),
        (" Stadt Y ", "01067", [HALLE_Y]),
    ],
    ids=["passend", "nicht-passend", "randleerzeichen"],
)
def test_tc152_stadt_und_plz_gemeinsam(
    stadt: str, plz: str, erwartet: list[Halle]
) -> None:
    """TC-152 (REQ-02.3, AK-02.6): UND-Verknüpfung beider Filter.

    Erwartet: nur Hallen, die Stadt und PLZ erfüllen; eine PLZ aus
    einer anderen Stadt ergibt eine leere Liste. Beide Werte gehen
    bereinigt an das Repository.
    """
    service, repository = _service()

    assert service.hallen_anzeigen(stadt, plz) == erwartet
    assert repository.aufrufe == [(stadt.strip(), plz)]


@pytest.mark.parametrize(
    ("stadt", "plz", "erwartet"),
    [
        (None, None, ALLE),
        ("", "", ALLE),
        ("Stadt X", None, [HALLE_X1, HALLE_X2, HALLE_X3, DEMO]),
        ("Stadt X", "  ", [HALLE_X1, HALLE_X2, HALLE_X3, DEMO]),
    ],
    ids=["ohne-filter", "leere-felder", "nur-stadt", "stadt-leere-plz"],
)
def test_tc153_ohne_plz_wie_bisher(
    stadt: str | None, plz: str | None, erwartet: list[Halle]
) -> None:
    """TC-153 (REQ-02.1, REQ-02.2, AK-02.3): ohne PLZ wie vor #73.

    Erwartet: Ohne oder mit leerer PLZ verhält sich die Suche wie
    der bisherige Stadtfilter; Demo-Hallen ohne PLZ bleiben
    enthalten; das Repository erhält ``plz=None``.
    """
    service, repository = _service()

    assert service.hallen_anzeigen(stadt, plz) == erwartet
    assert [aufruf[1] for aufruf in repository.aufrufe] == [None]
