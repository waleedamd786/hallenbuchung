# Änderungsprotokoll

Diese Datei dokumentiert die Änderungen je Release von HallenBuchung.

## [Unreleased]

- Noch keine weiteren Änderungen für die nächste Version dokumentiert.

## [v0.3] – 2026-12-03

**Release:** Detailentwurf. Dieser Eintrag ist zur Veröffentlichung nach Entwurfsreview und Merge vorbereitet. Bei späterer Veröffentlichung ist das Datum entsprechend anzupassen.

### Hinzugefügt

- UML-Klassendiagramm mit zentralen Fachklassen, Schnittstellen, Attributen, Methoden und Beziehungen (#19).
- Sequenzdiagramm zu UC-04 (Zeitfenster buchen) einschließlich konkurrierender Buchungsanfragen (#20).
- Aktivitätsdiagramm zu UC-05 (Buchung stornieren) einschließlich Berechtigungsprüfung (#21).
- ER-Diagramm und relationales Datenmodell mit Primär- und Fremdschlüsseln sowie Eindeutigkeitsregel gegen Doppelbuchungen (#22).
- Entwurfsprinzipien und Repository-Muster dokumentiert (#23).

### Geändert

- Traceability-Matrix um Entwurfszuordnungen für REQ-01 bis REQ-05 und NFR-01 bis NFR-06 erweitert (#24).
- KI-Nutzung der Detailentwurfsphase dokumentiert.
- Architektur- und Anforderungsbezüge sowie geplante Qualitätsnachweise im Detailentwurf konkretisiert.

### Bekannte Einschränkungen und Ausblick

- Der Detailentwurf beschreibt die geplante Umsetzung; eine lauffähige Implementierung und technische Testnachweise liegen damit noch nicht vor.
- Die fachliche Freigabe und Diagrammprüfung erfolgen vor Veröffentlichung (#24).
- Der MVP mit fünf einstündigen Zeitfenstern von 17:00 bis 22:00 Uhr bleibt unverändert. Eine tatsächliche Änderungsanforderung wird gesondert behandelt; CR-01 ist weiterhin ein Planbeispiel.

## [v0.2] – 2026-12-03

**Release:** Softwarearchitektur. Siehe [Release v0.2](https://github.com/waleedamd786/hallenbuchung/releases/tag/v0.2).

### Hinzugefügt

- Schichtenarchitektur im Client-Server-Modell mit Python, Flask und SQLite dokumentiert.
- Gewählten Architekturstil mit einem unstrukturierten Monolithen und Microservices verglichen und den Trade-off begründet.
- UML-Komponentendiagramm mit fünf Komponenten, bereitgestellten und benötigten Schnittstellen erstellt.
- UML-Verteilungsdiagramm für Browser, Flask-Anwendung und SQLite-Datenbank erstellt.
- ADR-01: Schichtenarchitektur und abstrahierter Datenzugriff.
- ADR-02: SQLite mit Eindeutigkeitsregel für Halle, Datum und Zeitfenster.
- ADR-03: Zeitfenster als Daten statt fest im Programmcode.
- Architekturmaßnahmen für NFR-01 bis NFR-06 beschrieben.
- Qualitätsszenarien QS-01 bis QS-06 mit messbaren Reaktionsmaßen und Zuordnung zu Architekturmaßnahmen ergänzt.
- Retrospektive der Anforderungsphase dokumentiert.

### Geändert

- Architekturdokumentation um Diagramme und ADR-Verweise ergänzt.
- Traceability-Matrix um die Architekturzuordnungen für REQ-01 bis REQ-05 sowie NFR-01 bis NFR-06 erweitert.
- KI-Nutzung für die Architekturphase dokumentiert.
- Architekturreview und fachliche Freigabe der drei ADRs dokumentiert (#18).

### Bekannte Einschränkungen und Ausblick

- Die Architektur beschreibt eine geplante Demonstrationsanwendung, keinen nachgewiesenen Produktivbetrieb.
- Der MVP mit fünf festen Zeitfenstern à 60 Minuten (17:00 bis 22:00 Uhr) bleibt unverändert.
- Detailentwurf, Implementierung, Messungen und Testnachweise folgen in späteren Phasen. Insbesondere sind die geforderte Antwortzeit, Klickzahl, Zweigüberdeckung und das Verhalten bei konkurrierenden Buchungen noch nachzuweisen.

## [v0.1] – 2026-12-03

**Release:** Anforderungen und Projektorganisation. Siehe [Release v0.1](https://github.com/waleedamd786/hallenbuchung/releases/tag/v0.1) und Pull Request #58.

### Hinzugefügt

- GitHub-Repository, Projektboard, Labels, fünf Milestones und ursprünglichen Product Backlog mit 45 Issues eingerichtet (#1).
- Automatische Qualitätsprüfung mit GitHub Actions, Python 3.12, Ruff, pytest und Zweigüberdeckung eingerichtet (#2).
- Zwei anonymisierte Interviews einschließlich Member Checking und gemeinsamer Auswertung dokumentiert (#3).
- Produktvision und MVP-Abgrenzung erstellt (#4).
- Stakeholder und Nutzerrollen beschrieben (#5).
- Glossar mit zentralen Fachbegriffen erstellt (#6).
- Projektziele und grafischen Zielbaum dokumentiert (#7).
- Drei Epics, fünf User Stories und zugehörige Akzeptanzkriterien ausgearbeitet (#8).
- Funktionale Anforderungen REQ-01 bis REQ-08 mit MoSCoW-Priorisierung dokumentiert (#9).
- UML-Use-Case-Diagramm und acht Use-Case-Beschreibungen erstellt (#10).
- Sechs nichtfunktionale Anforderungen, Randbedingungen und Annahmen dokumentiert (#11).
- Traceability-Matrix mit Quellen, Zielen, Anforderungen, User Stories und Use Cases erstellt (#12).
- Dokumentation der KI-Nutzung ergänzt (#13).

### Geändert

- Interviewergebnisse und Projektentscheidungen mit dem MVP abgeglichen.
- Fünf feste Zeitfenster zu jeweils 60 Minuten zwischen 17:00 und 22:00 Uhr als Ausgangsstand beibehalten; der Interviewwunsch nach 90 Minuten bleibt als Erweiterungsbedarf dokumentiert.
- Querverweise zwischen den Anforderungsartefakten präzisiert.
- Geplante Qualitätsnachweise und den Umgang mit späteren Änderungen konkretisiert.

### Bekannte Einschränkungen und Ausblick

- v0.1 dokumentiert die Anforderungen; die vollständige Anwendung ist noch nicht implementiert.
- GitHub Actions meldete beim Einrichtungs-Pull-Request zwei erfolgreiche Prüfungen. Bei fehlenden Testdateien überspringt der Workflow die Testausführung. Daraus folgt noch kein Nachweis der funktionalen Anforderungen oder der geforderten Testabdeckung.
- Architektur-, Entwurfs-, Implementierungs- und Testnachweise werden in den folgenden Projektphasen ergänzt.

## Weitere geplante Releases

- v0.9 – Implementierung und Tests
- v1.0 – Abschluss und Abgabe

Die Zieltermine stehen im [README](README.md).

---
**KI-Nutzung:** Grundentwurf mit ChatGPT (30.11.2026), aktualisiert mit ChatGPT (03.12.2026) zur Vorbereitung der Releases v0.1, v0.2 und v0.3 anhand der bisherigen Projektdokumentation und der berichteten GitHub-Schritte. Die Prüfung des tatsächlichen Repository-Stands und die Freigabe der Release-Einträge erfolgen durch den Projektverantwortlichen. Details: [KI-Protokoll](docs/ki-nutzung.md).
