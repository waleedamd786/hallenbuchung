# Auswertung der Anforderungserhebung – HallenBuchung

**Status:** Beide Interviewzusammenfassungen am 01.12.2026 laut Projektverantwortlichem bestätigt. Ausdrückliche Zustimmung zur anonymisierten Verwendung beider Interviews liegt laut seiner Rückmeldung vor. Zeitfenstermodell für v0.1 gemäß Projektentscheidung auf fünf einstündige Zeitfenster festgelegt. Weitere Kandidaten bleiben außerhalb des verbindlichen MVP; die abschließende Gesamtvalidierung erfolgt in Issue #13. Issue #3, Milestone v0.1.

## 1. Grundlage und Vorgehen

Zwei schriftliche, asynchrone Befragungen mit jeweils acht Kernfragen wurden über WhatsApp durchgeführt. Die Antworten sind ohne Namensnennung in den Protokollen dokumentiert:

| Quelle | Rolle | Perspektive |
|---|---|---|
| [I-01](interview-01.md) | Student und Hallensportnutzer | Private Sportaktivitäten, Zugang zur Hallenbuchung (S-01) |
| [I-02](interview-02.md) | Sportlehrer und Sportveranstalter | Berufliche und private Hallennutzung, Organisation (S-01/S-02; Rollenbezeichnung von S-02 bei der Validierung präzisieren) |

Die Auswertung vergleicht Aussagen thematisch, ordnet sie bestehenden Zielen und Anforderungen zu und erfasst zusätzliche Wünsche. Die Stichprobe umfasst nur zwei Personen; die Ergebnisse sind nicht repräsentativ für alle Hallennutzer oder Hallenbetreiber. Vergaberegeln der Betreiber wurden nicht unabhängig überprüft.

## 2. Member Checking

Der Projektverantwortliche hat beiden Personen Zusammenfassungen ihrer Kernaussagen zur Bestätigung vorgelegt. Am 01.12.2026 meldete er zurück, dass beide die Interviewantworten bestätigt haben. Die Bestätigung bezieht sich auf das Verständnis ihrer Aussagen, nicht auf die vollständige Anforderungsspezifikation.

| ID | Ergebnis | Nachweis / Einschränkung |
|---|---|---|
| MC-01 | I-01 bestätigt | Rückmeldung des Projektverantwortlichen am 01.12.2026; Begriff „Preisübersicht“ zuvor geklärt (I-01-A6). |
| MC-02 | I-02 bestätigt | Rückmeldung des Projektverantwortlichen am 01.12.2026. |

Die exakten Bestätigungsnachrichten und Uhrzeiten liegen in dieser Dokumentation nicht vor. Die Originalnachrichten verbleiben außerhalb des Repositorys; Namen und Kontaktdaten werden nicht aufgenommen.

### Zustimmung zur anonymisierten Verwendung

| Interview | Zustimmung | Grundlage |
|---|---|---|
| I-01 | Erteilt | Ausdrückliche Rückmeldung des Projektverantwortlichen; siehe [Interviewprotokoll](interview-01.md). |
| I-02 | Erteilt | Ausdrückliche Rückmeldung des Projektverantwortlichen; siehe [Interviewprotokoll](interview-02.md). |

Der genaue Zeitpunkt und Wortlaut der Zustimmung wurden nicht übermittelt. Die Zustimmung zur Verwendung und das Member Checking sind von einer Freigabe der abgeleiteten Anforderungen zu unterscheiden.

## 3. Thematischer Vergleich

| Thema | I-01 | I-02 | Schlussfolgerung |
|---|---|---|---|
| Heutige Nutzung | Zwei Stunden wöchentlich im Rahmen einer Schulveranstaltung (A1); keine eigene Buchung (A2) | Sechsmal pro Woche; feste Hallenzeiten (A1, A2) | Unterschiedliche Nutzungsintensität, beide ohne aktuelle eigene Einzelbuchung. |
| Probleme | Keine feste Buchungsplattform; schwieriger Zugang (A2, A3) | Fehlende Flexibilität, hohe Frequentierung und Leerstand (A3) | Zentrale Übersicht und Buchung sind sinnvolle Ansätze; bessere Auslastung ist damit nicht automatisch bewiesen. |
| Halleninformationen | Kosten, Verfügbarkeit, Ablauf (A4) | Größe und Materialien (A4) | Verfügbarkeit ist direkt belegt; weitere Informationswünsche separat priorisieren. |
| Dauer und Zeiten | Zweimal pro Woche je 90 Minuten, besonders im Winter (A5) | 90 Minuten; privat abends, beruflich morgens (A5) | 90 Minuten werden von beiden genannt. Morgennutzung ist ein zusätzlicher Bedarf. |
| Zeitfenstermodell | Persönlich lieber freie Zeiten, feste Slots für Hallen aber sinnvoll; Tageslimit als Beispiel (A7) | Grundsätzlich feste Zeitfenster (A7) | Feste Slots sind begründbar; I-01 hat eine differenzierte Präferenz. |
| Zusatzfunktionen | Zeiteinstellung, Preisübersicht (geklärt), eventuell Personenanzahl (A6) | Slots buchen, geteilte Nutzung, intelligente Verteilung, flexible Angebote bei Ausfällen (A6) | Slotbuchung passt zum MVP; weitere Wünsche erfordern getrennte Entscheidungen. |
| Konto | Ja (A8) | Ja (A8) | Beide akzeptieren Anmeldung; keine Aussage über Registrierung oder Testkonten. |

A1–A8 bezeichnen jeweils die vollständigen Aussagen-IDs des betreffenden Interviews (z. B. I-02-A5).

## 4. Abgleich mit den bestehenden Anforderungen

| Anforderung | Interviewquellen | Bewertung |
|---|---|---|
| REQ-01 – Anmeldung | I-01-A8, I-02-A8 | Anmeldung unterstützt. Vorhandene Testkonten bleiben eine Projektabgrenzung. |
| REQ-02 – Hallenübersicht/Stadtfilter | I-01-A3, I-01-A4, I-02-A4 | Informationsübersicht unterstützt; Stadtfilter ist eine begründete Projektentscheidung, nicht ausdrücklich verlangt. |
| REQ-03 – Zeitfenster anzeigen | I-01-A4, I-01-A5, I-01-A7, I-02-A5, I-02-A6, I-02-A7 | Verfügbarkeit, feste Zeitfenster und Dauer prüfen; 60 Minuten entsprechen nicht der von beiden genannten Dauer. |
| REQ-04 – Buchen/keine Doppelbuchungen | I-01-A2, I-01-A3, I-02-A6 | Buchungsfunktion unterstützt. Ausschluss von Doppelbuchungen ist eine fachliche Integritätsregel des MVP, nicht ausdrücklich als Interviewproblem bestätigt. |
| REQ-05 – Eigene Buchungen/Stornierung | I-02-A6 | Kurzfristige Ausfälle geben einen indirekten Hinweis auf Freigabe nicht benötigter Zeiten. Eigene Übersicht und Stornierung bleiben begründete Projektentscheidungen; automatische Angebote sind davon zu unterscheiden. |
| REQ-06 bis REQ-08 – Ausgeschlossene Funktionen | Keine direkte Bestätigung erforderlich | Bisherige Abgrenzung prüfen und begründen. Preisübersicht ist keine Online-Bezahlung. |

Referenz: [Funktionale Anforderungen](../04-1-epics-user-stories.md), [Ziele](../03-ziele.md), [Stakeholder](../02-stakeholder.md).

## 5. Entscheidungsvorschläge für zusätzliche Bedürfnisse

Die folgenden K-IDs kennzeichnen Anforderungskandidaten, noch keine verbindlich freigegebenen REQ-IDs. Die vorgeschlagenen MoSCoW-Prioritäten gelten relativ zum begrenzten Semesterprojekt. Sie sind keine von den Interviewpartnern erhobenen Prioritäten. Must bezeichnet den verbindlichen Kern nach Freigabe; Could bezeichnet eine optionale Reserve, die nicht zur verbindlichen Basisversion gehört; Won’t bezeichnet bewusst für v1.0 zurückgestellte Wünsche. Eine separate Should-Priorität ist derzeit nicht erforderlich.

| ID | Kandidat | Quelle | Vorschlag | Begründung |
|---|---|---|---|---|
| K-01 | Feste Zeitfenster von 90 Minuten | I-01-A5/A7, I-02-A5/A7 | Zurückgestellt | Gemeinsamer Bedarf; die fünf einstündigen Zeitfenster bleiben für v0.1 bestehen. |
| K-02 | Preisübersicht pro Zeitfenster | I-01-A4/A6 | Could | Hilfreiche Zusatzinformation; tatsächliche Preise fehlen. Keine Zahlungsfunktion. |
| K-03 | Hallengröße und verfügbare Materialien anzeigen | I-02-A4 | Could | Hilft bei der Auswahl; verlässliche Stammdaten fehlen bislang. |
| K-04 | Personenanzahl erfassen oder anzeigen | I-01-A6 | Won't für v1.0 | Nur eventuell gewünscht; Bedeutung nicht abschließend geklärt. |
| K-05 | Buchungslimit von drei Stunden pro Tag | I-01-A7 | Won't für v1.0 | Beispiel zur fairen Vergabe; Geltungsbereich und konkrete Regeln fehlen. |
| K-06 | Geteilte Hallennutzung | I-02-A6 | Won't für v1.0 | Benötigt Hallenteilung, Ressourcenmodell und komplexere Konfliktregeln. |
| K-07 | Intelligente Verteilung | I-02-A6 | Won't für v1.0 | Zusätzliche Optimierungslogik und Vergabekriterien wären erforderlich. |
| K-08 | Flexible Angebote bei kurzfristigen Ausfällen | I-02-A6 | Won't für v1.0 | Automatische Angebote/Benachrichtigungen gehen über die einfache Stornierung hinaus. |
| K-09 | Morgendliche Zeitfenster | I-02-A5 | Won't für v1.0 | Berufliche Nutzung ist relevant; der bisherige MVP konzentriert sich auf private Abendnutzung. Tatsächliche Öffnungszeiten sind unbekannt. |
| K-10 | Frei wählbare Anfangs- und Endzeiten | I-01-A7 | Won't für v1.0 | Feste Slots sind für beide nachvollziehbar und reduzieren die Komplexität. |

### Projektentscheidungen für v0.1

**D-01 – Zeitfenstermodell:** Der Projektverantwortliche behält fünf feste Zeitfenster à 60 Minuten pro Halle und Tag bei. Beide Interviewpartner nennen 90 Minuten als gewünschte Nutzungsdauer (I-01-A5, I-02-A5). Diese Abweichung bleibt als Erweiterungsbedarf K-01 dokumentiert. Die ursprünglich vorgeschlagene Variante mit vier 90-Minuten-Zeitfenstern wird nicht in die Basisversion übernommen. Feste Zeitfenster begrenzen den Entwicklungs- und Testumfang des Semesterprojekts.

| Slot | Beginn | Ende |
|---|---|---|
| 1 | 17:00 | 18:00 |
| 2 | 18:00 | 19:00 |
| 3 | 19:00 | 20:00 |
| 4 | 20:00 | 21:00 |
| 5 | 21:00 | 22:00 |

Die Uhrzeiten und die Beschränkung auf den Abend sind Projektannahmen für die Demonstrationsanwendung. Die tatsächlichen Öffnungszeiten der Hallen sind unbekannt. Die berufliche Morgennutzung aus I-02-A5 wird damit bewusst noch nicht abgedeckt (K-09). Die Anwendung vergibt jeweils eine ganze Halle exklusiv pro Slot; eine Person bucht jeweils einen vollständigen Slot. Frei gewählte Zeitintervalle und geteilte Nutzung sind nicht vorgesehen. Das Beispiel eines Tageslimits aus I-01-A7 wird nicht als verbindliche Regel übernommen.

**D-02 – Funktionsumfang:** REQ-01 bis REQ-05 bleiben Must: Anmeldung mit bestehendem Konto, Hallenübersicht mit Stadtfilter, Anzeige der freien und belegten Zeitfenster, Buchung ohne Doppelbuchung sowie Anzeige und Stornierung eigener Buchungen. Der Stadtfilter, Testkonten, Doppelbuchungsschutz und die genaue Stornierungslogik sind begründete Projektentscheidungen, nicht durch beide Interviews ausdrücklich geforderte Funktionen. K-01 bleibt ein möglicher späterer Änderungsbedarf für REQ-03 und REQ-04.

**D-03 – Zusatzwünsche:** K-02 (Preisübersicht) und K-03 (Hallengröße und Materialien) bleiben Could-Kandidaten. Sie gehören nicht zum verbindlichen Implementierungs- und Testumfang; eine spätere Aufnahme setzt geeignete Daten, ausreichend Zeit und eine Aktualisierung der Anforderungen voraus. K-04 bis K-10 bleiben für v1.0 zurückgestellt. REQ-06 bis REQ-08 bleiben nach bisheriger Planung ausgeschlossen. Die Begründungen stehen in der Kandidatentabelle.

**Abgrenzung:** Es werden keine echten Hallenbuchungen oder reale Verfügbarkeiten von Schulträgern zugesichert. Der Claude-Gesamtplan nennt als Beispiel CR-01 eine spätere Umstellung auf zwei Stunden. Nach der mitgeteilten Stud.IP-Nachricht des Professors ist keine künstliche Änderung als bereits beschlossene Anforderung anzusetzen. Der aktuelle MVP bleibt unverändert. Tatsächlich entstehende Änderungsanforderungen sind mit Begründung und Impact-Analyse zu dokumentieren. NFR-06 (Änderbarkeit) bleibt bestehen; der Nachweis kann anhand geänderter Test-Startdaten erfolgen. Die endgültige Behandlung von CR-01 ist anhand der Vorgaben des Professors zu klären.

**Freigabestatus:** D-01 entspricht der festgelegten Zeitfenstereinteilung. D-02 entspricht dem bisherigen verbindlichen MVP. D-03 dokumentiert zurückgestellte bzw. optionale Kandidaten, keine zusätzlichen verbindlichen Funktionen. Die abschließende fachliche Freigabe erfolgt im Rahmen von Issue #13. Eine Zustimmung der Interviewpartner zu den Entscheidungen selbst wird nicht behauptet.

## 6. Nächste Schritte

- [x] Zwei Interviews erhalten und dokumentiert.
- [x] Inhaltliche Bestätigung beider Interviewantworten laut Rückmeldung des Projektverantwortlichen erhalten.
- [x] Ausdrückliche Zustimmung beider Interviewpartner zur anonymisierten Verwendung erhalten und laut Projektverantwortlichem in beiden Interviewprotokollen aktualisiert.
- [x] Zeitfenstermodell für v0.1 festgelegt: fünf Zeitfenster à 60 Minuten.
- [ ] Gesamte MVP-Abgrenzung abschließend prüfen und freigeben (Issue #13).
- [ ] Produktvision, Stakeholderrollen, Glossar, Ziele/Zielbaum, User Stories, Anforderungen, Akzeptanzkriterien und Use Cases einschließlich Diagramm auf Konsistenz prüfen und bei Bedarf anpassen.
- [ ] Quellen und Entscheidungsbegründungen in Anforderungen und Traceability-Matrix ergänzen.
- [ ] Nichtfunktionale Anforderungen erarbeiten, ohne nicht erhobene Qualitätswerte als Interviewaussagen auszugeben.
- [ ] Eigene Prüfung und KI-Nutzung dokumentieren; Issue #3 erst nach Erfüllung seiner Kriterien abschließen.

---
**KI-Nutzung:** ChatGPT unterstützte am 01.12.2026 beim thematischen Vergleich der vom Projektverantwortlichen bereitgestellten Interviewantworten, bei der Zuordnung zu bestehenden Anforderungen und bei der Formulierung von Priorisierungs- und Zeitfenstervorschlägen. Prompt sinngemäß: Beide Interviewpartner haben die Antworten bestätigt; gemeinsame Auswertung fortsetzen. Befragung, Rückfragen und Member Checking erfolgten durch den Projektverantwortlichen. Weitere KI-Unterstützung: Dokumentation der vom Projektverantwortlichen bestätigten Einverständnisse und Ausarbeitung der Entscheidungsvorschläge D-01 bis D-03. Ergänzung am 03.12.2026 mit ChatGPT: Abgleich mit der festgelegten Zeitfenstereinteilung und Kennzeichnung des 90-Minuten-Wunsches als Erweiterungsbedarf. Die endgültige fachliche Freigabe bleibt beim Projektverantwortlichen. Details: [KI-Protokoll](../../ki-nutzung.md).
