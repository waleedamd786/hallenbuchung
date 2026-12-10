# Automatisierte Browserläufe der Akzeptanztests

Diese Skripte führen die Akzeptanztests AT-01 bis AT-08 und den Lauf mit Altbestand (R75-09) in einem echten Browser aus. Sie wurden während #26 bis #75 im temporären Arbeitsordner von Claude Code entwickelt und mit Issue #36 (10.12.2026) unverändert in Prüflogik und Sollwerten ins Repository übernommen, damit die Läufe wiederholbar bleiben. Beim Übernehmen wurden nur Ruff-Befunde der Projektkonfiguration behoben, Importpfade vereinheitlicht und Modulköpfe ergänzt.

**Keine pytest-Tests:** Die Dateien heißen nicht `test_*.py` und werden von `pytest` nicht gesammelt. Sie gehören nicht zur Zeilen- und Zweigüberdeckung.

| Skript | Akzeptanztest | Prüfschritte | Hinweis |
|---|---|---|---|
| `at01_cdp.py` | AT-01 Anmelden, Abmelden | 8 | Schritt 8 startet ohne SECRET_KEY |
| `at02_cdp.py` | AT-02 Hallenübersicht, Stadtfilter | 8 | |
| `at03_cdp.py` | AT-03 Zeitfenster, Belegung | 10 | enthält eine Messung zu NFR-01 mit 1000 Buchungen |
| `at04_cdp_v2.py` | AT-04 Buchen einschließlich REQ-04.4 | 13 | zählt Klicks (NFR-02); enthält die gemeinsamen CDP-Hilfen |
| `at05_cdp.py` | AT-05 eigene Buchungen | 13 | zwei getrennte Browser-Kontexte |
| `at06_cdp.py` | AT-06 reale Hallen (#71) | 8 | |
| `at07_cdp.py` | AT-07 Postleitzahlsuche (#73) | 10 | |
| `at08_cdp.py` | AT-08 Webdesign (#75) | 18 | Smartphone-, Tablet- und Tastaturprüfung |
| `altbestand_cdp.py` | Altbestand mit ehemaliger Demo-Buchung (R75-09) | 5 | nutzt `bilder.py` |
| `bilder.py` | Hilfsmodul: Bildschirmfotos, Breitenprüfung | – | |
| `starter.py` | Hilfsmodul: Server mit festem Anwendungsdatum 10.12.2026 | – | |

**Voraussetzungen:** Windows mit Google Chrome unter `C:\Program Files\Google\Chrome\Application\chrome.exe`, die Projekt-`.venv` (`requirements-dev.txt`). Weitere Pakete sind nicht nötig; die Skripte steuern Chrome über das DevTools-Protokoll nur mit der Standardbibliothek.

**Isolation:** Jedes Skript startet die Anwendung mit einer eigenen, neuen SQLite-Datenbank und einem eigenen Chrome-Profil im angegebenen Arbeitsordner. Es verwendet die Ports 5057 bis 5070 und 9337 bis 9340, nie 5000. Die reguläre Datenbank unter `instance/` bleibt unberührt.

**Aufruf** (PowerShell, im Projektordner; Arbeitsordner außerhalb des Repositorys):

```powershell
$arbeit = "$env:TEMP\hallenbuchung-at-laeufe"
foreach ($t in "at01_cdp","at02_cdp","at03_cdp","at04_cdp_v2","at05_cdp","at06_cdp","at07_cdp","at08_cdp","altbestand_cdp") {
    .\.venv\Scripts\python.exe "tests\akzeptanz\$t.py" (Get-Location).Path "$arbeit\$t" lauf | Tee-Object "$arbeit-$t.txt"
}
```

Jedes Skript gibt je Prüfschritt `OK` oder `ABWEICHUNG` mit dem beobachteten Wert und am Ende `GESAMT: bestanden` bzw. eine Abweichung aus. Die Ergebnisse werden in [akzeptanztests.md](../../docs/testing/akzeptanztests.md) dokumentiert.

**Grenzen:** Die Läufe sind automatisierte Prüfungen durch Claude Code, keine menschlichen Akzeptanztests. Für diese gibt es die [Anleitung für die menschlichen Akzeptanztests](../../docs/testing/anleitung-menschliche-akzeptanztests.md). Alle öffentlichen Funktionen, Klassen und Methoden haben Docstrings; Typangaben fehlen bewusst (eigenständige Prüfskripte ohne Schnittstelle für anderen Code). Die erweiterten Ruff-Befunde sind im [Reviewprotokoll #36](../../docs/testing/reviewprotokoll-36.md), Abschnitt 6a, nach Regeltyp bewertet (R36-02): keine Programmierfehler oder Sicherheitslücken, Zuverlässigkeitsrisiken behoben, rein stilistische Abweichungen begründet akzeptiert. Die Projektkonfiguration von Ruff meldet nichts.

**KI-Nutzung:** Alle Skripte vollständig mit Claude Code (Opus) erstellt. Die Prüfung durch den Projektverantwortlichen steht aus.
