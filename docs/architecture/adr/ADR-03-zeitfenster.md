# ADR-03 – Zeitfenster als Daten statt fest im Code

## Kontext

Hallen werden in festen Zeitfenstern vergeben (REQ-03, REQ-04). Der MVP sieht fünf einstündige Zeitfenster von 17:00 bis 22:00 Uhr vor. Beide Interviewpartner nannten 90 Minuten als gewünschte Nutzungsdauer; dieser Wunsch bleibt ein dokumentierter Erweiterungsbedarf, keine freigegebene Änderung des MVP. Eine spätere Änderung der Einteilung soll möglich sein, ohne Klassen oder Methoden ändern zu müssen (NFR-06).

Betrachtete Alternativen:

| Alternative | Bewertung |
|---|---|
| Zeitfenster als Konstanten im Programmcode | Einfach zu beginnen, aber jede neue Einteilung erfordert Codeänderungen. |
| Zeitfenster in einer Konfigurationsdatei | Änderungen ohne Anpassung der Programmlogik möglich; zusätzlicher Abgleich mit den persistenten Buchungen erforderlich. |
| Zeitfenster in einer Datenbanktabelle | Zeitfenster können aus denselben persistenten Daten gelesen und über ihre Nummer referenziert werden. |

## Entscheidung

Zeitfenster werden in einer SQLite-Tabelle `zeitfenster` mit Nummer, Beginn und Ende gespeichert. Die Ausgangsdaten sind:

| Nummer | Beginn | Ende |
|---|---|---|
| 1 | 17:00 | 18:00 |
| 2 | 18:00 | 19:00 |
| 3 | 19:00 | 20:00 |
| 4 | 20:00 | 21:00 |
| 5 | 21:00 | 22:00 |

Die Anwendung liest die verfügbaren Zeitfenster aus der Datenbank. Die Anzeige und die Gültigkeitsprüfung orientieren sich an den vorhandenen Einträgen, nicht an fest kodierten Nummerngrenzen, Anzahlen oder Uhrzeiten. Die Belegung wird weiterhin für die Kombination aus Halle, Datum und Zeitfenster ermittelt und gemäß ADR-02 abgesichert.

Damit kann eine alternative Einteilung durch geänderte Startdaten und angepasste Tests geprüft werden, ohne Klassen oder Methoden zu ändern. Voraussetzung sind gültige, nicht überlappende Zeitfenster und konsistente Buchungsdaten. Bei bestehenden realen Buchungen wäre eine Datenmigration bzw. eine fachliche Regelung erforderlich; bestehende Buchungszeiten dürfen nicht unbemerkt verändert werden.

## Status

Vorgeschlagen für v0.2 (03.12.2026); fachliche Freigabe durch den Projektverantwortlichen im Architekturreview. Die Entscheidung legt die Datenhaltung fest, nicht eine neue Zeitfenstereinteilung.

## Konsequenzen

**Positiv:**

- Neue Zeitfenstereinteilungen erfordern keine Änderung an Klassen oder Methoden, sofern das Zeitfenstermodell unverändert bleibt.
- Darstellung und Validierung verwenden eine gemeinsame Datenquelle.
- Verschiedene Einteilungen lassen sich mit alternativen Test-Startdaten überprüfen.

**Negativ:**

- Eine zusätzliche Tabelle sowie deren Startdaten müssen gepflegt werden.
- Änderungen der Daten müssen auf Gültigkeit und Überschneidungsfreiheit geprüft werden.
- Bestehende Buchungen können eine Migration oder weitere fachliche Entscheidungen erfordern.

## Querverweise und Nachweis

- [Ziele](../../requirements/03-ziele.md): Z-1, Z-2.
- [Funktionale Anforderungen](../../requirements/04-1-epics-user-stories.md): REQ-03, REQ-04.
- [Use Cases](../../requirements/04-2-use-cases.md): UC-03, UC-04.
- [Nichtfunktionale Anforderungen](../../requirements/05-nfr.md): NFR-06.
- [Interviewauswertung](../../requirements/erhebung/auswertung.md): gewünschte Nutzungsdauer und MVP-Abgrenzung.
- [ADR-02](ADR-02-sqlite.md), [Softwarearchitektur](../architektur.md), [Traceability-Matrix](../../traceability.md).

Geplanter Nachweis: In einer getrennten Testdatenbank eine alternative gültige Zeitfenstereinteilung bereitstellen und die angepassten Tests für Anzeige, Gültigkeitsprüfung und Buchung ausführen. Dabei überprüfen, dass keine Klassen oder Methoden geändert werden mussten. CR-01 bleibt ein Änderungsbeispiel des Gesamtplans und ist keine freigegebene Änderung; eine tatsächliche Änderungsanforderung wird gegebenenfalls gesondert dokumentiert. Die Erfüllung von NFR-06 ist noch nicht nachgewiesen.

Grundlage: HallenBuchung-Gesamtplan vom 28.11.2026, S. 13; Kapitel 3.4.3 des Kursbuchs gemäß Gesamtplan.

---
**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 beim Formulieren dieses ADRs auf Grundlage des Gesamtplans und der bestehenden Architektur- und Anforderungsdokumentation. Die fachliche Prüfung und Freigabe erfolgen durch den Projektverantwortlichen. Details: [KI-Nutzung](../../ki-nutzung.md).
