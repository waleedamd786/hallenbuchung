# HallenBuchung

Web-Anwendung zur Buchung von Sporthallen – Software Engineering, Wintersemester 2026/27, Hochschule Flensburg.

**Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.** Buchungen in der Anwendung reservieren keine echte Halle. Die Anwendung zeigt diesen Hinweis auf jeder Seite oben als Hinweisleiste und unten in der Fußzeile (R75-11).

**Inhalt:** [Projektidee](#projektidee) · [Funktionsumfang](#funktionsumfang) · [Technik](#technik) · [Voraussetzungen](#voraussetzungen) · [Installation](#installation) · [Konfiguration](#konfiguration) · [Start](#start) · [Bedienung](#bedienung) · [Tests und Qualitätsprüfungen](#tests-und-qualitätsprüfungen) · [Einschränkungen](#einschränkungen) · [Projektstand](#projektstand) · [Projektphasen](#projektphasen) · [Releases](#releases) · [Dokumentation](#dokumentation)

## Projektidee

HallenBuchung unterstützt Sportgruppen dabei, Sport- und Schulturnhallen zu finden, freie Zeitfenster einzusehen und online zu buchen. Eigene Buchungen lassen sich anzeigen und stornieren. Doppelbuchungen sind ausgeschlossen. Grundlage sind zwei Interviews mit Personen aus dem Sportbereich ([Produktvision und MVP-Abgrenzung](docs/requirements/01-einleitung.md)).

## Funktionsumfang

Umgesetzt und automatisiert getestet sind (Stand 15.12.2026):

- **Anmeldung und Abmeldung** mit vorhandenen fiktiven Testkonten (REQ-01). Bei falschen Zugangsdaten erscheint immer dieselbe neutrale Meldung. Abmelden ist eine ergänzende Funktion ohne eigene Anforderung.
- **Hallenübersicht** mit 30 realen Sporthallen in Flensburg, Heide, Husum, Kiel, Rendsburg und Neumünster, jeweils mit Postleitzahl und Adresse (REQ-02, #71). Name, Postleitzahl und Adresse stammen aus öffentlich abrufbaren Quellen (Stand 07.12.2026, [Quellenverzeichnis](docs/requirements/hallendaten-quellen.md)).
- **Stadtfilter** und **Postleitzahlsuche** nach einer exakten fünfstelligen Postleitzahl, auch kombiniert; ungültige Postleitzahlen werden mit einem Hinweis abgelehnt (REQ-02, #73).
- **Zeitfenster je Halle und Datum** mit Status frei oder belegt: fünf Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr. Die Zeiten stammen aus den Startdaten der Datenbank, nicht aus dem Programmcode (REQ-03, NFR-06).
- **Buchen** eines freien Zeitfensters nach der Anmeldung mit höchstens drei Klicks (REQ-04, NFR-02). Doppelbuchungen schließt eine Eindeutigkeitsregel der Datenbank auch bei gleichzeitigen Anfragen aus (NFR-04). Vergangene Kalendertage sind nicht buchbar; maßgeblich ist das Datum in Europe/Berlin (REQ-04.4).
- **Meine Buchungen:** Angemeldete Nutzer sehen nur ihre eigenen Buchungen und können sie nach einer Rückfrage stornieren; das Zeitfenster ist danach wieder frei. Fremde Buchungen lassen sich nicht ändern (REQ-05).
- **Oberfläche:** responsives Design ohne Frameworks, CDN oder Webfonts, deutsche 404-Seite, durchgehende Du-Ansprache (#75, [Gestaltungskonzept](docs/design/gestaltungskonzept.md)).

Gäste dürfen Hallen und Zeitfenster ansehen. Angemeldete Nutzer dürfen zusätzlich buchen und eigene Buchungen verwalten.

**Nicht enthalten** (bewusste MVP-Abgrenzung): Registrierung, Hallenverwaltung, Bezahlung, E-Mail-Benachrichtigungen und Kartenansicht. Die in den Interviews gewünschten 90-minütigen Zeitfenster sind als mögliche Erweiterung dokumentiert, aber nicht umgesetzt.

## Technik

- **Sprache und Framework:** Python 3.12, Flask mit Jinja-Templates, SQLite (Modul `sqlite3` der Standardbibliothek).
- **Architektur:** Schichten nach ADR-01 bis ADR-03: Routen und Templates → Services → abstrakte Repository-Schnittstellen → SQLite-Repositorys. Routen und Services enthalten kein SQL ([Architektur](docs/architecture/architektur.md), [Detailentwurf](docs/design/entwurf.md)).
- **Sicherheit:** Passwörter nur als Werkzeug-Hashes (NFR-03); CSRF-Schutz aller Formulare mit Flask-WTF; die Nutzer-ID stammt nur aus der Session; Berechtigungen werden serverseitig geprüft; parametrisierte Datenbankabfragen.
- **Zeitzone:** `tzdata` stellt Europe/Berlin auch unter Windows bereit (REQ-04.4).
- **Prüfwerkzeuge:** pytest und pytest-cov (Tests, Anweisungs- und Zweigüberdeckung) sowie Ruff (statische Codeanalyse).
- **Automatische Prüfungen:** Der GitHub-Actions-Workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) führt bei jedem Push und Pull Request Ruff, pytest mit Zweigüberdeckung und eine eigene NFR-05-Prüfung der Zweigüberdeckung des BuchungService aus (#37). Die Ergebnisse der Läufe stehen auf der Actions-Seite des Repositorys.

Alle Abhängigkeiten sind mit festen Versionen in [`requirements.txt`](requirements.txt) (Laufzeit) und [`requirements-dev.txt`](requirements-dev.txt) (zusätzlich Prüfwerkzeuge) festgelegt. [`pyproject.toml`](pyproject.toml) konfiguriert Ruff und pytest.

## Voraussetzungen

- Python 3.12 (lokal geprüft mit 3.12.10; GitHub Actions verwendet 3.12 unter Ubuntu);
- Git;
- ein aktueller Webbrowser.

Die Befehle unten sind für Windows mit PowerShell geschrieben und dort geprüft. Andere Betriebssysteme wurden nicht getestet.

## Installation

In PowerShell:

1. Repository klonen und in das Verzeichnis wechseln:

   ```powershell
   git clone https://github.com/waleedamd786/hallenbuchung.git
   cd hallenbuchung
   ```

   Das Repository ist öffentlich lesbar. Alle weiteren Befehle in diesem README werden im Projektverzeichnis `hallenbuchung` ausgeführt.

2. Virtuelle Umgebung anlegen:

   ```powershell
   py -3.12 -m venv .venv
   ```

3. Abhängigkeiten installieren. Zum Starten genügt `requirements.txt`; für Tests und Ruff wird `requirements-dev.txt` benötigt, das `requirements.txt` einschließt:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
   ```

Nach dem Aktualisieren des Repositorys die Abhängigkeiten erneut installieren, damit neue Pakete wie `tzdata` vorhanden sind. Ohne `tzdata` bricht der Start mit einem Hinweis ab.

## Konfiguration

Die Anwendung wird über Umgebungsvariablen konfiguriert:

| Variable | Pflicht | Bedeutung |
|---|---|---|
| `HALLENBUCHUNG_SECRET_KEY` | ja | Schlüssel zum Signieren der Session. Ohne ihn startet die Anwendung nicht. Einen eigenen zufälligen Wert verwenden und nicht ins Repository übernehmen |
| `HALLENBUCHUNG_DATENBANK` | nein | Pfad der SQLite-Datenbank. Standard: `src/instance/hallenbuchung.db` (von Git ignoriert) |
| `PYTHONPATH` | für den Start | `src`, damit Flask das Paket `hallenbuchung` findet. Für pytest nicht nötig; dort setzt `pyproject.toml` den Pfad |

## Start

```powershell
$env:PYTHONPATH = "src"
$env:HALLENBUCHUNG_SECRET_KEY = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))")
.\.venv\Scripts\flask.exe --app hallenbuchung run
```

Die mit `$env:` gesetzten Umgebungsvariablen gelten nur für das aktuelle PowerShell-Fenster. In einem neuen Fenster müssen sie vor dem Start erneut gesetzt werden.

Danach im Browser `http://127.0.0.1:5000/` öffnen. Beendet wird der Server mit Strg+C.

Ist Port 5000 bereits belegt, etwa durch einen anderen lokalen Server, startet die Anwendung mit `.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001` auf einem anderen Port; dann `http://127.0.0.1:5001/` öffnen.

**Datenbank:** Sie entsteht beim ersten Start automatisch mit den Startdaten: 30 reale Hallen, die fünf Zeitfenster und die zwei Testkonten.

- Eine vorhandene lokale Datenbank wird beim nächsten Start automatisch um Postleitzahl, Adresse und die realen Hallen ergänzt. Vorhandene Buchungen bleiben erhalten. Ein laufender Server zeigt die Änderung erst nach einem Neustart.
- Seit #75 entfernt der Start aus einer vorhandenen Datenbank die drei früheren fiktiven Demo-Hallen, sofern zu ihnen keine Buchung gespeichert ist. Eine Demo-Halle mit Buchungen bleibt mit diesen Buchungen erhalten, bis sie storniert sind; nichts wird ungefragt gelöscht. Eine solche Halle erscheint nicht in der Übersicht und ist nicht neu buchbar. Ihre Buchungen stehen unter „Meine Buchungen“ mit der Kennzeichnung „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ und lassen sich stornieren (R75-09).
- Lokale Datenbanken aus Versionen vor dem 04.12.2026 enthalten weder die Datumsprüfung noch die aktuellen Passwort-Hashes. Sie sollten gelöscht und neu angelegt werden.

## Bedienung

### Hallen finden

Die Startseite `/` zeigt alle Hallen als Karten mit Name, Stadt, Postleitzahl und Adresse, auch ohne Anmeldung.

- **Stadtfilter:** Im Feld „Stadt“ eine Stadt wählen („Alle Städte“ zeigt alle) und „Filtern“ klicken.
- **Postleitzahlsuche:** Im Feld „Postleitzahl“ genau fünf Ziffern eingeben, z. B. `25746`, und „Filtern“ klicken. Gesucht wird nach der exakten Postleitzahl; Leerzeichen am Rand werden ignoriert, ein leeres Feld filtert nicht. Bei einer ungültigen Eingabe erscheint der Hinweis „Bitte gib eine gültige fünfstellige Postleitzahl ein.“, ohne Treffer der Hinweis „Für deine Suche wurden keine Sporthallen gefunden.“
- Stadt und Postleitzahl lassen sich kombinieren, z. B. `/?stadt=Kiel&plz=24118`. „Filter zurücksetzen“ hebt beide Filter auf.

### Zeitfenster ansehen

An einer Hallenkarte „Zeitfenster anzeigen“ klicken. Die Seite fordert zunächst mit „Bitte ein Datum wählen.“ zur Datumswahl auf. Dafür entweder im Datumsfeld ein Datum wählen und „Anzeigen“ klicken oder einen der Links zu heute und den nächsten sechs Tagen nutzen. Danach zeigt die Seite die Zeitfenster der Halle für dieses Datum mit dem Status „frei“ oder „belegt“, jeweils als Text und Symbol. Das Datum lässt sich auf derselben Seite jederzeit wechseln.

### Anmelden und Testkonten

Über „Anmelden“ im Kopf der Seite oder unter `/anmelden` mit einem der fiktiven Testkonten anmelden. Es sind keine echten Zugangsdaten; in der Datenbank stehen nur Passwort-Hashes (NFR-03).

| E-Mail | Passwort |
|---|---|
| `demo1@example.test` | `Demo1-Passwort!` |
| `demo2@example.test` | `Demo2-Passwort!` |

Die E-Mail-Adresse wird ohne Leerzeichen am Rand und unabhängig von der Groß- und Kleinschreibung geprüft, das Passwort exakt. Nach der Anmeldung zeigt der Kopf „Angemeldet als …“, den Menüpunkt „Meine Buchungen“ und „Abmelden“.

### Buchen

Angemeldete Nutzer sehen auf der Zeitfensterseite an jedem freien Zeitfenster den Button „Buchen“. Ein Klick bucht sofort, ohne Bestätigungsseite; die Seite meldet den Erfolg und zeigt das Zeitfenster als belegt. Ist das Zeitfenster inzwischen belegt oder liegt der Tag in der Vergangenheit, erscheint ein Hinweis, und es wird nichts gebucht. Gäste sehen stattdessen den Hinweis „Zum Buchen bitte anmelden“.

### Eigene Buchungen und Stornieren

„Meine Buchungen“ (`/buchungen`) listet ausschließlich die eigenen Buchungen mit Halle, Datum und Zeitfenster. „Stornieren“ fragt zuerst „Möchtest du diese Buchung wirklich stornieren?“; nach der Bestätigung wird die Buchung gelöscht, und das Zeitfenster ist wieder frei.

### Abmelden

„Abmelden“ im Kopf der Seite beendet die Sitzung; danach ist man wieder Gast.

## Tests und Qualitätsprüfungen

Mit installierter `requirements-dev.txt`, im Projektverzeichnis:

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pytest --cov=hallenbuchung --cov-branch
```

Die Tests verwenden ausschließlich temporäre Testdatenbanken. Die Browserläufe der Akzeptanztests unter [`tests/akzeptanz/`](tests/akzeptanz/README.md) sind keine pytest-Tests und werden gesondert gestartet.

**Abschließende Messung** (15.12.2026, Commit `ab7bb7a`, ausgeführt von Claude Code in der lokalen `.venv`, [Reviewprotokoll #44](docs/testing/reviewprotokoll-44.md), Abschnitt 4): 371 von 371 Testausführungen bestanden (110 Unit, 261 Integration), 490 von 490 Anweisungen und 66 von 66 Zweigen abgedeckt (je 100 %), NFR-05 mit 10 von 10 Zweigen im BuchungService allein durch die Unit-Tests erfüllt, Ruff ohne Befund.

Die Browserläufe wurden dabei nicht wiederholt. Die 93 von 93 bestandenen automatisierten Browserprüfschritte sind der Stand vom 10.12.2026 (Lauf auf dem Branch `akzeptanztests-36` mit dem Anwendungscode von `46d2ec4`, mit dem Merge-Commit `1698681` in `main` übernommen, [Testbericht](docs/testing/testbericht.md)); seitdem hat sich der Anwendungscode nur durch die deutsche CSRF-Fehlerseite (#44) geändert. Am 10.12.2026 hat der Projektverantwortliche die Akzeptanztests selbst im Browser ausgeführt; 19 der 21 Akzeptanzkriterien sind damit zusätzlich menschlich geprüft. Die CSRF-Fehlerseite hat er am 14.12.2026 im Browser geprüft (Schritte A bis F, nachträglich bestätigt). Die manuellen Browserprüfungen fanden nach seiner Angabe in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom statt.

## Einschränkungen

- Studienprojekt: Verfügbarkeiten und Buchungen sind simuliert, es besteht keine Kooperation mit den Hallenbetreibern.
- Die Anwendung läuft lokal; es gibt keine Online-Bereitstellung.
- Die Rückfrage vor dem Stornieren benötigt JavaScript; ohne JavaScript wird ohne Rückfrage storniert. Die serverseitigen Prüfungen gelten unabhängig davon (R30-14, R75-07).
- Abgelehnte CSRF-Prüfungen (fehlendes, ungültiges oder abgelaufenes Formular-Token) zeigen die deutsche Fehlerseite „Anfrage abgelehnt“ mit Status 400; die Anfrage ändert nichts (R26-05, #44). Andere fehlerhafte Anfragen mit Status 400, die die Anwendung nicht selbst behandelt, zeigen weiterhin die englische Standardseite (R44-04).
- Eine formale Inspektion hat nicht stattgefunden. Nach eigener Bestätigung vom 16.12.2026 hat der Projektverantwortliche die offenen menschlichen Prüfungen aus [Reviewprotokoll #44, Abschnitt 4.7](docs/testing/reviewprotokoll-44.md#47-noch-erforderliche-menschliche-prüfungen) persönlich durchgeführt, darunter ein Quellcode-Review mindestens der kritischen Stellen. Einzelergebnisse sind nicht dokumentiert ([KI-Nutzung, Statusnachtrag](docs/ki-nutzung.md#stand-der-eigenen-prüfungen-statusnachtrag-14122026)).

Die vollständige Befundliste steht im [Testbericht](docs/testing/testbericht.md), Abschnitt 10.

## Projektstand

Stand 16.12.2026:

- Alle fünf funktionalen Must-Anforderungen REQ-01 bis REQ-05 und NFR-01 bis NFR-06 sind umgesetzt und unter den dokumentierten Bedingungen nachgewiesen ([Testbericht](docs/testing/testbericht.md), [Traceability-Matrix](docs/traceability.md)).
- Nachträglich und vom Projektverantwortlichen freigegeben kamen hinzu: 30 reale Hallen (#71), die Postleitzahlsuche (#73) und das Webdesign (#75). Die fiktiven Demo-Hallen sind seit #75 aus den Startdaten entfernt.
- Release v0.9 (Implementierung und Tests) ist als GitHub-Pre-release mit dem Tag `v0.9` veröffentlicht.
- Seitdem sind die Traceability (#40), die Dokumentation der KI-Nutzung (#41), die [Reflexion](docs/reflexion.md) (#42) sowie README und CHANGELOG (#43) abgeschlossen.
- Die abschließende Qualitätskontrolle (#44) hat die deutsche CSRF-Fehlerseite ergänzt (R26-05) und den Abschlusslauf vom 15.12.2026 dokumentiert; sie ist auf `main` gemergt (`decbe4d`). Die Freigabe von #44 und des Testberichts gehört zu den menschlichen Prüfungen, die der Projektverantwortliche nach eigener Bestätigung vom 16.12.2026 abgeschlossen hat. Der CI-Lauf auf `main` für `decbe4d` (Lauf #136) war erfolgreich.
- Release v1.0 ist auf dem Branch `release-v10-45` in Vorbereitung ([Release Notes v1.0](docs/release-notes-v1.0.md), Entwurf; [Reviewprotokoll #45](docs/testing/reviewprotokoll-45.md)). Danach folgen Tag, GitHub-Release und die Einreichung des Repository-Links in Moodle (#45).

Der Verlauf je Issue mit den jeweiligen Zwischenständen steht im [CHANGELOG](CHANGELOG.md).

## Projektphasen

| Phase | Beschreibung |
|---|---|
| 0 – Projekteinrichtung | Repository, Issues, Milestones und Entwicklungsumgebung |
| 1 – Anforderungen | Interviews, Stakeholder, Ziele und Anforderungen |
| 2 – Architektur | Softwarearchitektur und Architekturentscheidungen |
| 3 – Detailentwurf | UML-Diagramme und Datenmodell |
| 4 – Implementierung | Programmierung der Web-Anwendung |
| 5 – Änderung und Testing | Tests und Qualitätssicherung. Die ursprünglich geplante Änderungsanforderung ist auf Entscheidung des Lehrenden entfallen ([Reflexion](docs/reflexion.md)). Die Änderbarkeit der Zeitfenster (NFR-06) ist mit alternativen Test-Startdaten nachgewiesen |
| 6 – Abschluss | Dokumentation, Reflexion und Abgabe |

## Releases

| Version | Inhalt | Ursprünglicher Zieltermin (Planung) | Status |
|---|---|---|---|
| v0.1 | Anforderungen | 03.12.2026 | Tag `v0.1` auf Commit `9eb6e4f` (03.12.2026) |
| v0.2 | Architektur | 06.12.2026 | Tag `v0.2` auf Commit `96b0e9c` (03.12.2026) |
| v0.3 | Detailentwurf | 09.12.2026 | Tag `v0.3` auf Commit `a7f425e` (03.12.2026) |
| v0.9 | Implementierung und Tests | 15.12.2026 | als Pre-release veröffentlicht („v0.9 – Implementierung und Tests“); Tag `v0.9` auf dem Merge-Commit `665bc04` (12.12.2026) |
| v1.0 | Abschluss | 17.12.2026 | in Vorbereitung (#45); Tag und GitHub-Release folgen nach dem Merge |

Die Zieltermine sind die ursprünglichen Planwerte. Die Tags sind in der Git-Historie nachvollziehbar (`git tag`). Inhalte je Version: [CHANGELOG](CHANGELOG.md), [Release Notes v0.9](docs/release-notes-v0.9.md) und [Release Notes v1.0](docs/release-notes-v1.0.md) (Entwurf).

Offizielle Abgabe: 18.12.2026, 23:59 Uhr. Eingereicht wird der Repository-Link <https://github.com/waleedamd786/hallenbuchung> in Moodle (#45). Das Repository ist öffentlich; der Lehrende kann es ohne Einladung lesen.

## Dokumentation

- **Anforderungen:** [Produktvision und MVP](docs/requirements/01-einleitung.md), [Stakeholder](docs/requirements/02-stakeholder.md), [Ziele](docs/requirements/03-ziele.md), [User Stories und Anforderungen](docs/requirements/04-1-epics-user-stories.md), [Use Cases](docs/requirements/04-2-use-cases.md), [nichtfunktionale Anforderungen](docs/requirements/05-nfr.md), [Glossar](docs/requirements/glossar.md), [Quellen der Hallendaten](docs/requirements/hallendaten-quellen.md)
- **Architektur und Entwurf:** [Softwarearchitektur](docs/architecture/architektur.md), [Qualitätsszenarien](docs/architecture/qualitaetsszenarien.md), [ADRs](docs/architecture/adr/), [Detailentwurf](docs/design/entwurf.md), [Gestaltungskonzept](docs/design/gestaltungskonzept.md)
- **Implementierung:** [Coding-Standard](docs/coding-standard.md), [Quellcode](src/README.md)
- **Qualitätssicherung:** [Testkonzept](docs/testing/testkonzept.md), [Testfälle](docs/testing/testfaelle.md), [Akzeptanztests](docs/testing/akzeptanztests.md), [Testbericht](docs/testing/testbericht.md), Reviewprotokolle im [Testing-Verzeichnis](docs/testing/README.md)
- **Nachvollziehbarkeit:** [Traceability-Matrix](docs/traceability.md)
- **Projektverlauf:** [Versionsänderungen](CHANGELOG.md), [Release Notes v0.9](docs/release-notes-v0.9.md), [Release Notes v1.0](docs/release-notes-v1.0.md) (Entwurf), [Retrospektiven](docs/retrospektiven.md), [Reflexion](docs/reflexion.md)
- **KI-Nutzung:** [KI-Protokoll](docs/ki-nutzung.md) und [Promptprotokoll](docs/ki/prompts.md)

---
**KI-Nutzung:**
- Erstentwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen. Eine dokumentierte eigene Prüfung des Erstentwurfs liegt nicht vor; der Text wurde danach mehrfach überarbeitet.
- Überarbeitung mit Claude Code (Opus) am 05.12.2026: Projektstand, Installation und Prüfbefehle, fiktive Testzugänge, Dokumentationslinks und Release-Status; am 06.12.2026 Abschnitt „Technik“ und dieser Vermerk.
- Zusätzliches KI-Review durch ChatGPT (05.12.2026, gemeldet): Prüfung der damals 21 geänderten und neuen Dateien, darunter der damalige Stand dieses README.
- Überarbeitung mit Claude Code (Opus) am 06.12.2026 für #26: Technik, Projektstand, Startanleitung, Testzugänge und Dokumentationslinks.
- Überarbeitung mit Claude Code (Opus) am 06.12.2026 für #27: Technik, Projektstand, Startanleitung und Dokumentationslinks.
- Überarbeitung mit Claude Code (Opus) am 07.12.2026 für #28: Technik, Projektstand, Startanleitung und Dokumentationslinks.
- Überarbeitung mit Claude Code (Opus) am 07.12.2026 für #29: Technik, Projektstand, Startanleitung und Dokumentationslinks; Ergänzung zu REQ-04.4 (vergangene Tage, `tzdata`) am selben Tag.
- Überarbeitung mit Claude Code (Opus) am 11.12.2026 für #39: Projektstand, Beschreibung der automatischen Prüfungen, Releasetabelle und Dokumentationslinks.
- Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #41: Stand von AT-01, Link zum Promptprotokoll und dieser Vermerk.
- Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #43 (D-01, D-03, D-04): Gliederung, Funktionsumfang, Voraussetzungen, Installation, Konfiguration, Start, Bedienung, Einschränkungen, Projektstand, Projektphasen, Releasetabelle und Dokumentationslinks. Die bisherigen datierten Zwischenstände des Projektstands sind entfernt; sie stehen im CHANGELOG und in der Git-Historie.
- Korrektur mit Claude Code (Opus 5.5) am 15.12.2026 für #43 nach dem zweiten KI-Prüfbericht (F1 bis F5): Releasetabelle mit Tag und Pre-release v0.9, Datumswahl in „Zeitfenster ansehen“, Einstieg der Installation, Herkunft der Hallendaten, Hinweis zu den Umgebungsvariablen, sachliche Formulierungen in „Technik“ und Projektphase 5.
- Aktualisierung mit Claude Code (Opus 5.5) am 15.12.2026 für #44 (Phase 2): Stand des Funktionsumfangs, abschließende Messung, Einschränkung zur CSRF-Fehlerseite und Projektstand.
- Aktualisierung mit Claude Code (Opus 5.5) am 16.12.2026 für #45: Projektstand, Hinweis zu den bestätigten menschlichen Prüfungen, öffentliches Repository, CI-Lauf #136 sowie Browser und Auflösung der manuellen Browserprüfungen; Releasetabelle, Repository-Link und Dokumentationslinks für v1.0.
- Persönliche Prüfung der Überarbeitung durch den Projektverantwortlichen: **ausstehend**. Details: [KI-Protokoll](docs/ki-nutzung.md).
