"""Fachliche Fehler für REQ-03 bis REQ-05.

KI: ChatGPT unterstützte die Implementierung gemäß Detailentwurf.
"""


class ZeitfensterBelegtError(Exception):
    """Eine Buchung für dieselbe Halle, Datum und Zeitfenster existiert."""


class UngueltigeAuswahlError(Exception):
    """Die gewählte Halle, das Datum oder Zeitfenster ist ungültig."""


class BuchungNichtVerfuegbarError(Exception):
    """Eine Buchung fehlt oder gehört nicht dem angemeldeten Nutzer."""
