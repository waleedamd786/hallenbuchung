# Reviewprotokoll #39 – Release v0.9 vorbereiten

**Gegenstand:** Release-Bereitschaft von v0.9 und die Release-Dokumentation: CHANGELOG, README, [Release Notes](../release-notes-v0.9.md), KI-Nutzung.
**Branch:** `release-v09-39`, erstellt von `main` = `d4a2583` (Merge von #38).
**Art:** KI-unterstütztes Review durch Claude Code (Opus) am 11.12.2026. Eine menschliche Prüfung oder formale Inspektion hat nicht stattgefunden; die Spalte „Menschliche Prüfung“ steht auf „ausstehend“.

## 1. Ausgangslage

| Punkt | Ergebnis |
|---|---|
| Arbeitsverzeichnis vor Beginn | sauber |
| #38 gemergt | ja, Merge-Commit `d4a2583` auf `main` |
| `main` aktuell | `main` = `origin/main` = `d4a2583` nach `git fetch` |
| Issue-Text #39 | **nicht abrufbar:** privates Repository, kein `gh`, die öffentliche API liefert 404. Grundlage ist der Arbeitsauftrag (R39-01) |
| CI-Status | **für Claude Code nicht einsehbar** (R38-01 unverändert offen) |
| Vorhandene Tags | `v0.1`, `v0.2`, `v0.3`, jeweils leichtgewichtig auf dem Merge-Commit in `main` |
| Versionsangaben im Code | keine, also kein `__version__` und keine Version in `pyproject.toml`. Die Version steht nur in CHANGELOG, README und Git-Tag |
| Konvention CHANGELOG | Abschnitt `## [vX] – Datum` mit „Hinzugefügt“, „Geändert“, „Behoben“ und „Bekannte Einschränkungen und Ausblick“ |

## 2. Unveränderter Anwendungscode seit den Messungen

`git diff --stat 46d2ec4 HEAD -- src tests/unit tests/integration requirements.txt requirements-dev.txt pyproject.toml` ergibt **keine Änderung**. Die Messungen aus #34 bis #37 gelten deshalb für den Release-Stand. Sie sind als **historisch** gekennzeichnet und wurden nicht wiederholt, weil der Auftrag es so vorsah und der Code unverändert ist.

Zwischen `04af0cd`, dem im Testbericht beurteilten Stand, und `d4a2583` hat sich unter `src`, `tests`, `.github` und den Abhängigkeitsdateien nichts geändert.

## 3. Release-Bereitschaft

| Nr. | Kriterium | Nachweis | KI-Review | Menschliche Prüfung |
|---|---|---|---|---|
| K1 | REQ-01 bis REQ-05 umgesetzt | [Testbericht](testbericht.md) 6.1 | erfüllt | ausstehend |
| K2 | 21/21 AK automatisiert, 19/21 menschlich (teils nur Oberfläche) | Testbericht 6.2, 8 | erfüllt | ausstehend |
| K3 | NFR-01 bis NFR-06 unter den dokumentierten Bedingungen | Testbericht 6.3 | erfüllt | ausstehend |
| K4 | 361/361 Tests (110 Unit, 251 Integration), 93/93 Browserschritte | Reviewprotokolle 34 bis 37 | erfüllt (historisch) | ausstehend |
| K5 | Überdeckung 485/485 Anweisungen, 66/66 Zweige; NFR-05 10/10 nur mit Unit-Tests, in CI abgesichert, 16/16 Prüffälle | [Reviewprotokoll #37](reviewprotokoll-37.md) | erfüllt (historisch) | ausstehend |
| K6 | Ruff 0 Befunde | Reviewprotokoll #37 | erfüllt (historisch) | ausstehend |
| K7 | Anwendungscode seit Messung unverändert | Abschnitt 2 | erfüllt | ausstehend |
| K8 | Keine bekannten offenen Fehler im Anwendungsverhalten | Testbericht 10 | erfüllt | ausstehend |
| K9 | CI auf `main` grün | Actions-Seite | **nicht prüfbar** (R38-01) | ausstehend |
| K10 | MVP-Umfang unverändert, keine Zusatzfunktionen über die freigegebenen #71/#73/#75 hinaus | CLAUDE.md, CHANGELOG | erfüllt | ausstehend |
| K11 | Versionsangaben konsistent: CHANGELOG, README, Release Notes | Abschnitt 5 | erfüllt | ausstehend |
| K12 | Relative Links und Tabellen gültig | Abschnitt 5 | erfüllt | ausstehend |

## 4. Offene Befunde: Releaseblocker oder dokumentierte Einschränkung

| Befund | Status | Einordnung für v0.9 |
|---|---|---|
| R34-07, R37-04, D-08 | erledigt | – |
| S-21 | akzeptierte Designentscheidung | – |
| R26-05 (CSRF-Fehlerseite englisch) | offen (Darstellung), keine Sicherheitslücke | **kein Blocker**; dokumentierte Einschränkung, Entscheidung in #44 |
| R38-01 (CI nicht einsehbar) | offen | **Voraussetzung vor Tag und Release:** Der Projektverantwortliche bestätigt den grünen Lauf auf dem PR und auf `main` |
| R37-01, R38-02, R39-01 (Issue-Texte nicht abrufbar) | offen | **kein Blocker**; Abgleich der AK durch den Projektverantwortlichen |
| Menschliches Quellcode-Review | nicht durchgeführt | **kein Blocker für v0.9**; dokumentierte Einschränkung, Entscheidung bis v1.0 |
| MoSCoW-Validierung | offen | **kein Blocker**; #40 |
| Online-Deployment, Abgabedokumente | offen | **kein Blocker**; v1.0 (#40 bis #45) |

**Ergebnis:** Aus den Unterlagen ergibt sich **kein inhaltlicher Releaseblocker**. Tag und GitHub-Release setzen nur noch zwei Dinge voraus:
- die Bestätigung grüner GitHub-Actions-Läufe durch den Projektverantwortlichen (R38-01);
- dessen eigene Freigabe.

## 5. Review der Release-Dokumentation

| Prüfpunkt | Ergebnis |
|---|---|
| Versionskonsistenz | v0.9 heißt in CHANGELOG, README-Releasetabelle und Release Notes übereinstimmend „Implementierung und Tests“. Status überall: vorbereitet, Veröffentlichung nach dem Merge |
| Vollständigkeit der Release Notes | Ziel, Funktionen, technische Umsetzung, Qualitätssicherung und bekannte Einschränkungen sind enthalten |
| Testzahlen | Mit Testbericht und Reviewprotokoll #37 abgeglichen: 110 + 251 = 361; 93/93; 21/21 und 19/21; 485/485; 66/66; 10/10; 16/16; Ruff 0 |
| MVP-Abgleich | Die Funktionen entsprechen REQ-01 bis REQ-05 sowie den freigegebenen Erweiterungen #71, #73 und #75. Ausdrücklich nicht enthalten: Registrierung, Hallenverwaltung, Zahlung, E-Mail, Karte, CR-01 |
| Relative Links | Skript: alle Links und Anker in den geänderten Dateien aufgelöst, Tabellen mit gleicher Spaltenzahl |
| `git diff --check` | ohne Befund |
| Historische Ergebnisse | Unverändert erhalten; frühere „Stand“-Absätze im README bleiben als Verlauf stehen |

## 6. Befunde

| ID | Befund | Bewertung | Status |
|---|---|---|---|
| R39-01 | Issue-Text #39 nicht abrufbar | Die AK von #39 sind nur gegen den Arbeitsauftrag geprüft | offen; Bestätigung durch den Projektverantwortlichen |
| R39-02 | README nannte „Eine lauffähige Anwendung liegt noch nicht vor“ und v0.9 „in Arbeit“ | veralteter Stand | behoben: Projektstand und Releasetabelle aktualisiert |
| R39-03 | README beschrieb den CI-Workflow ohne die NFR-05-Prüfung und mit dem Hinweis „Lauf steht noch aus“ | veraltet seit #37 | behoben: Beschreibung aktualisiert, Status auf R38-01 verwiesen |
| R39-04 | Die Einträge zu #25 bis #38 standen unter `[Unreleased]` | für das Release zuzuordnen | behoben: als Abschnitt `[v0.9]` geführt, `[Unreleased]` leer |
| R39-05 | Bisherige Tags sind leichtgewichtig | Konvention fortführen oder bewusst ein annotiertes Tag wählen | Empfehlung in Abschnitt 7; Entscheidung beim Projektverantwortlichen |

**Nachtrag 16.12.2026 (#45) zu R39-01:** Originaltext von Issue #39 über die öffentliche GitHub-API gelesen (Claude Code, 16.12.2026): „Testergebnisse kontrollieren, Traceability und CHANGELOG aktualisieren und Release veröffentlichen.“ Issue #39 und PR #82 haben keine Kommentare oder Reviews. Abgleich:

- **Testergebnisse kontrollieren:** erfüllt (Abschnitt 3, K1 bis K8).
- **CHANGELOG aktualisieren:** erfüllt (Commit `0370d69`).
- **Release veröffentlichen:** erfüllt. Das Tag `v0.9` liegt auf `665bc04`; das GitHub-Pre-release hat der Projektverantwortliche am 15.12.2026 bestätigt.
- **Traceability aktualisieren:** **nicht in #39 erfüllt.** Commit `0370d69` ändert `docs/traceability.md` nicht, und dieses Protokoll prüft die Traceability nicht. Aktualisiert wurde sie erst mit #40 (Commit `a7c86b6`, 13.12.2026), also **nach dem Tag `v0.9`** vom 12.12.2026. Beim Tag stand die Matrix auf dem Stand vom 10.12.2026 (#37, #38); der Anwendungscode war seit `46d2ec4` unverändert.

Status R39-01: **teilweise erfüllt**. Der Issue-Text ist geklärt; die zeitliche Abweichung bei der Traceability bleibt ausdrücklich dokumentiert. Die Tabelle oben bleibt unverändert.

## 7. Schritte zur Veröffentlichung (nach dem Merge, durch den Projektverantwortlichen)

1. Pull Request `release-v09-39` → `main` erstellen. Prüfen, dass GitHub Actions grün ist (R38-01), und mergen.
2. Lokal aktualisieren:
   ```powershell
   git fetch origin
   git switch main
   git pull --ff-only
   git log --oneline -1   # Merge-Commit von #39 notieren
   ```
3. Tag auf den Merge-Commit setzen. Leichtgewichtig wie bei v0.1 bis v0.3:
   ```powershell
   git tag v0.9 <merge-commit>
   git push origin v0.9
   ```
   Alternativ ein annotiertes Tag: `git tag -a v0.9 <merge-commit> -m "v0.9 – Implementierung und Tests"`.
4. Auf GitHub unter „Releases“ → „Draft a new release“ das Tag `v0.9` wählen und den Titel „v0.9 – Implementierung und Tests“ eintragen. Als Text den Abschnitt zwischen den Trennlinien aus den [Release Notes](../release-notes-v0.9.md) einfügen. Nicht als Vorabversion markieren, es sei denn, der Projektverantwortliche entscheidet anders. Dann veröffentlichen.
5. Danach in #43 oder einem eigenen Commit nachtragen:
   - CHANGELOG-Abschnitt v0.9 mit Link auf das Release und tatsächlichem Datum;
   - README-Releasetabelle auf „veröffentlicht“.

   Nicht direkt auf `main`.

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 11.12.2026 für #39. Es wurden keine Tests, Mutationstests oder Browserläufe erneut ausgeführt. Eine menschliche Prüfung steht aus. Nachtrag vom 16.12.2026 (#45) mit Claude Code (Opus 5.5): Abgleich mit dem über die öffentliche GitHub-API gelesenen Issue-Text.
