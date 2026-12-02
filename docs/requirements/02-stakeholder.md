# 02 – Stakeholder und Nutzerrollen

**Status:** Interviewabgleich durchgeführt (02.12.2026); fachlicher Entwurf zur eigenen Prüfung und Freigabe. Bezug: Issue #5, Milestone v0.1. Die Interviewaussagen wurden laut Projektverantwortlichem von beiden Befragten bestätigt; dies ist keine Freigabe sämtlicher daraus abgeleiteter Anforderungen.

## 1. Stakeholderanalyse

Stakeholder sind Personen oder Gruppen, die ein Interesse am System haben oder dessen Rahmenbedingungen beeinflussen. Sie müssen nicht selbst mit der Anwendung interagieren. Die folgenden IDs bleiben gegenüber dem ersten Entwurf unverändert. Der Einfluss beschreibt den geschätzten Einfluss auf die fachlichen Anforderungen und Rahmenbedingungen, nicht die Berechtigungen im System.

| ID | Stakeholder | Interessen und Bedarf | Einfluss (geschätzt, mit Begründung) | Rolle in der App | Quellenstatus |
|---|---|---|---|---|---|
| S-01 | Sportgruppen und Hallensportnutzer | Einfacher Zugang zur Buchung; Verfügbarkeit, Kosten und Ablauf einsehen; passende Nutzungsdauer; übersichtliche Zeitfenster. | Hoch: Die Bedürfnisse dieser primären Zielgruppe bestimmen den Kernnutzen. | Gast oder Nutzer | Direkt erhoben: [I-01](erhebung/interview-01.md), insbesondere I-01-A2 bis A8; ergänzend [I-02](erhebung/interview-02.md), A1, A5, A7, A8. |
| S-02 | Organisierende Sportpersonen (z. B. Sportlehrer, Sportveranstalter, Vereinstrainer) | Planbare und flexible Hallennutzung, Informationen über Größe und Materialien, feste buchbare Slots, bessere Abstimmung der Auslastung und Umgang mit kurzfristigen Ausfällen. | Hoch: Organisierende Personen bringen Anforderungen an Terminplanung und Nutzung ein. | Gast oder Nutzer; keine gesonderten Organisationsrechte im MVP | Direkt erhoben für Sportlehrer und Sportveranstalter: [I-02](erhebung/interview-02.md), I-02-A1 bis A8. Vereinstrainer als mögliche Zielgruppe nicht separat befragt. |
| S-03 | Hallenverwalter | Geordnete Hallenvergabe, Übersicht über Belegung und Vermeidung von Doppelbelegungen. | Hoch: In einem realen Betrieb wären Hallenverwalter für Vergaberegeln und Belegungsdaten wichtig. | Keine eigene Systemrolle im MVP | Annahme aus Projektplan; nicht direkt befragt. I-02-A3 und A6 liefern nur Hinweise auf Auslastung aus Nutzersicht. |
| S-04 | Stadt bzw. Schulträger | Geordnete Nutzung der Hallen und Berücksichtigung der tatsächlichen Vergabe- und Zugangsregeln. | Hoch: Träger könnten die zulässigen Nutzungszeiten und Zugangsbedingungen festlegen. | Keine eigene Systemrolle im MVP | Annahme aus Projektplan; nicht direkt befragt. I-01-A2 und I-02-A2 sind Berichte über die eigene Nutzung, keine bestätigten Regelungen der Träger. |
| S-05 | Für Datenschutz zuständige Stelle bzw. Verantwortliche | Schutz personenbezogener Daten, sparsame Datenverarbeitung und angemessene Zugriffsbeschränkungen. | Hoch: Datenschutzanforderungen begrenzen die Verarbeitung von Nutzerdaten. | Keine eigene Systemrolle im MVP | Annahme aus Projektplan; nicht direkt befragt. Die Zustimmung zur Interviewverwendung bestätigt keine Datenschutzanforderungen an die App. |

Die Einflussbewertungen bleiben begründete Einschätzungen der Projektplanung. Sie wurden von den Befragten nicht ausdrücklich bewertet. Ein Interviewpartner kann mehrere Stakeholderperspektiven vertreten. Die Projektentwicklung und die Bewertung durch den Lehrenden betreffen zusätzlich den Studienprojektkontext; sie sind keine eigenen Nutzerrollen der Buchungsanwendung.

## 2. Zuordnung der Interviews

| Interview | Perspektive | Bestätigung | Einverständnis |
|---|---|---|---|
| [I-01](erhebung/interview-01.md) | Student, Fußballspieler und Hallensportnutzer; S-01 | Member Checking laut Projektverantwortlichem bestätigt | Anonymisierte Verwendung ausdrücklich gestattet (laut Projektverantwortlichem) |
| [I-02](erhebung/interview-02.md) | Sportlehrer und Sportveranstalter; S-02 sowie S-01 als Hallennutzer | Member Checking laut Projektverantwortlichem bestätigt | Anonymisierte Verwendung ausdrücklich gestattet (laut Projektverantwortlichem) |

Beide Befragten berichten, dass sie derzeit nicht selbst Hallen buchen (I-01-A2, I-02-A2). Ihre Aussagen geben daher Einblick in die gegenwärtige Hallennutzung und gewünschte Funktionen, nicht in einen bereits praktizierten Online-Buchungsprozess. Beide Interviews sind qualitative Einzelperspektiven; sie sind nicht repräsentativ für alle Sportgruppen oder Hallenbetreiber.

## 3. Nutzerrollen und Berechtigungen

| Rolle | Beschreibung | Vorgesehene Berechtigungen | Bezug |
|---|---|---|---|
| Gast | Nicht angemeldete Person | Hallen anzeigen, nach Stadt filtern, freie und belegte Zeitfenster ansehen, mit vorhandenem Konto anmelden. Keine Buchungsverwaltung. | REQ-01 bis REQ-03; UC-01, UC-02, UC-03, UC-08 |
| Nutzer | Angemeldete Person | Öffentliche Hallen- und Zeitfensterübersicht nutzen; freie Zeitfenster buchen; eigene Buchungen anzeigen und stornieren. Keine Verwaltung fremder Buchungen. | REQ-02 bis REQ-05; UC-02 bis UC-06, UC-08; UC-07 als verpflichtend eingebundene Verfügbarkeitsprüfung beim Buchen. |

Im [Use-Case-Modell](04-2-use-cases.md) dient der abstrakte Oberakteur **Besucher** der Modellierung der gemeinsamen öffentlichen Funktionen von Gast und Nutzer. Er ist weder eine zusätzliche konkrete Nutzerrolle noch ein eigener Kontotyp.

S-01 und S-02 können je nach Anmeldestatus als Gast oder Nutzer handeln. Beide Interviewpartner akzeptieren grundsätzlich ein Benutzerkonto (I-01-A8, I-02-A8). Die konkrete Berechtigungsaufteilung, vorhandene Testkonten, Stadtfilter und Beschränkung auf eigene Buchungen sind Projektentscheidungen; sie wurden nicht vollständig durch die Interviews vorgegeben. S-03 bis S-05 erhalten im MVP keine eigenen Verwaltungsfunktionen.

## 4. Ergebnis der Validierung und Abweichungen

| Prüfpunkt | Ergebnis | Konsequenz für die weiteren Artefakte |
|---|---|---|
| Zielgruppe und Problemstellung | I-01-A2/A3 und I-02-A2/A3 stützen den Bedarf nach einer übersichtlicheren und flexibleren Hallenvergabe. | S-01 beibehalten; S-02 von „Vereinstrainer“ auf organisierende Sportpersonen erweitern. Produktvision entsprechend präzisieren. |
| Zeitfenster | Beide nennen 90 Minuten als gewünschte Nutzungsdauer (I-01-A5, I-02-A5); I-01 bevorzugt persönlich frei gewählte Zeiten, hält feste Slots organisatorisch für sinnvoll (I-01-A7); I-02 bevorzugt feste Slots (I-02-A7). | Vier feste 90-Minuten-Zeitfenster am Nachmittag/Abend sind Entscheidungsvorschlag D-01; genaue Uhrzeiten sind nicht erhoben. Morgennutzung aus I-02-A5 bleibt als nicht abgedeckter Bedarf dokumentiert. |
| Anmeldung | Beide akzeptieren ein Benutzerkonto (I-01-A8, I-02-A8). | REQ-01 wird gestützt; keine Aussage über Registrierung oder Testkonten ableiten. |
| Zusätzliche Nutzerwünsche | Preisübersicht (I-01-A4/A6), eventuell Personenanzahl (I-01-A6), beispielhaftes Tageslimit (I-01-A7), Hallengröße und Materialien (I-02-A4), geteilte Nutzung, intelligente Verteilung und flexible Angebote (I-02-A6). | In der [Interviewauswertung](erhebung/auswertung.md) als Kandidaten mit Priorisierung und Begründung behandeln. Nicht automatisch als verbindliche Funktionen übernehmen. |
| Doppelbuchungen und Stornierung | Nicht ausdrücklich durch die Interviews gefordert. I-02-A6 weist auf kurzfristige Ausfälle hin, ohne einen konkreten Stornierungsablauf zu nennen. | Schutz vor Doppelbuchungen und Stornierung eigener Buchungen als begründete Projektentscheidungen kennzeichnen, nicht als direkt bestätigte Interviewforderungen. |
| Weitere Stakeholder | S-03 bis S-05 wurden nicht direkt befragt. | Als relevante, aber nicht empirisch bestätigte Stakeholder beibehalten. Keine realen Hallenvergaberechte oder Betreiberfreigaben behaupten. |

Die Entscheidungsvorschläge D-01 bis D-03 aus der [gemeinsamen Interviewauswertung](erhebung/auswertung.md) sind noch durch den Projektverantwortlichen freizugeben. Die Anpassung auf 90 Minuten ist Teil der erstmaligen Anforderungsvalidierung vor v0.1. Die im Studienprojekt gestrichene nachträgliche Änderungsanforderung wird nicht künstlich wieder eingeführt.

## 5. Prüfstatus und nächste Schritte

- [x] Zwei geeignete Interviewpartner ausgewählt und befragt (laut Projektverantwortlichem).
- [x] Member Checking und Einverständnis für beide Interviews dokumentiert.
- [x] Interessen der direkt befragten Stakeholder mit Interviewaussagen abgeglichen.
- [x] Belegte Bedürfnisse von Annahmen und Projektentscheidungen getrennt; unveränderte Stakeholder-IDs beibehalten.
- [x] Nicht befragte Stakeholder und Grenzen der Erhebung ausdrücklich ausgewiesen.
- [ ] Eigene Prüfung dieser Stakeholderanalyse und Freigabe durch den Projektverantwortlichen dokumentieren.
- [ ] S-02-Bezeichnung in den übrigen Artefakten angleichen; Nutzerrollen und UML-Akteure konsistent halten.
- [ ] Interviewquellen und Projektentscheidungen in der [Traceability-Matrix](../traceability.md) ergänzen (Issue #12).

Issue #5 kann nach eigener Prüfung der Stakeholder- und Rollenbeschreibung abgeschlossen werden. Die artefaktübergreifenden Anpassungen werden in den zugehörigen Issues und bei der abschließenden Validierung verfolgt.

## 6. Quellen und Verweise

- [Interviewleitfaden](erhebung/leitfaden.md), [Interview I-01](erhebung/interview-01.md), [Interview I-02](erhebung/interview-02.md), [gemeinsame Interviewauswertung](erhebung/auswertung.md).
- Offizielle Projektaufgabe Software Engineering WS 2026/27, Abschnitt 3, Artefakt 1 (Anforderungen), S. 2.
- Claude-Gesamtplan vom 28.11.2026, S. 2 und 9 (Projektumfang, Stakeholder und Rollen).
- [Produktvision](01-einleitung.md), [Ziele](03-ziele.md), [Glossar](glossar.md), [funktionale Anforderungen](04-1-epics-user-stories.md), [Use Cases](04-2-use-cases.md).

---
**KI-Nutzung:** Erster Entwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen. Am 02.12.2026 unterstützte ChatGPT beim Abgleich der Stakeholderanalyse mit den übermittelten und laut Projektverantwortlichem bestätigten Interviews sowie der Interviewauswertung. Prompt sinngemäß: Mit der Validierung der Stakeholder-Datei beginnen. Die Befragung, das Member Checking und die Einholung der Zustimmung wurden vom Projektverantwortlichen durchgeführt. KI-Vorschläge: Präzisierung der Bezeichnungen S-01 und S-02, Begründungen der geschätzten Einflussstufen, Trennung von belegten Interessen und Annahmen. Eigene Prüfung und Änderungen dieser Fassung: noch offen, nach tatsächlicher Prüfung ergänzen. Details: [KI-Protokoll](../ki-nutzung.md).
