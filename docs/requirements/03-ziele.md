# 03 – Ziele und Zielbaum

**Status:** Nach dem Abgleich mit zwei anonymisierten und bestätigten
Interviews fachlich überarbeitet (02.12.2026). Die Zielstruktur ist ein
validierter Arbeitsstand für den MVP, aber noch mit den detaillierten
Anforderungen und der Traceability-Matrix abzugleichen. Die grafische
Darstellung wird im nächsten Schritt an diese Fassung angepasst.

## 1. Zielübersicht

| ID    | Ziel                                                                        | Bezug zu Anforderungen | Grundlage                                                          |
|-------|-----------------------------------------------------------------------------|------------------------|--------------------------------------------------------------------|
| Z-0   | Hallenzeiten bedarfsgerecht und nachvollziehbar nutzbar machen.             | REQ-01 bis REQ-05      | Produktvision; I-01, I-02                                          |
| Z-1   | Hallen und verfügbare Zeitfenster transparent auffindbar machen.            | REQ-02, REQ-03         | I-01, I-02                                                         |
| Z-2   | Die Buchung und Stornierung von Hallenzeiten online ermöglichen.            | REQ-01, REQ-04, REQ-05 | I-01, I-02; MVP-Entscheidung                                       |
| Z-2.1 | Den Buchungsablauf einfach und mit wenigen notwendigen Schritten gestalten. | insbesondere REQ-04    | I-01; abgeleitetes Qualitätsziel                                   |
| Z-3   | Doppelbelegungen von Hallenzeiten verhindern.                               | REQ-04                 | Produktvision; MVP-Entscheidung                                    |
| Z-3.1 | Die Verfügbarkeit eines Zeitfensters bei der Buchung automatisch prüfen.    | REQ-04                 | Gewählte MVP-Lösung                                                |
| Z-3.2 | Buchungen alternativ durch einen Hallenverwalter freigeben lassen.          | keine MVP-Anforderung  | Ursprüngliche Lösungsalternative; nicht durch Interviews bestätigt |

**Hinweis zu den Bezügen:** Die REQ-Zuordnungen sind zunächst eine
fachliche Zuordnung auf Ebene des geplanten MVP-Umfangs. Sie müssen mit
den IDs und Inhalten der detaillierten Anforderungsspezifikation sowie
der Traceability-Matrix abgeglichen werden. Eine Zuordnung bedeutet
nicht automatisch, dass ein Ziel durch eine einzelne Anforderung
vollständig erfüllt wird.

## 2. Interviewgrundlage und Validierung

Die folgenden Aussagen stammen aus den zwei anonymisierten Interviews.
Beide Interviewpartner haben die zusammengefassten Antworten bestätigt
und der anonymisierten Verwendung zugestimmt.

### I-01 – Fußball / Vereins- und Gruppennutzung

- Als bisherige Nutzung wurden Fußball und eine wöchentliche
  zweistündige Schulveranstaltung genannt. Eine weitere regelmäßige
  Nutzung findet derzeit kaum statt.
- Eine Hallenbuchung erfolgt, wenn überhaupt, offiziell über einen
  Verein. Eine feste zentrale Plattform für die Buchung wurde nicht
  beschrieben.
- Als wichtige Informationen wurden Kosten beziehungsweise eine
  Preisübersicht, Verfügbarkeit und der Buchungsablauf genannt. Auch die
  Personenanzahl wurde als möglicherweise relevante Angabe erwähnt.
- Für eine mögliche Nutzung mit Kollegen wurden zweimal pro Woche
  jeweils 90 Minuten genannt, besonders im Winter.
- Feste Zeitfenster wurden bevorzugt. Zusätzlich wurde als Vorschlag
  eine Begrenzung auf höchstens drei Stunden pro Tag genannt.
- **Bedeutung für die Ziele:** Die Aussagen stützen insbesondere die
  Ziele Z-1 und Z-2. Die Beschreibung eines schwierigen Buchungsablaufs
  ist ein Hinweis für Z-2.1. Preisübersicht, Personenanzahl und eine
  tägliche Buchungsgrenze sind mögliche Erweiterungen und keine
  festgelegten MVP-Ziele.

### I-02 – Badminton / Schulsport

- Genannt wurden Badminton und Schulsport sowie eine Nutzung an sechs
  Tagen pro Woche.
- Bisher bestehen feste Hallenzeiten; eine individuelle Buchung findet
  nicht statt.
- Als Problem wurden fehlende Flexibilität sowie starke Auslastung und
  zeitweiliger Leerstand genannt.
- Wichtig sind Hallengröße und verfügbare Materialien.
- Die Nutzung findet privat abends und beruflich morgens statt. Als
  gewünschte Nutzungsdauer wurden 90 Minuten genannt.
- Gewünscht wurden buchbare Zeitfenster, geteilte Hallennutzung
  (beispielsweise eine Hallenhälfte für Tischtennis und eine für
  Badminton), eine intelligentere Abstimmung der Verteilung und flexible
  Angebote bei kurzfristigem Entfall.
- **Bedeutung für die Ziele:** Die Aussagen stützen insbesondere Z-1 und
  Z-2. Die festen Zeitfenster passen zum gewählten MVP-Ansatz. Geteilte
  Nutzung, intelligente Verteilung, kurzfristige Ersatzangebote und
  zusätzliche Morgenzeiten bleiben mögliche Erweiterungen.

## 3. Struktur des Zielbaums

- Z-0 wird durch Z-1, Z-2 und Z-3 gemeinsam erreicht (UND-Zerlegung).
- Z-2.1 konkretisiert das Ziel Z-2 und beschreibt ein abgeleitetes
  Qualitätsziel für einen einfachen Buchungsablauf.
- Z-3.1 und Z-3.2 sind alternative Lösungswege für Z-3 (ODER-Zerlegung).
- Für den MVP ist Z-3.1 vorgesehen: Die Verfügbarkeit wird bei der
  Buchung automatisch geprüft.
- Z-3.2 bleibt eine dokumentierte Alternative. Eine Freigabe durch einen
  Hallenverwalter ist nicht Bestandteil des aktuellen MVP und wurde in
  den beiden Interviews nicht als notwendiger Ablauf bestätigt.

## Grafischer Zielbaum

![Zielbaum – HallenBuchung](ziele.drawio.svg)


## 4. MVP-Entscheidungen und Abgrenzung

### Feste Zeitfenster und gewünschte Nutzungsdauer

Beide Interviewpartner bevorzugten grundsätzlich feste Zeitfenster und
nannten eine gewünschte Nutzungsdauer von 90 Minuten. Für den aktuellen
MVP bleiben dennoch die fünf festgelegten Zeitfenster von jeweils 60
Minuten zwischen 17:00 und 22:00 Uhr bestehen:

- 17:00–18:00 Uhr
- 18:00–19:00 Uhr
- 19:00–20:00 Uhr
- 20:00–21:00 Uhr
- 21:00–22:00 Uhr

Die 90-minütige Nutzungsdauer wird als Erweiterungsbedarf dokumentiert.
Sie wird nicht als bereits umgesetzte oder zugesagte MVP-Funktion
behandelt.

### Weitere Interviewwünsche außerhalb des MVP

Die folgenden Punkte wurden in den Interviews angesprochen, sind aber
nicht Bestandteil der aktuellen Zielstruktur des MVP:

- Preis- beziehungsweise Kostenübersicht und Angaben zur Personenanzahl.
- Anzeige von Hallengröße und verfügbaren Materialien.
- Buchungsmöglichkeiten am Morgen.
- Geteilte Nutzung einer Halle.
- Intelligentere Verteilung bei hoher Auslastung und zeitweisem
  Leerstand.
- Flexible Angebote bei kurzfristigem Entfall einer Hallenzeit.
- Prüfung einer Begrenzung der täglichen Buchungsdauer.
- Buchung von 90-minütigen Nutzungszeiten.

Diese Punkte bleiben dokumentierte Erweiterungs- oder Prüfbedarfe. Sie
dürfen nicht ohne weitere Priorisierung als verbindliche
MVP-Anforderungen behandelt werden.

## 5. Zielkonflikte und Gestaltungsabwägungen

Ein möglichst kurzer Buchungsablauf unterstützt Z-2.1. Gleichzeitig muss
die Anwendung nach einer Buchung verständlich anzeigen, ob die Buchung
erfolgreich war. Eine ausführliche Bestätigung mit zusätzlichen
Pflichtschritten könnte den Ablauf unnötig verlängern.

Die frühere Idee „Jede Buchung ausführlich bestätigen“ wird deshalb
nicht als eigenständiges, durch Interviews bestätigtes Ziel im Zielbaum
geführt. Sie ist eine Gestaltungsabwägung: Eine klare Rückmeldung zum
Buchungsergebnis soll ermöglicht werden, ohne zusätzliche unnötige
Buchungsschritte einzuführen. Die konkrete Ausgestaltung ist im
UI-/Detailentwurf festzulegen.

## 6. Quellen und Verweise

- **I-01:** Anonymisiertes Interview zur Fußball- und Vereinsnutzung;
  Antworten durch den Interviewpartner bestätigt.
- **I-02:** Anonymisiertes Interview zu Badminton und Schulsport;
  Antworten durch den Interviewpartner bestätigt.
- HallenBuchung-Gesamtplan vom 28.11.2026, insbesondere zum geplanten
  MVP-Umfang.
- [Produktvision](01-einleitung.md)
- [Stakeholderanalyse](02-stakeholder.md)
- [Epics und User Stories](04-1-epics-user-stories.md)
- [Use Cases](04-2-use-cases.md)
- [Traceability-Matrix](../traceability.md)

------------------------------------------------------------------------

**Nächste Schritte:** - \[x\] Zielentwurf anhand der zwei bestätigten
Interviews fachlich überarbeiten. - \[ \] Grafischen Zielbaum
`ziele.drawio.svg` an diese Zielstruktur anpassen. - \[ \] Ziel- und
Anforderungszuordnungen mit der detaillierten Anforderungsspezifikation
abgleichen. - \[ \] Traceability-Matrix vervollständigen und alle
Zuordnungen prüfen.

**KI-Nutzung:** Überarbeitung mit ChatGPT am 02.12.2026 auf Grundlage
der bestätigten anonymisierten Interviewantworten und des bestehenden
Projektumfangs. Die fachliche Prüfung, der Abgleich mit der
Traceability-Matrix und die Freigabe erfolgen durch den
Projektverantwortlichen. Details: [KI-Protokoll](../ki-nutzung.md).
