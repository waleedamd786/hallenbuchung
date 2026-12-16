# Release Notes – HallenBuchung v1.0 (Abschluss und Abgabe)

**Status:** Entwurf, in Vorbereitung auf dem Branch `release-v10-45` (Ausgangsstand `decbe4d`, 16.12.2026, Issue #45). Das Git-Tag `v1.0` und das GitHub-Release sind noch **nicht** erstellt; beides folgt erst nach dem Merge auf `main`, durch den Projektverantwortlichen. Prüfung der Release-Bereitschaft: [Reviewprotokoll #45](testing/reviewprotokoll-45.md).

## 1. Zweck und Umfang

HallenBuchung ist eine Web-Anwendung eines Einzelprojekts im Modul Software Engineering (HS Flensburg, WS 2026/27). Angemeldete Nutzer finden Sporthallen, sehen freie und belegte Zeitfenster und buchen ein freies Zeitfenster; eigene Buchungen können sie wieder stornieren. Verfügbarkeiten und Buchungen sind simuliert; eine Kooperation mit Hallenbetreibern besteht nicht.

v1.0 schließt das Projekt ab. Gegenüber [v0.9](release-notes-v0.9.md) ist die Anwendung nur um die deutsche Fehlerseite für abgelehnte CSRF-Prüfungen erweitert (#44). Dazu kommen Traceability (#40), KI-Dokumentation (#41), Reflexion (#42), README und CHANGELOG (#43) und die abschließende Qualitätskontrolle (#44).

## 2. Implementierte Funktionen

| Funktion | Anforderung |
|---|---|
| Anmeldung mit fiktiven Testkonten, neutrale Fehlermeldung; Abmelden als Ergänzung | REQ-01 |
| Hallenübersicht mit 30 realen Sporthallen in sechs Städten, Stadtfilter, Postleitzahlsuche | REQ-02 (Erweiterungen #71, #73) |
| Fünf Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr mit Status frei oder belegt; Zeiten aus den Startdaten | REQ-03, NFR-06 |
| Buchen eines freien Zeitfensters nach der Anmeldung, höchstens drei Klicks, Doppelbuchungen ausgeschlossen, keine vergangenen Tage | REQ-04, NFR-02, NFR-04 |
| Eigene Buchungen anzeigen und nach Rückfrage stornieren; fremde Buchungen sind geschützt | REQ-05 |
| Responsive Oberfläche, deutsche Fehlerseiten für 404 und abgelehnte CSRF-Prüfungen | #75, #44 (R26-05) |

Nicht enthalten (MVP-Abgrenzung): Registrierung, Hallenverwaltung, Bezahlung, E-Mail und Kartenansicht. Die Änderungsanforderung CR-01 (#32, #33) wurde nicht umgesetzt; der Projektverantwortliche hat beide Issues am 06.12.2026 mit dem Vermerk geschlossen, dass Änderungsanforderungen nach Rücksprache mit dem Professor kein verpflichtender Bestandteil sind.

## 3. Architektur und Technologien

- Schichtenarchitektur nach [ADR-01](architecture/adr/ADR-01-schichten.md) bis [ADR-03](architecture/adr/ADR-03-zeitfenster.md): Routen und Templates → Services → abstrakte Repository-Schnittstellen → SQLite-Repositorys. Routen und Services enthalten kein SQL.
- Python 3.12, Flask 3.1.3 mit Jinja, Flask-WTF 1.3.0 (CSRF-Schutz), SQLite, `tzdata` für Europe/Berlin. Prüfwerkzeuge: pytest 9.2.0, pytest-cov 7.1.0, Ruff 0.17.6. Alle Versionen sind in `requirements.txt` und `requirements-dev.txt` festgelegt.
- Einzelheiten: [Softwarearchitektur](architecture/architektur.md), [Detailentwurf](design/entwurf.md).

## 4. Qualitäts- und Testergebnisse

**Abschließender Lauf** am 15.12.2026 durch Claude Code auf dem integrierten Stand `ab7bb7a`, lokale `.venv`, Python 3.12.10 ([Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 4.2). Seitdem hat sich bis `decbe4d` außer `tests/README.md` keine Datei unter `src`, `tests`, `.github` oder in den Abhängigkeiten geändert.

| Prüfung | Ergebnis |
|---|---|
| pytest | 371 / 371 Ausführungen bestanden (110 Unit, 261 Integration) aus 204 Testfunktionen mit 204 Testfall-IDs |
| Ruff | ohne Befund |
| GitHub Actions auf `main`, Commit `decbe4d` | Lauf #136 vom 15.12.2026 erfolgreich (alle Schritte einschließlich Ruff, pytest und NFR-05); vom Projektverantwortlichen bestätigt und von Claude Code über die öffentliche GitHub-API nachgeprüft |
| Automatisierte Browserläufe AT-01 bis AT-08 | 93 / 93 Schritte bestanden am 10.12.2026 auf dem Branch `akzeptanztests-36` (Anwendungscode `46d2ec4`, übernommen mit `1698681`); danach nicht wiederholt. Seitdem hat sich der Anwendungscode nur durch die CSRF-Fehlerseite (#44) geändert. |
| Akzeptanzkriterien | 21 / 21 automatisiert; 19 / 21 zusätzlich menschlich (10.12.2026) |
| NFR-01 bis NFR-06 | unter den dokumentierten Bedingungen erfüllt ([Testbericht](testing/testbericht.md), Abschnitt 6.3) |

**Menschliche Prüfungen durch den Projektverantwortlichen:**

- Akzeptanzprüfung im Browser am 10.12.2026 ([Akzeptanztests](testing/akzeptanztests.md));
- Browserprüfung A bis F der CSRF-Fehlerseite, am 14.12.2026 nachträglich bestätigt;
- die offenen Prüfungen aus Reviewprotokoll #44, Abschnitt 4.7, nach seiner Bestätigung vom 16.12.2026: Quellcode-Review mindestens der kritischen Stellen, Sonderprüfungen aus #36, Kontrolle des Use-Case-Diagramms, Stichprobe der Hallenquellen, Prüfung von Texten, Freigabe von Testbericht und #44, GitHub-Kontrollen. Einzelergebnisse sind nicht dokumentiert;
- persönliche Prüfung dieser Release Notes und des [Reviewprotokolls #45](testing/reviewprotokoll-45.md) am 16.12.2026; Einzelergebnisse sind nicht dokumentiert;
- nach seiner Angabe fanden die manuellen Browserprüfungen in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom statt.

## 5. Testabdeckung

| Maß | Ergebnis (15.12.2026) |
|---|---|
| Anweisungen | 490 / 490 = 100 % |
| Zweige | 66 / 66 = 100 % |
| NFR-05: Zweige im BuchungService, nur Unit-Tests | 10 / 10 = 100 % (Soll ≥ 80 %), Prüfskript `tests/qualitaet/pruefe_nfr05.py` meldet „ERFÜLLT“ |

Alle Module sind vollständig abgedeckt. 100 % Überdeckung bedeuten keine Fehlerfreiheit ([Testbericht](testing/testbericht.md), Abschnitt 9).

## 6. Dokumentationsstand

| Bereich | Dokumente |
|---|---|
| Anforderungen | [Produktvision](requirements/01-einleitung.md), [Stakeholder](requirements/02-stakeholder.md), [Ziele](requirements/03-ziele.md), [User Stories](requirements/04-1-epics-user-stories.md), [Use Cases](requirements/04-2-use-cases.md), [NFR](requirements/05-nfr.md), Interviews |
| Architektur und Entwurf | [Architektur](architecture/architektur.md), [Qualitätsszenarien](architecture/qualitaetsszenarien.md), drei ADRs, [Detailentwurf](design/entwurf.md) mit Klassen-, Sequenz-, Aktivitäts- und ER-Diagramm |
| Qualitätssicherung | [Testkonzept](testing/testkonzept.md), [Testfälle](testing/testfaelle.md), [Akzeptanztests](testing/akzeptanztests.md), [Testbericht](testing/testbericht.md), Reviewprotokolle im [Testing-Verzeichnis](testing/README.md) |
| Projektverlauf | [CHANGELOG](../CHANGELOG.md), [Retrospektiven](retrospektiven.md) (Sprint 1 bis 3), [Reflexion](reflexion.md) |
| Bedienung | [README](../README.md) mit Installation, Konfiguration, Start, Bedienung und Testkonten |

## 7. Traceability

Die [Traceability-Matrix](traceability.md) verknüpft REQ-01 bis REQ-08 mit Teilanforderungen, NFR-01 bis NFR-06, UC-01 bis UC-09, 21 Akzeptanzkriterien und QS-01 bis QS-06 mit Architektur, Entwurf, Code und Tests. Am 16.12.2026 automatisch nachgeprüft ([Reviewprotokoll #45](testing/reviewprotokoll-45.md), Abschnitt 3):

- alle Anforderungs-, Use-Case-, AK- und QS-IDs zugeordnet;
- alle 204 Testfall-IDs je genau einer Testfunktion, `testfaelle.md` und Anhang A zugeordnet;
- alle genannten Code-Bezeichner und alle Dateien unter `src/hallenbuchung/` vorhanden bzw. zugeordnet.

**Offengelegte Prozessabweichung (R39-01):** Issue #39 verlangte, die Traceability für v0.9 zu aktualisieren. Das geschah erst mit #40 am 13.12.2026, nach dem Tag `v0.9` ([Reviewprotokoll #39](testing/reviewprotokoll-39.md), Nachtrag). Für v1.0 ist die Traceability vor dem Tag geprüft.

## 8. Bekannte Einschränkungen und offene Prüfungen

- Die Anwendung läuft lokal mit dem Flask-Entwicklungsserver; eine Online-Bereitstellung gibt es nicht ([Vorschlag](testing/reviewprotokoll-44.md#48-vorschlag-zur-online-bereitstellung-nicht-durchgeführt)).
- Die Rückfrage vor dem Stornieren benötigt JavaScript; der Server prüft unabhängig davon (R30-14, R75-07).
- Andere fehlerhafte Anfragen mit Status 400 außerhalb der eigenen Prüfungen zeigen die englische Standardseite (R44-04).
- NFR-01 ist lokal mit einem Nutzer gemessen, nicht unter Last oder auf einem entfernten Server.
- **Nicht durchgeführt bzw. nicht bestätigt:** formale Inspektion; menschlicher Abgleich der Qualitätsszenarien (v0.2); Entwurfsreview (v0.3); menschliche Konsistenzprüfung der Traceability und Stichprobe Entwurf gegen Code. Einzelergebnisse der Prüfungen vom 16.12.2026 sind nicht dokumentiert.
- Retrospektiven liegen nur für Sprint 1 bis 3 vor; ein eigenes Dokument zum Vorgehensmodell gibt es nicht.
- Der Schließgrund von #32 und #33 lautet auf GitHub `completed`, obwohl der Kommentar „not planned“ nennt.

## 9. KI-Unterstützung und Transparenz

ChatGPT und Claude Code wurden im gesamten Projekt eingesetzt. Die KI-Nutzung ist im [KI-Protokoll](ki-nutzung.md) dokumentiert. Das separate [Promptprotokoll](ki/prompts.md) enthält die wesentlichen Prompts bis #41; ein vollständiges Promptprotokoll für #42 bis #45 liegt noch nicht vor. Claude Code hat diese Release Notes am 16.12.2026 aus vorhandenen Nachweisen erstellt und keine Tests erneut ausgeführt. Claude Code hat die Vorlesungsfolien und die Projektaufgabe nicht gelesen. Menschliche Prüfungen sind nur so weit genannt, wie der Projektverantwortliche sie bestätigt hat.

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus 5.5) am 16.12.2026 für #45, ausschließlich aus vorhandenen Nachweisen. Persönliche Prüfung durch den Projektverantwortlichen am 16.12.2026: abgeschlossen; Einzelergebnisse sind nicht dokumentiert. Claude Code hat den Vermerk nach seiner Bestätigung ergänzt.
