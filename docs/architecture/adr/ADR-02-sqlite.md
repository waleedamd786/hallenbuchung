# ADR-02 – SQLite mit Eindeutigkeitsregel

## Kontext

Die Anwendung benötigt eine dauerhafte Speicherung von Nutzern, Hallen, Zeitfenstern und Buchungen. REQ-03 verlangt die Anzeige der Verfügbarkeit; REQ-04 verlangt, dass Doppelbuchungen ausgeschlossen sind. NFR-01 fordert die Anzeige freier Zeitfenster innerhalb einer Sekunde. NFR-04 fordert bei konkurrierenden gültigen Buchungsanfragen für dasselbe freie Zeitfenster genau eine erfolgreiche Buchung.

Betrachtete Alternativen:

| Alternative | Bewertung |
|---|---|
| Speicherung in Dateien, z. B. JSON | Einfacher Einstieg, aber Integritätsregeln und konkurrierende Schreibzugriffe müssen selbst abgesichert werden. |
| SQLite | Lokale relationale Datenbank mit Transaktionen und Eindeutigkeitsregeln; kein separater Datenbankserver erforderlich. |
| Relationaler Datenbankserver | Geeignet für höhere Parallelität und größere Installationen, aber zusätzlicher Installations- und Betriebsaufwand. |

## Entscheidung

SQLite wird über das Python-Modul `sqlite3` verwendet. Die Datenbankdatei `hallenbuchung.db` liegt auf dem Server bzw. dem lokalen Demonstrationsrechner. Der Zugriff erfolgt ausschließlich über die Datenzugriffsschicht.

Für Buchungen wird eine Eindeutigkeitsregel (`UNIQUE`) auf der Kombination aus Halle, Datum und Zeitfenster eingerichtet. Alle drei Bestandteile müssen belegt sein. Eine vorherige Prüfung im BuchungService allein genügt bei gleichzeitig eintreffenden Anfragen nicht. Das Repository speichert deshalb transaktional und die Datenbank verhindert eine zweite Buchung derselben Kombination. Bei einem Konflikt wird der fehlgeschlagene Schreibvorgang zurückgerollt und die Geschäftslogik gibt einen verständlichen Hinweis zurück. Andere Datenbankfehler werden nicht als Doppelbuchung ausgegeben.

Die Verfügbarkeitsabfrage wird gezielt nach Halle und Datum ausgeführt. Die Eindeutigkeitsregel und die darauf beruhende Indexstruktur unterstützen die Abfrage. Die tatsächliche Anzeigezeit wird später gemessen. Die konkreten Tabellenspalten, Transaktions- und Fehlerbehandlung einschließlich konkurrierender Schreibzugriffe werden im Detailentwurf ausgearbeitet.

## Status

Vorgeschlagen für v0.2 (03.12.2026); fachliche Freigabe durch den Projektverantwortlichen im Architekturreview. Umsetzung und Testnachweis folgen in späteren Phasen.

## Konsequenzen

**Positiv:**

- Keine zusätzliche Datenbankserver-Installation für die Demonstration.
- Relationale Integritätsregeln und Transaktionen schützen die Konsistenz der Buchungen.
- Gezielte Abfragen und lokaler Datenbankzugriff unterstützen kurze Antwortzeiten.

**Negativ:**

- SQLite erlaubt nur begrenzte gleichzeitige Schreibzugriffe; Sperren und Wartezeiten müssen berücksichtigt werden.
- Bei größerer Last oder verteiltem Betrieb kann ein Wechsel auf einen Datenbankserver erforderlich werden.
- Die Datenbankdatei und ihre Startdaten müssen gepflegt werden; eine Eindeutigkeitsregel ersetzt nicht die fachliche Berechtigungsprüfung.

## Querverweise und Nachweis

- [Ziele](../../requirements/03-ziele.md): Z-1, Z-3, Z-3.1.
- [Funktionale Anforderungen](../../requirements/04-1-epics-user-stories.md): REQ-03, REQ-04 (insbesondere REQ-04.2 und AK-04.4).
- [Use Cases](../../requirements/04-2-use-cases.md): UC-03, UC-04, UC-07.
- [Nichtfunktionale Anforderungen](../../requirements/05-nfr.md): NFR-01, NFR-04.
- [Softwarearchitektur](../architektur.md), [Verteilungsdiagramm](../verteilung.drawio.svg).
- [Traceability-Matrix](../../traceability.md).

Geplanter Nachweis: TC-21 prüft die Eindeutigkeitsregel in einer echten SQLite-Testdatenbank. Ein zusätzlicher Nachweis entsprechend AK-04.4 prüft zwei gleichzeitig eintreffende gültige Anfragen für dasselbe freie Zeitfenster: genau eine erfolgreiche Buchung, keine zweite Speicherung und eine geeignete Konfliktrückmeldung. Für NFR-01 wird die Anzeigezeit unter dokumentierten Testbedingungen gemessen. Die Erfüllung ist noch nicht nachgewiesen.

Grundlage: HallenBuchung-Gesamtplan vom 28.11.2026, S. 12–13 und 17; Kapitel 3.4.3 des Kursbuchs gemäß Gesamtplan.

---
**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 beim Formulieren dieses ADRs auf Grundlage des Gesamtplans, der Architekturdokumentation und der NFRs. Die fachliche Prüfung und Freigabe erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzung](../../ki-nutzung.md).
