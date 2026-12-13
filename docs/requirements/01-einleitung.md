# 01 – Einleitung und Produktvision

**Status:** Nach dem Abgleich mit zwei anonymisierten Interviews
überarbeitet (02.12.2026). Beide Interviewpartner haben ihre
zusammengefassten Antworten bestätigt und der anonymisierten Verwendung
zugestimmt. Die MVP-Abgrenzung wurde anschließend festgelegt.

## Produktvision

Sportgruppen, Vereine und Schulen benötigen passende Hallenzeiten für
ihre sportlichen Aktivitäten. Die Interviews zeigen unterschiedliche
heutige Abläufe: Teilweise werden Hallenzeiten über einen Verein
organisiert, teilweise bestehen feste Hallenzeiten ohne individuelle
Buchung. Eine zentrale Übersicht über verfügbare Zeiten ist nicht
überall vorhanden. Zudem wurden sowohl hohe Auslastung als auch
zeitweiliger Leerstand angesprochen.

HallenBuchung soll eine Web-Anwendung bereitstellen, in der Nutzer
städtische Sport- und Schulturnhallen finden, freie feste Zeitfenster
für ein Datum einsehen und online buchen können. Nutzer sollen ihre
eigenen Buchungen anzeigen und stornieren können. Doppelbuchungen sollen
verhindert werden.

## Projektumfang (MVP)

| ID     | Geplanter Umfang                                        | Priorität |
|--------|---------------------------------------------------------|-----------|
| REQ-01 | Anmeldung mit vorhandenem Konto                         | Must      |
| REQ-02 | Hallen anzeigen und nach Stadt filtern                  | Must      |
| REQ-03 | Freie Zeitfenster einer Halle für ein Datum anzeigen    | Must      |
| REQ-04 | Freies Zeitfenster buchen; Doppelbuchungen ausschließen | Must      |
| REQ-05 | Eigene Buchungen anzeigen und stornieren                | Must      |
| REQ-06 | Registrierung neuer Nutzer                              | Won’t     |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter              | Won’t     |
| REQ-08 | Bezahlung, E-Mail-Benachrichtigungen und Kartenansicht  | Won’t     |

**Ergänzung 13.12.2026 (#40, R40-06):** Die nachträglich ergänzte
Postleitzahlsuche (REQ-02.3 bis REQ-02.5, #73) hat die Priorität Could
und gehört nicht zum MVP. Die Prioritäten im Einzelnen und die der
nichtfunktionalen Anforderungen stehen in
[04-1](04-1-epics-user-stories.md), Abschnitt 4, und
[05-nfr](05-nfr.md), Abschnitt 5.

Hallen und Zeitfenster werden für den ersten Stand als Startdaten
bereitgestellt. Die Anmeldung erfolgt mit einem bereits vorhandenen
Konto; eine Registrierung neuer Nutzer ist nicht Teil des MVP.

### Feste Zeitfenster im MVP

Für den ersten Stand sind fünf feste Zeitfenster zwischen 17:00 und
22:00 Uhr vorgesehen:

- 17:00–18:00 Uhr
- 18:00–19:00 Uhr
- 19:00–20:00 Uhr
- 20:00–21:00 Uhr
- 21:00–22:00 Uhr

Jedes Zeitfenster dauert 60 Minuten. Die festen Zeitfenster halten die
Buchungslogik im MVP überschaubar. Ein Zeitfenster kann pro Halle und
Tag nur einmal gebucht werden; die konkrete Konfliktprüfung wird in den
funktionalen Anforderungen und Tests spezifiziert.

## Interviewerkenntnisse und MVP-Abgrenzung

Die folgenden Punkte fassen die zwei anonymisierten und bestätigten
Interviews zusammen. Sie unterscheiden beobachtete heutige Abläufe von
Wünschen für eine mögliche zukünftige Nutzung.

### I-01 – Fußball / Vereins- und Gruppennutzung

- Als Sportart wurde Fußball genannt. Zur bisherigen Nutzung wurden eine
  geringe Nutzung beziehungsweise eine wöchentliche zweistündige
  Schulveranstaltung beschrieben.
- Eine individuelle Buchung findet derzeit nicht beziehungsweise nur
  offiziell über einen Verein statt. Eine feste zentrale
  Buchungsplattform wurde als fehlend beschrieben.
- Als wichtige Informationen wurden Kosten beziehungsweise eine
  Preisübersicht, Verfügbarkeit und der Buchungsablauf genannt. Auch die
  Personenanzahl wurde als möglicher relevanter Punkt erwähnt.
- Für eine mögliche Nutzung mit Kollegen wurden zweimal pro Woche
  jeweils 90 Minuten genannt, besonders im Winter.
- Feste Zeitfenster wurden bevorzugt. Zusätzlich wurde vorgeschlagen,
  die tägliche Buchungsdauer beispielsweise auf höchstens drei Stunden
  zu begrenzen.
- **Berücksichtigung im MVP:** Die Anzeige freier Zeitfenster und die
  Online-Buchung werden berücksichtigt. Preisübersicht, Personenanzahl
  und eine tägliche Buchungsgrenze werden als mögliche spätere
  Anforderungen dokumentiert.

### I-02 – Badminton / Schulsport und Veranstaltungsorganisation

- Genannt wurden Badminton und Schulsport sowie eine Nutzung an sechs
  Tagen pro Woche.
- Bisher bestehen feste Hallenzeiten; eine individuelle Buchung findet
  nicht statt.
- Als Problem wurden fehlende Flexibilität sowie starke Auslastung und
  zeitweiliger Leerstand genannt.
- Wichtig sind die Hallengröße und die verfügbaren Materialien.
- Die Nutzung findet privat abends und beruflich morgens statt. Als
  gewünschte Nutzungsdauer wurden 90 Minuten genannt.
- Gewünscht wurden buchbare Zeitfenster, geteilte Hallennutzung
  (beispielsweise eine Hallenhälfte für Tischtennis und eine für
  Badminton), eine intelligentere Abstimmung der Verteilung und flexible
  Angebote bei kurzfristigem Entfall.
- **Berücksichtigung im MVP:** Hallensuche und feste buchbare
  Zeitfenster werden berücksichtigt. Hallengröße und Materialien,
  geteilte Nutzung, intelligente Verteilung, kurzfristige Ersatzangebote
  und zusätzliche Morgenzeiten bleiben mögliche Erweiterungen.

### Bewusste MVP-Entscheidung: 60 statt 90 Minuten

Beide Interviewpartner nannten eine gewünschte Nutzungsdauer von 90
Minuten und bevorzugten grundsätzlich feste Zeitfenster. Für das MVP
bleiben dennoch die fünf festgelegten Zeitfenster von jeweils 60 Minuten
zwischen 17:00 und 22:00 Uhr bestehen.

Der 90-Minuten-Wunsch wird ausdrücklich als zukünftiger
Erweiterungsbedarf dokumentiert und nicht verworfen. Eine spätere
Umsetzung müsste klären, wie längere Buchungen mit den festen
Zeitfenstern und der Vermeidung von Überschneidungen vereinbart werden
können.

### Weitere mögliche Erweiterungen

Die folgenden Punkte wurden in den Interviews angesprochen, gehören aber
nicht zum festgelegten MVP:

- Preis- beziehungsweise Kostenübersicht und Angaben zur Personenanzahl.
- Weitere Halleninformationen, insbesondere Hallengröße und verfügbare
  Materialien.
- Buchungsmöglichkeiten am Morgen.
- Geteilte Nutzung einer Halle.
- Unterstützung einer bedarfsgerechteren Verteilung bei hoher Auslastung
  und zeitweisem Leerstand.
- Flexible Angebote, wenn eine Hallenzeit kurzfristig entfällt.
- Prüfung einer Begrenzung der täglichen Buchungsdauer.
- Buchung von 90-minütigen Nutzungszeiten.

Diese Punkte sind dokumentierte Wünsche beziehungsweise Prüfpunkte. Sie
sind keine zugesagten Funktionen des aktuellen MVP.

## Quellen und Verweise

- Anonymisierte Interviews I-01 und I-02; beide Interviewpartner haben
  die zusammengefassten Antworten bestätigt und der anonymisierten
  Verwendung zugestimmt.
- HallenBuchung-Gesamtplan vom 28.11.2026, insbesondere zum vorgesehenen
  MVP-Umfang und zu den festen Zeitfenstern.
- [Stakeholderanalyse](02-stakeholder.md)
- [Ziele und Zielbaum](03-ziele.md)
- [Glossar](glossar.md)

------------------------------------------------------------------------

**KI-Nutzung:** Überarbeitung mit ChatGPT am 02.12.2026 auf Grundlage
der bestätigten anonymisierten Interviewantworten und der gemeinsam
festgelegten MVP-Abgrenzung. Die fachliche Prüfung des vollständigen
Diffs und die Freigabe vor dem Merge erfolgen durch den
Projektverantwortlichen. Details: [KI-Protokoll](../ki-nutzung.md).
