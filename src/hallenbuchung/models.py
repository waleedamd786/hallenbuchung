"""Modul models: unveränderliche Fachobjekte von HallenBuchung.

Die Datenklassen bilden die Fachklassen des Klassendiagramms
(Entwurf §2) ab. Sie sind ``frozen``, damit geladene Objekte nicht
unbemerkt verändert werden; Änderungen erzeugen neue Objekte, z. B.
``dataclasses.replace`` beim Speichern einer Buchung.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation nach Review)
Überarbeitet: 07.12.2026, Issue #71: ``Halle`` um Postleitzahl und
Adresse ergänzt (nachträgliche, vom Projektverantwortlichen
freigegebene Erweiterung um reale Hallenstandorte).
Überarbeitet: 09.12.2026, Issue #75 (R75-09): Kennzeichnung der
ehemaligen Demo-Hallen (``EHEMALIGE_DEMO_HALLEN``,
``Halle.ist_ehemalige_demo_halle``) für die Fachregel, dass sie nicht
mehr angezeigt und nicht neu gebucht werden.
Bezug: REQ-01 bis REQ-05; NFR-03, NFR-06; ADR-01, ADR-03;
Issues #25, #31
KI-Unterstützung: ChatGPT beim Entwurf und bei der Implementierung;
Claude Code (Opus) beim Review und bei der Überarbeitung der
Dokumentation. Prüfung durch den Projektverantwortlichen steht aus.
"""

from dataclasses import dataclass
from datetime import date, time

# Die drei fiktiven Demo-Hallen der Startdaten bis #75 als
# (id, name, stadt), Entwurf §5.2. Sie gehören nicht mehr zum
# Angebot, können in älteren Datenbanken aber noch mit Buchungen
# vorkommen (R75-09). Als ehemalige Demo-Halle gilt nur ein Eintrag,
# der in allen drei Werten übereinstimmt und keine Anschrift hat;
# so wird keine reale oder sonstige Halle versehentlich erfasst.
EHEMALIGE_DEMO_HALLEN = (
    (1, "Demo-Halle Nord", "Flensburg"),
    (2, "Demo-Halle Süd", "Flensburg"),
    (3, "Demo-Halle West", "Heide"),
)


@dataclass(frozen=True)
class Nutzer:
    """Vorhandenes Nutzerkonto (REQ-01).

    Attributes:
        id: Eindeutige Nutzer-ID.
        email: Eindeutige E-Mail-Adresse zur Anmeldung.
        passwort_hash: Werkzeug-Passwort-Hash, nie Klartext
            (NFR-03).
    """

    id: int
    email: str
    passwort_hash: str


@dataclass(frozen=True)
class Halle:
    """Buchbare Sporthalle (REQ-02).

    Postleitzahl und Adresse haben nur die realen Hallenstandorte
    aus #71. Die fiktiven Demo-Hallen besitzen keine Anschrift; die
    Standardwerte ``None`` halten außerdem alle bisherigen Aufrufe
    mit drei Werten gültig.

    Attributes:
        id: Eindeutige Hallen-ID.
        name: Anzeigename der Halle.
        stadt: Stadt, nach der gefiltert werden kann.
        plz: Fünfstellige Postleitzahl als Zeichenkette, damit eine
            führende Null erhalten bliebe; ``None`` bei Demo-Hallen.
        adresse: Straße und Hausnummer wie in der Quelle angegeben;
            ``None`` bei Demo-Hallen.
    """

    id: int
    name: str
    stadt: str
    plz: str | None = None
    adresse: str | None = None

    @property
    def ist_ehemalige_demo_halle(self) -> bool:
        """Gib an, ob dies eine der früheren Demo-Hallen ist (R75-09).

        Solche Hallen erscheinen nicht in der Übersicht und sind
        nicht neu buchbar; bestehende Buchungen bleiben sichtbar
        und stornierbar.

        Returns:
            ``True`` bei exakter Übereinstimmung von ID, Name und
            Stadt mit ``EHEMALIGE_DEMO_HALLEN`` und fehlender
            Anschrift, sonst ``False``.
        """
        return (
            (self.id, self.name, self.stadt) in EHEMALIGE_DEMO_HALLEN
            and self.plz is None
            and self.adresse is None
        )


@dataclass(frozen=True)
class Zeitfenster:
    """Aus den Startdaten geladene Zeitspanne (ADR-03, NFR-06).

    Anzahl und Uhrzeiten stehen nicht im Code, sondern in der
    Tabelle ``zeitfenster``.

    Attributes:
        nummer: Fachliche Nummer des Zeitfensters.
        beginn: Startzeit.
        ende: Endzeit; liegt nach ``beginn``.
    """

    nummer: int
    beginn: time
    ende: time


@dataclass(frozen=True)
class Buchung:
    """Buchung mit den Identitäten ihrer drei Beziehungen.

    Statt vollständiger Objekte werden nur IDs gehalten; für die
    Buchungslogik genügt die verifizierte Nutzer-ID (Entwurf §2.1).

    Attributes:
        id: Buchungs-ID; ``None`` bei einer noch nicht
            gespeicherten Buchung. Die ID vergibt die Datenbank.
        datum: Gebuchter Tag.
        nutzer_id: ID des buchenden Nutzers aus der Session.
        halle_id: ID der gebuchten Halle.
        zeitfenster_nummer: Nummer des gebuchten Zeitfensters.
    """

    id: int | None
    datum: date
    nutzer_id: int
    halle_id: int
    zeitfenster_nummer: int
