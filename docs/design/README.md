# Detailentwurf – HallenBuchung

## Zweck
Dieser Ordner enthält den Detailentwurf der Web-Anwendung HallenBuchung. Er baut auf den Anforderungen und der Softwarearchitektur auf und war die Grundlage der Implementierung.

## Inhalte

Die folgenden Inhalte werden in der Datei `entwurf.md` dokumentiert:

| Artefakt | Inhalt |
|---|---|
| Klassendiagramm | Klassen, Attribute, Methoden, Beziehungen und Multiplizitäten |
| Sequenzdiagramm | UC-04: Zeitfenster buchen, einschließlich des Falls eines bereits belegten Zeitfensters |
| Aktivitätsdiagramm | UC-05: Buchung stornieren, einschließlich der Prüfung der Berechtigung |
| ER-Diagramm | Datenmodell mit Tabellen, Primär- und Fremdschlüsseln sowie Beziehungen |
| Entwurfsprinzipien | Übersicht der angewandten Prinzipien und ihrer Umsetzung |

Die vier Diagramme sind in Mermaid umgesetzt.

Ergänzend beschreibt [`gestaltungskonzept.md`](gestaltungskonzept.md) die Gestaltung der Oberfläche (Issue #75): Farben und Kontraste, Typografie, Grafiken, Komponenten, responsives Verhalten und Barrierearmut.

## Status
Der Detailentwurf ist mit dem Tag `v0.3` (Commit `a7f425e`, 03.12.2026) abgeschlossen. Während der Implementierung wurde er um Umsetzungsvermerke und freigegebene Konkretisierungen ergänzt (#26 bis #30, #71, #73, #75) und mit #40 um die Bezüge auf UC-01 bis UC-09 (R40-10). Ein menschliches Entwurfsreview ist nicht belegt.

## Weitere Dokumentation
- [Anforderungsdokumentation](../requirements/README.md)
- [Softwarearchitektur](../architecture/README.md)
- [Traceability-Matrix](../traceability.md)
- [KI-Nutzung](../ki-nutzung.md)

**KI-Nutzung:** Gliederungsentwurf mit ChatGPT auf Grundlage des Projektplans; eigene Prüfung durch den Projektverantwortlichen steht noch aus. Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #43 (D-05): Überschrift und Status auf den Ist-Stand gebracht; persönliche Prüfung ausstehend.
