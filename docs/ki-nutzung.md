# Dokumentation der KI-Nutzung

**Stand:** 14.12.2026, abschließende Überprüfung (#41).

Dieses Protokoll legt offen, wofür KI im Projekt HallenBuchung eingesetzt wurde, mit welchen Prompts und welche eigenen Prüfungen bzw. Änderungen der Projektverantwortliche vorgenommen hat. Die Projektaufgabe verlangt laut der Erstfassung dieses Protokolls vom 30.11.2026 (S. 4) genau diese Offenlegung. Claude Code hat die Projektaufgabe selbst nicht eingesehen.

**Inhalt:**

- [Beteiligte und Rollen](#beteiligte-und-rollen)
- [Lesart und Kennzeichnung](#lesart-und-kennzeichnung)
- [Arbeitsmodi von Claude Code](#arbeitsmodi-von-claude-code)
- [Stand der eigenen Prüfungen (Statusnachtrag 14.12.2026)](#stand-der-eigenen-prüfungen-statusnachtrag-14122026)
- [Weitere ChatGPT-Nutzung ab 04.12.2026](#weitere-chatgpt-nutzung-ab-04122026)
- [Abgleich mit den Vorgaben der Lehrveranstaltung](#abgleich-mit-den-vorgaben-der-lehrveranstaltung)
- [Chronologisches Protokoll](#chronologisches-protokoll), ab [28.11.2026](#projektstart-2811-bis-30112026-nachtrag-41) bis [#45](#release-v10-und-abgabe-45-ab-16122026)
- Originalwortlaute der Prompts: [Promptprotokoll](ki/prompts.md)

## Beteiligte und Rollen

| Beteiligte | Werkzeug | Tatsächliche Aufgaben (mit Nachweis) |
|---|---|---|
| ChatGPT | Chat, ohne Zugriff auf das Repository | <ul><li>Projektorganisation: Labels, Milestones, Issues und Backlog (30.11.)</li><li>Erstentwürfe (P-01)</li><li>Interviewleitfaden sowie Strukturierung und Auswertung der Interviews</li><li>Vision, Stakeholder, Ziele und Zielbaum, User Stories und NFRs</li><li>Use Cases, Traceability v0.1–v0.3, Architektur, UML und ADRs</li><li>Qualitätsszenarien, Detailentwurf, CI-Konfiguration (#2)</li><li>Retrospektiven und CHANGELOG bis v0.3</li><li>Implementierung von Commit `75d448c`</li></ul>Ab 04.12.: GitHub-Anleitungen, Formulierungshilfen, zusätzliche Reviews, Folienabgleich und Bestätigung von Bildschirmfotos ([unten](#weitere-chatgpt-nutzung-ab-04122026)) |
| Claude (Chat) | Chat | Projektfahrplan („Gesamtplan“) vom 28.11.2026. Originalprompt und vollständiger Plantext sind nicht erhalten |
| Claude Code | Erweiterung für VS Code mit dem Modell Claude Opus 5.5, Zugriff auf das lokale Repository | Ab 04.12.2026: <ul><li>KI-Reviews</li><li>Überarbeitung und Implementierung ab #25/#31</li><li>Tests, Werkzeugläufe und automatisierte Browserläufe</li><li>Dokumentation</li><li>Commits und Pushes nach ausdrücklicher Freigabe</li></ul>Steuerdatei: [`CLAUDE.md`](../CLAUDE.md). Keine separat ausgewählten Skills. Teilagenten nur für den Abruf von Webseiten bei #71 |
| Projektverantwortlicher | – | <ul><li>Interviews und Member Checking</li><li>Fachliche Entscheidungen und Freigaben</li><li>Eigene Testläufe vom 05.12. und 06.12.2026</li><li>Begonnene Quellcodeprüfung vom 06.12.2026</li><li>Menschliche Akzeptanzprüfung vom 10.12.2026</li><li>Kontrolle von CI-Läufen (#38, #39)</li><li>Pull Requests, Merges, Tag und Release</li></ul>Einzelheiten im [Statusnachtrag](#stand-der-eigenen-prüfungen-statusnachtrag-14122026) |

## Lesart und Kennzeichnung

- **„Prompt sinngemäß“** ist eine Rekonstruktion, kein Zitat. Originalwortlaute stehen nur im [Promptprotokoll](ki/prompts.md): P-01 für ChatGPT, P-02 bis P-24 für Claude Code.
- **Spalte „Eigene Prüfung“:**
  - Eine Freigabe oder Entscheidung des Projektverantwortlichen ist keine Quellcodeprüfung.
  - Ein Werkzeuglauf durch Claude Code ist keine persönliche Testausführung.
  - Ein automatisierter Browserlauf ist keine menschliche Akzeptanzprüfung.
- **„Ausstehend“** in älteren Einträgen gibt den Stand des jeweiligen Datums wieder. Historische Einträge bleiben unverändert. Was sich seitdem geändert hat, steht im [Statusnachtrag](#stand-der-eigenen-prüfungen-statusnachtrag-14122026).
- **Git-Autorenschaft:** Alle Commits sind unter dem Git-Konto des Projektverantwortlichen erstellt. Das belegt nicht, wer den Inhalt erarbeitet hat.
  - Die Zeile „Co-Authored-By: Claude Opus 5.5“ tragen die Commits, die Claude Code ab `b9a0247` (06.12.2026) erstellt hat.
  - ChatGPT-Beiträge sind in Git nicht gekennzeichnet. Sie stehen nur in diesem Protokoll und in den KI-Vermerken der Dateien.
- **Datumsangaben** sind Ortszeit. Arbeiten nach Mitternacht sind teilweise dem Arbeitstag zugeordnet, an dem sie begonnen haben.

## Arbeitsmodi von Claude Code

Grundlage ist das lokale Sitzungsprotokoll von Claude Code: Berechtigungsmodus je Nutzernachricht und Aufrufe zum Verlassen des Planmodus. Es ist nicht Teil des Repositorys. Uhrzeiten in Ortszeit.

| Zeitraum | Modus | Zusammenhang |
|---|---|---|
| 04.12.2026, 21:05–21:48 | Planmodus | <ul><li>Prüfbericht zu `75d448c` (P-02)</li><li>Plan der Überarbeitung (#25, #31)</li></ul>Claude Code legt einen Plan vor und arbeitet erst nach Freigabe |
| 04.12.2026, ab 21:22, bis 06.12.2026 | Standardmodus mit Bestätigung der Werkzeugaufrufe | Überarbeitung von #25/#31 nach freigegebenem Plan (P-03) |
| 05.12.2026, 16:33 | Planmodus | Abschließender Review- und Verbesserungsplan K1–K9 (P-04) |
| 05.12.2026, 17:08, bis 06.12.2026, 12:36 | **manueller Modus** mit Diff-Freigabe | <ul><li>Ausdrücklich vereinbart: „Bleibe im manuellen Modus“ (P-05), „Wir bleiben im Manual Mode“ (06.12., 01:26)</li><li>Vor jeder Änderung zeigte Claude Code den geplanten Diff; umgesetzt wurde erst nach Freigabe</li><li>Betroffen: K1–K9, V1, V2, V4, CHANGELOG, Commit und Push von `b9a0247`</li></ul>Die Aussage zum „manuellen Modus“ im [Abschnitt #25/#31](#implementierung-v09--datenbank-repositorys-und-qualitätssicherung-25-31-35) bezieht sich nur auf diese Schritte |
| 06.12.2026, 01:22 | Planmodus | Abschließender Bericht zum Review- und Verbesserungsauftrag |
| 06.12.2026, 15:03–15:31 | Standard- und Planmodus | Bestandsaufnahme und Implementierungsplan #26, Fassung 1 (P-07) |
| 06.12.2026, 22:20 | Planmodus | Implementierungsplan #26, Fassung 2. Danach Freigabe |
| ab 06.12.2026, 22:36 | **Auto-Modus** | <ul><li>Fertigstellung von #26 (P-08) und alle folgenden Issues bis #41</li><li>Gewöhnliche Entwicklungs-, Test- und Reviewschritte ohne Einzelfreigabe</li><li>Commit und Push nur nach ausdrücklicher Freigabe oder ausdrücklichem Auftrag</li><li>Pull Requests, Merges, Tags und Issue-Abschlüsse nicht durch Claude Code</li></ul> |

Der Planmodus wurde also nicht nur für #26 genutzt, sondern auch am 04. bis 06.12.2026 für #25/#31. Der Projektfahrplan vom 28.11.2026 ist davon unabhängig: Ihn hat Claude im Chat erstellt, nicht Claude Code.

## Stand der eigenen Prüfungen (Statusnachtrag 14.12.2026)

Dieser Abschnitt ordnet die in älteren Einträgen offenen Prüfungen dem heutigen Stand zu. Als durchgeführt gilt nur, was belegt oder vom Projektverantwortlichen bestätigt ist.

| Prüfung | Stand 14.12.2026 | Nachweis |
|---|---|---|
| Persönliche Testausführung (automatisierte Tests) | **Durchgeführt am 05.12.2026:** 51/51 bestanden, 100 % Überdeckung der damaligen Datenzugriffsschicht, 15,60 s.<br>**Durchgeführt am 06.12.2026:** Ruff ohne Befunde, pytest 55 passed in 12,42 s, Python 3.12.10, Überdeckung nicht dokumentiert.<br>**Danach keine persönlichen Testläufe belegt.** Alle späteren Ergebnisse stammen aus Läufen von Claude Code und aus GitHub Actions | Einträge vom 05./06.12.2026 unten; [testfaelle.md](testing/testfaelle.md) |
| Menschliche Quellcodeprüfung | **Teilweise begonnen, nicht abgeschlossen.**<ul><li>Am 06.12.2026 begann der Projektverantwortliche die Einzelprüfung der 36 Punkte A1–I3 zu #25/#31. Sein Urteil zu A1 lautet „erfüllt mit Anmerkung“ (Begründung im Promptprotokoll, P-06).</li><li>Danach entschied er sich gegen die vollständige Einzelprüfung und für eine kompakte Prüfung kritischer Bereiche.</li><li>Dazu legte Claude Code einen lesenden Bericht vor. Der Projektverantwortliche erklärte die Prüfung anschließend für abgeschlossen. Seine eigenen Einzelergebnisse sind nicht dokumentiert.</li><li>In keinem Reviewprotokoll ist eine menschliche Prüfung eingetragen. Die Spalten stehen auf „ausstehend“.</li></ul>**Ein vollständiges menschliches Quellcode-Review hat nicht stattgefunden** | [P-06](ki/prompts.md#p-06--begonnene-menschliche-quellcodeprüfung-25-31); [Testbericht](testing/testbericht.md), Abschnitt 7 |
| Formale Inspektion | **Nicht durchgeführt** | – |
| Menschliche Akzeptanzprüfung AT-01 bis AT-08 und Altbestand | **Durchgeführt am 10.12.2026** im Browser (Chrome): alle browserbezogenen Schritte, teils mit Einzelbericht, teils nachträglich ohne Einzelbericht bestätigt.<ul><li>19 von 21 AK menschlich geprüft, davon AK-04.3 und AK-04.5 nur auf Oberflächenebene.</li><li>AK-04.4 und AK-05.3 sind nur automatisiert nachgewiesen.</li><li>Nicht menschlich geprüft: echte Gleichzeitigkeit, direkte bzw. manipulierte HTTP-Anfragen, Datenbankprüfungen, echte Geräte, Screenreader, gesonderte Tastatur-, Graustufen- und Zoomprüfung, Start ohne SECRET_KEY</li></ul> | [Testbericht](testing/testbericht.md), Abschnitt 8; [Reviewprotokoll #36](testing/reviewprotokoll-36.md), Abschnitt 1a |
| GitHub Actions | **Persönlich kontrolliert, mit Bildschirmfotos belegt:**<ul><li>erfolgreiche Läufe zu #38;</li><li>erfolgreiche Läufe zum Pull Request und zum Merge von #39, insbesondere zum Merge-Commit `665bc04` auf `main`.</li></ul>Andere Läufe gelten **nicht** als persönlich überprüft. Claude Code konnte den CI-Status nie selbst einsehen (R38-01). Die Bildschirmfotos liegen nicht im Repository | Angabe des Projektverantwortlichen vom 14.12.2026 |
| Architekturreview v0.2 | Fachliche Freigabe der ADRs und Bestätigung der Diagrammkontrolle durch den Projektverantwortlichen dokumentiert (03.12.2026). Umfang und Einzelergebnisse der Prüfung sind nicht dokumentiert | Commit `fa9c3df`; ADR-01 bis ADR-03 (Status); [architektur.md](architecture/architektur.md), Abschnitt 8 |
| Qualitätsszenarien („Abgleich vor dem Merge vorgesehen“) | **Nicht belegt**, offen | – |
| Entwurfsreview v0.3 | **Nicht belegt**, offen. [entwurf.md](design/entwurf.md), Abschnitt 8, enthält nur die geplanten Prüfpunkte | – |
| Konsistenzprüfung der Traceability (v0.1), Diagrammprüfung der Use Cases (v0.1) | **Nicht belegt**, offen. Die Traceability wurde mit #40 KI-gestützt vervollständigt; eine menschliche Prüfung steht aus | [Reviewprotokoll #40](testing/reviewprotokoll-40.md) |
| Stichprobe der Hallenquellen (#71) | **Nicht durchgeführt**, offen | – |
| Kontrolle des Use-Case-Diagramms in draw.io (#73) | **Nicht durchgeführt**, offen | – |
| Prüfung der KI-erstellten Texte (README, Anforderungen, Entwurf, Testdokumentation, Reviewprotokolle) | **Offen**, außer den ausdrücklich freigegebenen Diffs vom 05./06.12.2026. Freigaben von Entscheidungen sind keine Textprüfung | Einträge unten |
| Originaltexte der Issues | Per Screenshot bestätigt für #34, #35 und #36. Für #40 und #41 hat der Projektverantwortliche den Originaltext im Auftrag mitgegeben. Für die übrigen Issues konnte Claude Code den Text nicht lesen | Reviewprotokolle #34–#36; P-23, P-24 |

**Nachtrag 16.12.2026 (#45):** Nach seiner Bestätigung vom 16.12.2026 hat der Projektverantwortliche die offenen menschlichen Prüfungen aus [Reviewprotokoll #44, Abschnitt 4.7](testing/reviewprotokoll-44.md#47-noch-erforderliche-menschliche-prüfungen) persönlich durchgeführt und abgeschlossen. In der Tabelle oben betrifft das:

- die menschliche Quellcodeprüfung, mindestens der kritischen Stellen;
- die Stichprobe der Hallenquellen und die Kontrolle des Use-Case-Diagramms in draw.io;
- die Prüfung der KI-erstellten Texte von README, CHANGELOG, Reviewprotokoll #44 und Testbericht-Nachtrag;
- GitHub Actions nach dem Push und dem Merge von #44 (CI-Lauf #136 auf `main` für `decbe4d` erfolgreich, von Claude Code am 16.12.2026 über die öffentliche GitHub-API nachgeprüft);
- die Originaltexte der Issues #37 bis #40.

Die manuellen Browserprüfungen fanden nach Angabe des Projektverantwortlichen in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom statt; Browserversionen und die Zuordnung je Prüfung sind nicht dokumentiert. Das Repository ist inzwischen öffentlich. Einzelergebnisse, Ausführungsdaten und Belege liegen nicht vor. Weiterhin offen sind die formale Inspektion, der Qualitätsszenarien-Abgleich, das Entwurfsreview v0.3 und die Konsistenzprüfung der Traceability. Die Tabelle selbst gibt den Stand vom 14.12.2026 wieder.

**Entscheidungen und Freigaben** des Projektverantwortlichen sind in den Abschnitten unten und in den Reviewprotokollen einzeln belegt. Beispiele:

- MVP-Abgrenzung;
- sechs Entscheidungen zu #26;
- REQ-04.4 mit `tzdata`;
- R27-01, R27-04, R28-04, R29-02, R30-04, R71-01, R73-03 bis R73-08, R75-09 bis R75-11;
- D1 bis D6 zu R40-06.

Sie sind eigene fachliche Leistungen, aber keine Prüfungen des Quellcodes.

## Weitere ChatGPT-Nutzung ab 04.12.2026

ChatGPT wurde nach dem 04.12.2026 weiter genutzt. Die Angaben unten stammen vom Projektverantwortlichen (14.12.2026). Die einzelnen Prompts und Antworten sind nicht erhalten. ChatGPT hatte keinen Zugriff auf das Repository und hat keine Dateien verändert.

| Zweck | Zeitraum | Einordnung |
|---|---|---|
| GitHub-Anleitungen, Unterstützung bei Pull Requests und Releases | ab 04.12.2026, u. a. #39 | Die Schritte auf GitHub hat der Projektverantwortliche selbst ausgeführt |
| Formulierung von Issue- und Commit-Beschreibungen | ab 04.12.2026 | Welche Texte betroffen sind, ist nicht einzeln dokumentiert |
| Prüfung von Berichten von Claude Code | ab 05.12.2026 | Einzeln belegt: Review vom 05.12.2026 (21 Dateien) und README-Diff vom 06.12.2026 (siehe [#25/#31](#implementierung-v09--datenbank-repositorys-und-qualitätssicherung-25-31-35)) |
| Bestätigung von Bildschirmfotos der menschlichen Akzeptanzprüfung | 10.12.2026 | [#36](#akzeptanztests-abschließend-durchführen-36-10122026) |
| Abgleich mit den Originalfolien `06-2-blackbox-whitebox.pdf` | 10.12.2026 | [#37](#testabdeckung-messen-und-dokumentieren-37-10122026), [#38](#testbericht-erstellen-und-testkonzept-überprüfen-38-10122026) |
| Analyse von Dokumentation und Traceability, Abschlussarbeiten zu #39 und #40 | 11.–14.12.2026 | Ergebnisse hat der Projektverantwortliche in seine Aufträge und Entscheidungen übernommen (z. B. D1 bis D6) |
| Reflexion: gezielte Fragen, Strukturierung und Formulierung des ersten vollständigen Entwurfs | bis 14.12.2026 | Persönliche Erfahrungen und Bewertungen stammen vom Projektverantwortlichen ([#42](#reflexion-schreiben-42-14122026)) |

## Abgleich mit den Vorgaben der Lehrveranstaltung

Die Vorlesungsfolien hat Claude Code nicht gelesen. Die Vorgaben unten stammen aus [`CLAUDE.md`](../CLAUDE.md), dem [Coding-Standard](coding-standard.md) und den Aufträgen des Projektverantwortlichen (P-02, P-03).

| Vorgabe | Umsetzung im Projekt | Grenzen |
|---|---|---|
| PEP 8 und PEP 257 | Ruff mit `line-length = 79`, E501 und W505 (`max-doc-length = 72`) in `pyproject.toml`; Ruff-Lauf in GitHub Actions | Ein grüner Linter ersetzt kein Review |
| Docstrings im Google-Stil, Modulkommentare mit Autor, Datum, REQ-Bezug und KI-Hinweis | [Coding-Standard](coding-standard.md) §2; Prüfpunkte der [Review-Checkliste](testing/review-checkliste.md) | Eingehalten laut KI-Reviews und Ruff, nicht menschlich geprüft |
| Kommentararten (Inline-, Block-, Modulkommentar, Docstring) | Coding-Standard §2; Checkliste C | wie oben |
| Code-Reviews | <ul><li>KI-Reviews je Issue nach Checkliste A–J mit Reviewprotokollen</li><li>zusätzliche ChatGPT-Reviews am 05./06.12.2026</li><li>menschliche Prüfung nur begonnen ([Statusnachtrag](#stand-der-eigenen-prüfungen-statusnachtrag-14122026))</li></ul> | Kein vollständiges menschliches Review, keine formale Inspektion |
| Statische und dynamische QS (Ruff, pytest, Überdeckung) | Ruff und pytest mit Zweigüberdeckung in GitHub Actions; NFR-05-Prüfung `tests/qualitaet/pruefe_nfr05.py` | Persönliche Testläufe nur am 05./06.12.2026 |
| Offenlegung von KI-Nutzung und eigener Leistung | dieses Protokoll, [Promptprotokoll](ki/prompts.md), KI-Vermerke in den Dateien, Co-Author-Zeilen | Nicht erhaltene Prompts sind als solche gekennzeichnet |

## Chronologisches Protokoll

### Projektstart 28.11. bis 30.11.2026 (Nachtrag #41)

Die Erstfassung dieses Protokolls (Commit `70a7b50`, 30.11.2026) enthielt die folgenden Einträge. Commit `ee99460` vom 03.12.2026 hat sie versehentlich überschrieben, statt neue Einträge anzuhängen. Sie werden hier aus der Git-Historie unverändert wiederhergestellt. Die Spalte „Eigene Prüfung“ zeigt den Stand vom 30.11.2026.

| Datum | Phase / Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung / Änderung |
|---|---|---|---|---|
| 28.11.2026 | Gesamtplan | Claude: Projektplanung | Originalprompt noch nachtragen | Offen |
| 30.11.2026 | Setup / GitHub | ChatGPT: Labels, Milestones und Backlog | Alle Issues erstellen | Erstellung der Issues vom Nutzer bestätigt; fachliche Prüfung offen |
| 30.11.2026 | README.md | ChatGPT: Entwurf | P-01 | Offen |
| 30.11.2026 | CHANGELOG.md | ChatGPT: Entwurf | P-01 | Offen |
| 30.11.2026 | docs/ki-nutzung.md | ChatGPT: Protokollentwurf | P-01 | Offen |
| 30.11.2026 | docs/requirements/01-einleitung.md | ChatGPT: Vision | P-01 | Offen |
| 30.11.2026 | docs/requirements/02-stakeholder.md | ChatGPT: Stakeholderanalyse | P-01 | Offen |
| 30.11.2026 | docs/requirements/03-ziele.md | ChatGPT: Zielentwurf | P-01 | Offen |
| 30.11.2026 | docs/requirements/glossar.md | ChatGPT: Begriffe | P-01 | Offen |
| 30.11.2026 | docs/ki/prompts.md | ChatGPT: Promptprotokoll | P-01 | Offen |

Die Erstfassung legte außerdem diese Regeln fest:

- KI-Hinweis in jeder Markdown-Datei und bei KI-unterstütztem Code;
- Offenlegung der Steuerdatei, falls KI direkt am Repository arbeitet;
- keine erfundenen Interviewaussagen, Tests, Commits oder Prüfungen.

**Stand 14.12.2026:**

- Der Originalprompt zum Gesamtplan ist nicht erhalten.
- Eine dokumentierte eigene Prüfung der P-01-Entwürfe liegt nicht vor. Die Dateien wurden in den folgenden Phasen überarbeitet.

### Weitere Nachträge zu v0.1 bis v0.3 (#41)

Diese KI-Beiträge sind in den Dateien selbst vermerkt, fehlten aber bisher in diesem Protokoll:

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 30.11.–01.12.2026 | `docs/requirements/erhebung/leitfaden.md` (#3) | ChatGPT: ursprünglicher Leitfaden anhand des Claude-Projektplans (S. 9), Anpassung an acht kurze WhatsApp-Fragen | Fragen zum Kopieren und Verschicken erstellen; Fragen kürzen (laut KI-Vermerk der Datei) | Befragung durch den Projektverantwortlichen. Eine dokumentierte Prüfung des Leitfadens liegt nicht vor |
| 03.12.2026 | `docs/retrospektiven.md` (Sprints v0.1 bis v0.3) | ChatGPT: Formulierung der Retrospektiven | nicht erhalten | Die persönliche Bewertung erfolgt laut KI-Vermerk durch den Projektverantwortlichen. Die Retrospektiven bleiben unverändert |

### Ergänzung zur Anforderungsphase v0.1

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung / Änderung |
|---|---|---|---|---|
| 01.12.2026 | Interviews und Auswertung | ChatGPT: Strukturierung und Auswertung | Interviewantworten dokumentieren und vergleichen | Interviews und Member Checking selbst durchgeführt |
| 02.12.2026 | Produktvision und Stakeholder | ChatGPT: Überarbeitung | Dokumentation mit Interviews abgleichen | Projektumfang festgelegt |
| 02.–03.12.2026 | Ziele und Zielbaum | ChatGPT: Zielstruktur und Diagramm | Ziele anhand der Interviews überprüfen | MVP-Abgrenzung festgelegt |
| 02.–03.12.2026 | User Stories und Anforderungen | ChatGPT: Formulierung und Zuordnung | Anforderungen und Akzeptanzkriterien überprüfen | Fünf Zeitfenster à 60 Minuten beibehalten |
| 03.12.2026 | Nichtfunktionale Anforderungen | Claude und ChatGPT: Planung und Dokumentation | Sechs NFRs gemäß Gesamtplan dokumentieren | Datei in GitHub übernommen |
| 03.12.2026 | Traceability-Matrix | ChatGPT: Querverweise | Vollständige Markdown-Datei erstellen | Abschließende Konsistenzprüfung ausstehend |
| 03.12.2026 | Use Cases | ChatGPT: Interviewabgleich | Acht Use Cases überprüfen | Abschließende Diagrammprüfung ausstehend |
| 03.12.2026 | GitHub Actions | ChatGPT: CI-Konfiguration | Automatische Qualitätsprüfung einrichten | Dateipfad kontrolliert; zwei erfolgreiche GitHub-Prüfungen |

Die Interviewantworten wurden nicht durch KI erzeugt.
Die fachliche Verantwortung und endgültige Freigabe
der Anforderungen liegen beim Projektverantwortlichen.

### Architekturphase v0.2

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 03.12.2026 | architektur.md | ChatGPT: Architekturentwurf | Architektur gemäß Gesamtplan erstellen | Architekturreview |
| 03.12.2026 | Komponentendiagramm | ChatGPT: UML-Modellierung | Komponenten und Schnittstellen darstellen | Diagramm kontrollieren |
| 03.12.2026 | Verteilungsdiagramm | ChatGPT: UML-Modellierung | Client-Server-Verteilung darstellen | Diagramm kontrollieren |
| 03.12.2026 | ADR-01 bis ADR-03 | ChatGPT: Architekturentscheidungen | Entscheidungen und Alternativen dokumentieren | Fachliche Freigabe |
| 03.12.2026 | Traceability-Matrix | ChatGPT: Querverweise | Architekturzuordnungen ergänzen | Verknüpfungen kontrollieren |
| 03.12.2026 | CHANGELOG | ChatGPT: Release-Dokumentation | Release v0.2 vorbereiten | Vor Veröffentlichung prüfen |

### Ergänzung der Qualitätsszenarien

- Datum: 03.12.2026
- KI-Werkzeug: ChatGPT
- Artefakte: qualitaetsszenarien.md, architektur.md, traceability.md
- Zweck: Ausarbeitung der sechs Qualitätsszenarien auf Grundlage der bestehenden NFRs.
- Prompt sinngemäß: Erstelle messbare Qualitätsszenarien und verknüpfe diese mit den Architekturmaßnahmen.
- Eigene Prüfung: Abgleich mit den bestehenden NFRs und Architekturentscheidungen vor dem Merge vorgesehen.
- Die bestehenden Anforderungen bleiben unverändert.

### Sprint 3 – Detailentwurf (v0.3)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 03.12.2026 | Klassendiagramm (#19) | ChatGPT: Klassenmodellierung | Klassen und Schnittstellen aus der Architektur ableiten | Klassen und Beziehungen prüfen |
| 03.12.2026 | Sequenzdiagramm (#20) | ChatGPT: Ablaufmodellierung | UC-04 einschließlich Buchungskonflikten darstellen | Ablauf prüfen |
| 03.12.2026 | Aktivitätsdiagramm (#21) | ChatGPT: Ablaufmodellierung | UC-05 mit Berechtigungsprüfung darstellen | Ablauf prüfen |
| 03.12.2026 | ER-Diagramm (#22) | ChatGPT: Datenmodellierung | Tabellen, Schlüssel und Beziehungen definieren | Datenmodell prüfen |
| 03.12.2026 | Entwurfsprinzipien (#23) | ChatGPT: Dokumentation | Entwurfsprinzipien und Repository-Muster erläutern | Nachvollziehbarkeit prüfen |
| 03.12.2026 | Traceability-Matrix (#24) | ChatGPT: Querverweise | Anforderungen mit Detailentwurf verknüpfen | Zuordnungen prüfen |
| 03.12.2026 | CHANGELOG (#24) | ChatGPT: Release-Dokumentation | Release v0.3 vorbereiten | Vor Veröffentlichung prüfen |

Die fachliche Prüfung erfolgt im abschließenden Entwurfsreview.


### Implementierung v0.9 – Datenbank, Repositorys und Qualitätssicherung (#25, #31, #35)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 03.12.2026 | Schema, Modelle, Fehler, Repositorys, erste Integrationstests (Commit 75d448c) | ChatGPT: Implementierung gemäß Detailentwurf | Datenbank und Repositorys nach Klassendiagramm umsetzen | Nachtrag 14.12.2026 (#41): ChatGPT hat Schema, Modelle, Fehlerklassen, Repositorys und Tests gemäß dem damaligen Entwurf erstellt. Eine gesonderte persönliche Quellcodeprüfung dieses Commits ist nicht dokumentiert. Der spätere persönliche Testlauf vom 06.12.2026 (55/55) ist eine eigene Testausführung, kein menschliches Code-Review |
| 04.12.2026 | Prüfbericht zum Commit 75d448c | Claude Code (Opus): KI-unterstütztes Review, Ruff- und pytest-Läufe | Nach Professorenfeedback systematisches statisches und dynamisches Review, deutschsprachiger Prüfbericht ohne Dateiänderungen | Bericht ausgewertet; Freigabe zur Überarbeitung mit Vorgaben (Autor, Google-Docstrings, 79/72 Zeichen) |
| 04./05.12.2026 | Quellcode in `src/hallenbuchung/`, `schema.sql` | Claude Code (Opus): Überarbeitung | Modulköpfe, Docstrings, Kommentare, Konstanten, Zeilenlänge; Datumsprüfung; neue fiktive Demo-Hashes | Ausstehend |
| 04./05.12.2026 | `pyproject.toml`, `requirements*.txt`, CI, `.gitignore` | Claude Code (Opus): Reproduzierbarkeit | Ruff mit 79 Zeichen und E501, gepinnte Abhängigkeiten | Ausstehend; GitHub-Actions-Lauf nach dem Push |
| 04./05.12.2026 | Integrationstests TC-23 bis TC-44, `docs/testing/testfaelle.md` | Claude Code (Opus): Testentwurf und Implementierung | Testlücken D-01 bis D-10 mit Blackbox- und Whitebox-Verfahren schließen | Ausstehend |
| 05.12.2026 | `coding-standard.md`, `review-checkliste.md`, `reviewprotokoll-25-31.md`, Traceability, CHANGELOG, README | Claude Code (Opus): Dokumentation | Statische QS dokumentieren, Traceability nur für vorhandene Artefakte | Ausstehend |
| 05.12.2026 (gemeldet) | Alle 21 geänderten und neuen Dateien | ChatGPT: zusätzliches KI-Review anhand eines vollständigen Quellcodeexports | Überarbeitung prüfen | Befunde vom Projektverantwortlichen ausgewertet und beauftragt: S-30 (Jahr 0000 im Schema speicherbar, in separater SQLite-Testumgebung reproduziert), TC-35 mit doppelt ungültigen Werten, Entscheidung S-25, Bewertung der Checkliste, veraltete Release-Status |
| 05.12.2026 (gemeldet) | Integrationstests (Stand vor den Korrekturen aus dem ChatGPT-Review) | – (persönliche Ausführung, keine KI) | – | **Selbst lokal ausgeführt:** 51 von 51 Testfällen bestanden, 100 % Überdeckung der bisherigen Datenzugriffsschicht, Testdauer 15,60 s |
| 05.12.2026 | `schema.sql`, Tests TC-27/TC-28/TC-35, Reviewprotokoll, Testfälle, README, CHANGELOG, Traceability | Claude Code (Opus): Umsetzung der Befunde aus dem ChatGPT-Review | Untergrenze Jahr 0001, je Testfall nur eine ungültige Eigenschaft, S-25 dokumentieren, Checkliste A1–I3 bewerten, Release-Status korrigieren | Erneuter Lauf der KI: 55/55 bestanden. Die eigene Ausführung des erweiterten Stands und die menschliche Quellcodeprüfung stehen aus |
| 05.12.2026 | Abschließender Review- und Verbesserungsplan (K1–K9, V1–V4), keine Dateiänderungen | Claude Code (Opus): KI-unterstütztes Review mit lesenden Werkzeugläufen (Ruff ohne Befunde; pytest 55 passed in 10,98 s, Zeilen 145/145, Zweige 6/6) | Stand vor dem Abschluss von #25, #31 und #35 prüfen; notwendige Korrekturen und optionale Verbesserungen vorschlagen | Plan ausgewertet; K1–K9, V1, V2 und V4 freigegeben, V3 nicht beauftragt |
| 05.12.2026 | `.gitignore` (K5), `requirements.txt` und `requirements-dev.txt` (K6), `.github/workflows/ci.yml` (K7) | Claude Code (Opus): Reproduzierbarkeit. KI-Nachweise: `git check-ignore` für alle 12 SQLite-Muster; frische Umgebung aus `requirements-dev.txt` mit identischem `pip freeze` (16 Pakete), Ruff ohne Befunde, 55 passed in 13,59 s ohne `PYTHONPATH` | SQLite-Begleitdateien ausschließen, indirekte Abhängigkeiten pinnen, doppelte `PYTHONPATH`-Angabe in der CI entfernen | Vorgaben gemacht (u. a. alle sechs neuen Muster testen, keine KI-Kommentare in Konfigurationsdateien). Persönliche Prüfung ausstehend; GitHub-Actions-Lauf nach dem Push ausstehend |
| 05.12.2026 | `coding-standard.md` §1 und §2 (K1, V2), Kommentar in `pyproject.toml` (K2), `review-checkliste.md` C1 (K3) | Claude Code (Opus): Präzisierung der Zeilenlängenregeln (Befund S-31). KI-Nachweise: Probe über stdin zur Reichweite von E501 und W505, Ruff ohne Befunde, Ruff-Konfiguration unverändert | Reichweite von E501/W505 korrekt beschreiben; Python-Version einheitlich angeben | Wortlaut von C1 vom Projektverantwortlichen vorgegeben; eine pauschale 72-Zeichen-Grenze für Zeilen mit Inline-Kommentar abgelehnt. Persönliche Prüfung der Texte ausstehend |
| 06.12.2026 | `reviewprotokoll-25-31.md` (K4, V4) | Claude Code (Opus): Dokumentation. Neuer Befund S-31, Prüfart „Skript“ (Token- und Längenanalyse vom 05.12.2026: 0 Inline-Kommentare, 40 SQL-Kommentarzeilen mit höchstens 69 Zeichen), C1-Nachweis, Spalte „Menschliche Prüfung“ | Prüfarten klar trennen, Hash-Zeilen als Datenzeilen statt als Kommentarausnahme führen | Diff vor der Umsetzung nach Präzisierungen geprüft und freigegeben. Menschliche Prüfung der 36 Punkte: 0 von 36 (ausstehend) |
| 06.12.2026 | `README.md`: Abschnitt „Technik“ (V1) und KI-Vermerk (K8) | Claude Code (Opus): Dokumentation | Technischen Stand belegt darstellen (Flask und Jinja noch nicht umgesetzt); KI-Nutzung nachvollziehbar vermerken | Diff vor der Umsetzung nach Präzisierungen geprüft und vom Projektverantwortlichen endgültig freigegeben. Persönliche Prüfung des README-Inhalts ausstehend |
| 06.12.2026 (gemeldet) | Von Claude Code vorgelegter README-Diff (K8/V1) | ChatGPT: zusätzliche Prüfung auf Plausibilität und Konsistenz mit Hinweisen. ChatGPT hat keine Projektdateien verändert und keine Werkzeugläufe ausgeführt | – | Hinweise vom Projektverantwortlichen ausgewertet; endgültige Freigabe durch den Projektverantwortlichen |
| 06.12.2026 | Abschlusslauf | Claude Code (Opus): Werkzeuglauf in `.venv`. Ruff mit Projektkonfiguration ohne Befunde (Exitcode 0); pytest 55/55 bestanden in 13,85 s, 0 fehlgeschlagen; Zeilen 145/145 = 100 %, Zweige 6/6 = 100 %. Die Überdeckung betrifft nur das bisherige Paket `hallenbuchung`; NFR-05 ist noch nicht messbar | Abschließend Ruff und alle Tests mit Zweigüberdeckung ausführen, Ergebnisse nicht erfinden | Persönliche Ausführung am 06.12.2026 erfolgt (eigene Zeile unten) |
| 06.12.2026 | `testfaelle.md`, `reviewprotokoll-25-31.md` (K9), dieser Eintrag in `ki-nutzung.md` | Claude Code (Opus): Dokumentation | Abschlusslauf vom 06.12. getrennt von den Ergebnissen vom 05.12. eintragen; KI-Nutzung nachtragen | Diffs vor der Umsetzung nach Präzisierungen geprüft und freigegeben; historische Ergebnisse unverändert |
| 06.12.2026 | Ruff und Integrationstests (Endstand) | – (persönliche Ausführung, keine KI) | – | **Selbst lokal ausgeführt:** Ruff „All checks passed!“; pytest 55 passed in 12,42 s; Python 3.12.10. Überdeckungswerte nicht dokumentiert |
| 06.12.2026 | `testfaelle.md`, `reviewprotokoll-25-31.md`, `ki-nutzung.md` | Claude Code (Opus): Dokumentation | Persönlichen Testlauf mit den gemeldeten Ergebnissen nachtragen, keine Überdeckung behaupten, historische Läufe unverändert lassen | Diff vor der Umsetzung geprüft und freigegeben |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 04.12.2026):** Review von Kommentaren, Docstrings, Coding-Standard, Code Smells, Fehlerbehandlung, Datenbankintegrität und Entwurfstreue; Tests erneut ausführen, Abdeckung und Lücken untersuchen; nach Freigabe die Befunde beheben, Testfälle mit ID und Orakel dokumentieren, Review protokollieren. Keine Commits, kein Push, keine neuen fachlichen Anforderungen, REQ-01 nicht implementieren.

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 05./06.12.2026):** Abschließenden Review- und Verbesserungsplan ohne Dateiänderungen erstellen; nach Freigabe K1–K9, V1, V2 und V4 umsetzen (V3 nicht). Manueller Modus: vor jeder Änderung den geplanten Diff zeigen und auf Freigabe warten, nur die genannten Dateien ändern, keine fachlichen Anforderungen ändern, keine Commits, Pushes oder Merges, keine Issues schließen. *Präzisierung 14.12.2026 (#41):* Der manuelle Modus galt ab dem Auftrag vom 05.12.2026, 17:08 (P-05), für K1–K9, V1, V2 und V4 bis zum Push am 06.12.2026. Die Überarbeitung vom 04./05.12.2026 lief nach einer Freigabe auf Planebene ohne Diff-Freigabe je Änderung. Ab #26 arbeitete Claude Code im Auto-Modus ([Arbeitsmodi](#arbeitsmodi-von-claude-code)).

**Transparenzhinweise zu #25, #31 und #35:**

- Der Erstbericht enthielt einen Zählfehler (19 statt 16 E501-Meldungen); er ist im [Reviewprotokoll](testing/reviewprotokoll-25-31.md) korrigiert.
- Beim Überarbeiten von `sqlite_repository.py` entstand ein fehlerhafter, unvollständiger Zwischenstand. Er wurde vor jedem Testlauf vollständig ersetzt und ist im Ergebnis nicht enthalten.
- Die bisherigen Demo-Hashes passten zu keinem dokumentierten Passwort. Die neuen Hashes erzeugte Werkzeug lokal, und sie wurden mit `check_password_hash` nachweislich geprüft.
- Die Ergebnisse stammen aus tatsächlichen lokalen Läufen. Zwei KI-Reviews (Claude Code, ChatGPT) und eine persönliche Testausführung (51/51) liegen vor. Die **menschliche Prüfung des Quellcodes** durch den Projektverantwortlichen und eine formale Inspektion stehen weiterhin aus.
- Stand 06.12.2026: Die Freigaben der Diffs vom 05./06.12.2026 sind Prüfungen der geplanten Textänderungen, keine Quellcodeprüfung. Die Daten der Einträge vom 05./06.12.2026 entsprechen den lokal protokollierten Zeitpunkten (Ortszeit). Die persönliche Testausführung des Endstands (Ruff, 55/55) ist am 06.12.2026 erfolgt. Weiterhin ausstehend: menschliche Quellcodeprüfung (Spalte „Menschliche Prüfung“, 0 von 36), formale Inspektion falls vorgesehen, GitHub-Actions-Lauf nach dem Push sowie die Prüfung der Release-Links und -Daten im Browser.

### Implementierung v0.9 – Anmeldung (#26)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 06.12.2026 | Bestandsaufnahme zu REQ-01, keine Dateiänderungen | Claude Code (Opus): lesende Analyse von Code, Schema, Tests und Dokumentation | Vorhandenes und Fehlendes für #26 ermitteln, freie Testnummern feststellen | Ausgewertet; sechs Entscheidungen getroffen (Flask-WTF, Abmelden, E-Mail-Normalisierung, neutrale Meldung, SECRET_KEY aus der Umgebung, vorläufige Startseite) |
| 06.12.2026 | Implementierungsplan Fassung 1 und 2, keine Dateiänderungen | Claude Code (Opus): Planprüfung gegen das Repository; Abhängigkeiten per `pip --dry-run` ermittelt | Plan auf Widersprüche, Schnittstellen, Flask-WTF-Integration und Testabdeckung prüfen | Entscheidungen: `NutzerRepository.finde` ergänzen, TC-57 ergänzen; Fassung 2 mit Dummy-Hashprüfung, AT-01, Dokumentationsvorgaben, SECRET_KEY-Reihenfolge und eigenem Reviewprotokoll vorgegeben und freigegeben |
| 06.12.2026 | `__init__.py`, `routes.py`, `services/anmeldung_service.py`, Templates, `NutzerRepository.finde`, `requirements.txt` | Claude Code (Opus): Implementierung nach freigegebenem Plan; Installation von Flask-WTF 1.3.0 und WTForms 3.3.2 in die `.venv` | Issue #26 vollständig nach Plan Fassung 2 umsetzen, ohne Commit | Gesamtfreigabe des Umfangs erteilt; persönliche Quellcodeprüfung ausstehend |
| 06.12.2026 | TC-45 bis TC-57 (`tests/unit/`, `tests/integration/test_anmeldung_routen.py`) | Claude Code (Opus): Testentwurf und Implementierung; Werkzeuglauf: Ruff ohne Befunde, pytest 77 passed in 19,42 s, Zeilen 240/240, Zweige 24/24 | Unit- und Integrationstests nach Plan, Orakel aus der Spezifikation | Persönliche Testausführung ausstehend |
| 06.12.2026 | `reviewprotokoll-26.md`, Abschnitt J der `review-checkliste.md`, `akzeptanztests.md` (AT-01), `testfaelle.md`, Traceability, Entwurf §2, README, CHANGELOG, `src/README.md`, `tests/README.md`, `docs/testing/README.md`, S-17 in `reviewprotokoll-25-31.md` | Claude Code (Opus): KI-Review nach Checkliste A–J und Dokumentation | Review mit getrennter Spalte für die menschliche Prüfung; AT-01 ohne Ergebnisse anlegen | Menschliche Prüfung und Ausführung von AT-01 ausstehend |
| 06.12.2026 | Commit `b12437b` (#26): unabhängiges Review 2, Korrekturen R26-11/R26-12, Dokumentation | Claude Code (Opus): KI-Review nach Checkliste A–J, kombinierter Lauf (Ruff ohne Befunde; pytest 77 passed in 17,11 s; Zeilen 241/241, Zweige 24/24) | Issue #26 selbstständig prüfen, Fehler beheben, alle möglichen Tests ausführen, Dokumentation aktualisieren; kein Commit ohne Freigabe | Abschlussbericht zur Prüfung vorgelegt; Freigabe ausstehend |
| 06.12.2026 | AT-01 als automatisierter Browserlauf | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll mit einem Standardbibliotheks-Skript außerhalb des Repositorys; 8/8 Schritte wie erwartet | AT-01 mit echter Browserautomatisierung ausführen, ohne neue Abhängigkeiten | Kein Ersatz für die menschliche Ausführung; diese steht aus |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 06.12.2026):** Issue #26 (REQ-01) auf Branch `req-01-anmeldung` nach dem freigegebenen Implementierungsplan Fassung 2 vollständig umsetzen, testen, dokumentieren und reviewen; Fehler im freigegebenen Umfang selbstständig beheben. Keine menschliche Prüfung und kein Ergebnis von AT-01 eintragen; keine Commits, Pushes, Pull Requests oder Merges ohne Freigabe.

**Transparenzhinweise zu #26:**

- Der erste Ruff-Lauf meldete zwei zu lange Docstrings, der erweiterte Lauf fünf magische Statuscodes in einem Test; beides wurde behoben (R26-01, R26-02).
- Die Laufzeitmessung zur Dummy-Hashprüfung ist eine informative Einzelmessung, kein Nachweis gleicher Antwortzeiten (R26-04).
- Der automatisierte Browserlauf von AT-01 wurde von Claude Code gesteuert und ist keine menschliche Prüfung.
- Weiterhin ausstehend: persönliche Testausführung, menschliche Quellcodeprüfung (Spalte in `reviewprotokoll-26.md`), menschliche Ausführung von AT-01 und der GitHub-Actions-Lauf nach dem Push.

### Implementierung v0.9 – Hallenübersicht und Stadtfilter (#27)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 06.12.2026 | Git-Vorbereitung: Branch `req-02-hallenuebersicht` von `main` (`620e354`) | Claude Code (Opus): `fetch`, Abgleich `main` = `origin/main`, Branch angelegt | Arbeitsstand prüfen und Branch für #27 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 06.12.2026 | `services/hallen_service.py`, `routes.py`, `__init__.py`, `templates/start.html`, Endpunktnamen in `base.html` und `anmelden.html` | Claude Code (Opus): Implementierung nach dem Arbeitsauftrag | REQ-02 (Hallenübersicht, Stadtfilter per GET) mit vorhandenem HalleRepository umsetzen, ohne SQL in Service und Route, ohne REQ-03-Methoden | Persönliche Quellcodeprüfung ausstehend; R27-01 und R27-04 am 06.12.2026 freigegeben |
| 06.12.2026 | TC-58 bis TC-67 (`tests/unit/test_hallen_service.py`, `tests/integration/test_hallen_routen.py`) | Claude Code (Opus): Testentwurf und Implementierung; Werkzeuglauf: Ruff ohne Befunde, pytest 93 passed in 21,68 s, Zeilen 264/264, Zweige 24/24; zwei Wirksamkeitsproben | Unit-Tests mit Testattrappe und Integrationstests mit Orakel aus der Spezifikation; IDs ab TC-58 | Persönliche Testausführung ausstehend |
| 06.12.2026 | AT-02 als automatisierter Browserlauf | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll mit einem Standardbibliotheks-Skript außerhalb des Repositorys; 8/8 Schritte wie erwartet | AT-02 mit echter Browserautomatisierung ausführen, ohne neue Abhängigkeiten | Kein Ersatz für die menschliche Ausführung; diese steht aus |
| 06.12.2026 | `reviewprotokoll-27.md`, `akzeptanztests.md` (AT-02), `testfaelle.md`, `docs/testing/README.md`, Traceability, Entwurf (Umsetzungsschritt REQ-02), README, CHANGELOG, `src/README.md`, `tests/README.md` | Claude Code (Opus): KI-Review nach Checkliste A–J (R27-01 bis R27-09) und Dokumentation | Review mit getrennter Spalte für die menschliche Prüfung; Befunde selbst beheben | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 06.12.2026):** Issue #27 (REQ-02) auf Branch `req-02-hallenuebersicht` selbstständig umsetzen: HallenService mit `hallen_anzeigen`, Hallenübersicht mit Stadtfilter, Unit- und Integrationstests, automatisierter Browsertest AT-02, Review nach Checkliste A–J mit IDs R27-xx, Dokumentation. Keine menschliche Prüfung behaupten; kein Commit, Push, Pull Request oder Merge ohne Freigabe.

**Transparenzhinweise zu #27:**

- Der erweiterte Ruff-Lauf meldete zwei mehrdeutige Gedankenstriche in Docstrings; behoben (R27-02).
- Die Umbenennung des Blueprints (R27-01) und der schrittweise Konstruktor des HallenService (R27-04) wurden von Claude Code innerhalb des Auftrags vorgeschlagen und umgesetzt; der Projektverantwortliche hat beide Entscheidungen am 06.12.2026 freigegeben. Diese Freigabe ist keine Quellcodeprüfung.
- Das Issue selbst konnte nicht auf GitHub gelesen werden (keine `gh`-CLI); Grundlage waren der Arbeitsauftrag und die Anforderungsdokumente.
- Der automatisierte Browserlauf von AT-02 wurde von Claude Code gesteuert und ist keine menschliche Prüfung.
- Weiterhin ausstehend: persönliche Testausführung, menschliche Quellcodeprüfung (Spalte in `reviewprotokoll-27.md`), menschliche Ausführung von AT-02 und der GitHub-Actions-Lauf nach dem Push.

### Implementierung v0.9 – Zeitfenster und Belegungsstatus (#28)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | Git-Vorbereitung: Merge von PR #67 in `origin/main` geprüft, Branch `req-03-zeitfenster` von `main` (`8c28c23`) | Claude Code (Opus): `fetch`, Abstammung geprüft, `pull --ff-only`, Branch angelegt | Arbeitsstand prüfen und Branch für #28 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 07.12.2026 | `services/hallen_service.py`, `routes.py`, `__init__.py`, `templates/zeitfenster.html`, Link in `start.html` | Claude Code (Opus): Implementierung nach dem Arbeitsauftrag | REQ-03 mit vorhandenen Repositorys datengetrieben umsetzen, ohne SQL in Service und Route, ohne Buchungsfunktion | Persönliche Quellcodeprüfung ausstehend; Abstimmung zu R28-04 ausstehend |
| 07.12.2026 | TC-68 bis TC-85 (`tests/unit/test_hallen_service.py`, `tests/integration/test_zeitfenster_routen.py`); Anpassung `test_hallen_routen.py` | Claude Code (Opus): Testentwurf und Implementierung; Werkzeuglauf: Ruff ohne Befunde, pytest 122 passed, Zeilen 309/309, Zweige 32/32; drei Wirksamkeitsproben | Unit-, Integrations-, NFR-06- und NFR-01-Tests mit Orakel aus der Spezifikation; IDs ab TC-68 | Persönliche Testausführung ausstehend |
| 07.12.2026 | Qualitätsnachweis NFR-01 | Claude Code (Opus): Zeitmessung mit 1.000 Buchungen über den Flask-Testclient (TC-85) und im Browser | Reproduzierbare Messung mit Einzelwerten, Median und Maximum; Grenzwert unverändert | Ergebnisse aus tatsächlichen Läufen; persönliche Wiederholung ausstehend |
| 07.12.2026 | AT-03 als automatisierter Browserlauf | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll mit einem Standardbibliotheks-Skript außerhalb des Repositorys; 10/10 Schritte wie erwartet | AT-03 mit echter Browserautomatisierung ausführen, ohne neue Abhängigkeiten | Kein Ersatz für die menschliche Ausführung; diese steht aus |
| 07.12.2026 | `reviewprotokoll-28.md`, `akzeptanztests.md` (AT-03), `testfaelle.md`, `docs/testing/README.md`, Traceability, Entwurf (Klassendiagramm, Umsetzung REQ-03), README, CHANGELOG, `src/README.md`, `tests/README.md` | Claude Code (Opus): KI-Review nach Checkliste A–J (R28-01 bis R28-13) und Dokumentation | Review mit getrennter Spalte für die menschliche Prüfung; Befunde selbst beheben | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** Issue #28 (REQ-03) auf Branch `req-03-zeitfenster` vollständig und selbstständig umsetzen: HallenService erweitern, Zeitfensteransicht, Unit- und Integrationstests, NFR-01-Messung bei 1.000 Buchungen, NFR-06-Nachweis, automatisierter Browsertest AT-03, Review nach Checkliste A–J mit IDs R28-xx, Dokumentation, Commit und Push. Keine menschliche Prüfung behaupten; kein Pull Request, kein Merge.

**Transparenzhinweise zu #28:**

- Ruff meldete nach der Implementierung drei zu lange Zeilen, der erweiterte Lauf mehrdeutige Gedankenstriche und eine Testfunktion mit sechs Parametern; alles behoben (R28-01 bis R28-03).
- Die Service-Methode `halle_anzeigen` ist eine Entwurfserweiterung von Claude Code innerhalb des Auftrags (R28-04). Nachtrag 07.12.2026: vom Projektverantwortlichen freigegeben.
- Das Issue selbst konnte nicht auf GitHub gelesen werden (keine `gh`-CLI); Grundlage waren der Arbeitsauftrag und die Anforderungsdokumente.
- Der automatisierte Browserlauf von AT-03 und die Zeitmessungen wurden von Claude Code ausgeführt und sind keine menschliche Prüfung.
- Weiterhin ausstehend: persönliche Testausführung, menschliche Quellcodeprüfung (Spalte in `reviewprotokoll-28.md`), menschliche Ausführung von AT-03 und der GitHub-Actions-Lauf nach dem Push.

### Implementierung v0.9 – Zeitfenster buchen (#29)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | Git-Vorbereitung: Merge von PR #68 in `origin/main` geprüft, Branch `req-04-buchung` von `main` (`50f9e7d`) | Claude Code (Opus): `fetch`, Abstammung geprüft, `pull --ff-only`, Branch angelegt | Arbeitsstand prüfen und Branch für #29 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 07.12.2026 | neu `services/buchung_service.py`, `templates/fehler.html`; geändert `routes.py`, `__init__.py`, `templates/base.html`, `templates/zeitfenster.html` | Claude Code (Opus): Implementierung nach dem Arbeitsauftrag | REQ-04 gemäß Klassen- und Sequenzdiagramm umsetzen; Buchen nur per POST mit CSRF, Nutzer-ID nur aus der Session, Post/Redirect/Get, kein SQL in Service und Route, kein Stornieren | Persönliche Quellcodeprüfung ausstehend; Abstimmung zu R29-02 und Klärung zu R29-04 ausstehend |
| 07.12.2026 | TC-01 bis TC-08 (`tests/unit/test_buchung_service.py`), TC-22 und TC-86 bis TC-98 (`tests/integration/test_buchung_routen.py`) | Claude Code (Opus): Testentwurf und Implementierung; Werkzeuglauf: Ruff ohne Befunde, pytest 159 passed, Zeilen 371/371, Zweige 42/42, BuchungService 6/6; fünf Wirksamkeitsproben; mehrere protokollierte Läufe der Gleichzeitigkeitstests (konsolidiert im Reviewprotokoll #29, Abschnitt 4.2, R29-32) | Äquivalenzklassen und Grenzwerte mit Testattrappen, Integrations-, Gleichzeitigkeits- (Barrier) und NFR-06-Tests mit Orakel aus der Spezifikation; neue IDs ab TC-86 statt „ab TC-45“ (R29-01) | Ergebnisse aus tatsächlichen Läufen; persönliche Testausführung ausstehend |
| 07.12.2026 | AT-04 als automatisierter Browserlauf mit Klickzählung NFR-02 | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll, echte Mausereignisse, Standardbibliotheks-Skript außerhalb des Repositorys; 10/10 Schritte wie erwartet, 3 Klicks | AT-04 im echten Browser ausführen und Klicks ab der Hallenübersicht nach der Anmeldung zählen, Datumsauswahl mitgezählt | Kein Ersatz für die menschliche Ausführung und Zählung; diese steht aus |
| 07.12.2026 | `reviewprotokoll-29.md`, `akzeptanztests.md` (AT-04), `testfaelle.md`, `docs/testing/README.md`, Traceability, Entwurf (Umsetzung REQ-04, NFR-02-Zeile in §7), README, CHANGELOG, `src/README.md`, `tests/README.md` | Claude Code (Opus): KI-Review nach Checkliste A–J (R29-01 bis R29-16), zweiter Durchgang, Dokumentation | Review mit getrennter Spalte für die menschliche Prüfung; Befunde selbst beheben oder begründet dokumentieren; Traceability nur für vorhandene Artefakte | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** Issue #29 (REQ-04) auf Branch `req-04-buchung` vollständig und selbstständig umsetzen: BuchungService gemäß Klassendiagramm, Einbindung in `create_app`, Buchen in der Oberfläche (POST, CSRF, Nutzer-ID nur aus der Session, Post/Redirect/Get), NFR-02 im echten Browser zählen, NFR-04 mit echtem Gleichzeitigkeitstest, NFR-05 getrennt auswerten, NFR-06 beim Buchen nachweisen, Unit- und Integrationstests, automatisierter Browsertest AT-04, Review nach Checkliste A–J mit IDs R29-xx, Dokumentation, Commit und Push; kein Pull Request, kein Merge, Issue nicht schließen.

**Transparenzhinweise zu #29:**

- Der Arbeitsauftrag nannte für neue ergänzende Testfälle den Beginn „ab TC-45“; da TC-45 bis TC-85 vergeben sind, beginnen sie bei TC-86 (R29-01).
- Die Datums-Schnellauswahl (sieben Tage) ist eine UI-Entscheidung von Claude Code innerhalb des Auftrags, um NFR-02 zu erfüllen (R29-02). Nachtrag 07.12.2026: vom Projektverantwortlichen freigegeben. Ob vergangene Tage buchbar sein sollen, ist fachlich nicht geregelt (R29-04).
- Ruff meldete nach den Tests drei zu lange Docstring-Zeilen und einen f-String ohne Platzhalter, der erweiterte Lauf eine Zahl im Vergleich; alles behoben (R29-13).
- Der automatisierte Browserlauf AT-04, die Klickzählung und die Gleichzeitigkeitsläufe wurden von Claude Code ausgeführt und sind keine menschliche Prüfung.
- Das Issue selbst konnte nicht auf GitHub gelesen werden (keine `gh`-CLI); Grundlage waren der Arbeitsauftrag und die Anforderungsdokumente.
- Weiterhin ausstehend: persönliche Testausführung, menschliche Quellcodeprüfung (Spalte in `reviewprotokoll-29.md`), menschliche Ausführung von AT-04 und der GitHub-Actions-Lauf nach dem Push.

### Implementierung v0.9 – Vergangene Buchungstage REQ-04.4 (#29)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | `04-1-epics-user-stories.md` (REQ-04.4, AK-04.5 bis AK-04.7) | Claude Code (Opus): Formulierung nach den Vorgaben des Projektverantwortlichen, danach Korrektur nach dessen Korrekturauftrag | Fachliche Entscheidung zu vergangenen Tagen dokumentieren: Europe/Berlin, Hinweistext, direkte HTTP-Anfragen, festes Szenariodatum | Inhaltliche Entscheidung vom Projektverantwortlichen; Prüfung der Formulierung durch ihn steht aus |
| 07.12.2026 | `04-2-use-cases.md` (UC-04 Schritt 3, Szenario 3a, Umnummerierung 4a/5a) | Claude Code (Opus): Fortschreibung des Use Case | UC-04 an REQ-04.4 anpassen, UC-07 unverändert, kein neuer Use Case | Menschliche Prüfung ausstehend |
| 07.12.2026 | `traceability.md` | Claude Code (Opus): Fortschreibung, zunächst mit offenem Nachweis, nach den Tests mit Code- und Testzuordnung | Herkunft als Entscheidung des Projektverantwortlichen kennzeichnen; Nachweise erst nach erfolgreichen Tests eintragen | Menschliche Prüfung ausstehend |
| 07.12.2026 | `entwurf.md` (§1, §2, §2.1, §2.2, §3, §7, §8) | Claude Code (Opus): Entwurf des Datumsgebers, Klassen- und Sequenzdiagramm angepasst; Befund fehlender Zeitzonendaten unter Windows | Detailentwurf an REQ-04.4 anpassen, schlanke zentrale Datumsquelle, keine unnötigen Klassen | Erweiterungen und `tzdata` vom Projektverantwortlichen freigegeben; Prüfung der Diagrammdarstellung auf GitHub steht aus |
| 07.12.2026 | `buchung_service.py`, `fehler.py`, `routes.py`, `__init__.py`, `requirements.txt` | Claude Code (Opus): Implementierung nach dem freigegebenen Arbeitsauftrag | Datumsprüfung im Service vor jedem Datenbankzugriff, `VergangenerTagError`, Datumsgeber mit Europe/Berlin, `HEUTE`, Zeitzonenprüfung beim Start, Datumslinks aus derselben Quelle | Menschliche Quellcodeprüfung ausstehend |
| 07.12.2026 | TC-99 bis TC-105; angepasste Buchungstests | Claude Code (Opus): Testentwurf und Implementierung; Werkzeuglauf: Ruff (Projekt und erweitert) ohne Befunde, pytest 171 passed, Zeilen 390/390, Zweige 44/44, BuchungService allein aus Unit-Tests 8/8; sieben Wirksamkeitsproben | Festes Szenariodatum 10.12.2026, AK-04.5 über Oberfläche und direkte Anfrage, AK-04.6 und AK-04.7; bestehende Tests reproduzierbar machen | Persönliche Testausführung ausstehend |
| 07.12.2026 | AT-04 (Schritte 11 bis 13) | Claude Code (Opus): erneuter automatisierter Browserlauf in Headless Chrome 158 mit festem Anwendungsdatum über ein Startskript außerhalb des Repositorys; 13/13 | Vergangenen Tag, heute und morgen im Browser prüfen; Datenbankzustand kontrollieren | Kein Ersatz für die menschliche Ausführung; diese steht aus |
| 07.12.2026 | `reviewprotokoll-29.md` (R29-17 bis R29-31, Abschnitt 7), `testfaelle.md`, `akzeptanztests.md`, `docs/testing/README.md`, README, CHANGELOG, `src/README.md`, `tests/README.md`, diese Datei | Claude Code (Opus): zwei Reviewdurchgänge und Dokumentation | Befunde nach Schweregrad, behoben oder begründet akzeptiert; menschliche Prüfung getrennt ausweisen | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** REQ-04.4 auf Branch `req-04-buchung` vollständig umsetzen: Anwendungszeitzone Europe/Berlin mit `tzdata`, Fehlererkennung beim Start, freigegebene Erweiterungen des BuchungService, Ablehnung vergangener Tage vor jedem Datenbankzugriff, exakter Hinweistext, Datumslinks aus derselben Quelle, festes Szenariodatum 10.12.2026 in allen Tests, AT-04 erweitern, Dokumentation und Traceability, mindestens zwei Reviewdurchgänge, kombinierter Testlauf, Commit und Push; kein Pull Request, kein Merge, Issue nicht schließen.

**Transparenzhinweise zu REQ-04.4:**

- Die fachliche Regel stammt vom Projektverantwortlichen, nicht aus einem Interview; Claude Code hat sie nur formuliert und umgesetzt.
- Der Befund fehlender Zeitzonendaten unter Windows (R29-18) entstand bei einer lokalen Prüfung durch Claude Code; die Lösung mit `tzdata` hat der Projektverantwortliche freigegeben.
- Ein erster Browserlauf scheiterte an einem Fehler im Testskript (R29-31), nicht an der Anwendung; der vollständige Lauf wurde wiederholt.
- Alle Ergebnisse stammen aus tatsächlichen Läufen von Claude Code; eine menschliche Prüfung wird nicht behauptet.

**Konsistenzauftrag #29 (07.12.2026):** Claude Code (Opus) hat auf Anweisung des Projektverantwortlichen dessen Freigaben zu R29-02 (sieben Datumslinks) und R28-04 (`halle_anzeigen`) in Reviewprotokollen, Entwurf, Testdokumentation und Traceability nachgetragen. Die NFR-04-Testzahlen wurden anhand des Sitzungsprotokolls abgeglichen und korrigiert (R29-32). Danach liefen Ruff, pytest mit Überdeckung und die getrennte NFR-05-Messung erneut. Die Freigaben sind Entscheidungen, keine menschliche Quellcodeprüfung; diese und die menschliche Ausführung von AT-04 stehen aus.

### Implementierung v0.9 – Eigene Buchungen verwalten (#30)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | Git-Vorbereitung: Merge von PR #69 in `origin/main` geprüft (`fb42697` enthalten), Branch `req-05-buchungsverwaltung` von `main` (`370c897`) | Claude Code (Opus): `fetch`, Abstammung geprüft, `pull --ff-only`, Branch angelegt | Arbeitsstand prüfen und Branch für #30 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 07.12.2026 | neu `templates/meine_buchungen.html`; geändert `services/buchung_service.py`, `routes.py`, `templates/base.html`, `templates/fehler.html`; Kommentare in `fehler.py` und `test_sqlite_repository.py` | Claude Code (Opus): Implementierung nach dem Arbeitsauftrag | REQ-05 gemäß Klassen- und Aktivitätsdiagramm umsetzen; vorhandene Repository-Methoden nutzen, Stornieren nur per POST mit CSRF, Nutzer-ID nur aus der Session, keine Stornierungsfrist, keine fremden Daten | Menschliche Quellcodeprüfung ausstehend; Abstimmung zu R30-04 ausstehend |
| 07.12.2026 | TC-09, TC-10, TC-106 bis TC-109 (`tests/unit/test_buchungsverwaltung_service.py`), TC-110 bis TC-124 (`tests/integration/test_buchungsverwaltung_routen.py`) | Claude Code (Opus): Testentwurf und Implementierung; Abschlusslauf: Ruff (Projekt und erweitert) ohne Befunde, pytest 206 passed, Anweisungen 425/425, Zweige 52/52, BuchungService allein aus Unit-Tests 10/10; acht Wirksamkeitsproben (M13 bis M20) | Äquivalenzklassen und Grenzwerte, fremde und fehlende Buchungen, ungültige IDs, CSRF, Gäste, technische Fehler, gleichzeitige Stornierungen, erneute Buchbarkeit, NFR-06 | Ergebnisse aus tatsächlichen Läufen; persönliche Testausführung ausstehend |
| 07.12.2026 | AT-05 als automatisierter Browserlauf; AT-04 als Regression; Start der vollständigen Anwendung mit Screenshots | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll, getrennte Browser-Kontexte für Nutzer A und B, Standardbibliotheks-Skripte außerhalb des Repositorys; AT-05 12/12, AT-04 13/13; Anwendung mit `flask run` gestartet, REQ-01 bis REQ-05 erreichbar | AT-05 mit sichtbaren Ergebnissen und Datenbankzustand prüfen; Anwendung starten und Screenshots der laufenden Anwendung erstellen | Kein Ersatz für die menschliche Ausführung; diese steht aus |
| 07.12.2026 | `reviewprotokoll-30.md`, `testfaelle.md`, `akzeptanztests.md`, `docs/testing/README.md`, Traceability, Entwurf (Umsetzung REQ-05), README, CHANGELOG, `src/README.md`, `tests/README.md`, diese Datei | Claude Code (Opus): KI-Review in zwei Durchgängen nach Checkliste A–J (R30-01 bis R30-11) und Dokumentation | Befunde mit Schweregrad, Korrektur und erneuter Prüfung; menschliche Prüfung getrennt ausweisen; Traceability nur für vorhandene Artefakte | Menschliche Prüfung ausstehend |
| 07.12.2026 | Abschlusskorrekturen: `routes.py` (Pfadkonverter `ID_IM_PFAD` für alle Pfad-IDs, `RUECKFRAGE_STORNIEREN`), `templates/meine_buchungen.html` (Rückfrage); TC-125 bis TC-129 in drei Integrationstestdateien; Reviewprotokoll, Testfälle, Akzeptanztests, Entwurf, Traceability, README-Dateien, CHANGELOG, diese Datei | Claude Code (Opus): Reproduktion von R30-03 an allen Routen mit Pfad-IDs, Korrektur, Tests, Wirksamkeitsproben M21 bis M24, Prüfung der Bedingungen zu R30-04, dritter Review-Durchgang (R30-12 bis R30-14); Ruff (Projekt und erweitert) ohne Befunde, pytest 216 passed, Gesamtüberdeckung 427/427 Anweisungen und 52/52 Zweige, BuchungService aus Unit-Tests 10/10; AT-05 13/13 und AT-04 13/13 im Headless Chrome | Auftrag „Abschlusskorrekturen – Issue #30“: R30-03 beheben, R30-04 unter Bedingungen prüfen, R30-09 Rückfrage ergänzen, vollständige QS, Dokumentation, Commit und Push | Vom Projektverantwortlichen zu prüfen; menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** Issue #30 (REQ-05) auf einem neuen Branch `req-05-buchungsverwaltung` vollständig und selbstständig umsetzen: `eigene_buchungen` und `storniere` mit den vorhandenen Repository-Methoden, Übersicht „Meine Buchungen“ und Stornieren per POST mit CSRF, Schutz fremder Buchungen, TC-09 und TC-10 sowie ergänzende Tests, gleichzeitige Stornierungen, automatisierter Browsertest AT-05, zwei Reviewdurchgänge mit Reviewprotokoll #30, vollständige QS, Dokumentation und Traceability, Start der Anwendung mit Screenshots, Commit und Push; kein Pull Request, kein Merge, Issue nicht schließen.

**Transparenzhinweise zu #30:**

- Die Darstellung der Übersicht kombiniert in der Route vorhandene Methoden des HallenService; eine neue Service-Methode wurde nicht eingeführt (R30-04). Der Projektverantwortliche hat das unter Bedingungen akzeptiert; Claude Code hat die Bedingungen geprüft (KI-Review, Reviewprotokoll Abschnitt 2a).
- Bei einer Probe fiel ein vorbestehender Mangel der Routen aus #28/#29 auf: Zu große Pfad-IDs führen zu HTTP 500 (R30-03). Er wurde zunächst nur gemeldet und nach der Freigabe des Projektverantwortlichen in den Abschlusskorrekturen behoben.
- Eine Rückfrage vor dem Stornieren wurde zunächst nicht eingeführt, weil sie nicht gefordert war (R30-09); nach der Freigabe wurde sie mit dem vorgegebenen Wortlaut ergänzt. Die abweichende Anrede („du“ statt „Sie“) ist als R30-12 zur Entscheidung gemeldet, nicht eigenmächtig geändert.
- Beim zweiten automatisierten AT-05-Lauf meldete das Prüfskript zunächst eine Abweichung bei Schritt 6b, die aus dem Skript selbst stammte (verworfenes Netzwerkereignis). Das Skript wurde korrigiert und der gesamte Lauf wiederholt; beides ist in `akzeptanztests.md` dokumentiert.
- Die Screenshots stammen aus der tatsächlich laufenden Anwendung (Start wie im README, isolierte Datenbank) und liegen nicht im Repository.
- Das Issue selbst konnte nicht auf GitHub gelesen werden (keine `gh`-CLI); Grundlage waren der Arbeitsauftrag und die Anforderungsdokumente.
- Alle Ergebnisse stammen aus tatsächlichen Läufen von Claude Code; eine menschliche Prüfung wird nicht behauptet. Weiterhin ausstehend: persönliche Testausführung, menschliche Quellcodeprüfung (Spalte in `reviewprotokoll-30.md`), menschliche Ausführung von AT-05 und der GitHub-Actions-Lauf nach dem Push.

### Nachträgliche Erweiterung – Reale Hallenstandorte (#71)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | Git-Vorbereitung: Merge von PR #70 geprüft (`f1a2892`), `pull --ff-only` auf `main`, Branch `reale-hallendaten` | Claude Code (Opus) | Arbeitsstand prüfen und Branch für #71 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 07.12.2026 | Recherche der 30 Hallen; `docs/requirements/hallendaten-quellen.md` | Claude Code (Opus): Websuche und Abruf der Quellseiten (Webabruf-Agenten), lokale Textextraktion von PDF-Dateien, Abgleich von Name, PLZ und Adresse; Auswahl nur bei vollständig belegter Anschrift; begründete Anpassung der Verteilung | 30 reale Sporthallen in Schleswig-Holstein recherchieren, bevorzugt offizielle Quellen, keine Namen, Adressen oder Quellen erfinden | Verteilung vom Projektverantwortlichen am 07.12.2026 akzeptiert (R71-01); Stichprobe der Quellen ausstehend |
| 07.12.2026 | `models.py`, `schema.sql`, `repositories/datenbank.py`, `repositories/sqlite_repository.py`, `templates/start.html`, `templates/base.html` | Claude Code (Opus): Implementierung nach dem Auftrag | Datenmodell minimal erweitern, PLZ als Text, bestehende IDs, Buchungen und Datenbanken erhalten, wiederholbare Aktualisierung ohne Duplikate, Anzeige und Hinweis | Menschliche Quellcodeprüfung ausstehend |
| 07.12.2026 | `tests/integration/test_reale_hallen.py` (TC-130 bis TC-145); begründete Anpassung von `test_hallen_routen.py` und `test_sqlite_repository.py` | Claude Code (Opus): Testentwurf und Implementierung; Ruff (Projekt und erweitert) ohne Befunde; pytest 240 passed, 439/439 Anweisungen, 58/58 Zweige, BuchungService aus Unit-Tests 10/10; Wirksamkeitsproben M25 bis M33 | Neue Tests für alle im Auftrag genannten Fälle; Testdaten von den realen Startdaten entkoppeln; Tests nicht abschwächen | Ergebnisse aus tatsächlichen Läufen; persönliche Testausführung ausstehend |
| 07.12.2026 | AT-06 automatisiert; AT-04 und AT-05 als Regression; Start mit `flask run` auf einer Datenbank im Stand vor #71 mit Screenshots | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll; AT-06 8/8, AT-04 13/13, AT-05 13/13; Aktualisierung der bestehenden Datenbank 4/4 | Browserprüfung der erweiterten Übersicht, des Stadtfilters sowie Buchen und Stornieren einer neuen Halle; Screenshot | Kein Ersatz für die menschliche Ausführung |
| 07.12.2026 | `reviewprotokoll-71.md`, `testfaelle.md`, `akzeptanztests.md`, `docs/testing/README.md`, Entwurf, `04-1-epics-user-stories.md`, `docs/requirements/README.md`, Traceability, README, CHANGELOG, `src/README.md`, `tests/README.md`, diese Datei | Claude Code (Opus): KI-Review nach Checkliste A–J (R71-01 bis R71-10) und Dokumentation | Erweiterung als nachträgliche, freigegebene Verbesserung dokumentieren; keine menschliche Prüfung vortäuschen | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** Implementierungsauftrag zu Issue #71. Die Hallendatenbank wird um 30 reale Sporthallen in Schleswig-Holstein mit Name, Stadt, PLZ, Adresse und Quelle erweitert; die Verteilung darf begründet angepasst werden. Zum Auftrag gehören:

- Quellenverzeichnis unter `docs/`;
- sichere, wiederholbare Aktualisierung bestehender Datenbanken ohne Verlust von Daten oder Buchungen;
- Anzeige von PLZ und Adresse sowie ein Hinweis auf das Studienprojekt;
- neue Tests, vollständige QS, Browserprüfungen und Dokumentation;
- Commit und Push.

Ausdrücklich ausgeschlossen: Pull Request, Merge und Schließen des Issues; PLZ- oder Umkreissuche, Karten und externe Schnittstellen.

**Transparenzhinweise zu #71:**

- **Herkunft:** Die Erweiterung ist eine nachträgliche, vom Projektverantwortlichen freigegebene Verbesserung. Sie stammt nicht aus den Interviews und nicht aus einer Vorgabe der Lehrveranstaltung.
- **Quellenprüfung:** Claude Code hat die Hallendaten automatisiert recherchiert und mit den Quellen abgeglichen; eine menschliche Prüfung der Quellen hat nicht stattgefunden. Verworfene Kandidaten und die Gründe für die geänderte Verteilung stehen im Quellenverzeichnis.
- **Port der Vorführung:** Port 5000 war durch einen anderen, lokal gestarteten Server belegt. Dieser wurde nicht beendet; der Start zur Prüfung lief auf Port 5001.
- **Skriptfehler:** Beim Erstellen von Hilfsskripten im Scratchpad wurden Escape-Sequenzen durch die Shell verändert. Die Skripte wurden korrigiert; im Repository ist davon nichts betroffen.
- **Nachtrag 07.12.2026:** Die Entscheidungen des Projektverantwortlichen zu R71-01 (Verteilung akzeptiert) und R71-06 (für das Webdesign-Issue vorgemerkt) hat Claude Code im Reviewprotokoll #71 (Abschnitt 2a), im Quellenverzeichnis und in AT-06 dokumentiert; keine funktionale Änderung. Prompt sinngemäß: Entscheidungen nachvollziehbar dokumentieren, Diff prüfen, Dokumentation committen und pushen.
- **Ergebnisse:** Alle stammen aus tatsächlichen Läufen. Ausstehend sind die persönliche Testausführung, die menschliche Quellcodeprüfung, die menschliche Ausführung von AT-06 mit der Quellenstichprobe und der GitHub-Actions-Lauf nach dem Push.

### Nachträgliche Erweiterung – Postleitzahlsuche (#73)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | Git-Vorbereitung: Merge von PR #72 geprüft (`bf08a0e`), `pull --ff-only` auf `main`, Branch `plz-suche` | Claude Code (Opus) | Arbeitsstand prüfen und Branch für #73 anlegen | Vorgabe des Projektverantwortlichen; keine Dateiänderung |
| 07.12.2026 | `04-1-epics-user-stories.md` (REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7), `04-2-use-cases.md` (UC-09) | Claude Code (Opus): Formulierung nach den Vorgaben im Auftrag | REQ-02 um eindeutig identifizierbare, prüfbare Unteranforderungen erweitern; als nachträgliche, freigegebene Erweiterung kennzeichnen; bestehende IDs beibehalten | Prüfung durch den Projektverantwortlichen ausstehend |
| 07.12.2026 | `fehler.py`, `repositories/schnittstellen.py`, `repositories/sqlite_repository.py`, `services/hallen_service.py`, `routes.py`, `templates/start.html` | Claude Code (Opus): Implementierung nach dem Auftrag | Genau fünf Ziffern als Zeichenkette, exakte Suche, UND mit Stadtfilter, serverseitige Prüfung ohne HTTP 500, feste Hinweise, Schichten nach ADR-01, parametrisiertes SQL, keine Migration | Menschliche Quellcodeprüfung ausstehend |
| 07.12.2026 | `tests/unit/test_plz_suche_service.py` (TC-146 bis TC-153), `tests/integration/test_plz_suche_routen.py` (TC-154 bis TC-171); Signatur der Testattrappen in drei Unit-Testmodulen | Claude Code (Opus): Testentwurf und Implementierung; Ruff (Projekt und erweitert) ohne Befunde; pytest 297 passed, 465/465 Anweisungen, 64/64 Zweige, BuchungService aus Unit-Tests 10/10; Wirksamkeitsproben M34 bis M49 | Unit- und Integrationstests für alle im Auftrag genannten Fälle; synthetische Daten für führende Nullen; Tests nicht abschwächen | Ergebnisse aus tatsächlichen Läufen; persönliche Testausführung ausstehend |
| 07.12.2026 | AT-07 automatisiert; AT-04, AT-05 und AT-06 als Regression; Start mit `flask run` auf Port 5001 mit drei Screenshots | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll; AT-07 10/10, AT-04 13/13, AT-05 13/13, AT-06 8/8; echte Anwendung 3/3 | Browserprüfung der Suche mit gültiger PLZ, ohne Treffer, mit ungültiger Eingabe, mit Stadt und Zurücksetzen; danach Zeitfenster, Buchen, Stornieren | Kein Ersatz für die menschliche Ausführung |
| 07.12.2026 | `reviewprotokoll-73.md`, `testfaelle.md`, `akzeptanztests.md`, `docs/testing/README.md`, Entwurf, Traceability, `docs/requirements/README.md`, README, CHANGELOG, `src/README.md`, `tests/README.md`, diese Datei | Claude Code (Opus): zwei KI-Review-Durchgänge nach Checkliste A–J (R73-01 bis R73-10) und Dokumentation | Erweiterung als nachträgliche, freigegebene Verbesserung dokumentieren; keine menschliche Prüfung vortäuschen | Menschliche Prüfung ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026):** Implementierungsauftrag zu Issue #73. Die Hallenübersicht erhält eine Suche nach exakter fünfstelliger Postleitzahl, kombinierbar mit dem Stadtfilter. Zum Auftrag gehören:

- Erweiterung von REQ-02 um prüfbare Unteranforderungen und Akzeptanzkriterien;
- feste Prüf- und Meldungsregeln, serverseitige Validierung ohne HTTP 500;
- Zurücksetzen beider Filter, Anzeige aktiver Filter, smartphonegerechte Eingabe;
- Schichtenarchitektur, parametrisiertes SQL, keine Migration, keine neuen Bibliotheken;
- neue Unit- und Integrationstests ab TC-146, AT-07, Regression von AT-04 bis AT-06, Mutationsprüfungen, zwei KI-Reviews;
- Dokumentation, Commit und Push.

Ausdrücklich ausgeschlossen: Pull Request, Merge und Schließen des Issues; Umkreissuche, GPS, Karten, externe Schnittstellen, bundesweite Suche, weitere Hallen und Gestaltung.

**Transparenzhinweise zu #73:**

- **Herkunft:** Die Erweiterung ist eine nachträgliche, vom Projektverantwortlichen freigegebene Verbesserung. Sie stammt nicht aus den Interviews und nicht aus einer Vorgabe der Lehrveranstaltung.
- **Datum:** In einigen Modulköpfen stand zunächst irrtümlich der 08.12.2026; vor dem Commit wurde das auf das tatsächliche Datum 07.12.2026 korrigiert.
- **Regressionslauf:** Im ersten Durchgang teilten sich AT-04 bis AT-06 wegen eines Fehlers in der Shell-Ersetzung des Aufrufs eine Datenbank; AT-05 und AT-06 zeigten deshalb Abweichungen. Mit getrennten neuen Datenbanken liefen alle wie erwartet (Reviewprotokoll #73, Abschnitt 3).
- **Port der Vorführung:** Die echte Anwendung lief auf Port 5001; Port 5000 blieb unberührt, ein dort laufender Server des Nutzers wurde nicht beendet.
- **Ergebnisse:** Alle stammen aus tatsächlichen Läufen. Ausstehend sind die persönliche Testausführung, die menschliche Quellcodeprüfung, die menschliche Ausführung von AT-07 (einschließlich Smartphone) und der GitHub-Actions-Lauf nach dem Push.
- **Abschlusskorrekturen 07.12.2026:** Claude Code (Opus) hat nach dem Auftrag „Abschlusskorrekturen – Issue #73“ das Use-Case-Diagramm aktualisiert. Ein Hilfsskript im Scratchpad las das im SVG eingebettete draw.io-Modell, ergänzte UC-09 mit Assoziation und «extend» nach 04-2 und erzeugte daraus `use-cases.drawio` und das SVG; das gerenderte Bild wurde geprüft. Außerdem untersuchte Claude Code die Mutation M42 mit den Gegenproben M50 und M42+M50 und dokumentierte die Entscheidungen des Projektverantwortlichen zu R73-03 bis R73-08 im Reviewprotokoll #73 (Abschnitt 2a). Prompt sinngemäß: Diagramm mit bearbeitbarer Quelle aktualisieren, keine Beziehungen erfinden; M42 untersuchen, keine künstlichen Tests; Reviewentscheidungen dokumentieren. Code und Tests unverändert. Die Kontrolle in draw.io selbst und alle menschlichen Prüfungen stehen aus.
### Gestaltung – professionelles und responsives Webdesign (#75)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 07.12.2026 | `static/css/hallenbuchung.css`, `static/img/*.svg`, `templates/_symbole.html`, `templates/nicht_gefunden.html`, Überarbeitung aller Templates, `routes.py` (Du-Meldungen, `_anzahl_reale_hallen`, 404-Handler) | Claude Code (Opus): Gestaltung und Implementierung nach dem Auftrag | Professionelles, responsives Erscheinungsbild ohne Frameworks, CDN, Webfonts oder fremde Bilder; Du-Ansprache; deutsche 404-Seite; Funktionen, Formulare, CSRF und Berechtigungen unverändert | ausstehend |
| 07.–09.12.2026 | `tests/integration/test_webdesign.py` (TC-172 bis TC-185); Selektoren und Wortlaute in sechs Integrationstestdateien | Claude Code (Opus): Testentwurf und Implementierung; Ruff (Projekt und erweitert) ohne Befunde; pytest 316 passed, 470/470 Anweisungen, 64/64 Zweige; NFR-05 10/10; Mutationen M51 bis M64 alle erkannt | Orakel aus Auftrag und Gestaltungskonzept, Bestandstests nicht abschwächen | ausstehend |
| 07.–09.12.2026 | AT-08 automatisiert, Regression AT-01 bis AT-07, Bildschirmfotos bei sieben Breiten | Claude Code (Opus): Headless Chrome 158 über das DevTools-Protokoll, Port 5070; AT-08 18/18 | Sichtprüfung aller Seiten bei 320 bis 1920 px, optische Mängel beheben | Sichtprüfung durch Menschen und auf echten Geräten ausstehend |
| 09.12.2026 | `gestaltungskonzept.md`, `reviewprotokoll-75.md`, Anforderungen (Änderungsvermerk R30-12), Entwurf, Traceability, Testfälle, Akzeptanztests, READMEs, CHANGELOG, Statusvermerke in Reviewprotokoll #30 und #71, diese Datei | Claude Code (Opus): zwei KI-Review-Durchgänge (R75-01 bis R75-08), Sicherheitsprüfung, Dokumentation | Fortsetzung von #75: offene Aufgaben abschließen, nichts verwerfen, Commit und Push ohne PR | ausstehend |

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 07.12.2026, fortgesetzt am 09.12.2026):** Implementierungsauftrag zu Issue #75. HallenBuchung soll wie ein professionelles, vertrauenswürdiges Buchungsportal aussehen und auf Smartphone, Tablet und Desktop gut bedienbar sein. Zum Auftrag gehören:

- vorgegebene Markenfarben und eigenes Logo;
- Du-Ansprache und deutsche 404-Seite (R30-12, R30-13), schmale Bildschirme (R71-06);
- keine Frameworks, kein CDN, keine bezahlten Schriften oder Bilder;
- Schema, Hallendaten, Buchungslogik, Berechtigungen und CSRF unverändert;
- Tests, AT-08, Regression, zwei KI-Reviews, Dokumentation, Commit und Push.

Ausdrücklich ausgeschlossen: Pull Request, Merge, Schließen des Issues und Änderungen auf `main`.

**Transparenzhinweise zu #75:**

- **Herkunft:** Das Gestaltungskonzept ist eine Projektentscheidung des Projektverantwortlichen, keine Interview- oder Lehrveranstaltungsvorgabe.
- **Fortsetzung:** Die Arbeit lief über zwei Sitzungen. In der zweiten wurde der vorhandene Arbeitsstand weitergeführt, ohne Reset und ohne Verwerfen von Änderungen.
- **Sichtprüfung:** Die optische Bewertung der Bildschirmfotos (R75-01, R75-02) stammt von Claude Code, nicht von einem Menschen. Echte Geräte wurden nicht verwendet.
- **Barrierearmut:** Umgesetzt sind einzelne Maßnahmen; eine vollständige Barrierefreiheitsprüfung wurde nicht durchgeführt.
- **AT-02/AT-03:** Die Abweichungen (1/8, 9/10) sind vorbestehend und mit den Originalskripten auf `main` identisch; sie wurden nicht verdeckt.
- **Port:** Prüfungen liefen auf Port 5070; ein Server des Nutzers auf Port 5000 wurde nicht beendet.
- **Skriptfehler:** Beim Erstellen von Hilfsskripten im Scratchpad veränderte die Shell erneut Backslashes in regulären Ausdrücken. Das wurde vor jedem Testlauf korrigiert und im Diff geprüft.
- **Ergebnisse:** Alle stammen aus tatsächlichen Läufen. Ausstehend sind die persönliche Testausführung, die menschliche Quellcodeprüfung, die menschliche Ausführung von AT-08 (einschließlich Smartphone, Tablet und Tastatur) und der GitHub-Actions-Lauf nach dem Push.

#### Abschlusskorrektur zu #75 (09.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `schema.sql`, `repositories/datenbank.py` (`DEMO_HALLEN`, `_entferne_demo_hallen`), `tests/integration/demo_hallen.py`, `tests/integration/test_demo_hallen_entfernt.py` (TC-186 bis TC-193), angepasste Fixtures und Orakel in acht Integrationstestdateien | Claude Code (Opus): Implementierung, Tests, Mutationen M65 bis M71; Ruff ohne Befunde; pytest 328 passed, 474/474 Anweisungen, 64/64 Zweige; NFR-05 10/10 | Demo-Hallen aus den Startdaten entfernen, ohne vorhandene Buchungen unkontrolliert zu löschen; keine unnötige Schemaänderung; Konflikte melden | Menschliche Quellcodeprüfung ausstehend |
| 09.12.2026 | Skripte der automatisierten Akzeptanztests (Scratchpad), `akzeptanztests.md` | Claude Code (Opus): Ursachenanalyse AT-02/AT-03, Anpassung veralteter Orakel, Abschlussläufe AT-01 bis AT-08 (alle ohne Abweichung), 68 Bildschirmfotos | Ursachen trennen (veraltetes Orakel oder echter Fehler), keine Schritte streichen oder abschwächen | Menschliche Ausführung der Akzeptanztests ausstehend |
| 09.12.2026 | Anforderungen (Änderungsvermerk), Entwurf §5.2, Gestaltungskonzept (G-7, G-8), Traceability, Testfälle 3.11, Reviewprotokoll #75 Abschnitt 8, Reviewprotokoll #30 (Status R30-14), READMEs, CHANGELOG, Quellenverzeichnis, diese Datei | Claude Code (Opus): dritter KI-Reviewdurchgang (R75-09 bis R75-12) und Dokumentation | Entfernen als spätere, freigegebene Projektentscheidung dokumentieren; historische Stände nicht verfälschen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zur Abschlusskorrektur (#75):**
- **Konflikt gemeldet:** Eine Demo-Halle mit Buchungen in einer bestehenden Datenbank bleibt erhalten und bis zum Start ohne Buchungen buchbar (R75-09). Das wurde nicht eigenmächtig über eine neue Fachregel oder Schemaänderung gelöst.
- **Orakel:** AT-02 und AT-03 wichen wegen veralteter Erwartungen ab. Es gab keinen Fehler der Anwendung. Die Begründung je Schritt steht in `akzeptanztests.md`. Historische Läufe und Testtabellen wurden nicht rückwirkend geändert.
- **Port:** Prüfungen liefen auf den Ports 5058, 5059 und 5070. Ein Server des Nutzers auf Port 5000 wurde nicht beendet.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht. Alle bisher ausstehenden menschlichen Prüfungen bleiben offen.

#### Letzte Abschlusskorrekturen zu #75 (09.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `models.py`, `services/hallen_service.py`, `services/buchung_service.py`, `routes.py`, `repositories/datenbank.py`, `templates/base.html`, `templates/meine_buchungen.html` | Claude Code (Opus): minimale Fachregel für ehemalige Demo-Hallen (R75-09), einheitlicher Hinweis (R75-11) | Ehemalige Demo-Hallen nicht mehr anzeigen und nicht neu buchbar machen, bestehende Buchungen erhalten, anzeigen und stornierbar lassen; einfachste wartbare Lösung ohne Schemaänderung und neue Abhängigkeit | Menschliche Quellcodeprüfung ausstehend |
| 09.12.2026 | Unit-Tests TC-194 bis TC-197, Integrationstests TC-198 bis TC-203, Testhallen in `tests/integration/demo_hallen.py`, angepasste Fixtures und Orakel | Claude Code (Opus): Tests, Mutationen M72 bis M82 (11/11 erkannt); Ruff ohne Befunde; pytest 354 passed, 485/485 Anweisungen, 66/66 Zweige; NFR-05 10/10 | Gezielte Tests für Altbestand, Ausschluss, Ablehnung, Anzeige, Stornieren, reale Hallen, Kennzahlen und Hinweis; keine Testanforderungen abschwächen | Persönliche Testausführung ausstehend |
| 09.12.2026 | Skripte der automatisierten Akzeptanztests (Scratchpad), `akzeptanztests.md` | Claude Code (Opus): Hinweis-Orakel von AT-06 und AT-08 angepasst, Abschlussläufe AT-01 bis AT-08 und Browserlauf mit Altbestand | Getrennte Datenbanken je Lauf | Menschliche Ausführung ausstehend |
| 09.12.2026 | Anforderungen (Änderungsvermerke), Entwurf, Gestaltungskonzept, Traceability, Testfälle 3.12, Akzeptanztests, Reviewprotokoll #75 Abschnitt 9, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): vierter KI-Reviewdurchgang und Dokumentation | Entscheidungen zu R75-09 bis R75-11 dokumentieren; keine menschlichen Prüfungen vortäuschen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu den letzten Abschlusskorrekturen (#75):**
- **Bestandstests:** Einige Tests nutzten die exakten Demo-Hallen als buchbare Testhallen und scheiterten nach der neuen Regel erwartungsgemäß. Sie verwenden jetzt gleichartige Testhallen mit anderem Namen; die Testziele und Orakel bleiben erhalten (R75-13).
- **Skriptfehler:** Shell und Editor wandelten Escape-Sequenzen (`\u2013`) erneut in das Zeichen selbst um. Die Sequenzen wurden deshalb per Python-Skript geschrieben und mit Ruff geprüft.
- **Browserlauf:** Bei einem Lauf von AT-02 überschritt nur das Beenden des Headless-Chrome nach allen 8 erfüllten Schritten die Wartezeit. Der Lauf wurde wiederholt; beide Ausgaben liegen im Scratchpad.
- **Unterbrechung:** Die Sitzung wurde durch das Nutzungslimit unterbrochen und mit dem Auftrag „Fortsetzung der letzten Abschlusskorrekturen“ weitergeführt. Der vorhandene Arbeitsstand blieb erhalten; der dort präzisierte Hinweistext wurde nachgezogen, und betroffene Prüfungen liefen erneut.
- **Port:** Prüfungen liefen auf Port 5070; ein Server des Nutzers auf Port 5000 wurde nicht beendet.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Unit-Tests abschließend prüfen (#34, 09.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `tests/unit/test_anmeldung_service.py` (TC-204) | Claude Code (Opus): Bestandsaufnahme der Unit-Tests, Mutationsprobe U01 bis U26, Ergänzung eines fachlich begründeten Tests | Unit-Tests auf Vollständigkeit prüfen; nur begründete Lücken schließen, keine künstlichen Tests | Menschliche Prüfung ausstehend |
| 09.12.2026 | `reviewprotokoll-34.md`, Testfälle 3.13, Traceability, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): KI-Review der Unit-Tests und Dokumentation | Unit-Tests getrennt von der Gesamtsuite dokumentieren; #35 bis #39 nicht vorwegnehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #34:**
- **Issue-Text:** Der Text von Issue #34 war zunächst nicht abrufbar (privates Repository, kein `gh`). Grundlage war der Arbeitsauftrag. Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich im Reviewprotokoll #34, Abschnitt 6a, dokumentiert.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Integrationstests abschließend prüfen (#35, 10.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `tests/integration/test_sqlite_repository.py` (TC-205, TC-206), `tests/integration/test_anmeldung_routen.py` (TC-207, TC-208) | Claude Code (Opus): Bestandsaufnahme der Integrationstests, Mutationsprobe I01 bis I21 und I37 bis I39, Ergänzung fachlich begründeter Tests | Integrationstests auf Vollständigkeit prüfen; nur begründete Lücken schließen; nach der Anweisung „Beschleunigung und Abschluss“ höchstens drei zusätzliche, gezielte Mutationen | Menschliche Prüfung ausstehend |
| 10.12.2026 | `tests/integration/test_sqlite_repository.py` (TC-209), `reviewprotokoll-35.md`, Testfälle 3.14 | Claude Code (Opus): Abschlusskorrektur R35-05 und Eintrag der Reviewentscheidungen des Projektverantwortlichen | Integrationstest für die zugesicherte zeitliche Reihenfolge ergänzen; keine weiteren Mutationstests | Menschliche Prüfung ausstehend |
| 10.12.2026 | `reviewprotokoll-35.md`, Testfälle 3.14, Traceability, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): KI-Review der Integrationstests und Dokumentation | Begrenzte Mutationsprüfung nachvollziehbar dokumentieren; #36 bis #39 nicht vorwegnehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #35:**
- **Issue-Text:** Der Text von Issue #35 war zunächst nicht abrufbar (privates Repository, kein `gh`). Grundlage war der Arbeitsauftrag. Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich im Reviewprotokoll #35, Abschnitt 6a, dokumentiert (R35-08).
- **Mutationsprobe:** Bewusst begrenzt; I22 bis I36 wurden auf Anweisung abgebrochen bzw. nicht ausgeführt, I12 und I17 nach den neuen Tests nicht erneut ausgeführt.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Akzeptanztests abschließend durchführen (#36, 10.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `tests/akzeptanz/` | Claude Code (Opus): Übernahme der Browser-Skripte aus dem temporären Arbeitsordner, Ruff-Korrekturen, Modulköpfe; automatisierte Läufe AT-01 bis AT-08 und Altbestand | Vorhandene Skripte wiederverwenden, Orakel nicht abschwächen, reproduzierbare Nachweise sichern | Menschliche Prüfung ausstehend |
| 10.12.2026 | `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, `akzeptanztests.md`, Traceability, READMEs, CHANGELOG, Testfälle, diese Datei | Claude Code (Opus): Anleitung für die menschlichen Akzeptanztests, KI-Review der Abdeckung, Dokumentation | Kompakte Anleitung mit zusammenhängendem Ablauf; keine menschlichen Prüfungen simulieren | Menschliche Prüfung ausstehend |
| 10.12.2026 | `akzeptanztests.md`, `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, Traceability, Testfälle, diese Datei | Claude Code (Opus): Übertragung der vom Projektverantwortlichen berichteten menschlichen Akzeptanzergebnisse in die Dokumentation; ChatGPT: Bestätigung einzelner Ergebnisse anhand von Bildschirmfotos des Projektverantwortlichen | Nur tatsächlich ausgeführte Einzelprüfungen als bestanden eintragen; nicht ausgeführte und ausdrücklich nicht geprüfte Teile offen lassen | Ergebnisse stammen aus der eigenen Ausführung des Projektverantwortlichen |
| 10.12.2026 | `akzeptanztests.md`, `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, Traceability, Testfälle, diese Datei | Claude Code (Opus): Übertragung der nachträglichen persönlichen Bestätigung des Projektverantwortlichen für die übrigen Browserschritte | Bestätigte Schritte als bestanden „ohne Einzelbericht“ kennzeichnen; keine Einzelbeobachtungen oder Messwerte erfinden; nicht bestätigte Sonderprüfungen offen lassen | Bestätigung stammt vom Projektverantwortlichen |

**Transparenzhinweise zu #36:**
- **Issue-Text:** Der Text von Issue #36 war zunächst nicht abrufbar (privates Repository, kein `gh`). Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich mit allen Must-Anforderungen im Reviewprotokoll #36, Abschnitt 1a, dokumentiert (R36-05). Die Bewertung der erweiterten Ruff-Befunde (R36-02), die Korrekturen an den Browser-Skripten und der Nachtrag der 98 Docstrings (ausführbarer Code per Syntaxbaumvergleich unverändert) stammen ebenfalls von Claude Code (Abschnitt 6a).
- **Akzeptanztests:** Bis zum Nachtrag unten stammten alle Ergebnisse aus automatisierten Browserläufen von Claude Code.
- **Menschliche Akzeptanzprüfung (Nachtrag 10.12.2026):** Der Projektverantwortliche hat Teile von AT-01 bis AT-08 und den Altbestand selbst im Browser (Chrome) ausgeführt. Einen Teil der Ergebnisse hat er mit Bildschirmfotos ChatGPT zur Bestätigung vorgelegt. Claude Code hat nur seine Angaben übertragen und keine eigene menschliche Prüfung behauptet. Danach hat er bestätigt, auch die übrigen browserbezogenen Prüfungen persönlich und erfolgreich durchgeführt zu haben, ohne jeden Einzelschritt zu berichten. Diese Schritte sind als bestanden „ohne Einzelbericht“ eingetragen, ohne erfundene Einzelbeobachtungen.
- **Ausdrücklich nicht menschlich geprüft:** echte gleichzeitige HTTP-Anfragen, manipulierte bzw. direkte HTTP-Anfragen, Datenbankprüfungen, echtes Smartphone oder Tablet, Screenreader, gesonderte Tastatur-, Graustufen- und Zoomprüfung, Start ohne SECRET_KEY. Auch ein menschliches Quellcode-Review hat nicht stattgefunden.

### Testabdeckung messen und dokumentieren (#37, 10.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `reviewprotokoll-37.md`, Testfälle Abschnitt 4, Traceability, Testing-README, CHANGELOG, diese Datei | Claude Code (Opus): Coverage-Gesamtlauf, getrennte NFR-05-Messung mit Unit-Tests, Ruff, Prüfung von Messumfang und Ausschlüssen, Bewertung und Dokumentation | Testabdeckung mit der vorhandenen Konfiguration reproduzierbar messen, Anweisungs- und Zweigüberdeckung trennen, NFR-05 nicht aus der Gesamtüberdeckung ableiten, keine künstliche Erhöhung | Menschliche Prüfung ausstehend |
| 10.12.2026 | `tests/qualitaet/pruefe_nfr05.py`, `.github/workflows/ci.yml`, `reviewprotokoll-37.md` (Abschnitt 9), Traceability, CHANGELOG, `tests/README.md`, diese Datei | Claude Code (Opus): Prüfskript und CI-Schritt für NFR-05, gezielte Prüfung mit gültigen, unzureichenden und fehlenden Messdaten, Nachtrag des Folienabgleichs. ChatGPT: Einsicht der Originalfolien `06-2-blackbox-whitebox.pdf` und Abgleich mit der Bewertung | NFR-05 in CI nur aus Unit-Tests und nur über die Zweigüberdeckung prüfen, ungültige Messdaten nie als Erfolg werten; Folienabgleich transparent übernehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #37:**
- **Issue-Text:** Der Text von Issue #37 war nicht abrufbar (privates Repository, kein `gh`); Grundlage war der Arbeitsauftrag (R37-01).
- **Vorlesungsunterlagen:** Die Folien zu Kapitel 6 lagen Claude Code nicht vor; die Erstbewertung stützt sich auf `CLAUDE.md`, QS-05 und allgemeine Definitionen. Den Abgleich mit `06-2-blackbox-whitebox.pdf` hat ChatGPT anhand der Originalfolien erstellt; Claude Code hat ihn nur nach der Übermittlung durch den Projektverantwortlichen nachgetragen (R37-02).
- **Messwerte:** Alle Werte stammen aus den tatsächlich ausgeführten Läufen; keine Mutationstests, keine neuen Tests, keine Wiederholung der Browser-Akzeptanztests.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Testbericht erstellen und Testkonzept überprüfen (#38, 10.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `testkonzept.md`, `testbericht.md`, `reviewprotokoll-38.md`, Hinweis in `testfaelle.md` Abschnitt 6, Testing-README, Traceability, CHANGELOG, diese Datei | Claude Code (Opus): Prüfung des Testvorgehens (R34-07), Testkonzept und Testbericht aus den vorhandenen Nachweisen, Konsistenz- und Verweisprüfung | Testkonzept vervollständigen, geplant und durchgeführt trennen; Testbericht nur mit nachgewiesenen Ergebnissen; keine Fehlerfreiheit versprechen; keine Prüfungen erfinden | Menschliche Prüfung ausstehend |
| 10.12.2026 | Nachträge in `reviewprotokoll-25-31.md` (D-08, S-21) und `reviewprotokoll-26.md` (R26-05), `testbericht.md`, `reviewprotokoll-38.md`, Traceability, diese Datei | Claude Code (Opus): Bewertung offener Befunde und Konsistenzkorrekturen des Testberichts | D-08 und S-21 gegen Tests, Coding-Standard, Architektur und Entwurf bewerten; R26-05 nach Sicherheit und Darstellung trennen; historische Ergebnisse erhalten | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #38:**
- **Issue-Text:** Der Text von Issue #38 war nicht abrufbar; Grundlage war der Arbeitsauftrag (R38-02). Den CI-Status konnte Claude Code nicht einsehen (R38-01).
- **Vorlesungsunterlagen:** Den Bezug auf `06-2-blackbox-whitebox.pdf` (Folien 5–15, 29–33, 35–38, 40–51) hat ChatGPT anhand der Originalfolien hergestellt; Claude Code hat die Folien nicht gelesen und nur die Angaben des Projektverantwortlichen übernommen.
- **Messwerte:** Keine Tests erneut ausgeführt; alle Zahlen stammen aus den Protokollen zu #34 bis #37.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Release v0.9 vorbereiten (#39, 11.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 11.12.2026 | `docs/release-notes-v0.9.md`, `reviewprotokoll-39.md`, CHANGELOG (Abschnitt v0.9), README (Projektstand, CI-Beschreibung, Releasetabelle, Links), Testing-README, diese Datei | Claude Code (Opus): Prüfung der Release-Bereitschaft aus vorhandenen Nachweisen, Release Notes, Einordnung offener Befunde, Veröffentlichungsschritte | Release v0.9 vorbereiten; Ergebnisse als historisch kennzeichnen; Blocker und Einschränkungen trennen; kein Tag und kein GitHub-Release | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #39:**
- **Issue-Text:** Der Text von Issue #39 war nicht abrufbar; Grundlage war der Arbeitsauftrag (R39-01). Den CI-Status konnte Claude Code nicht einsehen (R38-01).
- **Messwerte:** Keine Tests, Mutationstests oder Browserläufe erneut ausgeführt; der Anwendungscode ist seit `46d2ec4` unverändert.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Traceability-Matrix vervollständigen (#40, 13.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 13.12.2026 | `docs/traceability.md` (Abschnitt 7, Anhang A, Statuskorrekturen), `reviewprotokoll-40.md`, Testing-README, CHANGELOG, diese Datei | Claude Code (Opus): Bestandsaufnahme, Zuordnung von Anforderungen zu Architektur, Entwurf, Code und Tests; temporäre Prüfskripte für TC-IDs, Code-Bezeichner und Links; Anhang A automatisch erzeugt | Matrix vervollständigen, bidirektional prüfen, keine Zuordnungen erfinden, Lücken offen kennzeichnen, automatisierte und menschliche Prüfung trennen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `architektur.md` (Abschnitt 4, Änderungsvermerk), `traceability.md` (7.4), `reviewprotokoll-40.md` (R40-04, Abschnitt 13), CHANGELOG, diese Datei | Claude Code (Opus): UC-09 im Anforderungsbezug der vorhandenen Komponenten ergänzt, Nachweis im Code | UC-09 in der Architektur dokumentieren; nur vorhandene Komponenten; keine Architekturänderung; R40-06 offen lassen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `entwurf.md` (drei Bezugsangaben, Änderungsvermerk), `reviewprotokoll-40.md` (R40-10, Abschnitt 14), CHANGELOG, diese Datei | Claude Code (Opus): Prüfung des Bedeutungsumfangs der drei Stellen und Nachtrag von UC-09 | R40-10 beheben; keine Entwurfsinhalte ändern; abweichende Stellen nicht blind anpassen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `04-1` (§4), `05-nfr` (§5), `04-2` (UC-09), `01-einleitung`, `traceability.md`, `testbericht.md`, `testkonzept.md`, `reviewprotokoll-40.md` (R40-06, Abschnitt 15), CHANGELOG, diese Datei | Claude Code (Opus): MoSCoW-Analyse als Entscheidungsvorlage; nach den Entscheidungen D1 bis D6 des Projektverantwortlichen Prüfung der NFR-Prioritäten gegen die Anforderungstexte und konsistente Dokumentation | R40-06 analysieren, Vorschlag ohne Änderungen; danach Entscheidungen umsetzen, keine IDs und Formulierungen ändern, Vererbungsregel präzisieren | Prioritäten vom Projektverantwortlichen entschieden; Prüfung der Dokumentation ausstehend |
| 14.12.2026 | `04-1` (Trennzeile der Querverweistabelle), `reviewprotokoll-40.md` (R40-11, R40-12, Abschnitt 16), CHANGELOG, diese Datei | Claude Code (Opus): Formatkorrektur und Markdown-Prüfung aller versionierten Markdown-Dateien | R40-11 beheben, nur die Trennzeile ändern, weitere offene Format- und Dokumentationsbefunde prüfen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #40:**
- **Issue-Text:** Der Text von Issue #40 und seine Kommentare waren nicht abrufbar (R40-01).
- **Projektaufgabe P1:** Claude Code hat P1 nicht eingesehen; die Angabe zu S. 2 (Priorisierung und Begründung je Anforderung, MoSCoW als Beispiel) stammt vom Projektverantwortlichen.
- **Prüfskripte:** Die Skripte liefen nur temporär im Scratchpad und sind nicht Teil des Repositorys; ihr Vorgehen steht im Reviewprotokoll #40, Abschnitt 3.
- **Messwerte:** Keine Tests ausgeführt; alle Ergebnisse stammen aus den Protokollen zu #34 bis #37.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### KI-Nutzung abschließend überprüfen (#41, 14.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 14.12.2026 | Bestandsaufnahme ohne Dateiänderungen | Claude Code (Opus 5.5): Prüfung dieses Protokolls, des Promptprotokolls, der KI-Vermerke aller Markdown-Dateien, von README und CHANGELOG sowie der Commit-Historie (Autoren, Co-Author-Zeilen, Historie dieser Datei) | Vorhandene und fehlende Angaben ermitteln, offene Fragen vorlegen, noch nichts ändern (P-24) | Bericht vom Projektverantwortlichen geprüft; Entscheidungen und Klarstellungen zu zehn Fragen am 14.12.2026 |
| 14.12.2026 | diese Datei (Kopf, Rollen, Lesart, Arbeitsmodi, Statusnachtrag, weitere ChatGPT-Nutzung, Abgleich mit den Vorgaben, Nachträge, Gliederung), `docs/ki/prompts.md` (P-02 bis P-24), README, CHANGELOG, `src/README.md`, `tests/README.md` | Claude Code (Opus 5.5): Dokumentation; Auswertung des lokalen Sitzungsprotokolls (Auszüge der Originalaufträge, Berechtigungsmodi, begonnene Quellcodeprüfung); temporäre Prüfskripte für Links, Anker und Tabellen | Dokumentation nach den Entscheidungen vervollständigen; Original und Rekonstruktion trennen; fehlende Nachweise als fehlend kennzeichnen; keine menschlichen Prüfungen erfinden | Inhaltliche Angaben zu CLAUDE.md, `75d448c`, CI-Kontrolle und ChatGPT-Nutzung vom Projektverantwortlichen; Prüfung der überarbeiteten Dokumentation ausstehend |

**Transparenzhinweise zu #41:**

- **Issue-Text:** Den Originaltext von #41 hat der Projektverantwortliche im Auftrag mitgegeben (P-24). Kommentare zum Issue konnte Claude Code nicht lesen.
- **Sitzungsprotokoll:** Arbeitsmodi, Uhrzeiten und Prompt-Auszüge stammen aus dem lokalen Sitzungsprotokoll von Claude Code. Es reicht vom 04.12.2026 bis heute und liegt nicht im Repository. Für ChatGPT gibt es keine vergleichbare Quelle; dort stützt sich die Dokumentation auf die Angaben des Projektverantwortlichen.
- **Befunde aus dem Sitzungsprotokoll:**
  - Der Planmodus wurde nicht nur für #26, sondern auch am 04. bis 06.12.2026 für #25/#31 genutzt.
  - Die am 06.12.2026 begonnene menschliche Quellcodeprüfung (Urteil zu A1) war bisher nicht dokumentiert. Sie ist jetzt im Statusnachtrag eingeordnet und gilt nicht als vollständiges Review.
- **Wiederhergestellte Einträge:** Die Einträge vom 28.11. bis 30.11.2026 stammen unverändert aus Commit `70a7b50`.
- **Unverändert:** Historische Einträge, Retrospektiven, Anwendungscode und Tests. Tests liefen nicht, weil nur Dokumentation geändert wurde.
- **Abgrenzung:** Die Korrektur R40-12 (#44) liegt auf dem eigenen Branch `qualitaetskontrolle-44` und ist hier nicht enthalten.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### Reflexion schreiben (#42, 14.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 14.12.2026 | Analyse ohne Dateiänderungen | Claude Code (Opus 5.5): Analyse der Projekthistorie aus Dokumentation und Commits; belegter Verlauf, dokumentierte Schwierigkeiten, Verbesserungsvorschläge, Gliederung, Fragen an den Projektverantwortlichen und ein Entwurf mit markierten Lücken für persönliche Einschätzungen | Projektverlauf aus belegbaren Quellen ermitteln; nur Analyse, keine Datei, kein Commit | Analyse vom Projektverantwortlichen gelesen; die Reflexion hat er danach selbst ausgearbeitet |
| vor dem 14.12.2026, genaues Datum nicht dokumentiert | `docs/reflexion.md` | ChatGPT: gezielte Fragen, Strukturierung und Formulierung des ersten vollständigen Entwurfs | nicht erhalten | Persönliche Erfahrungen, Bewertungen und Schlussfolgerungen stammen vom Projektverantwortlichen |
| 14.12.2026 | `docs/reflexion.md` | Claude Code (Opus 5.5): Abgleich der Reflexion mit der Repository-Dokumentation; Korrektur der Anzahl der Demo-Hallen von zwei auf drei; Formatierung (Zeilenende); Qualitätsprüfung; Commit `9b1648e` und Push | Reflexion prüfen, inhaltliche Aussagen nicht verändern, keine Erfahrungen erfinden | Hinweise des Berichts vom Projektverantwortlichen ausgewertet |
| 14.12.2026 | `docs/reflexion.md` (Ergänzung zu `75d448c`, KI-Hinweis), diese Datei, CHANGELOG | Claude Code (Opus 5.5): Dokumentation der KI-Nutzung zu #42; sachliche Ergänzung, dass ChatGPT die erste Implementierung der Datenzugriffsschicht erstellt hat; Prüfung von Links, Ankern und Tabellen; Commit und Push | KI-Beiträge zu #42 getrennt nach ChatGPT und Claude Code dokumentieren; Beschreibung der ChatGPT-Nutzung prüfen und ggf. sachlich korrigieren | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #42:**

- **Herkunft der Inhalte:** Die persönlichen Erfahrungen und Bewertungen der Reflexion stammen vom Projektverantwortlichen. Weder ChatGPT noch Claude Code haben persönliche Erfahrungen ergänzt.
- **ChatGPT:** Die Angaben zur Unterstützung bei der Reflexion stammen vom Projektverantwortlichen (14.12.2026). Prompts und Antworten sind nicht erhalten. ChatGPT hatte keinen Zugriff auf das Repository. Die erste Implementierung der Datenzugriffsschicht (`75d448c`, 03.12.2026) durch ChatGPT ist [oben](#implementierung-v09--datenbank-repositorys-und-qualitätssicherung-25-31-35) dokumentiert und jetzt auch in der Reflexion genannt.
- **Claude Code:** Die Reflexion wurde nur sachlich korrigiert und formatiert; die inhaltlichen Aussagen sind unverändert. Die Aussagen zur Streichung der Änderungsanforderungen und zu den Interviewpartnern beruhen allein auf den Angaben des Projektverantwortlichen.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

### README und CHANGELOG vervollständigen (#43, 14.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 14.12.2026 | README, CHANGELOG, `docs/architecture/README.md`, `docs/design/README.md`, `docs/requirements/README.md`, `docs/testing/README.md`, `src/README.md`, `tests/README.md`, diese Datei | Claude Code (Opus 5.5): Überarbeitung des README (Funktionsumfang, Voraussetzungen, Installation, Konfiguration, Start, Bedienung, Einschränkungen, Projektstand, Phasen, Releases), Nachtrag zu v0.9 im CHANGELOG, Ordner-READMEs auf den Ist-Stand; Abgleich mit Tags, Git-Historie und Oberflächentexten; Startprobe mit `flask routes` und einer temporären Datenbank; Prüfung von Links, Ankern und Tabellen | Installation, Start, Bedienung, Testkonten und Versionsänderungen dokumentieren; D-01 bis D-05 aus #44 bearbeiten; kein Anwendungscode, keine erfundenen Releases | Menschliche Prüfung ausstehend |
| 15.12.2026 | README, CHANGELOG, `docs/release-notes-v0.9.md`, diese Datei | Claude Code (Opus 5.5): zweiter KI-Prüfbericht ohne Dateiänderungen (Befunde F1 bis F5), danach Korrektur: Releasestatus nur mit dem Tag, Datumswahl in der Bedienung, Einstieg der Installation, Nachtrag in den Release Notes, Herkunft der Hallendaten, sachliche statt interner Formulierungen | Befunde F1 bis F5 vollständig beheben; keine unbelegte Veröffentlichung behaupten; historischen Text erhalten | Menschliche Prüfung ausstehend |
| 15.12.2026 | README, CHANGELOG, `docs/release-notes-v0.9.md`, diese Datei | Claude Code (Opus 5.5): Übernahme der vom Projektverantwortlichen bestätigten Angaben zum GitHub-Pre-release v0.9 | F1 anpassen: bestätigtes Pre-release dokumentieren, nur interne Formulierungen entfernen, persönliche Prüfung der Releaseseite festhalten | Releaseseite vom Projektverantwortlichen persönlich geprüft (15.12.2026); Prüfung der Texte ausstehend |

**Transparenzhinweise zu #43:**

- **Release v0.9:** Das Tag `v0.9` auf `665bc04` ist in der Git-Historie geprüft. Die Veröffentlichung des GitHub-Release war zunächst nicht nachgewiesen; deshalb nannten README, CHANGELOG und Release Notes nach der Korrektur F1 nur das Tag. Am 15.12.2026 hat der Projektverantwortliche die Releaseseite persönlich geprüft und bestätigt: Release „v0.9 – Implementierung und Tests“, Status Pre-release, Tag `v0.9`, Commit `665bc04`. Diese Angaben sind danach übernommen. Claude Code selbst kann die Releaseseite nicht einsehen.
- **Änderungsanforderung:** Dass sie entfallen ist, beruht auf der Angabe des Projektverantwortlichen in der [Reflexion](reflexion.md); ein schriftlicher Nachweis des Professors liegt im Repository nicht vor.
- **Bedienung:** Die Beschreibung stützt sich auf die Vorlagen, Routen und Meldungen im Quellcode. Die Anwendung wurde dafür nicht im Browser bedient.
- **Projektstand:** Die bisherigen datierten Zwischenstände im README sind entfernt; sie stehen im CHANGELOG und in der Git-Historie. Ergebnisse von #44 sind nicht enthalten, weil der Branch nicht gemergt ist.

### Abschließende Qualitätskontrolle (#44, ab 14.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 14.12.2026 | `reviewprotokoll-75.md` und `testfaelle.md` (je eine Zeile), `reviewprotokoll-44.md`, Testing-README, CHANGELOG, diese Datei | Claude Code (Opus): Maskierung zweier senkrechter Striche in Tabellen (R40-12) und Prüfung der Tabellen | R40-12 unter #44 beheben; nur die Escapes ändern, sichtbaren Inhalt erhalten | Menschliche Prüfung ausstehend |
| 14.12.2026 | Merge von `main` in `qualitaetskontrolle-44` (`9db7945`); `reviewprotokoll-44.md` (Abschnitt 2), `reviewprotokoll-40.md` (Verweis auf R40-12, Abschnitt 17), Testing-README, CHANGELOG, diese Datei | Claude Code (Opus 5.5): Konfliktauflösung; lesende Qualitätskontrolle mit Checkliste der Professorenvorgaben, Dokumentationsprüfung aller Markdown-Dateien (temporäre Skripte), Prüfung von Tags, Branches und versionierten Dateien, Ruff-Lauf, Vorschlag zu R26-05 | Phase 1 der abschließenden Qualitätskontrolle: Branch aktualisieren, Pflichtartefakte gegen die Professorenvorgaben prüfen, offene Befunde und menschliche Prüfungen auflisten; keine Tests, keine neuen Funktionen, kein Freigabeurteil | Menschliche Prüfung ausstehend |
| 14.12.2026 | `routes.py` (Handler `anfrage_abgelehnt`), neue Vorlage `anfrage_abgelehnt.html`, neue Testdatei `test_csrf_fehlerseite.py` (TC-210 bis TC-213); `testfaelle.md`, `testbericht.md`, `reviewprotokoll-44.md` (Abschnitt 3), `reviewprotokoll-26.md`, `entwurf.md`, `traceability.md`, `tests/README.md`, CHANGELOG, diese Datei | Claude Code (Opus 5.5), Auto-Modus: Analyse des CSRF-Ablaufs, Implementierung, Tests mit aktivem CSRF-Schutz, Wirksamkeitsprobe, Ruff, pytest mit Zweigüberdeckung, NFR-05-Prüfung, KI-Review, Dokumentation | R26-05 beheben: deutsche Fehlerseite für CSRF-Fehler; Status 400 und CSRF-Schutz unverändert, keine Zustandsänderung; Tests ab TC-210 | Menschliches Quellcode-Review ausstehend. Nachtrag 14.12.2026: Browserprüfung A bis F vom Projektverantwortlichen privat durchgeführt und am 14.12.2026 nachträglich als bestanden bestätigt |
| 14.12.2026 | `reviewprotokoll-44.md` (Abschnitt 3.9), `reviewprotokoll-26.md`, `testbericht.md`, `testfaelle.md`, diese Datei | Claude Code (Opus 5.5): lokalen Testserver mit separater Testdatenbank gestartet, Anleitung für die Browserprüfung A bis F erstellt, Nachtrag der Bestätigung dokumentiert | Browserprüfung vorbereiten; danach die vom Projektverantwortlichen bestätigten Ergebnisse nachtragen, ohne eigene Prüfung zu behaupten | Browserprüfung selbst durch den Projektverantwortlichen; Dokumentation: menschliche Prüfung ausstehend |
| 15.12.2026 | Merge von `main` in `qualitaetskontrolle-44` (`ab7bb7a`); `reviewprotokoll-44.md` (Abschnitt 4), README, CHANGELOG, Release Notes v0.9, Testbericht, Testing- und Test-README, diese Datei | Claude Code (Opus 5.5): Konfliktauflösung (`docs/ki-nutzung.md`, `tests/README.md`), Abschlusslauf (Ruff, pytest mit Zweigüberdeckung, NFR-05), Dokumentations- und Traceability-Prüfung mit temporären Skripten, Status der Kontrollpunkte, Abdeckungsmatrix, Vorschlag zur Online-Bereitstellung | #44 Phase 2: `main` integrieren, Dokumentation auf den integrierten Stand bringen, Abschlusslauf, Abschlussbericht; kein Push, kein Release | Menschliche Prüfung ausstehend |

**Transparenzhinweise zu #44:**
- **Professorenvorgaben:** Die geprüften Vorgaben stammen aus dem Auftrag des Projektverantwortlichen. ChatGPT hat dafür die Projektaufgabe (S. 2–6) eingesehen; Claude Code hat sie nicht gelesen.
- **Nicht zugänglich:** Issues, GitHub-Releases, CI-Status und Zugriffsrechte des Repositorys konnte Claude Code nicht einsehen. Sie sind als „menschlich zu prüfen“ gekennzeichnet.
- **Messwerte:** In Phase 1 nur Ruff ausgeführt; alle dort genannten Testergebnisse sind historisch (#34 bis #37). Für R26-05 hat Claude Code Ruff, pytest mit Zweigüberdeckung und die NFR-05-Prüfung selbst ausgeführt ([Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 3.5).
- **Menschliche Prüfungen:** In Phase 1 wurde keine durchgeführt oder vorgetäuscht. Die Browserprüfung A bis F der CSRF-Fehlerseite hat der Projektverantwortliche am 14.12.2026 nachträglich als bestanden bestätigt ([Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 3.9). Ein menschliches Quellcode-Review steht weiter aus.
- **Phase 2 (15.12.2026):** Die Messwerte in Abschnitt 4 des Reviewprotokolls hat Claude Code selbst ermittelt; Browserläufe wurden nicht wiederholt. GitHub (Issues, Zugriffsrechte, CI-Läufe) war auch in Phase 2 nicht einsehbar. Das GitHub-Release v0.9 und die mündliche Streichung der Änderungsanforderung beruhen auf Angaben des Projektverantwortlichen. Eine Online-Bereitstellung wurde nur vorgeschlagen, nicht durchgeführt.

### Release v1.0 und Abgabe (#45, ab 16.12.2026)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 16.12.2026 | keine Dateiänderung | Claude Code (Opus 5.5): Bestandsaufnahme für v1.0 (Git-Stand, Integration von #44, offene Aufgaben, fehlende Nachweise, erforderliche Entscheidungen, Reihenfolge bis zur Abgabe) | Vollständige Bestandsaufnahme und Abschlussplan; keine Dateien ändern | Bericht vom Projektverantwortlichen ausgewertet |
| 16.12.2026 | `reviewprotokoll-44.md` (Nachträge in 4.7 und 4.9), `testbericht.md`, README, CHANGELOG, diese Datei | Claude Code (Opus 5.5): Dokumentation der vom Projektverantwortlichen bestätigten menschlichen Prüfungen aus 4.7 als datierte Nachträge | Bestätigung nachvollziehbar dokumentieren, eindeutig als menschliche Prüfung kennzeichnen, keine Einzelergebnisse erfinden, historischen Text erhalten | Menschliche Prüfung des Nachtrags ausstehend |
| 16.12.2026 | `reviewprotokoll-44.md` (Nachträge in 3.9, 4.7 und 4.9), `testbericht.md`, README, CHANGELOG, diese Datei | Claude Code (Opus 5.5): Übernahme der Angaben des Projektverantwortlichen (öffentliches Repository, CI-Lauf #136, Browser und Auflösung); Nachprüfung über die öffentliche GitHub-API (Sichtbarkeit des Repositorys, Lauf #136 mit allen Schritten, Status und Kommentare von #32, #33 und #45) | Dokumentationsstand prüfen, bestätigte Angaben ergänzen, Status von #32 und #33 prüfen, keine Ergebnisse erfinden | Menschliche Prüfung ausstehend |
| 16.12.2026 | `reviewprotokoll-37.md` bis `reviewprotokoll-40.md`, `reviewprotokoll-44.md` (4.7, 4.9), `testbericht.md`, CHANGELOG, diese Datei | Claude Code (Opus 5.5): Abgleich von R37-01, R38-02, R39-01 und R40-01 mit den über die öffentliche GitHub-API gelesenen Texten, Kommentaren und Pull Requests von #37 bis #40; datierte Nachträge | Befunde prüfen und nach Freigabe als Nachträge dokumentieren; R39-01 mit der zeitlichen Abweichung der Traceability | Menschliche Prüfung ausstehend |
| 16.12.2026 | neu `docs/release-notes-v1.0.md` und `docs/testing/reviewprotokoll-45.md`; CHANGELOG (Abschnitt v1.0), README, `docs/traceability.md` (Ergänzung), Testing-README, diese Datei | Claude Code (Opus 5.5): Vorbereitung der Release-Dokumentation v1.0; Traceability-Prüfung mit temporären Skripten (IDs, Testfall-IDs, Code-Bezeichner, Dateien); Link- und Tabellenprüfung; keine Tests ausgeführt | Release-Dokumentation für v1.0 aus belegten Ergebnissen vorbereiten; v1.0 nicht als veröffentlicht darstellen; offene Prüfungen offen lassen | Menschliche Prüfung ausstehend |
| 16.12.2026 | `docs/release-notes-v1.0.md`, `docs/testing/reviewprotokoll-45.md`, README, diese Datei | Claude Code (Opus 5.5): Korrekturen S-1 bis S-3 aus der abschließenden Sichtprüfung (K13, Promptprotokoll, Angabe zum Browserlauf); Vermerk der persönlichen Prüfung | Freigegebene Korrekturen umsetzen; persönliche Prüfung der Release-Dokumentation dokumentieren, ohne Einzelergebnisse | Release Notes v1.0 und Reviewprotokoll #45 vom Projektverantwortlichen am 16.12.2026 persönlich geprüft; übrige Nachträge vom 16.12.2026: menschliche Prüfung nicht bestätigt |

**Transparenzhinweise zu #45:**

- **Issue-Text:** Den Text von #45 konnte Claude Code zunächst nicht lesen (privates Repository, kein `gh`, die öffentliche API lieferte 404). Nach der Veröffentlichung des Repositorys am 16.12.2026 über die API gelesen: „Finales Release veröffentlichen und Repository-Link in Moodle einreichen“ (Milestone „v1.0 – Abgabe“).
- **Nachprüfung über die API:** Sichtbarkeit des Repositorys, CI-Lauf #136 und der Status von #32 und #33 sind von Claude Code selbst abgefragt. Die Browserangaben beruhen allein auf dem Projektverantwortlichen.
- **Menschliche Prüfungen:** Die Prüfungen aus Reviewprotokoll #44, Abschnitt 4.7, hat allein der Projektverantwortliche durchgeführt. Claude Code hat nur seine Bestätigung vom 16.12.2026 dokumentiert; Einzelergebnisse liegen nicht vor.
- **Issue-Texte #37 bis #40:** Die bei #37 bis #40 als nicht abrufbar vermerkten Texte (R37-01, R38-02, R39-01, R40-01) hat Claude Code am 16.12.2026 über die öffentliche API gelesen. Ergebnis: R37-01, R38-02 und R40-01 behoben; R39-01 teilweise erfüllt, weil die Traceability erst nach dem Tag `v0.9` mit #40 aktualisiert wurde. Die historischen Hinweise in den Abschnitten zu #37 bis #40 bleiben unverändert. Eine menschliche Prüfung dieses Abgleichs ist nicht dokumentiert.
- **ChatGPT und Claude Code bei #45:** Alle Dateiänderungen zu #45 hat Claude Code vorgenommen. Eine Nutzung von ChatGPT für #45 ist nicht dokumentiert; ob die Arbeitsaufträge mit ChatGPT formuliert wurden, ist nicht bekannt.
- **Release-Dokumentation:** Release Notes v1.0 und Reviewprotokoll #45 beruhen auf vorhandenen Nachweisen; Tests hat Claude Code dafür nicht erneut ausgeführt. v1.0 ist als „in Vorbereitung“ dokumentiert; Tag und GitHub-Release erstellt allein der Projektverantwortliche. Menschliche Prüfungen erscheinen nur, soweit er sie bestätigt hat; die Traceability-Prüfung vom 16.12.2026 ist eine KI-Prüfung.
- **Persönliche Prüfung der Release-Dokumentation:** Release Notes v1.0 und Reviewprotokoll #45 hat der Projektverantwortliche am 16.12.2026 selbst geprüft; es ist keine KI-Prüfung. Claude Code hat nur seine Bestätigung dokumentiert. Einzelergebnisse liegen nicht vor, Fehlerfreiheit wird nicht behauptet. Die übrigen Nachträge vom 16.12.2026 sind davon nicht erfasst.
