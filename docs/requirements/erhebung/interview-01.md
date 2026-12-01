# Interview I-01 – Hallensportnutzer

**Status:** Antworten erhalten; Begriff aus Frage 6 durch Rückfrage geklärt. Inhaltliches Member Checking und ausdrückliche Zustimmung zur anonymisierten Verwendung laut Rückmeldung des Projektverantwortlichen bestätigt. Abschließende Validierung der daraus abgeleiteten Anforderungen noch offen.

## 1. Rahmenbedingungen

| Merkmal | Angabe |
|---|---|
| Interview-ID | I-01 |
| Person | Ohne Namensnennung |
| Rolle | Student, Fußballspieler und Hallensportnutzer |
| Stakeholder | S-01 – Sportgruppe / Hallensportnutzer |
| Methode | Schriftliche, asynchrone Befragung über WhatsApp |
| Versand | Versand am 01.12.2026 vom Projektverantwortlichen bestätigt; genauer Versandzeitpunkt nicht dokumentiert |
| Antworten | Am 01.12.2026 vom Projektverantwortlichen zur Dokumentation bereitgestellt |
| Dauer | Nicht erhoben |
| Einverständnis | Die anonymisierte Verwendung der Antworten für das Studienprojekt wurde laut Rückmeldung des Projektverantwortlichen ausdrücklich gestattet. Die inhaltliche Bestätigung der Aussagen liegt ebenfalls vor. Der genaue Zeitpunkt der Zustimmung ist nicht dokumentiert. |
| Grundlage | [Interviewleitfaden](leitfaden.md) |

## 2. Fragen und Originalantworten

Die folgenden Antworten stammen aus der vom Projektverantwortlichen übermittelten WhatsApp-Befragung. Schreibweise und Wortwahl wurden weitgehend beibehalten; Zeilenumbrüche wurden für die Lesbarkeit angepasst. Die Korrektur zu Frage 6 wird gesondert dokumentiert.

| Aussage-ID | Frage | Übermittelte Antwort |
|---|---|---|
| I-01-A1 | Welche Sportart machst du und wie oft nutzt du Sporthallen? | Fußball, wenig genutzt, nur wöchentlich 2 Stunden durch eine Schulveranstaltung |
| I-01-A2 | Wie buchst oder organisierst du aktuell eine Sporthalle? | Momentan garnicht. Wenn überhaupt dann offiziell über den Verein sonst geht es nicht |
| I-01-A3 | Welche Probleme gibt es dabei? | Es ist nicht einfach und es gibt keine feste Plattform über die man das ganze buchen kann |
| I-01-A4 | Welche Informationen über eine Sporthalle sind dir wichtig? | Kosten pro Buchungszeit, Verfügbarkeit und Ablauf |
| I-01-A5 | Wann und wie lange möchtest du eine Halle normalerweise nutzen? | 2 mal in der Woche für 1,5 Stunden um mit Kollegen eine Sportlichkeit durchzuführen und das umso mehr im Winter. |
| I-01-A6 | Welche Funktionen sollte eine Hallenbuchungs-App unbedingt haben? | Zeiteinstellung, Pressebericht vllt. Personenanzahl |
| I-01-A7 | Bevorzugst du feste Zeitfenster oder selbst gewählte Uhrzeiten? | Natürlich finde ich gewählte Zeiten besser aber ich finde für die hallen ist es besser feste Zeitfenster anzubieten so ist es übersichtlicher und strukturierter zumbeispiel man kann die Halle nicht länger als drei Stunden buchen am Tag damit andere auch buchen können. |
| I-01-A8 | Würdest du dich für eine Online-Buchung mit einem Benutzerkonto anmelden? (Ja/Nein) | Ja |

### Klärung zu I-01-A6

Der Projektverantwortliche hat beim Interviewpartner nachgefragt, was mit „Pressebericht“ gemeint war. Laut seiner Rückmeldung meinte der Interviewpartner **Preisübersicht**. Für die weitere Auswertung wird daher I-01-A6 als Wunsch nach Zeiteinstellung, Preisübersicht und möglicherweise Angabe der Personenanzahl verstanden. Die ursprüngliche Wortwahl bleibt oben nachvollziehbar erhalten.

## 3. Vorläufige Auswertung und Traceability

Die nachfolgenden Zuordnungen sind Interpretationen der Aussagen und keine zusätzlichen Interviewantworten. Die Verweise beziehen sich auf die bestehenden Entwürfe der [Ziele](../03-ziele.md) und [funktionalen Anforderungen](../04-1-epics-user-stories.md).

| Aussage-ID | Erkenntnis | Vorläufige Zuordnung / Handlungsbedarf |
|---|---|---|
| I-01-A1 | Aktuelle Nutzung: zwei Stunden pro Woche im Rahmen einer Schulveranstaltung. | S-01 und Zielgruppe der Produktvision; keine Aussage über eigene Buchungserfahrung. |
| I-01-A2 | Derzeit keine eigene Buchung; nach Erfahrung der Person wäre eine Buchung über den Verein möglich. | Z-2, REQ-04: Bedarf einer einfachen Buchungsmöglichkeit untersuchen; keine allgemeine Aussage über die tatsächlichen Vergaberegeln aller Hallen. |
| I-01-A3 | Buchung wird als schwierig erlebt; eine feste Plattform fehlt aus Sicht der Person. | Produktvision, Z-0, Z-2; unterstützt REQ-04 allgemein. |
| I-01-A4 | Kosten pro Buchungszeit, Verfügbarkeit und Ablauf sind wichtig. | Z-1 / REQ-03: Verfügbarkeit; Z-2 / REQ-04: Buchungsablauf. Preisübersicht als zusätzlicher Kandidat. |
| I-01-A5 | Gewünscht sind zwei Termine pro Woche mit je 90 Minuten, besonders im Winter. | REQ-03 und REQ-04: Zeitfensterdauer prüfen. Die geplanten 60 Minuten entsprechen nicht genau diesem Bedarf. Keine Serienbuchung ausdrücklich verlangt. |
| I-01-A6 | Zeiteinstellung, Preisübersicht (geklärt), eventuell Personenanzahl. | REQ-03 / REQ-04: zeitbezogener Bedarf. Preisübersicht und Personenanzahl als zusätzliche Kandidaten; genaue Bedeutung der Zeiteinstellung und Personenanzahl noch offen. |
| I-01-A7 | Persönlich bevorzugt die Person selbst gewählte Zeiten; für die Hallen hält sie feste Zeitfenster für übersichtlicher. Eine Begrenzung auf drei Stunden pro Tag nennt sie als Beispiel zur fairen Vergabe. | Z-0, REQ-03 / REQ-04: Abwägung zwischen Flexibilität und Struktur; feste Zeitfenster werden unter diesem Gesichtspunkt unterstützt. Tageslimit als zusätzlicher Kandidat, Geltungsbereich nicht geklärt. |
| I-01-A8 | Anmeldung mit Benutzerkonto wird akzeptiert. | Z-2 / REQ-01: unterstützt die geplante Anmeldung; bestätigt nicht ausdrücklich die Verwendung bereits angelegter Testkonten. |

## 4. Offene Punkte und Abweichungen

- 90-minütige Nutzungsdauer gegenüber derzeit geplanten 60-minütigen Zeitfenstern: Entscheidung nach Vergleich mit I-02.
- Preisübersicht: gewünschte Anzeige von Kosten, nicht gleichbedeutend mit Online-Bezahlung; als Anforderungskandidat separat priorisieren.
- Personenanzahl: optional geäußerter Wunsch, genaue Funktion unklar.
- Tageslimit von drei Stunden: Beispiel für faire Vergabe; noch nicht entschieden, auf wen oder welche Halle die Grenze anzuwenden wäre.
- Doppelbuchungen und Stornierung wurden nicht ausdrücklich thematisiert. Diese Anforderungen dürfen nicht als durch I-01 bestätigt bezeichnet werden; bei Bedarf gezielt nachfragen.
- Keine endgültige MoSCoW-Entscheidung allein aus diesem Interview ableiten.

## 5. Member Checking

- [x] Begriff „Pressebericht“ durch Rückfrage als „Preisübersicht“ geklärt (Rückmeldung des Projektverantwortlichen).
- [x] Kernaussagen im Rahmen des Member Checkings inhaltlich bestätigen lassen (laut Rückmeldung des Projektverantwortlichen vom 01.12.2026).
- Ergebnis: Die Interviewantworten wurden bestätigt. Der genaue Wortlaut der Bestätigung wurde nicht übermittelt; weitere Korrekturen wurden nicht berichtet.
- [x] Ausdrückliche Zustimmung zur anonymisierten Verwendung liegt laut Rückmeldung des Projektverantwortlichen vor. Der genaue Wortlaut und Zeitpunkt der Zustimmung wurden nicht übermittelt.
- [ ] Bei Bedarf Rückfragen zu Zeiteinstellung, Doppelbuchungen und Stornierung stellen.

Die gemeinsame Auswertung beider Interviews ist in [auswertung.md](auswertung.md) dokumentiert. Die dort vorgeschlagenen Prioritäten und Projektentscheidungen sind getrennt von der Bestätigung der Interviewaussagen zu prüfen. Die [Traceability-Matrix](../../traceability.md) wird danach mit bestätigten Quellen und begründeten Projektentscheidungen ergänzt.

---
**KI-Nutzung:** ChatGPT unterstützte am 01.12.2026 bei der Strukturierung der vom Projektverantwortlichen übermittelten Antworten und der vorläufigen Zuordnung zu Zielen und Anforderungen. Prompt sinngemäß: Interviewantworten dokumentieren, ohne Namen; Begriff aus Antwort 6 als Preisübersicht klären. Die Befragung und Rückfrage erfolgten durch den Projektverantwortlichen. Keine Interviewantworten wurden erfunden. ChatGPT unterstützte zusätzlich bei der Aktualisierung des Protokolls nach der Rückmeldung zur inhaltlichen Bestätigung. Das Member Checking wurde laut Projektverantwortlichem durchgeführt. ChatGPT unterstützte zusätzlich bei der Dokumentation der ausdrücklich erteilten Zustimmung zur anonymisierten Verwendung auf Grundlage der Rückmeldung des Projektverantwortlichen. Die eigene Prüfung des gesamten Protokolls ist noch ausdrücklich zu dokumentieren. Details: [KI-Protokoll](../../ki-nutzung.md).
