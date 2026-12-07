"""Modul fehler: fachliche Ausnahmen von HallenBuchung.

Die Ausnahmen trennen fachliche Ablehnungen (belegtes Zeitfenster,
ungültige Auswahl, fehlende oder fremde Buchung) von technischen
Datenbankfehlern (``sqlite3.Error``). Repositorys und Services lösen
sie aus; Routen übersetzen sie in verständliche Hinweise, ohne
interne Details anzuzeigen (Entwurf §2.1).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 03.12.2026 (Commit 75d448c)
Überarbeitet: 04.12.2026 (Dokumentation nach Review)
Überarbeitet: 07.12.2026, Issue #29: VergangenerTagError (REQ-04.4)
Überarbeitet: 07.12.2026, Issue #30: Modulkommentar aktualisiert;
BuchungNichtVerfuegbarError wird nun beim Stornieren genutzt (REQ-05)
Überarbeitet: 07.12.2026, Issue #73: UngueltigePostleitzahlError für
die Postleitzahlsuche (REQ-02.3, REQ-02.4)
Bezug: REQ-03, REQ-04, REQ-05; NFR-04; Issues #25, #31
KI-Unterstützung: ChatGPT bei der Implementierung gemäß
Detailentwurf; Claude Code (Opus) beim Review und bei der
Überarbeitung der Dokumentation. Prüfung durch den
Projektverantwortlichen steht aus.
"""


class ZeitfensterBelegtError(Exception):
    """Halle, Datum und Zeitfenster sind bereits gebucht.

    Wird auch ausgelöst, wenn bei gleichzeitigen Anfragen die
    UNIQUE-Regel der Datenbank den späteren Schreibversuch abweist
    (REQ-04.2, NFR-04).
    """


class UngueltigeAuswahlError(Exception):
    """Die gewählte Halle, das Datum oder Zeitfenster ist ungültig."""


class VergangenerTagError(UngueltigeAuswahlError):
    """Das Buchungsdatum liegt vor dem heutigen Kalenderdatum.

    Maßgeblich ist das Kalenderdatum in Europe/Berlin (REQ-04.4).
    Als Unterklasse bleibt der Fall eine ungültige Auswahl; die
    eigene Klasse erlaubt der Route den genauen Hinweis.
    """


class UngueltigePostleitzahlError(Exception):
    """Die eingegebene Postleitzahl hat nicht genau fünf Ziffern.

    Gilt für jede nicht leere Eingabe, die nach dem Entfernen der
    Randleerzeichen nicht aus genau fünf ASCII-Ziffern besteht
    (REQ-02.4). Die Route zeigt dafür einen festen Hinweis und gibt
    die Eingabe nicht als Suchwert weiter.
    """


class BuchungNichtVerfuegbarError(Exception):
    """Eine Buchung fehlt oder gehört nicht dem angemeldeten Nutzer.

    Beide Fälle werden bewusst gleich behandelt, damit eine Person
    nicht erkennen kann, ob eine fremde Buchungs-ID existiert
    (REQ-05.3).
    """
