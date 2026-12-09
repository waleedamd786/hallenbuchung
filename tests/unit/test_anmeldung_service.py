"""Unit-Tests des AnmeldungService mit einer Repository-Testattrappe.

Der Service wird isoliert von SQLite geprüft: Eine Testattrappe des
abstrakten ``NutzerRepository`` hält die Konten im Speicher und
zeichnet die abgefragten E-Mail-Adressen auf. Die Testorakel stammen
aus AK-01.1/AK-01.2 (04-1), Entwurf §2.1 und den Entscheidungen des
Projektverantwortlichen zu #26 (E-Mail-Normalisierung, neutrale
Ablehnung, Dummy-Hashprüfung), nicht aus dem Verhalten des Codes.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01.1, REQ-01.2; AK-01.1, AK-01.2; NFR-03; Issue #26
Überarbeitet: 09.12.2026, Issue #34: TC-204 prüft, dass der
Dummy-Hash dasselbe Verfahren und denselben Aufwand hat wie die
Kontenhashes der Startdaten (Lücke aus der Mutationsprobe U06).
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem freigegebenen Plan. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re

import pytest
from werkzeug.security import generate_password_hash

from hallenbuchung.models import Nutzer
from hallenbuchung.repositories.datenbank import SCHEMA_DATEI
from hallenbuchung.repositories.schnittstellen import NutzerRepository
from hallenbuchung.services import anmeldung_service
from hallenbuchung.services.anmeldung_service import AnmeldungService

# Geringer Hashaufwand nur für die Testkonten der Attrappe, damit die
# Unit-Tests schnell bleiben. Der Dummy-Hash im Service bleibt echt.
TEST_HASH_VERFAHREN = "pbkdf2:sha256:1000"

PASSWORT_1 = "Demo1-Passwort!"
PASSWORT_2 = "Demo2-Passwort!"
KONTO_1 = Nutzer(
    1,
    "demo1@example.test",
    generate_password_hash(PASSWORT_1, method=TEST_HASH_VERFAHREN),
)
KONTO_2 = Nutzer(
    2,
    "demo2@example.test",
    generate_password_hash(PASSWORT_2, method=TEST_HASH_VERFAHREN),
)


class NutzerRepositoryAttrappe(NutzerRepository):
    """Speicherbasierte Testattrappe mit Aufzeichnung der Abfragen."""

    def __init__(self, konten: list[Nutzer]) -> None:
        """Lege die Attrappe mit festen Konten an."""
        self._konten = {konto.email: konto for konto in konten}
        self.abgefragte_emails: list[str] = []

    def finde_nach_email(self, email: str) -> Nutzer | None:
        """Suche exakt wie SQLite, also ohne Normalisierung."""
        self.abgefragte_emails.append(email)
        return self._konten.get(email)

    def finde(self, nutzer_id: int) -> Nutzer | None:
        """Suche ein Konto anhand seiner ID."""
        for konto in self._konten.values():
            if konto.id == nutzer_id:
                return konto
        return None


@pytest.fixture
def repository() -> NutzerRepositoryAttrappe:
    """Liefere eine Attrappe mit den zwei Testkonten."""
    return NutzerRepositoryAttrappe([KONTO_1, KONTO_2])


@pytest.fixture
def service(repository: NutzerRepositoryAttrappe) -> AnmeldungService:
    """Liefere einen Service auf der Attrappe."""
    return AnmeldungService(repository)


def test_tc45_gueltige_zugangsdaten(service: AnmeldungService) -> None:
    """TC-45 (REQ-01.1, AK-01.1): gültige Zugangsdaten.

    Erwartet: Das passende Konto wird zurückgegeben.
    """
    assert service.anmelden("demo1@example.test", PASSWORT_1) == KONTO_1


@pytest.mark.parametrize(
    "falsches_passwort",
    [
        "",
        "demo1-passwort!",
        PASSWORT_2,
        "Demo1-Passwort",
    ],
    ids=["leer", "gross_klein", "fremdes_konto", "unvollstaendig"],
)
def test_tc46_falsches_passwort(
    service: AnmeldungService, falsches_passwort: str
) -> None:
    """TC-46 (REQ-01.2, AK-01.2, NFR-03): falsches Passwort.

    Erwartet: ``None``; je Fall genau eine ungültige Klasse.
    """
    assert service.anmelden("demo1@example.test", falsches_passwort) is None


@pytest.mark.parametrize(
    "email",
    ["unbekannt@example.test", "", "   "],
    ids=["unbekannt", "leer", "nur_leerzeichen"],
)
def test_tc47_kein_konto_mit_dummy_pruefung(
    service: AnmeldungService,
    monkeypatch: pytest.MonkeyPatch,
    email: str,
) -> None:
    """TC-47 (REQ-01.2, Entscheidung 4): kein passendes Konto.

    Erwartet: ``None`` ohne Ausnahme; genau eine Hashprüfung gegen
    den Dummy-Hash, damit die Antwortzeit kein Konto verrät.
    """
    gepruefte_hashes: list[str] = []
    original = anmeldung_service.check_password_hash

    def spion(passwort_hash: str, passwort: str) -> bool:
        gepruefte_hashes.append(passwort_hash)
        return original(passwort_hash, passwort)

    monkeypatch.setattr(anmeldung_service, "check_password_hash", spion)

    assert service.anmelden(email, PASSWORT_1) is None
    assert gepruefte_hashes == [anmeldung_service._dummy_hash()]


def test_tc48_email_wird_normalisiert(
    service: AnmeldungService, repository: NutzerRepositoryAttrappe
) -> None:
    """TC-48 (Entscheidung 3): Leerzeichen und Großschreibung.

    Erwartet: Anmeldung gelingt; das Repository wird mit der
    normalisierten Adresse abgefragt.
    """
    nutzer = service.anmelden(" Demo1@Example.TEST ", PASSWORT_1)

    assert nutzer == KONTO_1
    assert repository.abgefragte_emails == ["demo1@example.test"]


def test_tc49_passwort_wird_nicht_normalisiert(
    service: AnmeldungService,
) -> None:
    """TC-49 (Entscheidung 3, Grenzfall): Passwort bleibt unverändert.

    Erwartet: Ein angehängtes Leerzeichen macht das Passwort falsch.
    """
    assert service.anmelden("demo1@example.test", PASSWORT_1 + " ") is None


@pytest.mark.parametrize(
    ("nutzer_id", "erwartet"),
    [(1, KONTO_1), (999, None)],
    ids=["vorhanden", "unbekannt"],
)
def test_tc50_angemeldeter_nutzer(
    service: AnmeldungService, nutzer_id: int, erwartet: Nutzer | None
) -> None:
    """TC-50 (Entwurf §2.1, #26): Nutzer zur Session-ID laden.

    Erwartet: das Konto bzw. ``None`` für eine unbekannte ID.
    """
    assert service.angemeldeter_nutzer(nutzer_id) == erwartet


# Werkzeug-Hashes beginnen mit "Verfahren:Hashfunktion:Iterationen"
# vor dem ersten "$"; dieser Teil bestimmt den Rechenaufwand.
HASH_PARAMETER = re.compile(r"'(pbkdf2:[a-z0-9]+:[0-9]+)\$")


def test_tc204_dummy_hash_mit_aufwand_der_konten() -> None:
    """TC-204 (REQ-01.2, AK-01.2, Entscheidung 4): gleicher Aufwand.

    Die Dummy-Prüfung (TC-47) schützt nur dann vor dem Ermitteln
    registrierter Konten über die Antwortzeit, wenn sie so teuer ist
    wie die Prüfung eines echten Kontos. Statt einer unzuverlässigen
    Zeitmessung vergleicht der Test die Hashparameter.
    Orakel: die Kontenhashes in ``schema.sql`` (Startdaten), nicht
    der Service. Erwartet: Alle Konten nutzen dieselben Parameter,
    und der Dummy-Hash beginnt mit genau diesen.
    """
    schema = SCHEMA_DATEI.read_text(encoding="utf-8")
    kontoparameter = set(HASH_PARAMETER.findall(schema))

    assert len(kontoparameter) == 1, kontoparameter
    dummy_parameter = anmeldung_service._dummy_hash().split("$")[0]
    assert dummy_parameter == kontoparameter.pop()
