# Qualitätsszenarien – HallenBuchung

**Status:** Ergänzungsentwurf zur Architektur v0.2 (03.12.2026), zur fachlichen Prüfung. Die sechs Szenarien konkretisieren die bestehenden NFRs; sie führen keine neuen Anforderungen oder Architekturentscheidungen ein. Alle Nachweise sind geplant, nicht ausgeführt.

## 1. Zweck und Vorgehen

Die Qualitätsszenarien beschreiben einen konkreten Auslöser, die betroffene Komponente, die erwartete Reaktion und ein messbares Reaktionsmaß. Ergänzend werden Reizquelle und Umgebung angegeben. Die Zuordnung von Szenario, Taktik und Architekturmuster folgt dem Vorgehen des Attribute-Driven Design (ADD) aus Kapitel 3, Folien 77–80. Die bereits dokumentierten Architekturentscheidungen werden anhand dieser Szenarien nachvollziehbar gemacht; es wird keine nachträgliche historische ADD-Durchführung behauptet.

Grundlage: [NFR-01 bis NFR-06](../requirements/05-nfr.md), [Architektur](architektur.md), insbesondere Abschnitt 6, sowie die [Traceability-Matrix](../traceability.md).

## 2. Qualitätsszenarien

### QS-01 – Zeitverhalten

**Bezug:** NFR-01, REQ-03, UC-03, Z-1.

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Gast oder angemeldeter Nutzer. |
| Reiz | Eine Halle und ein gültiges Datum werden ausgewählt; die Verfügbarkeit wird angefordert. |
| Umgebung | Lokale Demonstrationsumgebung im Normalbetrieb mit dokumentierten Startdaten und vorhandenen Buchungen. |
| Artefakt | Web-Oberfläche, HallenService, Datenzugriff und SQLite. |
| Reaktion | Die Anwendung ermittelt die Belegung der Halle am gewählten Datum und zeigt die Zeitfenster mit korrektem Verfügbarkeitsstatus an. |
| Reaktionsmaß | Höchstens 1 Sekunde vom Auslösen der Verfügbarkeitsabfrage bis zur sichtbaren Anzeige der Ergebnisse. |

**Taktik → Architektur:** Gezielte Abfrage nach Halle und Datum, lokale relationale Speicherung und Nutzung der Indexstruktur → geschichteter Monolith mit SQLite ([ADR-02](adr/ADR-02-sqlite.md)).

**Geplanter Nachweis:** Ende-zu-Ende-Zeitmessung im Browser; Testumgebung, Datenbestand und Messverfahren im Testentwurf festhalten.

### QS-02 – Bedienbarkeit

**Bezug:** NFR-02, REQ-04, UC-04, Z-2.1.

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Angemeldeter Nutzer. |
| Reiz | Der Nutzer möchte ein freies Zeitfenster einer Halle buchen. |
| Umgebung | Normalbetrieb; gültige Anmeldung und mindestens ein buchbares Zeitfenster. |
| Artefakt | Web-Oberfläche und BuchungService. |
| Reaktion | Die Oberfläche ermöglicht Hallen- und Zeitfensterauswahl sowie die erfolgreiche Buchung ohne zusätzliche verpflichtende Bestätigungsseite. |
| Reaktionsmaß | Höchstens 3 Klicks nach der Anmeldung bis zur erfolgreichen Buchung. |

**Taktik → Architektur:** Kurzer Interaktionspfad mit fachlicher Verarbeitung im Service → getrennte Präsentations- und Geschäftslogik ([Architektur, Abschnitt 6](architektur.md#6-architekturmaßnahmen-für-qualitätsanforderungen)).

**Geplanter Nachweis:** Den gesamten Buchungsablauf nach der Anmeldung durchführen und alle notwendigen Klicks zählen. Ausgangspunkt, Datums-/Hallenauswahl und Zählweise im UI-/Testentwurf festlegen; erforderliche Interaktionen dürfen nicht ausgeblendet werden. Die konkrete Bedienoberfläche ist noch zu entwerfen.

### QS-03 – Sicherheit

**Bezug:** NFR-03, REQ-01, UC-01.

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Projektverantwortlicher beim Einrichten von Testkonten; Nutzer bei der Anmeldung. |
| Reiz | Ein Testkonto wird über Startdaten eingerichtet und anschließend werden Zugangsdaten bei der Anmeldung eingegeben. |
| Umgebung | Initialisierung und Normalbetrieb der lokalen Demonstrationsumgebung. |
| Artefakt | AnmeldungService, NutzerRepository und persistente Nutzerdaten. |
| Reaktion | Das Passwort wird als Hash gespeichert. Bei der Anmeldung prüft der Service das eingegebene Passwort gegen den gespeicherten Hash. |
| Reaktionsmaß | 0 als Klartext gespeicherte Passwörter; alle gespeicherten Passwortwerte sind Hashes. |

**Taktik → Architektur:** Schutz gespeicherter Zugangsdaten durch Passwort-Hashing mit Werkzeug (`generate_password_hash`, `check_password_hash`) → Authentifizierung in der Geschäftslogik und gekapselter Datenzugriff ([Architektur, Abschnitt 6](architektur.md#6-architekturmaßnahmen-für-qualitätsanforderungen)).

**Geplanter Nachweis:** Persistente Passwortwerte der Testkonten prüfen; Anmeldung mit korrektem und falschem Passwort testen. Keine öffentliche Registrierung voraussetzen. Der Nachweis betrifft die Passwortspeicherung, nicht die vollständige Sicherheit eines Produktivsystems.

### QS-04 – Korrektheit

**Bezug:** NFR-04, REQ-04, UC-04, UC-07, AK-04.4, Z-3, Z-3.1.

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Zwei angemeldete Nutzer mit gültigen Buchungsanfragen. |
| Reiz | Beide versuchen gleichzeitig, dieselbe Halle am selben Datum für dasselbe zunächst freie Zeitfenster zu buchen. |
| Umgebung | Normalbetrieb mit konkurrierenden Schreibzugriffen auf dieselbe SQLite-Datenbank. |
| Artefakt | BuchungService, BuchungRepository und SQLite-Datenbank. |
| Reaktion | Genau eine Buchung wird gespeichert. Die andere Anfrage erhält eine verständliche Konfliktrückmeldung; keine zweite Buchung bleibt gespeichert. |
| Reaktionsmaß | Genau 1 erfolgreiche Buchung und genau 1 gespeicherte Buchung für die Kombination aus Halle, Datum und Zeitfenster; 0 Doppelbuchungen. |

**Taktik → Architektur:** Zentrale Konfliktprüfung, transaktionales Speichern, `UNIQUE`-Regel und geeignete Fehlerbehandlung → geschichteter Monolith mit zentralem Datenzugriff ([ADR-02](adr/ADR-02-sqlite.md)).

**Geplanter Nachweis:** TC-21 prüft die Eindeutigkeitsregel in SQLite. Zusätzlich konkurrierende gültige Anfragen entsprechend AK-04.4 mit getrennten Verbindungen prüfen, Datenbestand und beide Rückmeldungen kontrollieren. Die Behandlung von SQLite-Schreibsperren ist im Detailentwurf festzulegen.

### QS-05 – Testbarkeit

**Bezug:** NFR-05, Buchungslogik (REQ-04 und REQ-05).

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Projektverantwortlicher bzw. automatisierte Testausführung. |
| Reiz | Unit-Tests für die Geschäftslogik des BuchungService werden ausgeführt. |
| Umgebung | Isolierte Testumgebung ohne Browser und ohne echte SQLite-Datenbank für die Unit-Tests. |
| Artefakt | BuchungService und Repository-Schnittstellen. |
| Reaktion | Die Geschäftslogik ist mit Testattrappen prüfbar; Tests erfassen erfolgreiche und alternative Ablaufzweige. |
| Reaktionsmaß | Mindestens 80 % Zweigüberdeckung im BuchungService. |

**Taktik → Architektur:** Kopplung reduzieren, Datenzugriff hinter Schnittstellen kapseln und Testattrappen verwenden → Schichtenarchitektur ([ADR-01](adr/ADR-01-schichten.md)).

**Geplanter Nachweis:** Unit-Tests mit `pytest --cov=hallenbuchung --cov-branch` ausführen und die Zweigüberdeckung des BuchungService gezielt im Bericht auswerten. Ein globaler Überdeckungswert allein genügt nicht.

### QS-06 – Änderbarkeit

**Bezug:** NFR-06, REQ-03, REQ-04, UC-03, UC-04.

| Bestandteil | Beschreibung |
|---|---|
| Reizquelle | Projektverantwortlicher. |
| Reiz | Für einen Änderbarkeitstest soll eine alternative gültige Zeitfenstereinteilung bereitgestellt werden. |
| Umgebung | Getrennte Testdatenbank mit konsistenten, nicht überlappenden Zeitfenstern; keine bestehenden produktiven Buchungen werden verändert. |
| Artefakt | Startdaten, ZeitfensterRepository, HallenService, BuchungService und betroffene Tests. |
| Reaktion | Die Anwendung liest die neue Einteilung aus den Startdaten, zeigt sie korrekt an und verwendet sie bei der Buchung und Validierung. |
| Reaktionsmaß | 0 notwendige Änderungen an Klassen oder Methoden; Änderung ausschließlich der Startdaten und Anpassung der betroffenen Tests. |

**Taktik → Architektur:** Späte Bindung durch datengetriebene Konfiguration statt fest codierter Uhrzeiten → Schichtenarchitektur mit persistierten Zeitfenstern ([ADR-03](adr/ADR-03-zeitfenster.md)).

**Geplanter Nachweis:** Alternative Startdaten laden, angepasste Tests für Anzeige, Gültigkeit und Buchung ausführen und den Git-Diff kontrollieren. Der MVP bleibt unverändert bei fünf Zeitfenstern à 60 Minuten (17:00–22:00 Uhr). CR-01 ist weiterhin nur ein Planbeispiel, keine freigegebene Änderung. Der Test ersetzt keine gesondert geforderte tatsächliche Änderungsanforderung.

## 3. Abgleich mit der Architektur

| Szenario | NFR | Taktik | Architekturbezug |
|---|---|---|---|
| QS-01 | NFR-01 | Effiziente Abfrage und lokaler Datenzugriff | ADR-02 |
| QS-02 | NFR-02 | Kurzer Bedienablauf | Web-Oberfläche, Architektur Abschnitt 6 |
| QS-03 | NFR-03 | Passwort-Hashing | Anmeldung, Architektur Abschnitt 6 |
| QS-04 | NFR-04 | Zentrale Konfliktprüfung und Integritätsregel | ADR-02 |
| QS-05 | NFR-05 | Geringe Kopplung, Schnittstellen | ADR-01 |
| QS-06 | NFR-06 | Späte Bindung durch Startdaten | ADR-03 |

Die Taktiken sind mit dem gewählten geschichteten Monolithen vereinbar. Für den begrenzten MVP ergeben sich aus diesen Szenarien keine zusätzlichen verteilten Dienste. Die Nachweise werden im Detailentwurf und in der Testphase konkretisiert und später mit Testfällen verknüpft.

## 4. Quellen

- Software Engineering, Kapitel 3 – Architektur (`03-architecture.pdf`), Folien 77–80: ADD, Szenarien mit Metrik, Zuordnung Szenario → Taktik → Muster; Folien 24–25: Qualitätstaktiken.
- Musterlösung Übungsblatt 3 (`loesung_03.pdf`), Aufgabe 8, S. 10–11: Szenarien, messbare Metriken und Herleitung der Taktiken.
- [Nichtfunktionale Anforderungen](../requirements/05-nfr.md), [Softwarearchitektur](architektur.md), [Traceability-Matrix](../traceability.md), HallenBuchung-Gesamtplan vom 28.11.2026.

---

**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 bei der Konkretisierung der bestehenden sechs NFRs zu Qualitätsszenarien, der Zuordnung zu den bereits vorgesehenen Architekturmaßnahmen und dem Ergänzen der Querverweise. Die sechs Bestandteile sind eine ausführlichere Dokumentationsstruktur; die Vorlesung fordert in ihrem Beispiel insbesondere Szenario, Metrik und die nachvollziehbare Taktik-/Musterzuordnung. Konkrete Testsituationen und Messvorgehen sind Entwurfsvorschläge. Die fachliche Prüfung der Ergänzung erfolgt durch den Projektverantwortlichen. Details: [KI-Nutzung](../ki-nutzung.md).
