# Änderungsprotokoll

Diese Datei dokumentiert die Änderungen je Release von HallenBuchung.

## [Unreleased]

- Noch keine weiteren Änderungen für die nächste Version dokumentiert.

## [v0.1] – 2026-12-03

**Release:** Anforderungen und Projektorganisation. Dieser Eintrag wird für das geplante Release v0.1 vorbereitet; die Veröffentlichung erfolgt über GitHub Releases nach Prüfung und Merge.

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
- Die endgültige Freigabe der Anforderungsdokumentation erfolgt im Rahmen von Issue #13.

## Geplante Releases

- v0.2 – Architektur
- v0.3 – Detailentwurf
- v0.9 – Implementierung und Tests
- v1.0 – Abschluss und Abgabe

Die Zieltermine stehen im [README](README.md).

---
**KI-Nutzung:** Grundentwurf mit ChatGPT (30.11.2026), aktualisiert mit ChatGPT (03.12.2026) zur Vorbereitung von Release v0.1 anhand der bisherigen Projektdokumentation und der berichteten GitHub-Schritte. Die Prüfung des tatsächlichen Repository-Stands und die Freigabe des Release-Eintrags erfolgen durch den Projektverantwortlichen. Details: [KI-Protokoll](docs/ki-nutzung.md).
