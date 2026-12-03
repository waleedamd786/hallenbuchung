# Traceability-Matrix – HallenBuchung

**Status:** Arbeitsstand für Release v0.1 (03.12.2026), Issue #12. Die fachlichen Zuordnungen sind vorbereitet. Die abschließende Konsistenzprüfung erfolgt in Issue #13. Architektur, Entwurf, Implementierung und Testnachweise werden in den folgenden Projektphasen ergänzt.

## 1. Zweck

Die Traceability-Matrix dokumentiert die Beziehungen zwischen Quellen, Zielen, Anforderungen, User Stories, Use Cases und den späteren technischen Artefakten. Dadurch lassen sich Anforderungen und ihre Auswirkungen bei Änderungen nachvollziehen.

## 2. Funktionale Anforderungen

| Ziel | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-2 | P; I-01-A8, I-02-A8 (Kontoanmeldung akzeptiert); Testkonten: MVP-Entscheidung | REQ-01 | US-01 | UC-01 | offen | offen | offen | offen |
| Z-1 | P; I-01-A3, I-01-A4, I-02-A4 (allgemeiner Informationsbedarf); Stadtfilter: MVP-Entscheidung | REQ-02 | US-02 | UC-02, UC-08 | offen | offen | offen | offen |
| Z-1 | P; I-01-A4, I-01-A7, I-02-A6, I-02-A7 (Verfügbarkeit und feste Zeitfenster); Dauer und Uhrzeiten: MVP-Entscheidung | REQ-03 | US-03 | UC-03 | offen | offen | offen | offen |
| Z-2, Z-2.1, Z-3, Z-3.1 | P; I-01-A2, I-01-A3, I-01-A4, I-02-A2, I-02-A6 (Buchungsbedarf); Doppelbuchungsschutz: MVP-Entscheidung | REQ-04 | US-04 | UC-04, UC-07 | offen | offen | offen | offen |
| Z-2 | P; MVP-Entscheidung; I-02-A6 nur indirekter Bezug zu kurzfristigen Ausfällen | REQ-05 | US-05 | UC-05, UC-06 | offen | offen | offen | offen |

Alle fünf Must-Anforderungen tragen mittelbar zum Oberziel Z-0 bei. Z-3.2 bleibt eine alternative Lösung außerhalb des MVP. UC-07 (Verfügbarkeit prüfen) und UC-08 (Stadtfilter anwenden) konkretisieren die bestehenden Anforderungen und sind keine zusätzlichen Kernfunktionen.

### Akzeptanzkriterien und Abhängigkeiten

| Anforderung | Vorhandene Akzeptanzkriterien | Fachlicher Zusammenhang |
|---|---|---|
| REQ-01 | AK-01.1, AK-01.2 | Anmeldung als Voraussetzung für geschützte Buchungsfunktionen |
| REQ-02 | AK-02.1, AK-02.2 | Hallenauswahl für REQ-03 und REQ-04 |
| REQ-03 | AK-03.1, AK-03.2 | Anzeige der Verfügbarkeit; Grundlage für REQ-04 |
| REQ-04 | AK-04.1 bis AK-04.4 | Gültige Anmeldung (REQ-01), Halle und Zeitfenster (REQ-02/03); verändert die Verfügbarkeit |
| REQ-05 | AK-05.1 bis AK-05.3 | Anmeldung (REQ-01) und bestehende Buchung (REQ-04); Stornierung gibt das Zeitfenster für REQ-03/04 wieder frei |

Akzeptanzkriterien sind geplante Prüfbedingungen und keine bereits ausgeführten Tests. Konkrete Testfall-IDs und Ergebnisse werden später ergänzt.

## 3. Nichtfunktionale Anforderungen

Die sechs NFRs stammen aus dem Gesamtplan vom 28.11.2026 und sind in [05-nfr.md](requirements/05-nfr.md) festgelegt. Die folgenden fachlichen Zuordnungen beziehen sich auf die betroffenen Funktionen; querschnittliche Qualitätsanforderungen benötigen keine eigene User Story.

| Ziel / Bezug | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-1 | P | NFR-01 – Zeitverhalten | US-03 | UC-03 | offen | offen | offen | offen |
| Z-2.1 | P | NFR-02 – Bedienbarkeit | US-04 | UC-04 | offen | offen | offen | offen |
| Z-2 (unterstützend) | P | NFR-03 – Sicherheit | US-01 | UC-01 | offen | offen | offen | offen |
| Z-3, Z-3.1 | P | NFR-04 – Korrektheit | US-04 | UC-04, UC-07 | offen | offen | offen | offen |
| Querschnitt (Buchungslogik) | P | NFR-05 – Testbarkeit | – | – | offen | offen | offen | offen |
| Querschnitt (Zeitfenstermodell) | P | NFR-06 – Änderbarkeit | US-03, US-04 (betroffen) | UC-03, UC-04 (betroffen) | offen | offen | offen | offen |

### Vorgesehene Qualitätsnachweise

| NFR | Geplante Überprüfung |
|---|---|
| NFR-01 | Anzeige der freien Zeitfenster innerhalb von höchstens 1 Sekunde; Messbedingungen im Testentwurf festlegen. |
| NFR-02 | Höchstens 3 Klicks für eine Buchung nach der Anmeldung; Ausgangspunkt und Zählweise im UI-/Testentwurf festlegen. |
| NFR-03 | Überprüfen, dass Passwörter ausschließlich als Hash gespeichert werden. |
| NFR-04 | Gleichzeitige Buchungsversuche für dasselbe freie Zeitfenster prüfen: genau eine erfolgreiche Buchung; Bezug zu REQ-04.2 und AK-04.4. |
| NFR-05 | Mindestens 80 % Zweigüberdeckung im BuchungService anhand des Testberichts nachweisen. |
| NFR-06 | Neue Zeitfenstereinteilung durch geänderte Startdaten und angepasste Tests ohne Änderung an Klassen oder Methoden nachweisen. |

Die geplanten Architekturentscheidungen und Testverweise stehen in der NFR-Dokumentation. Ihre konkrete Verknüpfung erfolgt in den jeweiligen Projektphasen. NFR-04 konkretisiert die bereits vorhandene funktionale Korrektheitsregel; NFR-05 ist zugleich ein Qualitätssicherungsziel. Die IDs bleiben gemäß Gesamtplan erhalten. Für die NFRs ist keine gesonderte MoSCoW-Priorisierung vorgesehen.

## 4. MVP-Abgrenzung

| ID | Anforderung | Priorität | Begründung |
|---|---|---|---|
| REQ-06 | Registrierung neuer Nutzer | Won't | Vorhandene Testkonten genügen für den geplanten Funktionsnachweis. |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter | Won't | Hallen werden als Startdaten bereitgestellt. |
| REQ-08 | Bezahlung, E-Mail und Kartenansicht | Won't | Außerhalb des begrenzten Projektumfangs. |

Für REQ-06 bis REQ-08 sind in dieser Projektversion keine Implementierungs- oder Testzuordnungen vorgesehen.

Der MVP-Ausgangsstand umfasst fünf feste Zeitfenster von je 60 Minuten zwischen 17:00 und 22:00 Uhr. Beide Interviewpartner nannten 90 Minuten als gewünschte Nutzungsdauer (I-01-A5, I-02-A5). Dieser Wunsch bleibt ein dokumentierter Erweiterungsbedarf und ändert den aktuellen Ausgangsstand nicht. Eine frühere 90-Minuten-Variante ist kein verbindlicher Bestandteil dieser Matrix. Weitere Interviewwünsche werden in der Erhebung dokumentiert, ohne sie als verbindliche MVP-Anforderungen auszugeben.

## 5. Quellen und Verweise

- **P:** HallenBuchung-Gesamtplan vom 28.11.2026 (aktuelle Fassung mit sechs NFRs).
- [Produktvision](requirements/01-einleitung.md)
- [Stakeholderanalyse](requirements/02-stakeholder.md)
- [Ziele und Zielbaum](requirements/03-ziele.md)
- [Epics, User Stories und funktionale Anforderungen](requirements/04-1-epics-user-stories.md)
- [Use Cases und Diagramm](requirements/04-2-use-cases.md)
- [Nichtfunktionale Anforderungen und Randbedingungen](requirements/05-nfr.md)
- [Interview I-01](requirements/erhebung/interview-01.md)
- [Interview I-02](requirements/erhebung/interview-02.md)
- [Gemeinsame Interviewauswertung](requirements/erhebung/auswertung.md)

I-01-A… und I-02-A… bezeichnen die jeweiligen dokumentierten Interviewantworten. Eine bestätigte Interviewaussage ist nicht automatisch eine freigegebene Systemanforderung. Insbesondere Testkonten, Stadtfilter, die konkrete Zeitfenstereinteilung, Doppelbuchungsschutz und die Verwaltung eigener Buchungen sind MVP-Ausgestaltungen.

## 6. Pflege der Matrix

- **v0.1:** Ziele, Quellen, Anforderungen, User Stories und Use Cases zuordnen und auf Konsistenz prüfen.
- **v0.2:** Architekturartefakte und Architekturentscheidungen verknüpfen.
- **v0.3:** Entwurfsartefakte verknüpfen.
- **v0.9:** Implementierung und Testfälle zuordnen.
- **v1.0:** Vollständigkeit und Konsistenz prüfen.

`offen` bezeichnet eine erst in einer späteren Projektphase zu konkretisierende Zuordnung. `–` bedeutet, dass für den betreffenden Bezug keine eigene Zuordnung erforderlich ist. Bei Änderungen werden alle betroffenen Verweise aktualisiert. Der endgültige Abgleich mit den aktuellen Dateien im Repository, insbesondere der Interviewauswertung, den User Stories und den Use Cases, erfolgt vor Release v0.1.

---

**KI-Nutzung:** Erstellung und Überarbeitung der Matrix mit ChatGPT anhand des Gesamtplans, der dokumentierten Interviews und der vorhandenen Anforderungsartefakte. Die fachlichen NFR-Bezüge und die vorgesehenen Prüfungen wurden als nachvollziehbare Zuordnungsvorschläge ergänzt. Die fachliche Prüfung und Freigabe erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzung](ki-nutzung.md).
