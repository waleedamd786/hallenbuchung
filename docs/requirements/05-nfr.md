# 05 – Nichtfunktionale Anforderungen und Randbedingungen

**Status:** Arbeitsstand für Release v0.1 (03.12.2026), Issue #11 und #13. Die sechs Qualitätsanforderungen, Randbedingungen und Annahmen beruhen auf dem HallenBuchung-Gesamtplan vom 28.11.2026. Die technische Umsetzung und die vorgesehenen Nachweise erfolgen in den folgenden Projektphasen.

## 1. Nichtfunktionale Anforderungen (NFR)

| ID | Qualitätsmerkmal | Anforderung | Bezug / vorgesehener Nachweis |
|---|---|---|---|
| NFR-01 | Zeitverhalten | Die freien Zeitfenster einer Halle müssen innerhalb von höchstens 1 Sekunde angezeigt werden. | ADR-02; Zeitmessung |
| NFR-02 | Bedienbarkeit | Eine Buchung muss nach der Anmeldung mit höchstens 3 Klicks möglich sein. | Z-2.1; Prüfung des Buchungsablaufs |
| NFR-03 | Sicherheit | Passwörter dürfen ausschließlich als Hash gespeichert werden. | `architektur.md`; Prüfung der Passwortspeicherung |
| NFR-04 | Korrektheit | Ein Zeitfenster wird auch bei gleichzeitigen Anfragen für dieselbe Halle, dasselbe Datum und dasselbe freie Zeitfenster genau einmal gebucht. | Z-3; ADR-02; TC-21; AK-04.4 |
| NFR-05 | Testbarkeit | Die Tests müssen im `BuchungService` mindestens 80 % Zweigüberdeckung erreichen. | ADR-01; Testbericht |
| NFR-06 | Änderbarkeit | Eine neue Einteilung der Zeitfenster muss durch neue Startdaten und angepasste Tests möglich sein, ohne Klassen oder Methoden ändern zu müssen. | ADR-03; Änderbarkeitsnachweis |

### Erläuterungen und vorgesehene Nachweise

- **NFR-01:** ADR-02 berücksichtigt den Datenbankzugriff. Die tatsächliche Anzeigezeit wird später unter dokumentierten Testbedingungen gemessen.
- **NFR-02:** Ziel Z-2.1 unterstützt einen einfachen Buchungsablauf. Ausgangspunkt nach der Anmeldung und Zählweise der Klicks werden im Entwurf und bei der Prüfung festgelegt.
- **NFR-03:** Für die Passwortspeicherung ist in der Architektur `generate_password_hash` aus Werkzeug vorgesehen. Die Speicherung ohne Klartext wird überprüft.
- **NFR-04:** ADR-02 sieht eine Eindeutigkeitsregel für Halle, Datum und Zeitfenster vor. TC-21 überprüft die Eindeutigkeitsregel der Datenbank. AK-04.4 beschreibt zusätzlich den Nachweis bei konkurrierenden Buchungsanfragen.
- **NFR-05:** Die Schichtenarchitektur aus ADR-01 unterstützt die getrennte Testbarkeit der Geschäftslogik. Die erreichte Zweigüberdeckung des BuchungService wird im Testbericht dokumentiert.
- **NFR-06:** ADR-03 sieht vor, Zeitfenster als Daten statt fest im Programmcode zu speichern. Der Nachweis erfolgt anhand einer geänderten Zeitfenstereinteilung. Sofern keine entsprechende fachliche Änderung beschlossen wird, kann die Änderbarkeit isoliert mit alternativen Test-Startdaten und angepassten Tests überprüft werden.

### Abgrenzung der Änderungsanforderung

CR-01 ist im Gesamtplan ein geplantes Beispiel zur späteren Änderung von fünf einstündigen auf drei zweistündige Zeitfenster. Es ist keine freigegebene Änderung des aktuellen MVP. Die Behandlung einer tatsächlichen Änderungsanforderung richtet sich nach den Vorgaben des Professors und dem weiteren Projektverlauf. Sie wird mit Auslöser, Begründung und Impact-Analyse dokumentiert. Ein Änderbarkeitstest allein ersetzt keine gegebenenfalls geforderte Dokumentation einer tatsächlichen Änderungsanforderung.

Der aktuelle MVP umfasst weiterhin fünf feste Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr. Der in beiden Interviews genannte Wunsch nach 90 Minuten bleibt als Erweiterungsbedarf dokumentiert. NFR-02 und NFR-06 gelten unabhängig davon, ob CR-01 später umgesetzt wird.

## 2. Randbedingungen

| ID | Randbedingung | Beschreibung |
|---|---|---|
| RB-01 | Abgabetermin | Die Projektabgabe erfolgt spätestens am 18.12.2026. |
| RB-02 | Anwendungstyp | HallenBuchung wird als Web-Anwendung für die Nutzung im Browser entwickelt. |
| RB-03 | Technologie | Die Anwendung wird mit Python und Flask umgesetzt. |

Die technische Planung sieht Python 3.12 oder neuer vor.

## 3. Annahmen

| ID | Annahme | Bedeutung |
|---|---|---|
| A-01 | Hallen und Zeitfenster werden als Startdaten gepflegt. | Die benötigten Hallen und Zeitfenster werden als Startdaten in der Datenbank bereitgestellt. Eine eigene Hallenverwaltung ist nicht Bestandteil des aktuellen Projektumfangs. |

## 4. Zuordnung zu Architektur und Tests

| Element | Zugeordnete NFR | Vorgesehene Umsetzung |
|---|---|---|
| ADR-01 – Schichtenarchitektur | NFR-05 | Trennung der Geschäftslogik für bessere Testbarkeit |
| ADR-02 – SQLite mit Eindeutigkeitsregel | NFR-01, NFR-04 | Datenbankentscheidung und Schutz vor Doppelbuchungen |
| ADR-03 – Zeitfenster als Daten | NFR-06 | Änderungen der Zeitfenster ohne Änderung von Klassen oder Methoden |
| Architektur (`architektur.md`) | NFR-03 | Speicherung von Passwörtern als Hash |
| Integrationstest TC-21; Akzeptanzkriterium AK-04.4 | NFR-04 | Eindeutigkeitsregel und konkurrierende Buchungsanfragen |
| Testbericht | NFR-05 | Dokumentation der erreichten Zweigüberdeckung |
| Prüfung des Buchungsablaufs | NFR-02 | Klickzahl nach Anmeldung messen |
| Änderbarkeitsnachweis (CR-01 als Planbeispiel) | NFR-06 | Alternative Zeitfenstereinteilung überprüfen; falls CR-01 umgesetzt wird, zusätzlich Auswirkungen auf NFR-02 prüfen |

Die Architekturentscheidungen und Testnachweise werden in den jeweiligen Projektphasen ausgearbeitet und dokumentiert. Diese Tabelle enthält geplante Nachweise, keine bereits erzielten Testergebnisse.

## 5. Priorisierung

Die Projektaufgabe P1 (S. 2) verlangt eine Priorisierung mit Begründung **je Anforderung** und nennt MoSCoW als Beispiel. Das gilt auch für die nichtfunktionalen Anforderungen. Die Priorisierung der funktionalen Anforderungen steht in [04-1](04-1-epics-user-stories.md), Abschnitt 4.

Die folgenden Prioritäten hat der Projektverantwortliche am 13.12.2026 festgelegt (R40-06). Die Bedeutung von Must, Should, Could und Won't entspricht 04-1.

| ID | Priorität | Begründung |
|---|---|---|
| NFR-01 | Must | Die Anzeige der freien Zeitfenster ist Grundlage jeder Buchung (REQ-03, Z-1). Ohne zeitnahe Anzeige ist das Kernszenario nicht sinnvoll nutzbar. |
| NFR-02 | Should | Unterstützt das abgeleitete Qualitätsziel Z-2.1 (einfacher Buchungsablauf, I-01). Wichtig für die Bedienbarkeit. Eine Buchung bliebe aber auch mit mehr Klicks fachlich korrekt möglich; die Funktion hängt nicht davon ab. |
| NFR-03 | Must | Schutz der Zugangsdaten. Gespeicherte Klartextpasswörter wären ein Sicherheitsmangel, unabhängig vom Funktionsumfang (Architektur, Abschnitt 6). |
| NFR-04 | Must | Der Ausschluss von Doppelbuchungen auch bei gleichzeitigen Anfragen ist Kern von REQ-04.2 und Z-3. Ohne ihn ist die Buchung nicht verlässlich. |
| NFR-05 | Must | Messbarer Qualitätsnachweis der Geschäftslogik im Projektplan (ADR-01, Testbericht). Er sichert die Testbarkeit der zentralen Buchungsregeln und wird in jedem CI-Lauf geprüft. |
| NFR-06 | Should | Hält künftige Zeitfenstereinteilungen ohne Codeänderung offen (ADR-03), etwa den Interviewwunsch nach 90 Minuten. Eine Änderungsanforderung ist nicht freigegeben (CR-01 ist nur ein Planbeispiel), und die MVP-Funktionen hängen nicht davon ab. Der Nachweis mit alternativen Test-Startdaten wurde trotzdem erbracht. |

**Formulierung und Priorität:** Die Anforderungstexte und ihre Wörter „muss“ bzw. „dürfen“ bleiben unverändert. Sie beschreiben das zu prüfende Qualitätsziel; die Priorität drückt aus, wie verzichtbar es für den Projektumfang ist. Das gilt auch bei Should.

**Änderungsvermerk 13.12.2026 (#40, R40-06):**
- **Bisheriger Text:** „Für die nichtfunktionalen Anforderungen wird im HallenBuchung-Gesamtplan keine gesonderte MoSCoW-Priorisierung festgelegt. Die MoSCoW-Priorisierung mit Must, Should, Could und Won't gilt für die funktionalen Anforderungen REQ-01 bis REQ-08 …“
- **Korrektur:** Der Abgleich mit der Projektaufgabe P1, S. 2, ergab, dass eine Priorisierung mit Begründung je Anforderung verlangt ist. Die Aussage zum Gesamtplan bleibt als dessen Inhalt zutreffend, reicht aber nicht aus.
- **Quellen:** Die Prioritäten hat der Projektverantwortliche vorgeschlagen. Claude Code (Opus) hat sie gegen die Anforderungstexte geprüft und formuliert. P1 hat Claude Code nicht selbst eingesehen; die Angabe zu P1 stammt vom Projektverantwortlichen.

## 6. Quellen und Verweise

- HallenBuchung-Gesamtplan vom 28.11.2026, insbesondere Phase 1, Schritt 6.
- [Ziele und Zielbaum](03-ziele.md)
- [Epics, User Stories und funktionale Anforderungen](04-1-epics-user-stories.md)
- [Use Cases](04-2-use-cases.md)
- [Interviewauswertung und MVP-Entscheidungen](erhebung/auswertung.md)
- [Traceability-Matrix](../traceability.md)

Die konkreten Qualitätswerte stammen aus der Projektplanung, nicht aus ausdrücklich erhobenen Interviewaussagen.

---

**KI-Nutzung:** Dokumentationsentwurf und Konsistenzabgleich mit ChatGPT am 03.12.2026 auf Grundlage des HallenBuchung-Gesamtplans vom 28.11.2026. Die sechs NFR-IDs und Qualitätsziele wurden beibehalten; Nachweise und die Abgrenzung von CR-01 wurden präzisiert. Die fachliche Freigabe und spätere Überprüfung erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzungsdokumentation](../ki-nutzung.md).
