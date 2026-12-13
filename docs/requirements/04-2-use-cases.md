# 04.2 – Use Cases

**Status:** Überarbeiteter Arbeitsstand für v0.1 (03.12.2026), Issue #10. Die acht Use-Case-Beschreibungen sind mit dem aktuellen MVP, den funktionalen Anforderungen und den dokumentierten Interviewaussagen abgeglichen. Die abschließende Gesamtvalidierung erfolgt in Issue #13. Die Use Cases beschreiben geplantes Verhalten, keine bereits implementierten oder getesteten Funktionen.

## 1. Systemgrenze und Akteure

Das betrachtete System ist die Web-Anwendung **HallenBuchung**. Die Akteure stehen außerhalb der Systemgrenze und nutzen die Funktionen innerhalb des Systems.

| Akteur | Beschreibung | Zugeordnete Use Cases |
|---|---|---|
| Besucher (abstrakter Oberakteur) | Gemeinsame Rolle für Personen, die Hallen und Zeitfenster ansehen. Keine zusätzliche Berechtigungsstufe und kein eigenständiger Nutzerkontotyp. | UC-02, UC-03, UC-08; seit #73 auch UC-09 |
| Gast | Nicht angemeldete Person; spezialisiert Besucher. | Erbt UC-02, UC-03 und UC-08; zusätzlich UC-01. |
| Nutzer | Angemeldete Person; spezialisiert Besucher. | Erbt UC-02, UC-03 und UC-08; zusätzlich UC-04, UC-05 und UC-06. |

Die Stakeholder S-01 (Sportgruppe) und S-02 (Vereinstrainer) können je nach Anmeldestatus als Gast oder Nutzer handeln. S-03 (Hallenverwalter), S-04 (Stadt bzw. Schulträger) und S-05 (Datenschutz) sind Stakeholder, erhalten aber keine eigenen Systemfunktionen im MVP. Sie werden deshalb nicht als eigenständige Akteure im Diagramm dargestellt. Siehe [Stakeholderanalyse](02-stakeholder.md) und [Glossar](glossar.md).

## 2. Use-Case-Diagramm und Beziehungen

**Diagrammstatus:** Erstellt und eingebunden. Die vorhandene Diagrammstruktur mit acht Use Cases bleibt unverändert. Die finale Kontrolle der im Repository gespeicherten SVG-Datei erfolgt vor dem Release v0.1. Seit #73 (07.12.2026) enthält das Diagramm zusätzlich UC-09; siehe Nachtrag unten.

![UML-Use-Case-Diagramm von HallenBuchung](use-cases.drawio.svg)

Modellierte UML-Beziehungen:

| Beziehung | Richtung | Begründung |
|---|---|---|
| Generalisierung | Gast → Besucher; Nutzer → Besucher | Beide konkreten Akteure erben die gemeinsamen öffentlichen Funktionen. Die Anmeldefunktion bleibt dem Gast zugeordnet. |
| Assoziation | Besucher — UC-02, UC-03, UC-08; Gast — UC-01; Nutzer — UC-04, UC-05, UC-06 | Die Akteure nehmen an den jeweiligen Use Cases teil. |
| «include» | UC-04 → UC-07 | Jeder Buchungsversuch eines angemeldeten Nutzers für ein zulässiges Datum muss die Verfügbarkeit des ausgewählten Zeitfensters prüfen. Die Prüfung ist nicht optional. |
| «extend» | UC-08 → UC-02 | Das Filtern nach Stadt ist optional. Bedingung: Der Besucher wählt eine Stadt aus. Erweiterungspunkt: Hallenliste eingrenzen. |
| «extend» (seit #73) | UC-09 → UC-02 | Die Suche nach Postleitzahl ist optional und mit UC-08 kombinierbar. Bedingung: Der Besucher gibt eine Postleitzahl ein. Erweiterungspunkt: Hallenliste eingrenzen. |

**Nachtrag 07.12.2026 (Issue #73, Abschlusskorrekturen):** Das Diagramm zeigt UC-09 „Nach Postleitzahl suchen“ mit der Assoziation zum Besucher und «extend» UC-09 → UC-02 mit der Bedingung [Postleitzahl eingegeben] am Erweiterungspunkt „Hallenliste eingrenzen“. Alle bisherigen acht Use Cases, Akteure und Beziehungen sind unverändert enthalten; die unteren Elemente sind nur um 90 Pixel nach unten gerückt. Bearbeitbare Quelle ist `use-cases.drawio` (draw.io-Format) im selben Ordner; dasselbe Modell ist auch im SVG eingebettet. Die frühere Aussage, es gebe keine bearbeitbare Quelle, war falsch: Das SVG enthielt das Modell schon seit Commit `50b3cbe` im Attribut `content` (Reviewprotokoll #73, R73-08).

Die Anmeldung (UC-01) ist ein eigenständiger Use Case. Ein gültiger Anmeldestatus ist Vorbedingung der Buchungsverwaltung. Daher wird keine verpflichtende erneute Anmeldung per «include» bei jedem Buchungs- oder Stornierungsvorgang modelliert. Diese Modellierungsentscheidung weicht bewusst vom Beispiel im Claude-Gesamtplan ab und hält Diagramm und Vorbedingungen konsistent.

UC-07 und UC-08 konkretisieren vorhandene Anforderungen (REQ-04.2 und REQ-02.2); sie erweitern den Funktionsumfang nicht. Eine automatische Empfehlung anderer Zeitfenster ist nicht Teil der bisherigen Anforderungen. Bei einem Buchungskonflikt erhält der Nutzer einen Hinweis und kann selbst ein anderes Zeitfenster auswählen.

## 3. Übersicht und Querverweise

Alle aufgeführten Use Cases außer UC-09 konkretisieren Must-Anforderungen des MVP. UC-09 konkretisiert die Could-Anforderungen REQ-02.3 bis REQ-02.5 (Priorität seit 13.12.2026, R40-06). Grundlage sind der Claude-Gesamtplan (28.11.2026, S. 2–3, 10–11), die [funktionalen Anforderungen](04-1-epics-user-stories.md) und die beiden bestätigten Interviewprotokolle. Die Interviewbezüge stützen den fachlichen Bedarf; konkrete MVP-Ausgestaltungen bleiben Projektentscheidungen. Die Bestätigung der Interviewaussagen ist keine Freigabe sämtlicher Use Cases durch die Interviewpartner.

| ID | Name | User Story | Anforderungen | Akzeptanzkriterien | Ziele |
|---|---|---|---|---|---|
| UC-01 | Anmelden | US-01 | REQ-01.1, REQ-01.2 | AK-01.1, AK-01.2 | Z-2 |
| UC-02 | Hallen suchen | US-02 | REQ-02.1, REQ-02.2 | AK-02.1, AK-02.2 | Z-1 |
| UC-03 | Freie Zeitfenster anzeigen | US-03 | REQ-03.1, REQ-03.2 | AK-03.1, AK-03.2 | Z-1 |
| UC-04 | Zeitfenster buchen | US-04 | REQ-04.1 bis REQ-04.4 | AK-04.1 bis AK-04.7 | Z-2, Z-2.1, Z-3, Z-3.1 |
| UC-05 | Buchung stornieren | US-05 | REQ-05.2, REQ-05.3 | AK-05.2, AK-05.3 | Z-2 |
| UC-06 | Eigene Buchungen ansehen | US-05 | REQ-05.1, REQ-05.3 | AK-05.1, AK-05.3 | Z-2 |
| UC-07 | Verfügbarkeit prüfen | US-04 | REQ-04.2 | AK-04.1, AK-04.2, AK-04.4 | Z-3, Z-3.1 |
| UC-08 | Stadtfilter anwenden | US-02 | REQ-02.2 | AK-02.2 | Z-1 |
| UC-09 | Nach Postleitzahl suchen (seit #73) | US-02 | REQ-02.3 bis REQ-02.5 | AK-02.3 bis AK-02.7 | Z-1 |

### Interviewbezüge und Projektentscheidungen

| Use Case | Quellen / fachliche Einordnung |
|---|---|
| UC-01 | I-01-A8 und I-02-A8: Kontoanmeldung akzeptiert. Vorhandene Testkonten sind eine MVP-Entscheidung. |
| UC-02 | I-01-A3, I-01-A4 und I-02-A4: allgemeiner Bedarf nach einer Übersicht bzw. Halleninformationen. Name und Stadt sind die festgelegten MVP-Angaben; weitere gewünschte Halleninformationen bleiben außerhalb des MVP. |
| UC-03 | I-01-A4, I-01-A7, I-02-A6 und I-02-A7: Verfügbarkeit, buchbare und feste Zeitfenster. Fünf Slots à 60 Minuten sind eine MVP-Entscheidung; I-01-A5 und I-02-A5 nennen 90 Minuten als Wunsch. |
| UC-04 | I-01-A2, I-01-A3, I-01-A4, I-02-A2 und I-02-A6: Bedarf bzw. Ausgangslage für eine Online-Buchung. Die automatische Konfliktprüfung ist eine MVP-Entscheidung. |
| UC-05, UC-06 | Eigene Buchungsverwaltung und Stornierung sind MVP-Entscheidungen. I-02-A6 hat nur einen indirekten Bezug zu kurzfristigen Ausfällen. |
| UC-07 | MVP-Entscheidung zur Vermeidung von Doppelbuchungen (Z-3, Z-3.1, REQ-04.2, NFR-04). Kein ausdrücklich bestätigter Interviewwunsch. |
| UC-08 | Stadtfilter als MVP-Ausgestaltung von REQ-02.2, nicht ausdrücklich in den Interviews gefordert. |
| UC-09 | Nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung (#73). Nicht aus den Interviews und nicht aus einer Vorgabe der Lehrveranstaltung. |

Die Quellen sind in [I-01](erhebung/interview-01.md), [I-02](erhebung/interview-02.md) und der [Interviewauswertung](erhebung/auswertung.md) dokumentiert. Die Anforderungsbeziehungen werden in der [Traceability-Matrix](../traceability.md) zusammengeführt. Qualitätsbezüge: UC-03 zu NFR-01, UC-04 zu NFR-02 und NFR-04, UC-01 zu NFR-03 sowie UC-03/UC-04 zu NFR-06; NFR-05 betrifft die Testbarkeit der Buchungslogik. Siehe [NFR-Dokumentation](05-nfr.md).

## 4. Use-Case-Beschreibungen

Die folgenden Vorlagen verwenden die Felder aus der Musterlösung des Professors zu Übungsblatt 2 (Aufgabe 4b) und ergänzen Priorität, Querverweise sowie Fehlerbedingungen. UC-04 und UC-05 werden besonders ausführlich beschrieben.

### UC-01 – Anmelden

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Gast |
| Beschreibung | Der Gast meldet sich mit einem vorhandenen Testkonto an. |
| Auslöser | Der Gast wählt die Anmeldung. |
| Vorbedingungen | Der Gast ist nicht angemeldet. |
| Nachbedingungen bei Erfolg | Der Gast ist als Nutzer angemeldet. |
| Nachbedingungen bei Misserfolg | Der Gast bleibt nicht angemeldet. |
| Verweise | US-01, REQ-01, AK-01.1, AK-01.2 |

**Hauptszenario:**
1. Der Gast öffnet das Anmeldeformular.
2. Er gibt die Zugangsdaten ein und bestätigt.
3. Das System prüft die Zugangsdaten.
4. Das System meldet ihn bei gültigen Zugangsdaten als Nutzer an.

**Alternativszenario 3a:** Zugangsdaten ungültig: Das System lehnt die Anmeldung ab, zeigt einen verständlichen Hinweis und ermöglicht einen erneuten Versuch.

### UC-02 – Hallen suchen

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Besucher (Gast oder Nutzer) |
| Beschreibung | Der Besucher sieht die vorhandenen Hallen. |
| Auslöser | Der Besucher öffnet die Hallenübersicht. |
| Vorbedingungen | Keine Anmeldung erforderlich. |
| Nachbedingungen bei Erfolg | Die Hallen werden mit Name und Stadt angezeigt. |
| Erweiterungspunkt | Hallenliste eingrenzen; optional UC-08 bei Auswahl einer Stadt. |
| Verweise | US-02, REQ-02, AK-02.1, AK-02.2 |

**Hauptszenario:**
1. Der Besucher öffnet die Hallenübersicht.
2. Das System ermittelt die vorhandenen Hallen.
3. Das System zeigt die Hallen mit Name und Stadt an.

**Alternativszenario 3a:** Der Besucher möchte die Liste eingrenzen: UC-08 wird am Erweiterungspunkt ausgeführt. Eine leere Ergebnisliste wird als solche angezeigt (vorgeschlagenes Detail, noch zu validieren).

### UC-03 – Freie Zeitfenster anzeigen

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Besucher (Gast oder Nutzer) |
| Beschreibung | Der Besucher sieht für eine Halle und ein Datum die Belegung der Zeitfenster. |
| Auslöser | Der Besucher wählt eine Halle und ein Datum aus. |
| Vorbedingungen | Die gewählte Halle existiert und das Datum ist gültig; keine Anmeldung erforderlich. |
| Nachbedingungen bei Erfolg | Die fünf Zeitfenster werden mit aktuellem Status frei oder belegt angezeigt. Keine Buchung wird angelegt. |
| Verweise | US-03, REQ-03, AK-03.1, AK-03.2 |

**Hauptszenario:**
1. Der Besucher wählt eine Halle und ein Datum.
2. Das System ermittelt die Belegung der fünf Zeitfenster (17–18, 18–19, 19–20, 20–21 und 21–22 Uhr).
3. Das System zeigt alle fünf Zeitfenster mit Status frei oder belegt an.

**Alternativszenario 3a:** Alle Zeitfenster sind belegt: Das System zeigt alle als belegt an. Dies ist ein gültiges Ergebnis, kein Systemfehler.

### UC-04 – Zeitfenster buchen

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Nutzer |
| Beschreibung | Der Nutzer bucht ein Zeitfenster einer Halle an einem Datum. |
| Auslöser | Der Nutzer wählt für ein angezeigtes freies Zeitfenster die Buchungsfunktion. |
| Vorbedingungen | Der Nutzer ist angemeldet; Halle, Datum und Zeitfenster sind ausgewählt und gültig. Das gewählte Datum darf nicht vor dem aktuellen Kalenderdatum in der Anwendungszeitzone Europe/Berlin liegen; heute und zukünftige Tage sind zulässig. Datum und aktuelle Verfügbarkeit müssen noch geprüft werden. |
| Nachbedingungen bei Erfolg | Genau eine Buchung für diesen Nutzer, diese Halle, dieses Datum und dieses Zeitfenster besteht. Das Zeitfenster ist belegt; der Nutzer erhält eine Bestätigung. |
| Nachbedingungen bei Misserfolg | Keine zusätzliche Buchung entsteht; bestehende Buchungen bleiben unverändert. |
| Includes | UC-07 – Verfügbarkeit prüfen |
| Erweiterungen | Keine. Die Konfliktbehandlung ist ein Alternativszenario, keine automatische Zeitfensterempfehlung. |
| Verweise | US-04, REQ-04.1 bis REQ-04.4, AK-04.1 bis AK-04.7 |

**Hauptszenario:**
1. Der Nutzer löst den Buchungsversuch für das gewählte Zeitfenster aus.
2. Das System prüft den gültigen Anmeldestatus.
3. Das System prüft, ob das gewählte Datum nicht vor dem aktuellen Kalenderdatum in der Anwendungszeitzone Europe/Berlin liegt. Maßgeblich ist nur das Kalenderdatum; heute und zukünftige Tage sind zulässig, auch wenn die Uhrzeit eines Zeitfensters am heutigen Tag bereits vergangen ist.
4. Bei zulässigem Datum prüft das System mit UC-07, ob das Zeitfenster für diese Halle und dieses Datum noch frei ist.
5. Das System legt die Buchung nur an, wenn dadurch keine Doppelbuchung entsteht. Prüfung und Speicherung müssen auch bei gleichzeitigen Anfragen zusammen die Eindeutigkeit gewährleisten.
6. Das System zeigt die Buchungsbestätigung und den aktualisierten Belegungsstatus an.

**Alternativ- und Fehlerszenarien:**
- 2a – Anmeldung fehlt oder ist nicht mehr gültig: Das System lehnt den Buchungsversuch ab. Es wird keine Buchung angelegt. Eine neue Anmeldung kann separat über UC-01 erfolgen (AK-04.3).
- 3a – Vergangener Tag: Liegt das gewählte Datum vor dem aktuellen Kalenderdatum in der Anwendungszeitzone Europe/Berlin, lehnt das System den Buchungsversuch mit dem Hinweis „Vergangene Tage können nicht gebucht werden.“ ab. Es wird keine Buchung gespeichert; bestehende Buchungen bleiben unverändert. Das gilt unabhängig davon, ob der Versuch über die Oberfläche oder als direkt übermittelte Anfrage eingeht (REQ-04.4, AK-04.5).
- 4a – Zeitfenster bereits belegt: Das System lehnt die Buchung mit einem verständlichen Hinweis ab. Der Nutzer kann die Zeitfensterübersicht aktualisieren und selbst ein anderes Zeitfenster wählen (AK-04.2).
- 5a – Gleichzeitige Buchungsversuche: Bei zwei gleichzeitigen gültigen Buchungsversuchen für dasselbe freie Zeitfenster entsteht genau eine Buchung. Der andere Versuch wird abgelehnt; der betroffene Nutzer erhält einen verständlichen Hinweis. Die erfolgreiche Buchung bleibt erhalten (REQ-04.2, AK-04.4, NFR-04).

Buchungen für heute (AK-04.6) und für zukünftige Tage (AK-04.7) folgen dem Hauptszenario.

**Änderung 07.12.2026 (Issue #29):** Nach der fachlichen Entscheidung des Projektverantwortlichen (REQ-04.4) wurde die Prüfung des Buchungsdatums als Schritt 3 eingefügt und das Szenario 3a ergänzt. Die bisherigen Szenarien „Zeitfenster bereits belegt“ und „Gleichzeitige Buchungsversuche“ heißen seitdem 4a und 5a (vorher 3a und 4a). Die Datumsprüfung ist Teil von UC-04 und kein eigener Use Case; UC-07 bleibt unverändert.

### UC-05 – Buchung stornieren

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Nutzer |
| Beschreibung | Der Nutzer hebt eine eigene bestehende Buchung auf. |
| Auslöser | Der Nutzer wählt die Stornierungsfunktion für eine Buchung. |
| Vorbedingungen | Der Nutzer ist angemeldet und hat eine Buchung zur Stornierung ausgewählt. Die Berechtigung und das Bestehen der Buchung werden noch geprüft. |
| Nachbedingungen bei Erfolg | Die eigene Buchung ist aufgehoben, erscheint nicht mehr in der Übersicht und das zugehörige Zeitfenster ist wieder frei. |
| Nachbedingungen bei Misserfolg | Keine unberechtigte Veränderung findet statt. Andere Buchungen bleiben unverändert. |
| Includes / Erweiterungen | Keine; UC-06 kann der Stornierung vorausgehen, muss aber nicht erneut ausgeführt werden. |
| Verweise | US-05, REQ-05.2, REQ-05.3, AK-05.2, AK-05.3 |

**Hauptszenario:**
1. Der Nutzer löst die Stornierung für die ausgewählte Buchung aus.
2. Das System prüft den gültigen Anmeldestatus.
3. Das System prüft, ob die Buchung noch besteht und dem angemeldeten Nutzer gehört.
4. Das System hebt ausschließlich diese eigene Buchung auf und gibt das Zeitfenster frei.
5. Das System aktualisiert die eigene Buchungsübersicht.

**Alternativ- und Fehlerszenarien:**
- 2a – Anmeldung fehlt: Das System lehnt die Stornierung ab. Keine Buchung wird geändert. Dies folgt aus der Nutzerrolle und ist bei der Validierung als eigenes Akzeptanzkriterium zu prüfen.
- 3a – Fremde Buchung: Das System verweigert den Zugriff. Die fremde Buchung bleibt erhalten und das Zeitfenster bleibt belegt (AK-05.3).
- 3b – Buchung existiert nicht mehr: Das System nimmt keine weitere Änderung vor. Ein verständlicher Hinweis ist als Fehlerbehandlung vorgesehen und noch zu validieren.

### UC-06 – Eigene Buchungen ansehen

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Nutzer |
| Beschreibung | Der Nutzer sieht seine eigenen Buchungen. |
| Auslöser | Der Nutzer öffnet die persönliche Buchungsübersicht. |
| Vorbedingungen | Der Nutzer ist angemeldet. |
| Nachbedingungen bei Erfolg | Nur eigene Buchungen mit Halle, Datum und Zeitfenster werden angezeigt. |
| Nachbedingungen bei Misserfolg | Keine fremden Buchungsdaten werden ausgegeben. |
| Verweise | US-05, REQ-05.1, REQ-05.3, AK-05.1, AK-05.3 |

**Hauptszenario:**
1. Der Nutzer öffnet die Übersicht.
2. Das System prüft den Anmeldestatus und ermittelt ausschließlich seine eigenen Buchungen.
3. Das System zeigt die Buchungen mit Halle, Datum und Zeitfenster an.

**Alternativszenarien:** 2a – Kein gültiger Anmeldestatus: Zugriff wird verweigert (Rollenregel). 2b – Direkter Zugriff auf eine fremde Buchung: Das System lehnt den Zugriff ab (AK-05.3). 3a – Keine eigenen Buchungen vorhanden: Die Übersicht bleibt leer; eine verständliche Anzeige ist als Detail noch zu validieren.

### UC-07 – Verfügbarkeit prüfen (eingeschlossener Use Case)

| Feld | Inhalt |
|---|---|
| Priorität | Must |
| Akteur | Nutzer, indirekt über UC-04 |
| Beschreibung | Das System prüft, ob das angeforderte Zeitfenster noch frei ist. |
| Auslöser | UC-04 erreicht die verpflichtende Verfügbarkeitsprüfung. |
| Vorbedingungen | Halle, Datum und Zeitfenster sind bekannt und gültig. |
| Nachbedingungen | Das Ergebnis frei oder belegt liegt vor; die Prüfung allein erzeugt keine Buchung. |
| Verweise | US-04, REQ-04.2, AK-04.1, AK-04.2, AK-04.4 |

**Hauptszenario:** 1. Das System prüft die Belegung für die Kombination aus Halle, Datum und Zeitfenster. 2. Das System liefert das Ergebnis an UC-04 zurück.

**Alternativszenario 2a:** Ist das Zeitfenster belegt, wird UC-04 im Konfliktszenario fortgesetzt. Die endgültige Verhinderung einer Doppelbuchung bleibt auch beim Speichern verpflichtend.

### UC-08 – Stadtfilter anwenden (erweiternder Use Case)

| Feld | Inhalt |
|---|---|
| Priorität | Must als angebotene Funktion; ihre Nutzung ist optional. |
| Akteur | Besucher (Gast oder Nutzer) |
| Beschreibung | Der Besucher grenzt die Hallenliste auf eine Stadt ein. |
| Auslöser | Der Besucher wählt eine Stadt in der Hallenübersicht. |
| Vorbedingungen | UC-02 läuft am Erweiterungspunkt „Hallenliste eingrenzen“. |
| Nachbedingungen | Nur Hallen der gewählten Stadt werden angezeigt. |
| Extends | UC-02; Bedingung: Stadt ausgewählt. |
| Verweise | US-02, REQ-02.2, AK-02.2 |

**Hauptszenario:** 1. Der Besucher wählt eine Stadt. 2. Das System filtert die Hallenliste. 3. Das System zeigt die gefilterte Liste an.

**Alternativszenario 3a:** Es gibt keine passende Halle. Das System zeigt eine leere Ergebnisliste an (vorgeschlagenes Detail, noch zu validieren).

### UC-09 – Nach Postleitzahl suchen (erweiternder Use Case, seit #73)

Nachträgliche, vom Projektverantwortlichen am 07.12.2026 freigegebene Erweiterung (Issue #73); nicht aus den Interviews und nicht aus einer Vorgabe der Lehrveranstaltung.

| Feld | Inhalt |
|---|---|
| Priorität | Could (REQ-02.3 bis REQ-02.5; Entscheidung des Projektverantwortlichen vom 13.12.2026, R40-06). Die Nutzung ist optional; die Hallenauswahl bleibt über UC-02 und UC-08 vollständig möglich. Bisheriger Eintrag: „Wie REQ-02 angeboten; ihre Nutzung ist optional.“ |
| Akteur | Besucher (Gast oder Nutzer) |
| Beschreibung | Der Besucher grenzt die Hallenliste auf eine exakte fünfstellige Postleitzahl ein, wahlweise zusammen mit dem Stadtfilter (UC-08). |
| Auslöser | Der Besucher gibt in der Hallenübersicht eine Postleitzahl ein und wählt „Filtern“. |
| Vorbedingungen | UC-02 läuft am Erweiterungspunkt „Hallenliste eingrenzen“. |
| Nachbedingungen | Nur Hallen mit genau dieser Postleitzahl (und gegebenenfalls in der gewählten Stadt) werden angezeigt; die Eingabe bleibt im Suchfeld, der aktive Filter wird genannt. Gebucht oder gespeichert wird nichts. |
| Extends | UC-02; Bedingung: Postleitzahl eingegeben. |
| Verweise | US-02, REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7 |

**Hauptszenario:** 1. Der Besucher gibt eine Postleitzahl ein, optional mit einer Stadt. 2. Das System entfernt Leerzeichen am Anfang und Ende und prüft die Eingabe. 3. Das System filtert die Hallenliste exakt nach Postleitzahl und gegebenenfalls Stadt. 4. Das System zeigt die gefilterte Liste und den aktiven Filter an.

**Alternativszenario 2a:** Das Suchfeld ist leer. Das System filtert nicht nach Postleitzahl; es gilt UC-02 bzw. UC-08.

**Alternativszenario 2b:** Die Eingabe besteht nicht aus genau fünf Ziffern. Das System zeigt „Bitte gib eine gültige fünfstellige Postleitzahl ein.“ und keine Hallenliste (AK-02.4).

**Alternativszenario 3a:** Keine Halle passt. Das System zeigt „Für deine Suche wurden keine Sporthallen gefunden.“ (AK-02.5, AK-02.6).

**Alternativszenario 4a:** Der Besucher wählt „Filter zurücksetzen“. Das System hebt Stadt- und Postleitzahlfilter auf und zeigt alle Hallen (AK-02.7).

**Änderung 09.12.2026 (Issue #75, R30-12):** Die Hinweise in 2b und 3a sprechen die Nutzer jetzt mit „du“ an (bisher „Bitte geben Sie …“ und „Für Ihre Suche …“). Ablauf und Ergebnis bleiben unverändert.

## 5. Validierung und offene Aufgaben

- [x] UML-Diagramm erstellen und in die Dokumentation einbinden.
- [x] Acht Use-Case-Vorlagen mit IDs, Akteuren, Szenarien und Anforderungsbezügen dokumentieren.
- [x] Interviewbezüge und MVP-Entscheidungen für die Use Cases dokumentieren.
- [x] Querverweise zur Traceability-Matrix vorbereiten.
- [ ] Aktuelle SVG-Darstellung im Repository sowie Konsistenz aller Artefakte vor Release v0.1 prüfen (Issue #13).
- [ ] Vorgesehene Randfälle und Fehlerbehandlungen bei der Gesamtvalidierung beurteilen und bei Bedarf durch Akzeptanzkriterien konkretisieren.
- [ ] Eigene Prüfung und zentrale KI-Nutzungsdokumentation abschließen.

Die fünf einstündigen Zeitfenster zwischen 17:00 und 22:00 Uhr bleiben der Ausgangsstand des MVP. Die von beiden Interviewpartnern genannten 90 Minuten werden als Erweiterungsbedarf dokumentiert, nicht als bereits beschlossene Änderung. Der bisherige Dokumentationsstand sieht aufgrund der mitgeteilten Stud.IP-Nachricht des Professors vom 01.12.2026 keine künstliche Änderungsanforderung zur Umstellung auf zwei Stunden vor. Da der Gesamtplan und die NFR-Dokumentation noch auf CR-01 verweisen, ist die Behandlung dieses Nachweises bei der Gesamtvalidierung zu klären. Der Nachweis der Änderbarkeit (NFR-06) bleibt vorgesehen.

## 6. Quellen

- Offizielle Projektaufgabe Software Engineering WS 2026/27, Kai Petersen, S. 2, Abschnitt 3, Artefakt 1 (Use-Case-Diagramm und ausgefüllte Templates).
- Musterlösung Übungsblatt 2, Aufgabe 4a–b, S. 4–5 (Akteure, Generalisierung, «include», «extend», Auslöser, Vor-/Nachbedingungen, Szenarien).
- Claude-Gesamtplan vom 28.11.2026, S. 10–11 (geplante Use Cases und Vorlagen; Modellierungsabweichungen in Abschnitt 2 erläutert).
- [Epics, User Stories und funktionale Anforderungen](04-1-epics-user-stories.md) · [Ziele](03-ziele.md) · [Stakeholder](02-stakeholder.md) · [Traceability-Matrix](../traceability.md)

---
**KI-Nutzung:** Entwurf mit ChatGPT (01.12.2026). Prompt sinngemäß: Mit Issue #10 (Use Cases und Use-Case-Diagramm) für HallenBuchung fortfahren und auf fachliche Qualität achten. ChatGPT hat die vorhandenen sechs Use-Case-IDs beibehalten, zwei Teil-Use-Cases sowie einen abstrakten Oberakteur vorgeschlagen, die Vorlagen formuliert und die Beziehungen gegenüber dem Plan angepasst. Überarbeitung mit ChatGPT am 03.12.2026: Abgleich der acht Beschreibungen mit den bekannten Anforderungen und Interviewbezügen, Aktualisierung des Status und Ergänzung der Rückmeldung bei konkurrierenden Buchungen. Am 07.12.2026 ergänzte Claude Code (Opus) in UC-04 die Datumsprüfung (REQ-04.4, Europe/Berlin), das Szenario 3a und die Querverweise nach der fachlichen Entscheidung des Projektverantwortlichen. Die Prüfung der aktuellen SVG-Datei und die eigene fachliche Freigabe durch den Projektverantwortlichen bleiben offen. Details: [KI-Protokoll](../ki-nutzung.md).
