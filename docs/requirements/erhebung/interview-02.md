# Interview I-02 – Sportlehrer und Sportveranstalter

**Status:** Antworten erhalten und vorläufig ausgewertet. Inhaltliches Member Checking und Zustimmung zur anonymisierten Verwendung laut Rückmeldung des Projektverantwortlichen bestätigt. Priorisierung und abschließende Validierung der Anforderungen noch offen. Bezug: Issue #3, Milestone v0.1.

## 1. Rahmenbedingungen

| Merkmal | Angabe |
|---|---|
| Interview-ID | I-02 |
| Person | Ohne Namensnennung |
| Rolle | Sportlehrer und Sportveranstalter; beruflicher und privater Hallensportnutzer |
| Stakeholder | S-02 – organisierende Sportperson (bisher als Vereinstrainer bezeichnet; Rollenbezeichnung bei der Validierung prüfen), zusätzlich Perspektive eines Hallensportnutzers (S-01) |
| Methode | Schriftliche, asynchrone Befragung über WhatsApp |
| Versand | Versand der Befragung am 01.12.2026 vom Projektverantwortlichen bestätigt; genauer Zeitpunkt für I-02 nicht dokumentiert |
| Antworten | Am 01.12.2026 vom Projektverantwortlichen zur Dokumentation bereitgestellt |
| Dauer | Nicht erhoben |
| Einverständnis | Die anonymisierte Verwendung der Antworten für das Studienprojekt wurde laut Rückmeldung des Projektverantwortlichen ausdrücklich gestattet. Die inhaltliche Bestätigung der Aussagen liegt ebenfalls vor. Der genaue Zeitpunkt der Zustimmung ist nicht dokumentiert. |
| Grundlage | [Interviewleitfaden](leitfaden.md) |

## 2. Fragen und Originalantworten

Die folgenden Antworten wurden vom Projektverantwortlichen übermittelt. Wortwahl und Schreibweise sind beibehalten; Zeilenumbrüche sind durch `<br>` dargestellt. Interpretationen stehen ausschließlich in den nachfolgenden Abschnitten.

| Aussage-ID | Frage | Übermittelte Antwort |
|---|---|---|
| I-02-A1 | Welche Sportart machst du und wie oft nutzt du Sporthallen? | Badminton und Schulsport<br>Nutzung: 6x pro Woche |
| I-02-A2 | Wie buchst oder organisierst du aktuell eine Sporthalle? | keine Buchung, feste Hallenzeiten |
| I-02-A3 | Welche Probleme gibt es dabei? | fehlende Flexibilität<br>Häufig sehr starke Frequentierung und teilweise leerstand |
| I-02-A4 | Welche Informationen über eine Sporthalle sind dir wichtig? | Größe und verfügbare Materialien |
| I-02-A5 | Wann und wie lange möchtest du eine Halle normalerweise nutzen? | privat abends<br>Beruflich morgens<br>Nutzung: 90 Minuten |
| I-02-A6 | Welche Funktionen sollte eine Hallenbuchungs-App unbedingt haben? | Buchung von slots<br>Möglichkeit für eine geteilte Nutzung (zB Hälfte Tischtennis, Hälfte Badminton)<br>Intelligente Abstimmung der Verteilung<br>Möglichkeit von flexiblen Angeboten bei kurzfristigen Entfall |
| I-02-A7 | Bevorzugst du feste Zeitfenster oder selbst gewählte Uhrzeiten? | grundsätzlich feste zeitfenster |
| I-02-A8 | Würdest du dich für eine Online-Buchung mit einem Benutzerkonto anmelden? (Ja/Nein) | Ja |

## 3. Vorläufige Auswertung und Traceability

Die Zuordnungen sind fachliche Interpretationen, keine zusätzlichen Interviewantworten. Sie beziehen sich auf die bestehenden Entwürfe der [Stakeholderanalyse](../02-stakeholder.md), [Ziele](../03-ziele.md) und [funktionalen Anforderungen](../04-1-epics-user-stories.md). Sie stellen noch keine endgültigen Anforderungen dar.

| Aussage-ID | Erkenntnis | Vorläufige Zuordnung / Handlungsbedarf |
|---|---|---|
| I-02-A1 | Häufige Hallennutzung (sechsmal pro Woche), für Badminton und Schulsport. | S-01 / S-02 und Zielgruppe der Produktvision; keine Aussage über eigene Buchungserfahrung. |
| I-02-A2 | Aktuell keine Buchung, sondern feste Hallenzeiten. | Z-2 / REQ-04: bestehender organisatorischer Ablauf als Ausgangspunkt; Online-Buchung als möglicher neuer Weg. |
| I-02-A3 | Fehlende Flexibilität; starke Frequentierung und zeitweiser Leerstand. | Z-0 / Z-1 / Z-2: Bedarf nach besserer Übersicht und flexiblerer Vergabe. REQ-03 und REQ-04 sind mögliche Beiträge. Die Aussagen belegen keine Doppelbuchungen und keine garantierte Verbesserung der Auslastung. |
| I-02-A4 | Hallengröße und verfügbare Materialien sind wichtige Informationen. | REQ-02 als Bezug zur Hallenübersicht. Größe und Materialien sind zusätzliche Anforderungskandidaten, da die bisherige REQ-02 nur Name, Stadt und Stadtfilter vorsieht. |
| I-02-A5 | Private Nutzung abends, berufliche Nutzung morgens; 90 Minuten Nutzungsdauer. | REQ-03 / REQ-04: Zeitfensterdauer und Angebotszeiten prüfen. Der derzeitige Entwurf mit 60 Minuten und ausschließlich 17–22 Uhr deckt nicht den gesamten geäußerten Bedarf ab. |
| I-02-A6 | Gewünscht sind Slot-Buchung, geteilte Hallennutzung, intelligente Verteilung und flexible Angebote bei kurzfristigem Entfall. | Z-2 / REQ-04: Slot-Buchung direkt unterstützt. Geteilte Nutzung und intelligente Verteilung sind zusätzliche Kandidaten. Flexible Angebote können einen Bezug zu REQ-03 / REQ-05 haben; eine automatische Benachrichtigung, Warteliste oder konkrete Stornierungsfunktion wurde nicht ausdrücklich gefordert. |
| I-02-A7 | Grundsätzliche Präferenz für feste Zeitfenster. | REQ-03 / REQ-04: unterstützt feste Slots, bestätigt aber weder die bisherige Anzahl noch deren Dauer oder Uhrzeiten. |
| I-02-A8 | Anmeldung mit Benutzerkonto wird akzeptiert. | Z-2 / REQ-01: unterstützt die Anmeldung; bestätigt nicht ausdrücklich die Verwendung bereits angelegter Testkonten. |

## 4. Offene Punkte und Abweichungen

| Anforderungskandidat / Thema | Quelle | Offener Entscheidungsbedarf |
|---|---|---|
| Anzeige der Hallengröße | I-02-A4 | Welche Maße oder Größenangaben werden benötigt? Aufnahme in REQ-02 oder begründete Zurückstellung prüfen. |
| Anzeige verfügbarer Materialien | I-02-A4 | Welche Materialien sind relevant? Statische Information oder tatsächliche Verfügbarkeit? |
| 90-minütige Zeitfenster | I-02-A5 | Dauer mit I-01 vergleichen und vor Festlegung der Anforderungen entscheiden. |
| Zeitfenster morgens und abends | I-02-A5 | Prüfen, ob berufliche Nutzung zum Semesterumfang gehört und welche Uhrzeiten angeboten werden sollen. |
| Geteilte Hallennutzung | I-02-A6 | Würde die bisher geplante exklusive Buchung je Halle, Datum und Zeitfenster verändern. Hallenteilung, Kapazität und Konfliktregeln wären zu klären. |
| Intelligente Abstimmung der Verteilung | I-02-A6 | Ziel, Kriterien und erwartetes Verhalten sind noch nicht konkretisiert; kein bestimmter Algorithmus ableitbar. |
| Flexible Angebote bei kurzfristigem Entfall | I-02-A6 | Klären, ob das erneute Anzeigen frei gewordener Slots genügt oder eine zusätzliche Funktion gewünscht ist. |

Doppelbuchungsschutz und Verwaltung bzw. Stornierung eigener Buchungen bleiben bisherige Projektanforderungen, sind aber durch I-02 nicht ausdrücklich bestätigt. Auch der Stadtfilter wurde nicht ausdrücklich gewünscht. Die Priorisierung erfolgt erst im gemeinsamen Vergleich mit [I-01](interview-01.md); keine neuen Funktionen sind durch dieses Protokoll beschlossen.

## 5. Member Checking

**MC-02 – Inhaltliche Bestätigung:** Am 01.12.2026 meldete der Projektverantwortliche zurück, dass beide Interviewpartner ihre Interviewantworten bestätigt haben. Damit ist die inhaltliche Bestätigung für I-02 dokumentiert. Die genaue Bestätigungsnachricht und Uhrzeit liegen hier nicht vor. Die Bestätigung bezieht sich auf die Kernaussagen, nicht auf die daraus abgeleiteten Anforderungen oder Projektentscheidungen.

- [x] Kernaussagen zur Bestätigung vorgelegt (laut Rückmeldung des Projektverantwortlichen).
- [x] Inhaltliche Bestätigung dokumentiert.
- [x] Ausdrückliche Zustimmung zur anonymisierten Verwendung dokumentiert (laut Rückmeldung des Projektverantwortlichen).
- [ ] Bei Bedarf neutral nachfragen, was mit intelligenter Verteilung und flexiblen Angeboten konkret gemeint ist.
- [ ] Bei Bedarf nachfragen, wie belegte Hallenzeiten und nicht mehr benötigte Termine heute gehandhabt werden.

Beide Interviews wurden in der [gemeinsamen Auswertung](auswertung.md) verglichen. Die Priorisierung und die endgültigen Projektentscheidungen stehen noch aus. Die [Traceability-Matrix](../../traceability.md) wird mit den tatsächlich bestätigten Quellen und begründeten Projektentscheidungen ergänzt.

---
**KI-Nutzung:** ChatGPT unterstützte am 01.12.2026 bei der Strukturierung der vom Projektverantwortlichen übermittelten Antworten und der vorläufigen Zuordnung zu den bestehenden Zielen und Anforderungen. Prompt sinngemäß: Die acht Antworten des Sportlehrers und Sportveranstalters als zweites anonymisiertes Interviewprotokoll dokumentieren. Die Befragung erfolgte durch den Projektverantwortlichen. Keine Interviewantworten wurden durch KI erzeugt. ChatGPT unterstützte zusätzlich bei der Aktualisierung des Protokolls nach der Rückmeldung zur inhaltlichen Bestätigung. Das Member Checking wurde laut Projektverantwortlichem durchgeführt. Die ausdrückliche Zustimmung zur anonymisierten Verwendung wurde nach einer weiteren Rückmeldung des Projektverantwortlichen mit Unterstützung von ChatGPT dokumentiert. Die eigene Prüfung des gesamten Protokolls ist noch ausdrücklich zu dokumentieren. Details: [KI-Protokoll](../../ki-nutzung.md).
