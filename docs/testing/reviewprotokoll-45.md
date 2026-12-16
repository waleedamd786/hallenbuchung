# Reviewprotokoll #45 – Release v1.0 vorbereiten

**Gegenstand:** Release-Bereitschaft von v1.0 und die Release-Dokumentation: CHANGELOG, README, [Release Notes v1.0](../release-notes-v1.0.md), Traceability, KI-Nutzung.
**Issue #45:** „Release v1.0 erstellen und Projekt abgeben“; Text laut öffentlicher GitHub-API: „Finales Release veröffentlichen und Repository-Link in Moodle einreichen“ (Milestone „v1.0 – Abgabe“).
**Branch:** `release-v10-45`, erstellt von `main` = `origin/main` = `decbe4d` (Merge von #44).
**Art:** KI-unterstütztes Review durch Claude Code (Opus 5.5) am 16.12.2026. Es ist keine menschliche Prüfung und keine formale Inspektion. Menschliche Prüfungen sind in Abschnitt 6 nur so weit genannt, wie der Projektverantwortliche sie bestätigt hat.

## 1. Ausgangsstand

| Punkt | Ergebnis |
|---|---|
| `main` | `decbe4d` „Abschließende Qualitätskontrolle (#44)“, Merge von `037622c` in `b47f228` |
| #44 in `main` | ja: `c5437e7`, `b3164c4`, `c88ba49`, `ab7bb7a` und `037622c` sind Vorfahren von `decbe4d` |
| Code seit dem Abschlusslauf | `git diff ab7bb7a decbe4d -- src tests requirements.txt requirements-dev.txt pyproject.toml .github` betrifft nur `tests/README.md`. Anwendungscode, Tests und Konfiguration sind unverändert |
| Arbeitsstand dieses Branches | nur Markdown-Dateien geändert oder neu, keine Änderung an Code, Tests oder Anforderungen |
| Tags | `v0.1`, `v0.2`, `v0.3`, `v0.9`; **kein** `v1.0` |
| Sichtbarkeit | Repository öffentlich (`private: false` laut API, 16.12.2026) |
| Konvention | wie bei #39: Release Notes und CHANGELOG-Abschnitt auf dem Branch; Tag und GitHub-Release erst nach dem Merge auf den Merge-Commit |

## 2. Abgleich der sieben Projektartefakte

Der Auftrag nennt die sieben Artefakte nicht einzeln. Verwendet werden hier die Artefaktgruppen A bis G der Checkliste aus [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 2.2; diese Zuordnung ist eine Annahme von Claude Code. Gruppe H (Repository und Abgabe) steht in Abschnitt 9.

| Nr. | Artefakt | Nachweis | Stand 16.12.2026 |
|---|---|---|---|
| A | Anforderungen | 01 bis 05, Glossar, Interviews in `requirements/erhebung/` | vorhanden; MoSCoW vom Projektverantwortlichen validiert (#40) |
| B | Architektur | [architektur.md](../architecture/architektur.md), ADR-01 bis ADR-03 (Akzeptiert), [Qualitätsszenarien](../architecture/qualitaetsszenarien.md), Komponenten- und Verteilungsdiagramm | vorhanden; menschlicher Abgleich der Qualitätsszenarien offen |
| C | Detailentwurf | [entwurf.md](../design/entwurf.md): vier Mermaid-Diagramme (Klassen, Sequenz UC-04, Aktivität UC-05, ER), Datenmodell, Prinzipien | vorhanden; Entwurfsreview v0.3 offen; Konsistenz zum Code durch KI geprüft (Abschnitt 3) |
| D | Implementierung | `src/hallenbuchung/`, [Coding-Standard](../coding-standard.md) | vorhanden; Ruff ohne Befund; menschliches Quellcode-Review mindestens der kritischen Stellen nach Bestätigung vom 16.12.2026 |
| E | Testing | [Testkonzept](testkonzept.md), [Testfälle](testfaelle.md), [Akzeptanztests](akzeptanztests.md), [Testbericht](testbericht.md), Reviewprotokolle | vorhanden; Ergebnisse in Abschnitt 4 |
| F | Evolution und Konfigurationsmanagement | Git-Historie, Tags, [CHANGELOG](../../CHANGELOG.md), Release Notes, CI | vorhanden; v1.0 in Vorbereitung |
| G | Traceability und Reflexion | [Traceability](../traceability.md), [Reflexion](../reflexion.md), [KI-Protokoll](../ki-nutzung.md) | vorhanden; Traceability in Abschnitt 3 geprüft |

## 3. Prüfung der Traceability (C-5 und G-1)

Geprüft am 16.12.2026 durch Claude Code mit temporären Skripten (nicht im Repository) auf dem Stand `decbe4d` plus den Dokumentationsänderungen dieses Branches. Das ist eine **KI-Prüfung**.

| Prüfung | Ergebnis |
|---|---|
| REQ-IDs aus 04-1 (einschließlich Teilanforderungen) | 24 IDs, alle in der Matrix; keine ID nur in der Matrix |
| NFR-01 bis NFR-06 | alle 6 zugeordnet |
| UC-01 bis UC-09 | alle 9 zugeordnet |
| Akzeptanzkriterien | alle 21 zugeordnet |
| QS-01 bis QS-06 | alle 6 zugeordnet |
| Testfall-IDs | 204 IDs (TC-01 bis TC-10, TC-20 bis TC-213) entsprechen 204 Testfunktionen (46 Unit, 158 Integration); jede ID genau einmal, alle in `testfaelle.md` und in Anhang A; keine ID ohne Test, kein Test ohne ID |
| C-5: Entwurf gegen Code | Alle 31 Klassen und Methoden des Klassendiagramms in `entwurf.md` sind in `src/` definiert. Die 17 Bezeichner in Abschnitt 7.4 und die 121 Bezeichner in Abschnitt 7.5 der Matrix existieren im Quellcode |
| Code → Anforderungen | Alle 24 Dateien unter `src/hallenbuchung/` sind in Abschnitt 7.5 einer Anforderung oder einem Querschnittszweck zugeordnet, die Bilddateien über `static/img` |
| Links und Anker | gültig (Abschnitt 8) |
| Veraltete Angaben | **zwei Fundstellen:** Abschnitt 7.1 nennt Sonderprüfungen und das menschliche Quellcode-Review als „nicht durchgeführt“, und Abschnitt 7.2 enthält nur die Messung vom 10.12.2026 (361 Tests, 485 Anweisungen). Beides ist durch den Lauf vom 15.12.2026 und die Bestätigung vom 16.12.2026 überholt. **Maßnahme:** datierte Ergänzung vom 16.12.2026 in der Matrix; die historischen Abschnitte bleiben unverändert |

**Ergebnis:** G-1 ist vollständig und durch KI geprüft. C-5 ist durch KI geprüft. Die menschliche Konsistenzprüfung der Matrix und eine menschliche Stichprobe Entwurf gegen Code sind **nicht bestätigt** und bleiben offen.

## 4. Testergebnisse vom 15.12.2026

Quelle: [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 4.2. Nicht erneut ausgeführt, weil sich Code und Tests seitdem nicht geändert haben (Abschnitt 1).

| Lauf | Ergebnis |
|---|---|
| `ruff check .` | „All checks passed!“ |
| `pytest --cov=hallenbuchung --cov-branch` | 371 passed, 0 failed (110 Unit, 261 Integration) |
| Anweisungen / Zweige | 490 / 490 und 66 / 66 = 100 % |
| NFR-05 (nur Unit-Tests, `pruefe_nfr05.py`) | 10 / 10 Zweige = 100 %, „ERFÜLLT“ |
| Browserläufe | nicht wiederholt; historischer Stand 93 / 93 vom 10.12.2026 |

## 5. CI-Lauf #136 vom 15.12.2026

Workflow „Continuous Integration“ (`.github/workflows/ci.yml`), Ereignis `push` auf `main`, Commit `decbe4d`, gestartet am 15.12.2026 um 05:03 Uhr MEZ, Ergebnis `success`. Alle Schritte erfolgreich: Abhängigkeiten installieren, Ruff, pytest mit Zweigüberdeckung, NFR-05-Prüfung. Der Projektverantwortliche hat den Lauf bestätigt; Claude Code hat ihn am 16.12.2026 über die öffentliche GitHub-API nachgeprüft.

## 6. Menschliche Prüfungen und ihre Abgrenzung

| Prüfung | Durchgeführt von | Stand | Grundlage |
|---|---|---|---|
| Akzeptanzprüfung AT-01 bis AT-08 im Browser, 19 / 21 AK | Projektverantwortlicher | 10.12.2026 | [Akzeptanztests](akzeptanztests.md), [Reviewprotokoll #36](reviewprotokoll-36.md) |
| MoSCoW-Validierung | Projektverantwortlicher | #40 | [Reviewprotokoll #40](reviewprotokoll-40.md) |
| Browserprüfung A bis F der CSRF-Fehlerseite | Projektverantwortlicher | nachträglich bestätigt am 14.12.2026 | Reviewprotokoll #44, Abschnitt 3.9 |
| GitHub-Pre-release v0.9 | Projektverantwortlicher | 15.12.2026 | KI-Protokoll, Abschnitt #43 |
| Prüfungen aus Reviewprotokoll #44, Abschnitt 4.7 (GitHub, Quellcode-Review mindestens der kritischen Stellen, Sonderprüfungen aus #36, Use-Case-Diagramm, Hallenquellen, Texte, Freigabe von Testbericht und #44) | Projektverantwortlicher | bestätigt am 16.12.2026, ohne Einzelergebnisse | Reviewprotokoll #44, Nachtrag in 4.7 |
| Browserumgebung der manuellen Prüfungen | Projektverantwortlicher | Angabe vom 16.12.2026: Chrome und Edge, 1366 × 768, 100 % Zoom | Reviewprotokoll #44, Nachtrag in 3.9 |
| Prüfung der Release-Dokumentation: [Release Notes v1.0](../release-notes-v1.0.md) und dieses Reviewprotokoll | Projektverantwortlicher | persönlich geprüft am 16.12.2026, abgeschlossen; ohne Einzelergebnisse | Bestätigung des Projektverantwortlichen vom 16.12.2026 |

**Nicht bestätigt und deshalb offen:**

- formale Inspektion;
- menschlicher Abgleich der Qualitätsszenarien (v0.2);
- Entwurfsreview (v0.3);
- menschliche Konsistenzprüfung der Traceability (G-1) und Stichprobe Entwurf gegen Code (C-5);
- Prüfung der Nachträge vom 16.12.2026 in den übrigen Dateien (README, CHANGELOG, Testbericht, Traceability, KI-Protokoll, Reviewprotokolle #37 bis #40 und #44). Die Prüfung der Release-Dokumentation ist abgeschlossen (Tabelle oben).

KI-Prüfungen (Claude Code) und menschliche Prüfungen sind in diesem Protokoll getrennt. Keine KI-Prüfung ersetzt eine der offenen menschlichen Prüfungen.

## 7. R39-01 als offengelegte Prozessabweichung

Issue #39 verlangte unter anderem, die Traceability zu aktualisieren. Das geschah nicht in #39, sondern mit #40 (`a7c86b6`, 13.12.2026), also nach dem Tag `v0.9` vom 12.12.2026 ([Reviewprotokoll #39](reviewprotokoll-39.md), Nachtrag vom 16.12.2026). Status: teilweise erfüllt, offengelegt.

**Konsequenz für v1.0:** Die Traceability ist vor Tag und Release ausdrücklich geprüft (Abschnitt 3); die gefundenen veralteten Angaben sind per datierter Ergänzung nachgezogen.

## 8. Dokumentationsprüfung

| Prüfung | Ergebnis |
|---|---|
| Relative Links und Anker aller Markdown-Dateien | 0 Fehler |
| Tabellenstruktur | 0 Fehler |
| Versionsangaben | v0.1 bis v0.3 nur als Tags, v0.9 als Pre-release, v1.0 in Vorbereitung ohne Tag; README, CHANGELOG und Release Notes stimmen überein |
| Commit-Referenzen | `decbe4d`, `ab7bb7a`, `665bc04`, `a7c86b6`, `0370d69` in der Git-Historie vorhanden |
| Kodierung | UTF-8 ohne BOM, Zeilenenden CRLF |
| `git diff --check` | ohne Befund |

## 9. Release-Bereitschaft

| Nr. | Kriterium | Nachweis | KI-Urteil |
|---|---|---|---|
| K1 | REQ-01 bis REQ-05 umgesetzt | [Testbericht](testbericht.md) 6.1 | erfüllt |
| K2 | 21 / 21 AK automatisiert, 19 / 21 menschlich | Testbericht 6.2, 8 | erfüllt |
| K3 | NFR-01 bis NFR-06 unter dokumentierten Bedingungen | Testbericht 6.3 | erfüllt |
| K4 | 371 / 371 Tests auf unverändertem Code | Abschnitte 1 und 4 | erfüllt |
| K5 | Überdeckung 100 %; NFR-05 10 / 10 | Abschnitt 4 | erfüllt |
| K6 | Ruff ohne Befund | Abschnitt 4 | erfüllt |
| K7 | CI auf `main` erfolgreich | Abschnitt 5 | erfüllt |
| K8 | keine bekannten offenen Fehler im Anwendungsverhalten | Testbericht 10; R26-05 behoben (#44) | erfüllt |
| K9 | Traceability vollständig und aktuell | Abschnitt 3 | erfüllt (KI-geprüft); menschliche Prüfung offen |
| K10 | MVP-Umfang unverändert | CHANGELOG; nur #44 seit v0.9 im Code | erfüllt |
| K11 | Versionsangaben konsistent, Links und Tabellen gültig | Abschnitt 8 | erfüllt |
| K12 | Zugang für den Professor | Repository öffentlich (H-1) | erfüllt |
| K13 | Menschliche Prüfungen | Abschnitt 6 | teilweise: bestätigte Prüfungen vorhanden, darunter die Prüfung der Release-Dokumentation (16.12.2026); vier Prüfungen offen sowie die Prüfung der übrigen Nachträge vom 16.12.2026 |

**Begründung:** Die technischen Kriterien K1 bis K12 sind nach den vorhandenen Nachweisen erfüllt. Offen sind nur menschliche Prüfungen (K13), die als Grenze in den Release Notes offengelegt sind; sie betreffen kein bekanntes Fehlverhalten der Anwendung. Aus Sicht von Claude Code ist der Stand damit ein **Release-Kandidat für v1.0**. Die Entscheidung über Freigabe, Tag und Release trifft allein der Projektverantwortliche.

## 10. Verbleibende offene Punkte

1. Menschliche Prüfungen aus Abschnitt 6 („nicht bestätigt“), oder ihre bewusste Offenlegung als Grenze.
2. Commit, Push, PR und CI für diesen Branch; Merge durch den Projektverantwortlichen.
3. Nach dem Merge: Tag `v1.0` auf dem Merge-Commit und GitHub-Release „v1.0“, durch den Projektverantwortlichen; danach Kontrolle der Releaseseite.
4. Einreichung des Repository-Links in Moodle bis 18.12.2026, 23:59 Uhr (laut Issue #45), durch den Projektverantwortlichen.
5. Optional: Schließgrund von #32 und #33 auf „not planned“ ändern; Promptprotokoll für #42 bis #45.
6. #45 erst nach Release und Einreichung schließen.

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus 5.5) am 16.12.2026 für #45. Keine Tests erneut ausgeführt; Werkzeugläufe: temporäre Prüfskripte für Traceability, Links und Tabellen sowie Abfragen der öffentlichen GitHub-API. Persönliche Prüfung dieses Protokolls durch den Projektverantwortlichen am 16.12.2026: abgeschlossen; Einzelergebnisse sind nicht dokumentiert. Claude Code hat den Vermerk nach seiner Bestätigung ergänzt.
