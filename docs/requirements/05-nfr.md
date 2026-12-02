# 05 – Nichtfunktionale Anforderungen und Randbedingungen

**Status:** Arbeitsstand gemäß HallenBuchung-Gesamtplan vom 28.11.2026. Die sechs nichtfunktionalen Anforderungen, Randbedingungen und Annahmen sind für den aktuellen Projektumfang festgelegt. Die technische Umsetzung und die vorgesehenen Nachweise erfolgen in den folgenden Projektphasen.

## 1. Nichtfunktionale Anforderungen (NFR)

| ID | Qualitätsmerkmal | Anforderung | Bezug / Nachweis |
|---|---|---|---|
| NFR-01 | Zeitverhalten | Die freien Zeitfenster einer Halle müssen innerhalb von höchstens 1 Sekunde angezeigt werden. | ADR-02 |
| NFR-02 | Bedienbarkeit | Eine Buchung muss nach der Anmeldung mit höchstens 3 Klicks möglich sein. | Ziel Z-2.1; CR-01 |
| NFR-03 | Sicherheit | Passwörter dürfen ausschließlich als Hash gespeichert werden. | `architektur.md` |
| NFR-04 | Korrektheit | Ein Zeitfenster darf auch bei gleichzeitig eingehenden Buchungsanfragen genau einmal gebucht werden. | ADR-02; TC-21 |
| NFR-05 | Testbarkeit | Die Tests müssen im `BuchungService` mindestens 80 % Zweigüberdeckung erreichen. | ADR-01; Testbericht |
| NFR-06 | Änderbarkeit | Eine neue Einteilung der Zeitfenster muss durch neue Startdaten und angepasste Tests möglich sein, ohne Klassen oder Methoden ändern zu müssen. | ADR-03; CR-01 |

### Erläuterungen und vorgesehene Nachweise

- **NFR-01:** Das Zeitverhalten wird durch die Datenbankentscheidung in ADR-02 berücksichtigt.
- **NFR-02:** Das Ziel Z-2.1 unterstützt einen einfachen Buchungsablauf. Durch CR-01 wird die Bedienbarkeit zusätzlich verbessert.
- **NFR-03:** Die Passwortspeicherung wird in der Architektur mit `generate_password_hash` aus Werkzeug vorgesehen.
- **NFR-04:** ADR-02 sieht eine Eindeutigkeitsregel für Halle, Datum und Zeitfenster vor. Der Integrationstest TC-21 überprüft, dass keine zweite Buchung desselben Zeitfensters gespeichert werden kann.
- **NFR-05:** Die Schichtenarchitektur aus ADR-01 unterstützt die getrennte Testbarkeit der Geschäftslogik. Die Zweigüberdeckung wird im Testbericht dokumentiert.
- **NFR-06:** ADR-03 sieht vor, Zeitfenster als Daten statt fest im Programmcode zu speichern. CR-01 überprüft diese Änderbarkeit anhand einer neuen Zeitfenstereinteilung.

## 2. Randbedingungen

Für die Entwicklung und Abgabe gelten folgende Randbedingungen:

| ID | Randbedingung | Beschreibung |
|---|---|---|
| RB-01 | Abgabetermin | Die Projektabgabe erfolgt spätestens am 18.12.2026. |
| RB-02 | Anwendungstyp | HallenBuchung wird als Web-Anwendung für die Nutzung im Browser entwickelt. |
| RB-03 | Technologie | Die Anwendung wird mit Python und Flask umgesetzt. |

Die technische Planung sieht Python 3.12 oder neuer vor.

## 3. Annahmen

| ID | Annahme | Bedeutung |
|---|---|---|
| A-01 | Hallen und Zeitfenster werden als Startdaten gepflegt. | Die benötigten Hallen und Zeitfenster sind bereits in der Datenbank vorhanden. Eine eigene Hallenverwaltung ist nicht Bestandteil des aktuellen Projektumfangs. |

## 4. Zuordnung zu Architektur und Tests

Die nichtfunktionalen Anforderungen werden in den folgenden Projektphasen berücksichtigt:

| Element | Zugeordnete NFR | Vorgesehene Umsetzung |
|---|---|---|
| ADR-01 – Schichtenarchitektur | NFR-05 | Trennung der Geschäftslogik für bessere Testbarkeit |
| ADR-02 – SQLite mit Eindeutigkeitsregel | NFR-01, NFR-04 | Datenbankentscheidung und Schutz vor Doppelbuchungen |
| ADR-03 – Zeitfenster als Daten | NFR-06 | Änderungen der Zeitfenster ohne Änderung von Klassen oder Methoden |
| Architektur (`architektur.md`) | NFR-03 | Speicherung von Passwörtern als Hash |
| Integrationstest TC-21 | NFR-04 | Überprüfung der Eindeutigkeitsregel |
| Testbericht | NFR-05 | Dokumentation der erreichten Zweigüberdeckung |
| Änderungsanforderung CR-01 | NFR-02, NFR-06 | Überprüfung der Bedienbarkeit und Änderbarkeit bei einer neuen Zeitfenstereinteilung |

Die genannten Architekturentscheidungen und Testnachweise werden in den jeweiligen Projektphasen ausgearbeitet und dokumentiert.

## 5. Priorisierung

Für die nichtfunktionalen Anforderungen wird im HallenBuchung-Gesamtplan keine gesonderte MoSCoW-Priorisierung festgelegt.

Die MoSCoW-Priorisierung mit Must, Should, Could und Won't gilt ausschließlich für die funktionalen Anforderungen REQ-01 bis REQ-08 und wird in `04-1-epics-user-stories.md` dokumentiert.

## 6. Quellen und Verweise

- HallenBuchung-Gesamtplan vom 28.11.2026, insbesondere Phase 1, Schritt 6.
- [Ziele und Zielbaum](03-ziele.md)
- [Epics, User Stories und funktionale Anforderungen](04-1-epics-user-stories.md)
- [Traceability-Matrix](../traceability.md)

---

**KI-Nutzung:** Dokumentationsentwurf mit ChatGPT auf Grundlage des aktuellen HallenBuchung-Gesamtplans vom 28.11.2026 erstellt. Die fachliche Prüfung, die Kontrolle der Zuordnungen und die spätere Überprüfung der Qualitätsanforderungen erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzungsdokumentation](../ki-nutzung.md).
