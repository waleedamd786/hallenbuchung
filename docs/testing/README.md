# Testing – HallenBuchung

## Zweck
Dieser Ordner dokumentiert die Qualitätssicherung der Web-Anwendung HallenBuchung. Die Tests sollen zeigen, ob die Anforderungen und Akzeptanzkriterien erfüllt werden.

## Geplante Inhalte

| Datei | Inhalt | Status |
|---|---|---|
| [`testfaelle.md`](testfaelle.md) | Automatisierte Testfälle mit ID, Anforderungsbezug, Vorbedingung, Orakel, tatsächlichem Ergebnis und Urteil; Überdeckung | vorhanden (fortgeschrieben bis #73, 07.12.2026) |
| [`review-checkliste.md`](review-checkliste.md) | Checkliste der statischen QS | vorhanden |
| [`reviewprotokoll-25-31.md`](reviewprotokoll-25-31.md) | KI-unterstütztes Review zu #25/#31/#35 mit Befund-IDs, Korrekturen und offenen Punkten | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-26.md`](reviewprotokoll-26.md) | KI-unterstütztes Review zu #26 (Anmeldung) mit Befunden R26-xx und Checkliste A–J | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-27.md`](reviewprotokoll-27.md) | KI-unterstütztes Review zu #27 (Hallenübersicht) mit Befunden R27-xx und Checkliste A–J | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-28.md`](reviewprotokoll-28.md) | KI-unterstütztes Review zu #28 (Zeitfenster) mit Befunden R28-xx, Checkliste A–J und Qualitätsnachweis NFR-01 | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-29.md`](reviewprotokoll-29.md) | KI-unterstütztes Review zu #29 (Buchen) mit Befunden R29-xx, Checkliste A–J und Qualitätsnachweisen NFR-02, NFR-04, NFR-05, NFR-06; Abschnitt 7 zu REQ-04.4 | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-30.md`](reviewprotokoll-30.md) | KI-unterstütztes Review zu #30 (eigene Buchungen, Stornieren) mit Befunden R30-xx, Checkliste A–J, AK-05.1 bis AK-05.3, gleichzeitigen Stornierungen und NFR-01 bis NFR-06 | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-71.md`](reviewprotokoll-71.md) | KI-unterstütztes Review zu #71 (reale Hallenstandorte) mit Befunden R71-xx, Checkliste A–J, Aktualisierung bestehender Datenbanken und NFR-01 bis NFR-06 | vorhanden; menschliche Prüfung ausstehend |
| [`reviewprotokoll-73.md`](reviewprotokoll-73.md) | KI-unterstütztes Review zu #73 (Postleitzahlsuche) in zwei Durchgängen mit Befunden R73-xx, Checkliste A–J, Wirksamkeitsproben M34 bis M49 und NFR-01 bis NFR-06 | vorhanden; menschliche Prüfung ausstehend |
| [`akzeptanztests.md`](akzeptanztests.md) | Akzeptanztestfälle mit Bezug zu Anforderungen und Akzeptanzkriterien sowie erwarteten und tatsächlichen Ergebnissen | AT-01 (REQ-01) und AT-02 (REQ-02): automatisierte Browserläufe je 8/8; AT-03 (REQ-03): 10/10; AT-04 (REQ-04 einschließlich REQ-04.4, NFR-02: 3 Klicks): 13/13; AT-05 (REQ-05): 12/12, nach den Abschlusskorrekturen 13/13 mit Rückfrage; AT-06 (reale Hallenstandorte, #71): 8/8; AT-07 (Postleitzahlsuche, #73): 10/10; menschliche Ausführung jeweils offen |
| `testbericht.md` | Testvorgehen, Ergebnisse der Teststufen, Testabdeckung, bekannte Fehler und abschließendes Urteil | geplant |

Die automatisierten Unit- und Integrationstests werden im Ordner `tests/` abgelegt. Für die automatisierten Tests sind pytest und für die Messung der Testabdeckung pytest-cov vorgesehen.

## Status
Dieses Inhaltsverzeichnis gehört zum Projektgerüst (Issue #1). Stand 05.12.2026: Für die Datenzugriffsschicht (#25) liegen Integrationstests mit tatsächlichen Ergebnissen vor (55/55 bestanden, siehe `testfaelle.md`). Service-, Routen-, System- und Akzeptanztests folgen mit den weiteren Issues bis Release v0.9. Stand 06.12.2026 (#26): Für die Anmeldung liegen Unit-Tests (TC-45 bis TC-50) und Integrationstests über den Flask-Testclient (TC-51 bis TC-57) vor; insgesamt 77/77 bestanden. Der Akzeptanztest AT-01 lief automatisiert in Headless Chrome (8/8 wie erwartet); die menschliche Ausführung steht aus. Stand 06.12.2026 (#27): Für die Hallenübersicht liegen Unit-Tests (TC-58 bis TC-61) und Integrationstests (TC-62 bis TC-67) vor; insgesamt 93/93 bestanden. AT-02 lief automatisiert in Headless Chrome (8/8 wie erwartet); die menschliche Ausführung steht aus. Stand 07.12.2026 (#28): Für die Zeitfenster liegen Unit-Tests (TC-68 bis TC-72) und Integrationstests (TC-73 bis TC-85, einschließlich NFR-06 und Zeitmessung NFR-01) vor; insgesamt 122/122 bestanden. AT-03 lief automatisiert in Headless Chrome (10/10 wie erwartet); die menschliche Ausführung steht aus. Stand 07.12.2026 (#29): Für das Buchen liegen Unit-Tests des BuchungService (TC-01 bis TC-08) und Integrationstests (TC-22, TC-86 bis TC-98, einschließlich Gleichzeitigkeit NFR-04 und NFR-06) vor; insgesamt 159/159 bestanden, Zweigüberdeckung des BuchungService 100 % (NFR-05). AT-04 lief automatisiert in Headless Chrome (10/10 wie erwartet, 3 Klicks); die menschliche Ausführung steht aus. Stand 07.12.2026 (#29, REQ-04.4): Zusätzlich TC-99 bis TC-105 für vergangene Buchungstage in Europe/Berlin; insgesamt 171/171 bestanden, Zweigüberdeckung des BuchungService allein aus Unit-Tests 8/8 = 100 % (NFR-05). AT-04 erweitert und erneut automatisiert ausgeführt (13/13 wie erwartet, Anwendungsdatum fest 10.12.2026, 3 Klicks); die menschliche Ausführung steht aus. Stand 07.12.2026 (#30): Für eigene Buchungen und Stornieren liegen Unit-Tests (TC-09, TC-10, TC-106 bis TC-109) und Integrationstests (TC-110 bis TC-124, einschließlich gleichzeitiger Stornierungen und NFR-06) vor; insgesamt 206/206 bestanden, Zweigüberdeckung des BuchungService allein aus Unit-Tests 10/10 = 100 % (NFR-05). AT-05 lief automatisiert in Headless Chrome mit getrennten Browser-Kontexten (12/12 wie erwartet); die menschliche Ausführung steht aus. Nach den Abschlusskorrekturen (R30-03 zu große Pfad-IDs, R30-09 Rückfrage) kamen TC-125 bis TC-129 hinzu: 216/216 bestanden, BuchungService weiterhin 10/10, AT-05 13/13. Stand 07.12.2026 (#71): TC-130 bis TC-145 zu den realen Hallenstandorten; 240/240 bestanden, Anweisungen 439/439 und Zweige 58/58, BuchungService 10/10; AT-06 automatisiert 8/8, menschliche Ausführung offen. Stand 07.12.2026 (#73): TC-146 bis TC-171 zur Postleitzahlsuche; 297/297 bestanden, Anweisungen 465/465 und Zweige 64/64, BuchungService 10/10; AT-07 automatisiert 10/10, menschliche Ausführung offen.

## Weitere Dokumentation
- [Anforderungsdokumentation](../requirements/README.md)
- [Detailentwurf](../design/README.md)
- [Traceability-Matrix](../traceability.md)
- [KI-Nutzung](../ki-nutzung.md)

**KI-Nutzung:** Gliederungsentwurf mit ChatGPT auf Grundlage des Projektplans; eigene Prüfung durch den Projektverantwortlichen steht noch aus.
