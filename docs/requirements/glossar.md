# Glossar

**Status:** Arbeitsentwurf; Begriffe werden nach den Interviews überprüft. Bezug: Issue #6.

| Begriff | Definition |
|---|---|
| Belegung | Zustand eines Zeitfensters einer Halle an einem Datum, wenn dafür eine Buchung besteht. |
| Buchung | Zuordnung eines Zeitfensters einer Halle an einem Datum zu einem angemeldeten Nutzer. |
| Doppelbuchung | Zustand, bei dem für dasselbe Zeitfenster derselben Halle am selben Datum mehrere Buchungen bestehen. Die Anwendung soll dies verhindern, indem sie weitere Buchungsversuche ablehnt. |
| Freies Zeitfenster | Zeitfenster einer Halle an einem Datum, für das keine Buchung besteht. |
| Gast | Person, die die Anwendung ohne Anmeldung verwendet. |
| Halle | Sport- oder Schulturnhalle, deren Zeitfenster in der Anwendung angezeigt werden. |
| Hallenverwalter | Person, die für die Vergabe oder Verwaltung von Hallenzeiten zuständig ist. Im MVP keine eigene Systemrolle. |
| MVP | Minimal funktionsfähige Version der Anwendung mit den geplanten Must-Anforderungen. |
| Nutzer | Angemeldete Person, die freie Zeitfenster buchen und eigene Buchungen verwalten darf. |
| Sportgruppe | Gruppe von Personen, die gemeinsam Sport treibt und dafür Hallenzeiten benötigt. |
| Startdaten | Vorab bereitgestellte Daten, z. B. Hallen, Testkonten und Zeitfenster. |
| Stornierung | Aufhebung einer eigenen Buchung, wodurch das zugehörige Zeitfenster wieder frei wird. |
| Testkonto | Vorhandenes Benutzerkonto, das zur Demonstration und zum Testen der Anwendung dient. |
| Zeitfenster | Fest vorgegebener Zeitraum, der für eine Halle an einem Datum gebucht werden kann. |

## Quelle
Claude-Gesamtplan vom 28.11.2026, S. 2–3 und 10. Die Definitionen sind auf die geplante Anwendung zugeschnitten. Sie werden in den weiteren Dokumenten einheitlich verwendet.

[Produktvision](01-einleitung.md) · [Stakeholder](02-stakeholder.md)

---
**KI-Nutzung:** Entwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen. Begriffsdefinition zur Doppelbuchung am 01.12.2026 mit ChatGPT präzisiert. Eigene Prüfung und Änderungen: noch offen. Details: [KI-Protokoll](../ki-nutzung.md).
