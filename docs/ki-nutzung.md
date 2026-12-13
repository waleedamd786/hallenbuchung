## Ergänzung zur Anforderungsphase v0.1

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

## Architekturphase v0.2

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 03.12.2026 | architektur.md | ChatGPT: Architekturentwurf | Architektur gemäß Gesamtplan erstellen | Architekturreview |
| 03.12.2026 | Komponentendiagramm | ChatGPT: UML-Modellierung | Komponenten und Schnittstellen darstellen | Diagramm kontrollieren |
| 03.12.2026 | Verteilungsdiagramm | ChatGPT: UML-Modellierung | Client-Server-Verteilung darstellen | Diagramm kontrollieren |
| 03.12.2026 | ADR-01 bis ADR-03 | ChatGPT: Architekturentscheidungen | Entscheidungen und Alternativen dokumentieren | Fachliche Freigabe |
| 03.12.2026 | Traceability-Matrix | ChatGPT: Querverweise | Architekturzuordnungen ergänzen | Verknüpfungen kontrollieren |
| 03.12.2026 | CHANGELOG | ChatGPT: Release-Dokumentation | Release v0.2 vorbereiten | Vor Veröffentlichung prüfen |

## Ergänzung der Qualitätsszenarien

- Datum: 03.12.2026
- KI-Werkzeug: ChatGPT
- Artefakte: qualitaetsszenarien.md, architektur.md, traceability.md
- Zweck: Ausarbeitung der sechs Qualitätsszenarien auf Grundlage der bestehenden NFRs.
- Prompt sinngemäß: Erstelle messbare Qualitätsszenarien und verknüpfe diese mit den Architekturmaßnahmen.
- Eigene Prüfung: Abgleich mit den bestehenden NFRs und Architekturentscheidungen vor dem Merge vorgesehen.
- Die bestehenden Anforderungen bleiben unverändert.

- ## Sprint 3 – Detailentwurf (v0.3)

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


## Implementierung v0.9 – Datenbank, Repositorys und Qualitätssicherung (#25, #31, #35)

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 03.12.2026 | Schema, Modelle, Fehler, Repositorys, erste Integrationstests (Commit 75d448c) | ChatGPT: Implementierung gemäß Detailentwurf | Datenbank und Repositorys nach Klassendiagramm umsetzen | Vom Projektverantwortlichen nachzutragen |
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

**Aufgabenstellung (sinngemäß, Projektverantwortlicher, 05./06.12.2026):** Abschließenden Review- und Verbesserungsplan ohne Dateiänderungen erstellen; nach Freigabe K1–K9, V1, V2 und V4 umsetzen (V3 nicht). Manueller Modus: vor jeder Änderung den geplanten Diff zeigen und auf Freigabe warten, nur die genannten Dateien ändern, keine fachlichen Anforderungen ändern, keine Commits, Pushes oder Merges, keine Issues schließen.

**Transparenzhinweise:**

- Der Erstbericht enthielt einen Zählfehler (19 statt 16 E501-Meldungen); er ist im [Reviewprotokoll](testing/reviewprotokoll-25-31.md) korrigiert.
- Beim Überarbeiten von `sqlite_repository.py` entstand ein fehlerhafter, unvollständiger Zwischenstand. Er wurde vor jedem Testlauf vollständig ersetzt und ist im Ergebnis nicht enthalten.
- Die bisherigen Demo-Hashes passten zu keinem dokumentierten Passwort. Die neuen Hashes erzeugte Werkzeug lokal, und sie wurden mit `check_password_hash` nachweislich geprüft.
- Die Ergebnisse stammen aus tatsächlichen lokalen Läufen. Zwei KI-Reviews (Claude Code, ChatGPT) und eine persönliche Testausführung (51/51) liegen vor. Die **menschliche Prüfung des Quellcodes** durch den Projektverantwortlichen und eine formale Inspektion stehen weiterhin aus.
- Stand 06.12.2026: Die Freigaben der Diffs vom 05./06.12.2026 sind Prüfungen der geplanten Textänderungen, keine Quellcodeprüfung. Die Daten der Einträge vom 05./06.12.2026 entsprechen den lokal protokollierten Zeitpunkten (Ortszeit). Die persönliche Testausführung des Endstands (Ruff, 55/55) ist am 06.12.2026 erfolgt. Weiterhin ausstehend: menschliche Quellcodeprüfung (Spalte „Menschliche Prüfung“, 0 von 36), formale Inspektion falls vorgesehen, GitHub-Actions-Lauf nach dem Push sowie die Prüfung der Release-Links und -Daten im Browser.

## Implementierung v0.9 – Anmeldung (#26)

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

## Implementierung v0.9 – Hallenübersicht und Stadtfilter (#27)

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

## Implementierung v0.9 – Zeitfenster und Belegungsstatus (#28)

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

## Implementierung v0.9 – Zeitfenster buchen (#29)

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

## Implementierung v0.9 – Vergangene Buchungstage REQ-04.4 (#29)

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

## Implementierung v0.9 – Eigene Buchungen verwalten (#30)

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

## Nachträgliche Erweiterung – Reale Hallenstandorte (#71)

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

## Nachträgliche Erweiterung – Postleitzahlsuche (#73)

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
## Gestaltung – professionelles und responsives Webdesign (#75)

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

**Abschlusskorrektur zu #75 (09.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `schema.sql`, `repositories/datenbank.py` (`DEMO_HALLEN`, `_entferne_demo_hallen`), `tests/integration/demo_hallen.py`, `tests/integration/test_demo_hallen_entfernt.py` (TC-186 bis TC-193), angepasste Fixtures und Orakel in acht Integrationstestdateien | Claude Code (Opus): Implementierung, Tests, Mutationen M65 bis M71; Ruff ohne Befunde; pytest 328 passed, 474/474 Anweisungen, 64/64 Zweige; NFR-05 10/10 | Demo-Hallen aus den Startdaten entfernen, ohne vorhandene Buchungen unkontrolliert zu löschen; keine unnötige Schemaänderung; Konflikte melden | Menschliche Quellcodeprüfung ausstehend |
| 09.12.2026 | Skripte der automatisierten Akzeptanztests (Scratchpad), `akzeptanztests.md` | Claude Code (Opus): Ursachenanalyse AT-02/AT-03, Anpassung veralteter Orakel, Abschlussläufe AT-01 bis AT-08 (alle ohne Abweichung), 68 Bildschirmfotos | Ursachen trennen (veraltetes Orakel oder echter Fehler), keine Schritte streichen oder abschwächen | Menschliche Ausführung der Akzeptanztests ausstehend |
| 09.12.2026 | Anforderungen (Änderungsvermerk), Entwurf §5.2, Gestaltungskonzept (G-7, G-8), Traceability, Testfälle 3.11, Reviewprotokoll #75 Abschnitt 8, Reviewprotokoll #30 (Status R30-14), READMEs, CHANGELOG, Quellenverzeichnis, diese Datei | Claude Code (Opus): dritter KI-Reviewdurchgang (R75-09 bis R75-12) und Dokumentation | Entfernen als spätere, freigegebene Projektentscheidung dokumentieren; historische Stände nicht verfälschen | Menschliche Prüfung ausstehend |

**Transparenzhinweise zur Abschlusskorrektur:**
- **Konflikt gemeldet:** Eine Demo-Halle mit Buchungen in einer bestehenden Datenbank bleibt erhalten und bis zum Start ohne Buchungen buchbar (R75-09). Das wurde nicht eigenmächtig über eine neue Fachregel oder Schemaänderung gelöst.
- **Orakel:** AT-02 und AT-03 wichen wegen veralteter Erwartungen ab. Es gab keinen Fehler der Anwendung. Die Begründung je Schritt steht in `akzeptanztests.md`. Historische Läufe und Testtabellen wurden nicht rückwirkend geändert.
- **Port:** Prüfungen liefen auf den Ports 5058, 5059 und 5070. Ein Server des Nutzers auf Port 5000 wurde nicht beendet.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht. Alle bisher ausstehenden menschlichen Prüfungen bleiben offen.

**Letzte Abschlusskorrekturen zu #75 (09.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `models.py`, `services/hallen_service.py`, `services/buchung_service.py`, `routes.py`, `repositories/datenbank.py`, `templates/base.html`, `templates/meine_buchungen.html` | Claude Code (Opus): minimale Fachregel für ehemalige Demo-Hallen (R75-09), einheitlicher Hinweis (R75-11) | Ehemalige Demo-Hallen nicht mehr anzeigen und nicht neu buchbar machen, bestehende Buchungen erhalten, anzeigen und stornierbar lassen; einfachste wartbare Lösung ohne Schemaänderung und neue Abhängigkeit | Menschliche Quellcodeprüfung ausstehend |
| 09.12.2026 | Unit-Tests TC-194 bis TC-197, Integrationstests TC-198 bis TC-203, Testhallen in `tests/integration/demo_hallen.py`, angepasste Fixtures und Orakel | Claude Code (Opus): Tests, Mutationen M72 bis M82 (11/11 erkannt); Ruff ohne Befunde; pytest 354 passed, 485/485 Anweisungen, 66/66 Zweige; NFR-05 10/10 | Gezielte Tests für Altbestand, Ausschluss, Ablehnung, Anzeige, Stornieren, reale Hallen, Kennzahlen und Hinweis; keine Testanforderungen abschwächen | Persönliche Testausführung ausstehend |
| 09.12.2026 | Skripte der automatisierten Akzeptanztests (Scratchpad), `akzeptanztests.md` | Claude Code (Opus): Hinweis-Orakel von AT-06 und AT-08 angepasst, Abschlussläufe AT-01 bis AT-08 und Browserlauf mit Altbestand | Getrennte Datenbanken je Lauf | Menschliche Ausführung ausstehend |
| 09.12.2026 | Anforderungen (Änderungsvermerke), Entwurf, Gestaltungskonzept, Traceability, Testfälle 3.12, Akzeptanztests, Reviewprotokoll #75 Abschnitt 9, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): vierter KI-Reviewdurchgang und Dokumentation | Entscheidungen zu R75-09 bis R75-11 dokumentieren; keine menschlichen Prüfungen vortäuschen | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Bestandstests:** Einige Tests nutzten die exakten Demo-Hallen als buchbare Testhallen und scheiterten nach der neuen Regel erwartungsgemäß. Sie verwenden jetzt gleichartige Testhallen mit anderem Namen; die Testziele und Orakel bleiben erhalten (R75-13).
- **Skriptfehler:** Shell und Editor wandelten Escape-Sequenzen (`\u2013`) erneut in das Zeichen selbst um. Die Sequenzen wurden deshalb per Python-Skript geschrieben und mit Ruff geprüft.
- **Browserlauf:** Bei einem Lauf von AT-02 überschritt nur das Beenden des Headless-Chrome nach allen 8 erfüllten Schritten die Wartezeit. Der Lauf wurde wiederholt; beide Ausgaben liegen im Scratchpad.
- **Unterbrechung:** Die Sitzung wurde durch das Nutzungslimit unterbrochen und mit dem Auftrag „Fortsetzung der letzten Abschlusskorrekturen“ weitergeführt. Der vorhandene Arbeitsstand blieb erhalten; der dort präzisierte Hinweistext wurde nachgezogen, und betroffene Prüfungen liefen erneut.
- **Port:** Prüfungen liefen auf Port 5070; ein Server des Nutzers auf Port 5000 wurde nicht beendet.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Unit-Tests abschließend prüfen (#34, 09.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 09.12.2026 | `tests/unit/test_anmeldung_service.py` (TC-204) | Claude Code (Opus): Bestandsaufnahme der Unit-Tests, Mutationsprobe U01 bis U26, Ergänzung eines fachlich begründeten Tests | Unit-Tests auf Vollständigkeit prüfen; nur begründete Lücken schließen, keine künstlichen Tests | Menschliche Prüfung ausstehend |
| 09.12.2026 | `reviewprotokoll-34.md`, Testfälle 3.13, Traceability, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): KI-Review der Unit-Tests und Dokumentation | Unit-Tests getrennt von der Gesamtsuite dokumentieren; #35 bis #39 nicht vorwegnehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #34 war zunächst nicht abrufbar (privates Repository, kein `gh`). Grundlage war der Arbeitsauftrag. Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich im Reviewprotokoll #34, Abschnitt 6a, dokumentiert.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Integrationstests abschließend prüfen (#35, 10.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `tests/integration/test_sqlite_repository.py` (TC-205, TC-206), `tests/integration/test_anmeldung_routen.py` (TC-207, TC-208) | Claude Code (Opus): Bestandsaufnahme der Integrationstests, Mutationsprobe I01 bis I21 und I37 bis I39, Ergänzung fachlich begründeter Tests | Integrationstests auf Vollständigkeit prüfen; nur begründete Lücken schließen; nach der Anweisung „Beschleunigung und Abschluss“ höchstens drei zusätzliche, gezielte Mutationen | Menschliche Prüfung ausstehend |
| 10.12.2026 | `tests/integration/test_sqlite_repository.py` (TC-209), `reviewprotokoll-35.md`, Testfälle 3.14 | Claude Code (Opus): Abschlusskorrektur R35-05 und Eintrag der Reviewentscheidungen des Projektverantwortlichen | Integrationstest für die zugesicherte zeitliche Reihenfolge ergänzen; keine weiteren Mutationstests | Menschliche Prüfung ausstehend |
| 10.12.2026 | `reviewprotokoll-35.md`, Testfälle 3.14, Traceability, READMEs, CHANGELOG, diese Datei | Claude Code (Opus): KI-Review der Integrationstests und Dokumentation | Begrenzte Mutationsprüfung nachvollziehbar dokumentieren; #36 bis #39 nicht vorwegnehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #35 war zunächst nicht abrufbar (privates Repository, kein `gh`). Grundlage war der Arbeitsauftrag. Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich im Reviewprotokoll #35, Abschnitt 6a, dokumentiert (R35-08).
- **Mutationsprobe:** Bewusst begrenzt; I22 bis I36 wurden auf Anweisung abgebrochen bzw. nicht ausgeführt, I12 und I17 nach den neuen Tests nicht erneut ausgeführt.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Akzeptanztests abschließend durchführen (#36, 10.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `tests/akzeptanz/` | Claude Code (Opus): Übernahme der Browser-Skripte aus dem temporären Arbeitsordner, Ruff-Korrekturen, Modulköpfe; automatisierte Läufe AT-01 bis AT-08 und Altbestand | Vorhandene Skripte wiederverwenden, Orakel nicht abschwächen, reproduzierbare Nachweise sichern | Menschliche Prüfung ausstehend |
| 10.12.2026 | `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, `akzeptanztests.md`, Traceability, READMEs, CHANGELOG, Testfälle, diese Datei | Claude Code (Opus): Anleitung für die menschlichen Akzeptanztests, KI-Review der Abdeckung, Dokumentation | Kompakte Anleitung mit zusammenhängendem Ablauf; keine menschlichen Prüfungen simulieren | Menschliche Prüfung ausstehend |
| 10.12.2026 | `akzeptanztests.md`, `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, Traceability, Testfälle, diese Datei | Claude Code (Opus): Übertragung der vom Projektverantwortlichen berichteten menschlichen Akzeptanzergebnisse in die Dokumentation; ChatGPT: Bestätigung einzelner Ergebnisse anhand von Bildschirmfotos des Projektverantwortlichen | Nur tatsächlich ausgeführte Einzelprüfungen als bestanden eintragen; nicht ausgeführte und ausdrücklich nicht geprüfte Teile offen lassen | Ergebnisse stammen aus der eigenen Ausführung des Projektverantwortlichen |
| 10.12.2026 | `akzeptanztests.md`, `anleitung-menschliche-akzeptanztests.md`, `reviewprotokoll-36.md`, Traceability, Testfälle, diese Datei | Claude Code (Opus): Übertragung der nachträglichen persönlichen Bestätigung des Projektverantwortlichen für die übrigen Browserschritte | Bestätigte Schritte als bestanden „ohne Einzelbericht“ kennzeichnen; keine Einzelbeobachtungen oder Messwerte erfinden; nicht bestätigte Sonderprüfungen offen lassen | Bestätigung stammt vom Projektverantwortlichen |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #36 war zunächst nicht abrufbar (privates Repository, kein `gh`). Danach hat der Projektverantwortliche den Originaltext per Screenshot bestätigt; Claude Code hat den Abgleich mit allen Must-Anforderungen im Reviewprotokoll #36, Abschnitt 1a, dokumentiert (R36-05). Die Bewertung der erweiterten Ruff-Befunde (R36-02), die Korrekturen an den Browser-Skripten und der Nachtrag der 98 Docstrings (ausführbarer Code per Syntaxbaumvergleich unverändert) stammen ebenfalls von Claude Code (Abschnitt 6a).
- **Akzeptanztests:** Bis zum Nachtrag unten stammten alle Ergebnisse aus automatisierten Browserläufen von Claude Code.
- **Menschliche Akzeptanzprüfung (Nachtrag 10.12.2026):** Der Projektverantwortliche hat Teile von AT-01 bis AT-08 und den Altbestand selbst im Browser (Chrome) ausgeführt. Einen Teil der Ergebnisse hat er mit Bildschirmfotos ChatGPT zur Bestätigung vorgelegt. Claude Code hat nur seine Angaben übertragen und keine eigene menschliche Prüfung behauptet. Danach hat er bestätigt, auch die übrigen browserbezogenen Prüfungen persönlich und erfolgreich durchgeführt zu haben, ohne jeden Einzelschritt zu berichten. Diese Schritte sind als bestanden „ohne Einzelbericht“ eingetragen, ohne erfundene Einzelbeobachtungen.
- **Ausdrücklich nicht menschlich geprüft:** echte gleichzeitige HTTP-Anfragen, manipulierte bzw. direkte HTTP-Anfragen, Datenbankprüfungen, echtes Smartphone oder Tablet, Screenreader, gesonderte Tastatur-, Graustufen- und Zoomprüfung, Start ohne SECRET_KEY. Auch ein menschliches Quellcode-Review hat nicht stattgefunden.

**Testabdeckung messen und dokumentieren (#37, 10.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `reviewprotokoll-37.md`, Testfälle Abschnitt 4, Traceability, Testing-README, CHANGELOG, diese Datei | Claude Code (Opus): Coverage-Gesamtlauf, getrennte NFR-05-Messung mit Unit-Tests, Ruff, Prüfung von Messumfang und Ausschlüssen, Bewertung und Dokumentation | Testabdeckung mit der vorhandenen Konfiguration reproduzierbar messen, Anweisungs- und Zweigüberdeckung trennen, NFR-05 nicht aus der Gesamtüberdeckung ableiten, keine künstliche Erhöhung | Menschliche Prüfung ausstehend |
| 10.12.2026 | `tests/qualitaet/pruefe_nfr05.py`, `.github/workflows/ci.yml`, `reviewprotokoll-37.md` (Abschnitt 9), Traceability, CHANGELOG, `tests/README.md`, diese Datei | Claude Code (Opus): Prüfskript und CI-Schritt für NFR-05, gezielte Prüfung mit gültigen, unzureichenden und fehlenden Messdaten, Nachtrag des Folienabgleichs. ChatGPT: Einsicht der Originalfolien `06-2-blackbox-whitebox.pdf` und Abgleich mit der Bewertung | NFR-05 in CI nur aus Unit-Tests und nur über die Zweigüberdeckung prüfen, ungültige Messdaten nie als Erfolg werten; Folienabgleich transparent übernehmen | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #37 war nicht abrufbar (privates Repository, kein `gh`); Grundlage war der Arbeitsauftrag (R37-01).
- **Vorlesungsunterlagen:** Die Folien zu Kapitel 6 lagen Claude Code nicht vor; die Erstbewertung stützt sich auf `CLAUDE.md`, QS-05 und allgemeine Definitionen. Den Abgleich mit `06-2-blackbox-whitebox.pdf` hat ChatGPT anhand der Originalfolien erstellt; Claude Code hat ihn nur nach der Übermittlung durch den Projektverantwortlichen nachgetragen (R37-02).
- **Messwerte:** Alle Werte stammen aus den tatsächlich ausgeführten Läufen; keine Mutationstests, keine neuen Tests, keine Wiederholung der Browser-Akzeptanztests.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Testbericht erstellen und Testkonzept überprüfen (#38, 10.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 10.12.2026 | `testkonzept.md`, `testbericht.md`, `reviewprotokoll-38.md`, Hinweis in `testfaelle.md` Abschnitt 6, Testing-README, Traceability, CHANGELOG, diese Datei | Claude Code (Opus): Prüfung des Testvorgehens (R34-07), Testkonzept und Testbericht aus den vorhandenen Nachweisen, Konsistenz- und Verweisprüfung | Testkonzept vervollständigen, geplant und durchgeführt trennen; Testbericht nur mit nachgewiesenen Ergebnissen; keine Fehlerfreiheit versprechen; keine Prüfungen erfinden | Menschliche Prüfung ausstehend |
| 10.12.2026 | Nachträge in `reviewprotokoll-25-31.md` (D-08, S-21) und `reviewprotokoll-26.md` (R26-05), `testbericht.md`, `reviewprotokoll-38.md`, Traceability, diese Datei | Claude Code (Opus): Bewertung offener Befunde und Konsistenzkorrekturen des Testberichts | D-08 und S-21 gegen Tests, Coding-Standard, Architektur und Entwurf bewerten; R26-05 nach Sicherheit und Darstellung trennen; historische Ergebnisse erhalten | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #38 war nicht abrufbar; Grundlage war der Arbeitsauftrag (R38-02). Den CI-Status konnte Claude Code nicht einsehen (R38-01).
- **Vorlesungsunterlagen:** Den Bezug auf `06-2-blackbox-whitebox.pdf` (Folien 5–15, 29–33, 35–38, 40–51) hat ChatGPT anhand der Originalfolien hergestellt; Claude Code hat die Folien nicht gelesen und nur die Angaben des Projektverantwortlichen übernommen.
- **Messwerte:** Keine Tests erneut ausgeführt; alle Zahlen stammen aus den Protokollen zu #34 bis #37.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Release v0.9 vorbereiten (#39, 11.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 11.12.2026 | `docs/release-notes-v0.9.md`, `reviewprotokoll-39.md`, CHANGELOG (Abschnitt v0.9), README (Projektstand, CI-Beschreibung, Releasetabelle, Links), Testing-README, diese Datei | Claude Code (Opus): Prüfung der Release-Bereitschaft aus vorhandenen Nachweisen, Release Notes, Einordnung offener Befunde, Veröffentlichungsschritte | Release v0.9 vorbereiten; Ergebnisse als historisch kennzeichnen; Blocker und Einschränkungen trennen; kein Tag und kein GitHub-Release | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #39 war nicht abrufbar; Grundlage war der Arbeitsauftrag (R39-01). Den CI-Status konnte Claude Code nicht einsehen (R38-01).
- **Messwerte:** Keine Tests, Mutationstests oder Browserläufe erneut ausgeführt; der Anwendungscode ist seit `46d2ec4` unverändert.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.

**Traceability-Matrix vervollständigen (#40, 13.12.2026):**

| Datum | Artefakt | KI und Zweck | Prompt sinngemäß | Eigene Prüfung |
|---|---|---|---|---|
| 13.12.2026 | `docs/traceability.md` (Abschnitt 7, Anhang A, Statuskorrekturen), `reviewprotokoll-40.md`, Testing-README, CHANGELOG, diese Datei | Claude Code (Opus): Bestandsaufnahme, Zuordnung von Anforderungen zu Architektur, Entwurf, Code und Tests; temporäre Prüfskripte für TC-IDs, Code-Bezeichner und Links; Anhang A automatisch erzeugt | Matrix vervollständigen, bidirektional prüfen, keine Zuordnungen erfinden, Lücken offen kennzeichnen, automatisierte und menschliche Prüfung trennen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `architektur.md` (Abschnitt 4, Änderungsvermerk), `traceability.md` (7.4), `reviewprotokoll-40.md` (R40-04, Abschnitt 13), CHANGELOG, diese Datei | Claude Code (Opus): UC-09 im Anforderungsbezug der vorhandenen Komponenten ergänzt, Nachweis im Code | UC-09 in der Architektur dokumentieren; nur vorhandene Komponenten; keine Architekturänderung; R40-06 offen lassen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `entwurf.md` (drei Bezugsangaben, Änderungsvermerk), `reviewprotokoll-40.md` (R40-10, Abschnitt 14), CHANGELOG, diese Datei | Claude Code (Opus): Prüfung des Bedeutungsumfangs der drei Stellen und Nachtrag von UC-09 | R40-10 beheben; keine Entwurfsinhalte ändern; abweichende Stellen nicht blind anpassen | Menschliche Prüfung ausstehend |
| 13.12.2026 | `04-1` (§4), `05-nfr` (§5), `04-2` (UC-09), `01-einleitung`, `traceability.md`, `testbericht.md`, `testkonzept.md`, `reviewprotokoll-40.md` (R40-06, Abschnitt 15), CHANGELOG, diese Datei | Claude Code (Opus): MoSCoW-Analyse als Entscheidungsvorlage; nach den Entscheidungen D1 bis D6 des Projektverantwortlichen Prüfung der NFR-Prioritäten gegen die Anforderungstexte und konsistente Dokumentation | R40-06 analysieren, Vorschlag ohne Änderungen; danach Entscheidungen umsetzen, keine IDs und Formulierungen ändern, Vererbungsregel präzisieren | Prioritäten vom Projektverantwortlichen entschieden; Prüfung der Dokumentation ausstehend |
| 14.12.2026 | `04-1` (Trennzeile der Querverweistabelle), `reviewprotokoll-40.md` (R40-11, R40-12, Abschnitt 16), CHANGELOG, diese Datei | Claude Code (Opus): Formatkorrektur und Markdown-Prüfung aller versionierten Markdown-Dateien | R40-11 beheben, nur die Trennzeile ändern, weitere offene Format- und Dokumentationsbefunde prüfen | Menschliche Prüfung ausstehend |

**Transparenzhinweise:**
- **Issue-Text:** Der Text von Issue #40 und seine Kommentare waren nicht abrufbar (R40-01).
- **Projektaufgabe P1:** Claude Code hat P1 nicht eingesehen; die Angabe zu S. 2 (Priorisierung und Begründung je Anforderung, MoSCoW als Beispiel) stammt vom Projektverantwortlichen.
- **Prüfskripte:** Die Skripte liefen nur temporär im Scratchpad und sind nicht Teil des Repositorys; ihr Vorgehen steht im Reviewprotokoll #40, Abschnitt 3.
- **Messwerte:** Keine Tests ausgeführt; alle Ergebnisse stammen aus den Protokollen zu #34 bis #37.
- **Menschliche Prüfungen:** Keine wurde durchgeführt oder vorgetäuscht.
