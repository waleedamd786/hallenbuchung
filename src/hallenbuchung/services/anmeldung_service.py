"""Modul anmeldung_service: Anmeldung mit vorhandenen Konten.

Der AnmeldungService prüft Zugangsdaten gegen die gespeicherten
Werkzeug-Passwort-Hashes und lädt den angemeldeten Nutzer anhand der
Nutzer-ID aus der Session. Er kennt nur die abstrakte Schnittstelle
``NutzerRepository`` und enthält weder SQL noch HTTP-Logik (ADR-01).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01.1, REQ-01.2; UC-01; AK-01.1, AK-01.2; NFR-03, QS-03;
ADR-01; Entwurf §2, §2.1; Issue #26
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import secrets
from functools import cache

from werkzeug.security import check_password_hash, generate_password_hash

from hallenbuchung.models import Nutzer
from hallenbuchung.repositories.schnittstellen import NutzerRepository

# Gleiches Hashverfahren wie bei den Demo-Konten in schema.sql, damit
# die Dummy-Prüfung denselben Rechenaufwand verursacht.
HASH_VERFAHREN = "pbkdf2:sha256"


@cache
def _dummy_hash() -> str:
    """Liefere einen einmalig erzeugten Hash ohne bekanntes Passwort.

    Das Passwort ist zufällig und wird nirgends gespeichert; kein
    Eingabewert kann daher zu diesem Hash passen.
    """
    return generate_password_hash(
        secrets.token_urlsafe(32), method=HASH_VERFAHREN
    )


class AnmeldungService:
    """Prüft Zugangsdaten und lädt angemeldete Nutzer (REQ-01)."""

    def __init__(self, nutzer_repository: NutzerRepository) -> None:
        """Initialisiere den Service.

        Args:
            nutzer_repository: Lesender Zugriff auf Nutzerkonten.
        """
        self._nutzer_repository = nutzer_repository

    def anmelden(self, email: str, passwort: str) -> Nutzer | None:
        """Prüfe die Zugangsdaten eines vorhandenen Kontos.

        Die E-Mail-Adresse wird vor der Suche von umgebenden
        Leerzeichen befreit und kleingeschrieben. Das Passwort wird
        unverändert geprüft.

        Args:
            email: Eingegebene E-Mail-Adresse.
            passwort: Eingegebenes Passwort im Klartext; es wird nur
                mit dem gespeicherten Hash verglichen, nie gespeichert.

        Returns:
            Das Konto bei gültigen Zugangsdaten, sonst ``None``. Ein
            unbekanntes Konto und ein falsches Passwort sind von außen
            nicht unterscheidbar (AK-01.2).
        """
        # Nur die E-Mail wird normalisiert: Groß- und Kleinschreibung
        # und Leerzeichen am Rand sind bei Adressen versehentlich. Beim
        # Passwort sind sie Teil des Geheimnisses.
        normalisierte_email = email.strip().lower()
        konto = None
        if normalisierte_email:
            konto = self._nutzer_repository.finde_nach_email(
                normalisierte_email
            )
        if konto is None:
            # Auch ohne Konto wird ein Hash geprüft. Sonst antwortete
            # eine unbekannte E-Mail messbar schneller als ein falsches
            # Passwort, und registrierte Konten ließen sich über die
            # Antwortzeit ermitteln. Das Ergebnis ist bedeutungslos.
            check_password_hash(_dummy_hash(), passwort)
            return None
        if check_password_hash(konto.passwort_hash, passwort):
            return konto
        return None

    def angemeldeter_nutzer(self, nutzer_id: int) -> Nutzer | None:
        """Lade den Nutzer zur Nutzer-ID aus der Session.

        Args:
            nutzer_id: In der Session gespeicherte Nutzer-ID.

        Returns:
            Das Konto oder ``None``, wenn es nicht mehr existiert,
            z. B. nach einer neu angelegten Datenbank.
        """
        return self._nutzer_repository.finde(nutzer_id)
