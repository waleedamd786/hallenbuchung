# Traceability-Matrix – HallenBuchung

**Status:** Die Zuordnungen bis zum Detailentwurf sind mit den Releases v0.1, v0.2 und v0.3 (Issues #19 bis #24) veröffentlicht. Die Entwurfsspalte enthält Verweise für alle fünf Must-Anforderungen und sechs NFRs. **Ergänzung 05.12.2026 (Issues #25, #31, #35):** Für die Datenzugriffsschicht sind Code und Integrationstests eingetragen und als *teilweise* gekennzeichnet; Services, Routen und Oberfläche sind noch nicht implementiert. NFR-01, NFR-02 und NFR-05 bleiben offen. **Ergänzung 06.12.2026:** REQ-01 (#26) und REQ-02 (#27) sind mit Code und Tests eingetragen; REQ-03 bis REQ-05 folgen. **Ergänzung 07.12.2026:** REQ-03 (#28) mit Code und Tests eingetragen; NFR-01 unter dokumentierten Bedingungen nachgewiesen, NFR-06 in der Anzeige ergänzt.

## 1. Zweck

Die Traceability-Matrix dokumentiert die Beziehungen zwischen Quellen, Zielen, Anforderungen, User Stories, Use Cases und den späteren technischen Artefakten. Dadurch lassen sich Anforderungen und ihre Auswirkungen bei Änderungen nachvollziehen.

## 2. Funktionale Anforderungen

| Ziel | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-2 | P; I-01-A8, I-02-A8 (Kontoanmeldung akzeptiert); Testkonten: MVP-Entscheidung | REQ-01 | US-01 | UC-01 | [Architektur](architecture/architektur.md) (Anmeldung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (AnmeldungService, NutzerRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (nutzer) | umgesetzt (#26): AnmeldungService in [anmeldung_service.py](../src/hallenbuchung/services/anmeldung_service.py); Routen `/anmelden` und `/abmelden` (Abmelden als Ergänzung ohne eigene Anforderung) in [routes.py](../src/hallenbuchung/routes.py); `create_app()` mit CSRF-Schutz in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); Templates in [templates/](../src/hallenbuchung/templates/); NutzerRepository einschließlich `finde` in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py); Demo-Konten in [schema.sql](../src/hallenbuchung/schema.sql) | teilweise: automatisiert TC-36 bis TC-38 (Repository) und TC-45 bis TC-57 (Service, Flask-Testclient) ([Testfälle](testing/testfaelle.md)); AK-01.1 nur für den Anmeldestatus (Buchungsfunktionen mit #29); Akzeptanztest [AT-01](testing/akzeptanztests.md): automatisierter Browserlauf 8/8, menschliche Ausführung offen |
| Z-1 | P; I-01-A3, I-01-A4, I-02-A4 (allgemeiner Informationsbedarf); Stadtfilter: MVP-Entscheidung | REQ-02 | US-02 | UC-02, UC-08 | [Architektur](architecture/architektur.md) (Hallen); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService, HalleRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (halle) | umgesetzt (#27): HallenService mit `hallen_anzeigen` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py); Hallenübersicht mit Stadtfilter (GET-Parameter `stadt`) als Startseite `/` in [routes.py](../src/hallenbuchung/routes.py) und [start.html](../src/hallenbuchung/templates/start.html); Zusammenbau in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); HalleRepository und SqliteHalleRepository unverändert in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py) | automatisiert: TC-29 bis TC-31 (Repository), TC-58 bis TC-61 (Service mit Testattrappe), TC-62 bis TC-67 (Flask-Testclient) ([Testfälle](testing/testfaelle.md)); Akzeptanztest [AT-02](testing/akzeptanztests.md): automatisierter Browserlauf 8/8, menschliche Ausführung offen |
| Z-1 | P; I-01-A4, I-01-A7, I-02-A6, I-02-A7 (Verfügbarkeit und feste Zeitfenster); Dauer und Uhrzeiten: MVP-Entscheidung | REQ-03 | US-03 | UC-03 | [Architektur](architecture/architektur.md) (Hallen); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService, ZeitfensterRepository, BuchungRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [Qualitätsnachweise](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#28): HallenService mit `zeitfenster_anzeigen`, `ist_belegt` und `halle_anzeigen` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py); Route `GET /hallen/<id>/zeitfenster?datum=JJJJ-MM-TT` in [routes.py](../src/hallenbuchung/routes.py); [zeitfenster.html](../src/hallenbuchung/templates/zeitfenster.html) und Link in [start.html](../src/hallenbuchung/templates/start.html); Zusammenbau in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); ZeitfensterRepository, BuchungRepository (`ist_belegt`) und HalleRepository (`finde`) unverändert in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py); ADR-01 bis ADR-03 | automatisiert: TC-20, TC-32 bis TC-35 (Repository), TC-68 bis TC-72 (Service mit Testattrappen), TC-73 bis TC-85 (Flask-Testclient; AK-03.1: TC-73, AK-03.2: TC-74) ([Testfälle](testing/testfaelle.md)); Akzeptanztest [AT-03](testing/akzeptanztests.md): automatisierter Browserlauf 10/10, menschliche Ausführung offen |
| Z-2, Z-2.1, Z-3, Z-3.1 | P; I-01-A2, I-01-A3, I-01-A4, I-02-A2, I-02-A6 (Buchungsbedarf); Doppelbuchungsschutz: MVP-Entscheidung | REQ-04 | US-04 | UC-04, UC-07 | [Architektur](architecture/architektur.md) (Buchung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (BuchungService); [Sequenzdiagramm UC-04](design/entwurf.md#3-sd-zeitfenster-buchen-uc-04); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [Qualitätsnachweise](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | teilweise (Datenzugriff): `speichere` mit UNIQUE-Regel ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py), [schema.sql](../src/hallenbuchung/schema.sql)); BuchungService und Route offen | teilweise: TC-20, TC-21, TC-23 bis TC-28 ([Testfälle](testing/testfaelle.md)); TC-01 bis TC-08 und TC-22 offen |
| Z-2 | P; MVP-Entscheidung; I-02-A6 nur indirekter Bezug zu kurzfristigen Ausfällen | REQ-05 | US-05 | UC-05, UC-06 | [Architektur](architecture/architektur.md) (Buchung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (BuchungService, BuchungRepository); [Aktivitätsdiagramm UC-05](design/entwurf.md#4-aktivitätsdiagramm--buchung-stornieren-uc-05); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) | teilweise (Datenzugriff): `liste_fuer_nutzer`, `loesche_eigene` ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)); BuchungService und Route offen | teilweise: TC-39 bis TC-42 ([Testfälle](testing/testfaelle.md)); TC-09, TC-10 offen |

Alle fünf Must-Anforderungen tragen mittelbar zum Oberziel Z-0 bei. Z-3.2 bleibt eine alternative Lösung außerhalb des MVP. UC-07 (Verfügbarkeit prüfen) und UC-08 (Stadtfilter anwenden) konkretisieren die bestehenden Anforderungen und sind keine zusätzlichen Kernfunktionen.

### Akzeptanzkriterien und Abhängigkeiten

| Anforderung | Vorhandene Akzeptanzkriterien | Fachlicher Zusammenhang |
|---|---|---|
| REQ-01 | AK-01.1, AK-01.2 | Anmeldung als Voraussetzung für geschützte Buchungsfunktionen |
| REQ-02 | AK-02.1, AK-02.2 | Hallenauswahl für REQ-03 und REQ-04 |
| REQ-03 | AK-03.1, AK-03.2 | Anzeige der Verfügbarkeit; Grundlage für REQ-04 |
| REQ-04 | AK-04.1 bis AK-04.4 | Gültige Anmeldung (REQ-01), Halle und Zeitfenster (REQ-02/03); verändert die Verfügbarkeit |
| REQ-05 | AK-05.1 bis AK-05.3 | Anmeldung (REQ-01) und bestehende Buchung (REQ-04); Stornierung gibt das Zeitfenster für REQ-03/04 wieder frei |

Akzeptanzkriterien sind Prüfbedingungen und keine bereits ausgeführten Tests. Ausgeführte Testfälle mit IDs und Ergebnissen stehen in [testfaelle.md](testing/testfaelle.md); bisher betreffen sie nur die Datenzugriffsschicht.

## 3. Nichtfunktionale Anforderungen

Die sechs NFRs stammen aus dem Gesamtplan vom 28.11.2026 und sind in [05-nfr.md](requirements/05-nfr.md) festgelegt. Die folgenden fachlichen Zuordnungen beziehen sich auf die betroffenen Funktionen; querschnittliche Qualitätsanforderungen benötigen keine eigene User Story.

| Ziel / Bezug | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-1 | P | NFR-01 – Zeitverhalten | US-03 | UC-03 | [ADR-02](architecture/adr/ADR-02-sqlite.md); [Architektur](architecture/architektur.md) (Abschnitt 6); [Verteilung](architecture/verteilung.drawio.svg); [QS-01](architecture/qualitaetsszenarien.md#qs-01--zeitverhalten) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [QS-01 / Messung](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#28): Zeitfensteransicht über HallenService und indexgestützte Belegungsprüfung ([routes.py](../src/hallenbuchung/routes.py), [hallen_service.py](../src/hallenbuchung/services/hallen_service.py)); keine Optimierung nötig | nachgewiesen unter dokumentierten Bedingungen: TC-85 (1.000 Buchungen, 20 Messungen über den Flask-Testclient, Maximum 2,99 ms) und informative Browsermessung im AT-03-Lauf (Maximum 10,3 ms) ([Reviewprotokoll #28](testing/reviewprotokoll-28.md), Abschnitt 4) |
| Z-2.1 | P | NFR-02 – Bedienbarkeit | US-04 | UC-04 | [Architektur](architecture/architektur.md) (Abschnitt 6, Web-Oberfläche); [QS-02](architecture/qualitaetsszenarien.md#qs-02--bedienbarkeit) | [QS-02 / UI-Entwurf](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | offen | offen |
| Z-2 (unterstützend) | P | NFR-03 – Sicherheit | US-01 | UC-01 | [Architektur](architecture/architektur.md) (Abschnitt 6, Passwort-Hashing); [QS-03](architecture/qualitaetsszenarien.md#qs-03--sicherheit) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (AnmeldungService); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (passwort_hash); [QS-03](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt: Werkzeug-Hashes der Demo-Konten in [schema.sql](../src/hallenbuchung/schema.sql); Hashvergleich mit `check_password_hash` und Dummy-Hashprüfung in [anmeldung_service.py](../src/hallenbuchung/services/anmeldung_service.py) (#26) | TC-36, TC-37 (gespeicherte Hashes), TC-45 bis TC-49 und TC-53 (Anmeldung, kein Hash in Antworten) ([Testfälle](testing/testfaelle.md)); AT-01 automatisiert 8/8, menschlich offen |
| Z-3, Z-3.1 | P | NFR-04 – Korrektheit | US-04 | UC-04, UC-07 | [ADR-02](architecture/adr/ADR-02-sqlite.md); [Architektur](architecture/architektur.md) (Abschnitt 6, Doppelbuchungsschutz); [QS-04](architecture/qualitaetsszenarien.md#qs-04--korrektheit) | [Sequenzdiagramm UC-04](design/entwurf.md#3-sd-zeitfenster-buchen-uc-04); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (UNIQUE); [QS-04](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | teilweise (Datenzugriff): UNIQUE-Regel in [schema.sql](../src/hallenbuchung/schema.sql), atomares `speichere` ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)) | teilweise: TC-21, TC-23 auf Repository-Ebene ([Testfälle](testing/testfaelle.md)); AK-04.4 auf Service-/Request-Ebene offen |
| Querschnitt (Buchungslogik) | P | NFR-05 – Testbarkeit | – | – | [ADR-01](architecture/adr/ADR-01-schichten.md); [Architektur](architecture/architektur.md) (Abschnitt 2 und 6); [QS-05](architecture/qualitaetsszenarien.md#qs-05--testbarkeit) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (Repository-Schnittstellen); [Entwurfsprinzipien](design/entwurf.md#6-entwurfsprinzipien-und-entwurfsmuster); [QS-05](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | offen | offen |
| Querschnitt (Zeitfenstermodell) | P | NFR-06 – Änderbarkeit | US-03, US-04 (betroffen) | UC-03, UC-04 (betroffen) | [ADR-03](architecture/adr/ADR-03-zeitfenster.md); [Architektur](architecture/architektur.md) (Abschnitt 6); [QS-06](architecture/qualitaetsszenarien.md#qs-06--änderbarkeit) | [Datenmodell und Startdaten](design/entwurf.md#5-er-diagramm-und-datenmodell); [Entwurfsprinzipien](design/entwurf.md#6-entwurfsprinzipien-und-entwurfsmuster); [QS-06](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | teilweise: datengetriebenes SqliteZeitfensterRepository ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)), Startdaten in [schema.sql](../src/hallenbuchung/schema.sql) | teilweise: TC-44 mit alternativen Startdaten auf Repository-Ebene, TC-84 in der Zeitfensteransicht ohne Codeänderung ([Testfälle](testing/testfaelle.md)); Buchung über die Oberfläche offen (#29) |

### Vorgesehene Qualitätsnachweise

| NFR | Geplante Überprüfung |
|---|---|
| NFR-01 | Anzeige der freien Zeitfenster innerhalb von höchstens 1 Sekunde; Messbedingungen im Testentwurf festlegen. |
| NFR-02 | Höchstens 3 Klicks für eine Buchung nach der Anmeldung; Ausgangspunkt und Zählweise im UI-/Testentwurf festlegen. |
| NFR-03 | Überprüfen, dass Passwörter ausschließlich als Hash gespeichert werden. |
| NFR-04 | Gleichzeitige Buchungsversuche für dasselbe freie Zeitfenster prüfen: genau eine erfolgreiche Buchung; Bezug zu REQ-04.2 und AK-04.4. |
| NFR-05 | Mindestens 80 % Zweigüberdeckung im BuchungService anhand des Testberichts nachweisen. |
| NFR-06 | Neue Zeitfenstereinteilung durch geänderte Startdaten und angepasste Tests ohne Änderung an Klassen oder Methoden nachweisen. |

Die Architekturentscheidungen und die ergänzenden [Qualitätsszenarien](architecture/qualitaetsszenarien.md) sind in der Architekturspalte verknüpft. Die Qualitätsszenarien sind mit Release v0.2 veröffentlicht. Die Verweise dokumentieren geplante Architekturmaßnahmen, keine bereits erreichte Qualität. Die Entwurfsverweise sind ergänzt; Code- und Testverweise sind für die Datenzugriffsschicht teilweise eingetragen und werden in den folgenden Phasen vervollständigt. NFR-04 konkretisiert die bereits vorhandene funktionale Korrektheitsregel; NFR-05 ist zugleich ein Qualitätssicherungsziel. Die IDs bleiben gemäß Gesamtplan erhalten. Für die NFRs ist keine gesonderte MoSCoW-Priorisierung vorgesehen.

## 4. MVP-Abgrenzung

| ID | Anforderung | Priorität | Begründung |
|---|---|---|---|
| REQ-06 | Registrierung neuer Nutzer | Won't | Vorhandene Testkonten genügen für den geplanten Funktionsnachweis. |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter | Won't | Hallen werden als Startdaten bereitgestellt. |
| REQ-08 | Bezahlung, E-Mail und Kartenansicht | Won't | Außerhalb des begrenzten Projektumfangs. |

Für REQ-06 bis REQ-08 sind in dieser Projektversion keine Implementierungs- oder Testzuordnungen vorgesehen.

Der MVP-Ausgangsstand umfasst fünf feste Zeitfenster von je 60 Minuten zwischen 17:00 und 22:00 Uhr. Beide Interviewpartner nannten 90 Minuten als gewünschte Nutzungsdauer (I-01-A5, I-02-A5). Dieser Wunsch bleibt ein dokumentierter Erweiterungsbedarf und ändert den aktuellen Ausgangsstand nicht. Eine frühere 90-Minuten-Variante ist kein verbindlicher Bestandteil dieser Matrix. Weitere Interviewwünsche werden in der Erhebung dokumentiert, ohne sie als verbindliche MVP-Anforderungen auszugeben.

## 5. Quellen und Verweise

- [Detailentwurf v0.3](design/entwurf.md) mit vier Diagrammen und Entwurfsprinzipien.
- [Qualitätsszenarien](architecture/qualitaetsszenarien.md).

- [Softwarearchitektur](architecture/architektur.md)
- [UML-Komponentendiagramm](architecture/komponenten.drawio.svg) und [UML-Verteilungsdiagramm](architecture/verteilung.drawio.svg)
- [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md)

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

`offen` bezeichnet eine erst in einer späteren Projektphase zu konkretisierende Zuordnung. `–` bedeutet, dass für den betreffenden Bezug keine eigene Zuordnung erforderlich ist. Bei Änderungen werden alle betroffenen Verweise aktualisiert. Die Prüfung der Architekturzuordnungen wurde vom Projektverantwortlichen am 03.12.2026 bestätigt. Die ADRs stehen auf „Akzeptiert“. Die Entwurfszuordnungen sind mit Release v0.3 veröffentlicht.

---

**KI-Nutzung:** Erstellung und Überarbeitung der Matrix mit ChatGPT anhand des Gesamtplans, der dokumentierten Interviews und der vorhandenen Anforderungsartefakte. Die fachlichen NFR-Bezüge und die vorgesehenen Prüfungen wurden als nachvollziehbare Zuordnungsvorschläge ergänzt. Am 03.12.2026 ergänzte ChatGPT die Architekturspalte auf Grundlage von architektur.md und ADR-01 bis ADR-03. Die fachliche Prüfung und Freigabe wurden vom Projektverantwortlichen am 03.12.2026 bestätigt. ChatGPT unterstützte bei der Statusaktualisierung. ChatGPT ergänzte am 03.12.2026 die sechs Szenarioverweise; die Ergänzung ist noch fachlich zu prüfen. Am 03.12.2026 unterstützte ChatGPT die Zuordnung der elf Anforderungen zum Detailentwurf. Die fachliche Prüfung der neuen Zuordnungen erfolgt im Entwurfsreview (#24). Am 06.12.2026 trug Claude Code (Opus) die Code- und Testnachweise zu REQ-01 (#26) und REQ-02 (#27) ein, am 07.12.2026 zu REQ-03, NFR-01 und NFR-06 (#28); deren Prüfung durch den Projektverantwortlichen steht aus. Details: [KI-Nutzung](ki-nutzung.md).
