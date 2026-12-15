# Softwarearchitektur – HallenBuchung

## Zweck
Dieser Ordner enthält die Architektur der Web-Anwendung HallenBuchung. Die Architektur wurde auf Grundlage der Anforderungsdokumentation erarbeitet.

## Inhalte

| Datei / Ordner | Inhalt |
|---|---|
| `architektur.md` | Architekturstil, Alternativen und Begründung |
| `komponenten.drawio.svg` | Komponentendiagramm mit Schnittstellen und Abhängigkeiten |
| `verteilung.drawio.svg` | Verteilungsdiagramm der Anwendung |
| `qualitaetsszenarien.md` | Qualitätsszenarien QS-01 bis QS-06 zu NFR-01 bis NFR-06 |
| `adr/` | Drei Architecture Decision Records (ADR-01 bis ADR-03) mit Bezug zu den nichtfunktionalen Anforderungen |

## Status
Die Architektur ist mit dem Tag `v0.2` (Commit `96b0e9c`, 03.12.2026) abgeschlossen; die drei ADRs sind akzeptiert. Ergänzt sind die Qualitätsszenarien QS-01 bis QS-06 in [`qualitaetsszenarien.md`](qualitaetsszenarien.md) und mit #40 der Bezug der Komponenten auf UC-09 (R40-04). Die Implementierung folgt dieser Architektur (ADR-01 bis ADR-03).

## Weitere Dokumentation
- [Anforderungsdokumentation](../requirements/README.md)
- [Traceability-Matrix](../traceability.md)
- [KI-Nutzung](../ki-nutzung.md)

**KI-Nutzung:** Gliederungsentwurf mit ChatGPT auf Grundlage des Projektplans; eigene Prüfung durch den Projektverantwortlichen steht noch aus. Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #43 (D-05): Überschrift und Status auf den Ist-Stand gebracht; persönliche Prüfung ausstehend.
