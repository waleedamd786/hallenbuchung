# 01 – Einleitung und Produktvision

**Status:** Nach dem Abgleich mit zwei anonymisierten Interviews
aktualisiert. Beide Interviewpartner haben die zusammengefassten
Antworten bestätigt und der anonymisierten Verwendung zugestimmt. Die
MVP-Abgrenzung wurde anschließend festgelegt.

## Produktvision

Sportgruppen, Vereine und Schulen benötigen passende Hallenzeiten für
ihre sportlichen Aktivitäten. Die Interviews zeigen unterschiedliche
heutige Abläufe: Hallenzeiten werden teilweise über einen Verein
vergeben, teilweise bestehen feste Hallenzeiten ohne individuelle
Buchung. Eine zentrale Übersicht über verfügbare Zeiten ist dabei nicht
überall vorhanden. Außerdem wurde von hoher Auslastung und gleichzeitig
zeitweisem Leerstand berichtet.

HallenBuchung soll eine Web-Anwendung bereitstellen, in der Nutzer
städtische Sport- und Schulturnhallen finden, freie feste Zeitfenster
für ein Datum einsehen und online buchen können. Nutzer sollen ihre
eigenen Buchungen übersichtlich anzeigen und stornieren können.
Doppelbuchungen sollen verhindert werden.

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
| REQ-08 | Bezahlung, E-Mail, Kartenansicht                        | Won’t     |

Hallen und Zeitfenster werden für den ersten Stand als Startdaten
bereitgestellt. Die Buchung erfolgt über feste Zeitfenster. Ein
Zeitfenster kann pro Halle und Tag nur einmal gebucht werden.

### Feste Zeitfenster im MVP

Für den ersten Stand sind fünf feste Zeitfenster zwischen 17:00 und
22:00 Uhr vorgesehen:

- 17:00–18:00 Uhr
- 18:00–19:00 Uhr
- 19:00–20:00 Uhr
- 20:00–21:00 Uhr
- 21:00–22:00 Uhr

Jedes Zeitfenster dauert 60 Minuten. Diese Festlegung begrenzt die
Komplexität der Buchungs- und Konfliktprüfung. Sie passt außerdem zum in
beiden Interviews bestätigten grundsätzlichen Wunsch nach festen
Zeitfenstern.

## Erkenntnisse aus den Interviews und Abgrenzung

Die folgenden Angaben stammen aus den beiden anonymisierten und von den
Interviewpartnern bestätigten Interviews. Die Aussagen werden getrennt
dargestellt, damit unterschiedliche Nutzungssituationen nicht zu einer
vermeintlich einheitlichen Nutzung zusammengefasst werden.

### I-01 – Fußball / Vereinsnutzung

- Hallenzeiten werden bisher meist offiziell über den Verein
  organisiert. Eine zentrale Buchungsplattform wurde nicht beschrieben.
- Wichtig sind eine Übersicht zu Kosten beziehungsweise Preisen,
  Verfügbarkeit und Buchungsablauf sowie Angaben zur Personenanzahl.
- Für eine zukünftige Nutzung wurden zweimal pro Woche jeweils 90
  Minuten genannt, besonders im Winter.
- Bevorzugt werden feste Zeitfenster. Außerdem wurde eine Grenze von
  maximal drei Stunden pro Tag genannt.
- **Berücksichtigung im MVP:** Die zentrale Anzeige freier Zeitfenster
  und die Online-Buchung werden berücksichtigt. Preisübersicht,
  Personenanzahl und eine Begrenzung der täglichen Buchungsdauer sind
  zunächst nicht Bestandteil des MVP und bleiben als spätere Prüfpunkte
  dokumentiert.

### I-02 – Badminton / Schulsport

- Die Nutzung findet sechsmal pro Woche statt. Bisher bestehen feste
  Hallenzeiten statt einer individuellen Buchung.
- Als Problem wurden fehlende Flexibilität sowie starke Frequentierung
  und zeitweiliger Leerstand genannt.
- Wichtig sind Hallengröße und verfügbare Materialien.
- Die Nutzung findet privat abends und beruflich morgens statt. Als
  gewünschte Dauer wurden 90 Minuten genannt.
- Gewünscht wurden Slot-Buchungen, geteilte Hallennutzung
  (beispielsweise eine Hallenhälfte für Tischtennis und eine für
  Badminton), eine intelligente Verteilung und flexible Angebote bei
  kurzfristigem Entfall.
- **Berücksichtigung im MVP:** Hallensuche und feste buchbare
  Zeitfenster werden berücksichtigt. Hallengröße und Materialien,
  geteilte Nutzung, intelligente Verteilung, kurzfristige Ersatzangebote
  und zusätzliche Morgenzeiten bleiben mögliche Erweiterungen.

### Gemeinsame Erkenntnisse

Beide Interviewpartner haben eine Nutzungsdauer von 90 Minuten und
grundsätzlich feste Zeitfenster bestätigt. Die Antworten wurden von
beiden Interviewpartnern geprüft und bestätigt. Die anonymisierte
Verwendung wurde von beiden erlaubt.

### Bewusste MVP-Abgrenzung: 90 Minuten

Der Wunsch nach 90-minütigen Nutzungszeiten wird ausdrücklich
dokumentiert und nicht verworfen. Für das MVP bleiben dennoch die fünf
festgelegten Zeitfenster von jeweils 60 Minuten bestehen. Damit bleibt
die Buchungslogik im ersten Projektstand überschaubar und eindeutig
testbar.

Die Unterstützung von 90-minütigen Buchungen wird als möglicher
Erweiterungsbedarf für eine spätere Version festgehalten. Eine spätere
Umsetzung müsste unter anderem klären, wie 90 Minuten mit den festen
Zeitfenstern und der Vermeidung von Überschneidungen vereinbart werden.

### Weitere Erweiterungsbedarfe

Nicht Bestandteil des aktuellen MVP, aber durch die Interviews als
mögliche spätere Bedarfe erkennbar, sind:

- Buchung mit Angaben zur Personenanzahl und Anzeige von Kosten
  beziehungsweise Preisen.
- Anzeige zusätzlicher Halleninformationen, insbesondere Größe und
  verfügbare Materialien.
- Nutzung am Morgen zusätzlich zu den zunächst vorgesehenen Abendzeiten.
- Geteilte Nutzung einer Halle.
- Unterstützung einer bedarfsgerechteren Verteilung bei gleichzeitiger
  hoher Auslastung und Leerstand.
- Flexible Angebote, wenn eine Hallenzeit kurzfristig entfällt.
- Prüfung einer Begrenzung der täglichen Buchungsdauer.
- Unterstützung von 90-minütigen Nutzungszeiten.

Diese Punkte sind dokumentierte Interviewwünsche beziehungsweise
Prüfpunkte. Sie sind keine zugesagten Funktionen des aktuellen MVP.

## Quellen und Verweise

- Anonymisierte Interviews I-01 und I-02; beide Interviewpartner haben
  die zusammengefassten Antworten bestätigt und der anonymisierten
  Verwendung zugestimmt.
- HallenBuchung-Gesamtplan vom 28.11.2026, insbesondere zum vorgesehenen
  MVP-Umfang und zu den festen Zeitfenstern.
- [Stakeholder](02-stakeholder.md) · [Ziele](03-ziele.md) ·
  [Glossar](glossar.md)

------------------------------------------------------------------------

**KI-Nutzung:** Überarbeitung mit ChatGPT am 02.12.2026 auf Grundlage
der bestätigten anonymisierten Interviewergebnisse und der gemeinsam
festgelegten MVP-Abgrenzung. Die fachliche Prüfung des vollständigen
Diffs und die Freigabe vor dem Commit erfolgen durch den
Projektverantwortlichen. Details: [KI-Protokoll](../ki-nutzung.md).
