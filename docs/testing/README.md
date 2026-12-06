# Testing – HallenBuchung

## Zweck
Dieser Ordner dokumentiert die Qualitätssicherung der Web-Anwendung HallenBuchung. Die Tests sollen zeigen, ob die Anforderungen und Akzeptanzkriterien erfüllt werden.

## Geplante Inhalte

| Datei | Inhalt | Status |
|---|---|---|
| [`testfaelle.md`](testfaelle.md) | Automatisierte Testfälle mit ID, Anforderungsbezug, Vorbedingung, Orakel, tatsächlichem Ergebnis und Urteil; Überdeckung | vorhanden (Datenzugriffsschicht, 05.12.2026) |
| [`review-checkliste.md`](review-checkliste.md) | Checkliste der statischen QS | vorhanden |
| [`reviewprotokoll-25-31.md`](reviewprotokoll-25-31.md) | KI-unterstütztes Review zu #25/#31/#35 mit Befund-IDs, Korrekturen und offenen Punkten | vorhanden; menschliche Prüfung ausstehend |
| `akzeptanztests.md` | Akzeptanztestfälle mit Bezug zu Anforderungen und Akzeptanzkriterien sowie erwarteten und tatsächlichen Ergebnissen | geplant |
| `testbericht.md` | Testvorgehen, Ergebnisse der Teststufen, Testabdeckung, bekannte Fehler und abschließendes Urteil | geplant |

Die automatisierten Unit- und Integrationstests werden im Ordner `tests/` abgelegt. Für die automatisierten Tests sind pytest und für die Messung der Testabdeckung pytest-cov vorgesehen.

## Status
Dieses Inhaltsverzeichnis gehört zum Projektgerüst (Issue #1). Stand 05.12.2026: Für die Datenzugriffsschicht (#25) liegen Integrationstests mit tatsächlichen Ergebnissen vor (55/55 bestanden, siehe `testfaelle.md`). Service-, Routen-, System- und Akzeptanztests folgen mit den weiteren Issues bis Release v0.9.

## Weitere Dokumentation
- [Anforderungsdokumentation](../requirements/README.md)
- [Detailentwurf](../design/README.md)
- [Traceability-Matrix](../traceability.md)
- [KI-Nutzung](../ki-nutzung.md)

**KI-Nutzung:** Gliederungsentwurf mit ChatGPT auf Grundlage des Projektplans; eigene Prüfung durch den Projektverantwortlichen steht noch aus.
