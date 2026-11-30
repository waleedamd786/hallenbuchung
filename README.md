# HallenBuchung

Web-Anwendung zur Buchung von Sporthallen – Software Engineering, Wintersemester 2026/27, Hochschule Flensburg.

## Projektidee
HallenBuchung soll Sportgruppen dabei unterstützen, städtische Sport- und Schulturnhallen zu finden, freie Zeitfenster einzusehen und online zu buchen. Eigene Buchungen sollen angezeigt und storniert werden können. Doppelbuchungen sollen verhindert werden.

## Geplanter Funktionsumfang
- Anmeldung mit vorhandenen Testkonten (REQ-01).
- Hallenübersicht und Filter nach Stadt (REQ-02).
- Anzeige freier Zeitfenster für eine Halle und ein Datum (REQ-03).
- Buchung eines freien Zeitfensters ohne Doppelbuchung (REQ-04).
- Eigene Buchungen anzeigen und stornieren (REQ-05).

Gäste dürfen Hallen und Zeitfenster ansehen. Angemeldete Nutzer dürfen zusätzlich buchen und eigene Buchungen verwalten. Registrierung, Hallenverwaltung, Bezahlung, E-Mail und Kartenansicht sind nicht Teil des geplanten Semesterumfangs.

## Technik (geplant)
Python ab 3.12, Flask, Jinja/HTML, SQLite, pytest, pytest-cov und Ruff. GitHub Actions soll die automatischen Prüfungen ausführen.

## Projektstand
Stand: 30.11.2026. Repository, Labels, Milestones, Project und 45 Issues wurden laut eigener Projektmeldung angelegt. Die Anforderungen werden vorbereitet; eine lauffähige Anwendung und Testergebnisse sind noch nicht nachgewiesen.

## Installation und Start
Die verifizierte Installations- und Bedienungsanleitung wird nach der technischen Einrichtung bzw. Implementierung ergänzt. Derzeit ist die Anwendung noch nicht als lauffähig dokumentiert.

## Dokumentation
- [Produktvision](docs/requirements/01-einleitung.md)
- [Stakeholder und Nutzerrollen](docs/requirements/02-stakeholder.md)
- [Projektziele](docs/requirements/03-ziele.md)
- [Glossar](docs/requirements/glossar.md)
- [Versionsänderungen](CHANGELOG.md)
- [KI-Nutzung](docs/ki-nutzung.md)
## Projektphasen

| Phase | Beschreibung |
|---|---|
| 0 – Projekteinrichtung | Repository, Issues, Milestones und Entwicklungsumgebung |
| 1 – Anforderungen | Interviews, Stakeholder, Ziele und Anforderungen |
| 2 – Architektur | Softwarearchitektur und Architekturentscheidungen |
| 3 – Detailentwurf | UML-Diagramme und Datenmodell |
| 4 – Implementierung | Programmierung der Web-Anwendung |
| 5 – Änderung und Testing | Änderungsanforderung, Tests und Qualitätssicherung |
| 6 – Abschluss | Dokumentation, Reflexion und Abgabe |

## Releases (geplant)
| Version | Inhalt | Zieltermin |
|---|---|---|
| v0.1 | Anforderungen | 03.12.2026 |
| v0.2 | Architektur | 06.12.2026 |
| v0.3 | Detailentwurf | 09.12.2026 |
| v0.9 | Implementierung und Tests | 15.12.2026 |
| v1.0 | Abschluss | 17.12.2026 |

Offizielle Abgabe: 18.12.2026, 23:59 Uhr. Bei privatem Repository muss der Lehrende Lesezugriff erhalten.

---
**KI-Nutzung:** Entwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen. Eigene Prüfung und Änderungen: noch offen. Details: [KI-Protokoll](docs/ki-nutzung.md).
