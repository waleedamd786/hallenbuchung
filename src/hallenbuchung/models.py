"""Unveränderliche Fachobjekte für REQ-01 bis REQ-05.

KI: ChatGPT unterstützte den Entwurf und die Implementierung.
"""

from dataclasses import dataclass
from datetime import date, time


@dataclass(frozen=True)
class Nutzer:
    """Vorhandenes Nutzerkonto mit gehashtem Passwort."""

    id: int
    email: str
    passwort_hash: str


@dataclass(frozen=True)
class Halle:
    """Buchbare Sporthalle."""

    id: int
    name: str
    stadt: str


@dataclass(frozen=True)
class Zeitfenster:
    """Eine aus Startdaten geladene Zeitspanne."""

    nummer: int
    beginn: time
    ende: time


@dataclass(frozen=True)
class Buchung:
    """Buchung mit Identitäten ihrer drei fachlichen Beziehungen."""

    id: int | None
    datum: date
    nutzer_id: int
    halle_id: int
    zeitfenster_nummer: int
