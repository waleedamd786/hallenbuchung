"""pruefe_nfr05: Prüft NFR-05 anhand eines Coverage-JSON-Berichts.

Liest den JSON-Bericht einer Messung nur mit den Unit-Tests und
bewertet ausschließlich die Zweigüberdeckung des BuchungService
(``covered_branches`` / ``num_branches``). Gibt Soll, Ist und
Urteil aus. Rückgabecode 0 nur bei erfüllter Anforderung, sonst 1;
fehlende oder ungültige Messdaten gelten als nicht erfüllt.

Aufruf (wie in GitHub Actions)::

    pytest tests/unit --cov=hallenbuchung.services.buchung_service
        --cov-branch --cov-report=json:nfr05-coverage.json
    python tests/qualitaet/pruefe_nfr05.py nfr05-coverage.json

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 10.12.2026 (Issue #37, Befund R37-03)
Bezug: NFR-05, QS-05, ADR-01
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
"""
import json
import sys
from pathlib import Path

MINDEST_ZWEIGUEBERDECKUNG = 80.0
MODUL_ENDUNG = "hallenbuchung/services/buchung_service.py"
# Skriptname und Pfad zum JSON-Bericht.
ANZAHL_ARGUMENTE = 2


class UngueltigeMessdatenError(Exception):
    """Messdaten fehlen oder sind für die Bewertung unbrauchbar."""


def lies_zweige(bericht: dict) -> tuple[int, int]:
    """Liest die Zweigzahlen des BuchungService aus dem Bericht.

    Args:
        bericht: Eingelesener Coverage-JSON-Bericht.

    Returns:
        Abgedeckte und vorhandene Zweige als Paar.

    Raises:
        UngueltigeMessdatenError: Wenn ohne Zweigmessung gemessen
            wurde, das Modul fehlt oder mehrfach vorkommt oder die
            Zahlen unplausibel sind.
    """
    if bericht.get("meta", {}).get("branch_coverage") is not True:
        raise UngueltigeMessdatenError(
            "Bericht ohne Zweigmessung (--cov-branch)."
        )
    # Windows-Pfade enthalten Backslashes; vor dem Vergleich angleichen.
    treffer = [
        daten for pfad, daten in bericht.get("files", {}).items()
        if pfad.replace("\\", "/").endswith(MODUL_ENDUNG)
    ]
    if len(treffer) != 1:
        raise UngueltigeMessdatenError(
            f"{MODUL_ENDUNG} nicht eindeutig im Bericht "
            f"({len(treffer)} Treffer)."
        )
    zusammenfassung = treffer[0].get("summary", {})
    abgedeckt = zusammenfassung.get("covered_branches")
    vorhanden = zusammenfassung.get("num_branches")
    # bool ist in Python eine Unterklasse von int und wird abgelehnt.
    zahlen_gueltig = all(
        isinstance(wert, int) and not isinstance(wert, bool)
        for wert in (abgedeckt, vorhanden)
    )
    if not zahlen_gueltig or not 0 <= abgedeckt <= vorhanden:
        raise UngueltigeMessdatenError("Ungültige Zweigzahlen im Bericht.")
    # Ohne Zweige ist kein Prozentwert bestimmbar; das darf NFR-05
    # nicht stillschweigend als erfüllt gelten lassen.
    if vorhanden == 0:
        raise UngueltigeMessdatenError("Im BuchungService wurden keine Zweige "
                              "gemessen.")
    return abgedeckt, vorhanden


def pruefe(pfad: Path) -> int:
    """Bewertet NFR-05 und gibt das Ergebnis aus.

    Args:
        pfad: Pfad zum Coverage-JSON-Bericht.

    Returns:
        0, wenn die Zweigüberdeckung den Mindestwert erreicht,
        sonst 1 (auch bei fehlenden oder ungültigen Messdaten).
    """
    print(f"NFR-05 Soll: mindestens {MINDEST_ZWEIGUEBERDECKUNG:.0f} % "
          "Zweigüberdeckung im BuchungService (nur Unit-Tests)")
    try:
        bericht = json.loads(pfad.read_text(encoding="utf-8"))
        abgedeckt, vorhanden = lies_zweige(bericht)
    except (
        OSError, ValueError, AttributeError, UngueltigeMessdatenError
    ) as fehler:
        print(f"NFR-05 Ist: keine gültigen Messdaten ({fehler})")
        print("NFR-05 Urteil: NICHT ERFÜLLT")
        return 1
    prozent = 100.0 * abgedeckt / vorhanden
    print(f"NFR-05 Ist: {abgedeckt}/{vorhanden} Zweige = {prozent:.1f} %")
    if prozent >= MINDEST_ZWEIGUEBERDECKUNG:
        print("NFR-05 Urteil: ERFÜLLT")
        return 0
    print("NFR-05 Urteil: NICHT ERFÜLLT")
    return 1


if __name__ == "__main__":
    if len(sys.argv) != ANZAHL_ARGUMENTE:
        print("Aufruf: python tests/qualitaet/pruefe_nfr05.py "
              "<coverage.json>")
        sys.exit(1)
    sys.exit(pruefe(Path(sys.argv[1])))
