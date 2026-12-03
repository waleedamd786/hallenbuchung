# ADR-01 – Schichtenarchitektur

## Kontext

HallenBuchung soll als kleine Web-Anwendung mit Python und Flask entwickelt werden. Die fünf funktionalen Must-Anforderungen (REQ-01 bis REQ-05) betreffen Anmeldung, Hallensuche, Verfügbarkeitsanzeige, Buchung und Verwaltung eigener Buchungen. Die Geschäftslogik soll unabhängig von der Oberfläche und der konkreten Datenbank prüfbar sein. NFR-05 fordert mindestens 80 % Zweigüberdeckung im `BuchungService`.

Betrachtete Alternativen:

| Alternative | Bewertung |
|---|---|
| Monolith ohne Schichtentrennung | Geringer Startaufwand, aber vermischte Zuständigkeiten und erschwerte isolierte Tests. |
| Geschichteter Monolith | Klare Zuständigkeiten und isoliert testbare Geschäftslogik bei überschaubarem Aufwand. |
| Microservices | Unabhängig bereitstellbare Dienste, aber zusätzlicher Betriebs-, Kommunikations- und Integrationsaufwand. |

## Entscheidung

Die Anwendung wird als geschichteter Monolith im Client-Server-Modell umgesetzt. Der Browser kommuniziert mit Flask-Routen und HTML-Vorlagen. Die Präsentation ruft Services auf; die Services verwenden Repository-Schnittstellen. Konkrete SQLite-Repositories kapseln den Datenbankzugriff.

Die Buchungslogik liegt im `BuchungService`. Durch eine abstrahierte `BuchungRepository`-Schnittstelle kann sie mit Testattrappen geprüft werden, ohne eine echte SQLite-Datenbank oder einen Browser zu benötigen. Die Präsentation greift nicht direkt auf SQLite zu.

Diese Lösung unterstützt NFR-05 und ist für die begrenzte Demonstrationsanwendung sowie die Einzelentwicklung angemessen.

## Status

Vorgeschlagen für v0.2 (03.12.2026); fachliche Freigabe durch den Projektverantwortlichen im Architekturreview. Umsetzung und Testnachweis folgen in späteren Phasen.

## Konsequenzen

**Positiv:**

- Klare Trennung von Darstellung, Geschäftslogik und Datenzugriff.
- Services lassen sich unabhängig vom Browser und mit Testattrappen prüfen.
- Änderungen an der Oberfläche oder konkreten Datenbankimplementierung bleiben möglichst lokal.

**Negativ:**

- Zusätzliche Schnittstellen und Schichten erhöhen den anfänglichen Strukturaufwand.
- Die Anwendung wird als Ganzes bereitgestellt; fachliche Komponenten sind nicht unabhängig skalierbar oder deploybar.

## Querverweise und Nachweis

- [Ziele](../../requirements/03-ziele.md): Z-0, unterstützend Z-1, Z-2 und Z-3.
- [Funktionale Anforderungen](../../requirements/04-1-epics-user-stories.md): REQ-01 bis REQ-05.
- [Nichtfunktionale Anforderungen](../../requirements/05-nfr.md): NFR-05.
- [Softwarearchitektur](../architektur.md), [Komponentendiagramm](../komponenten.drawio.svg).
- [Traceability-Matrix](../../traceability.md).

Geplanter Nachweis: Unit-Tests des BuchungService mit Testattrappen; Zweigüberdeckung mit `pytest --cov=hallenbuchung --cov-branch` messen und mindestens 80 % im BuchungService im Testbericht nachweisen. Die Erfüllung ist noch nicht gemessen.

Grundlage: HallenBuchung-Gesamtplan vom 28.11.2026, S. 12–13; Kapitel 3.4.3 des Kursbuchs gemäß Gesamtplan.

---
**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 beim Formulieren dieses ADRs auf Grundlage des Gesamtplans und der Architekturdokumentation. Die fachliche Prüfung und Freigabe erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzung](../../ki-nutzung.md).
