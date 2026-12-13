# HallenBuchung

Web-Anwendung zur Buchung von Sporthallen – Software Engineering, Wintersemester 2026/27, Hochschule Flensburg.

## Projektidee
HallenBuchung soll Sportgruppen dabei unterstützen, städtische Sport- und Schulturnhallen zu finden, freie Zeitfenster einzusehen und online zu buchen. Eigene Buchungen sollen angezeigt und storniert werden können. Doppelbuchungen sollen verhindert werden.

## Geplanter Funktionsumfang
- Anmeldung mit vorhandenen Testkonten (REQ-01).
- Hallenübersicht und Filter nach Stadt (REQ-02).
- Anzeige freier Zeitfenster für eine Halle und ein Datum (REQ-03).
- Buchung eines freien Zeitfensters ohne Doppelbuchung (REQ-04).
- Eigene Buchungen anzeigen und stornieren (REQ-05).

Gäste dürfen Hallen und Zeitfenster ansehen. Angemeldete Nutzer dürfen zusätzlich buchen und eigene Buchungen verwalten. Registrierung, Hallenverwaltung, Bezahlung, E-Mail und Kartenansicht sind nicht Teil des geplanten Semesterumfangs.

## Technik
- **Umgesetzte Datenzugriffsschicht** (Stand 05.12.2026): Python 3.12 und SQLite (Modul `sqlite3` der Standardbibliothek).
- **Umgesetzte Anmeldung** (Stand 06.12.2026, #26): Flask mit Jinja-Templates, Flask-WTF für den CSRF-Schutz der Formulare, Werkzeug für den Passwortvergleich.
- **Entwicklungs- und Testwerkzeuge:** pytest und pytest-cov (Tests, Zeilen- und Zweigüberdeckung) sowie Ruff (statische Codeanalyse). In den Tests wird `werkzeug.security.check_password_hash` verwendet, um die gespeicherten Passwort-Hashes der fiktiven Testkonten zu prüfen.
- **Automatische Prüfungen:** Der GitHub-Actions-Workflow `.github/workflows/ci.yml` führt Ruff, pytest mit Zweigüberdeckung und eine eigene NFR-05-Prüfung der Zweigüberdeckung des BuchungService aus (#37). Den Status der Läufe bestätigt der Projektverantwortliche auf der Actions-Seite (R38-01).
- **Umgesetzte Hallenübersicht** (Stand 06.12.2026, #27): Startseite mit allen Hallen und Stadtfilter, ohne Anmeldung nutzbar; keine zusätzliche Abhängigkeit.
- **Umgesetzte Zeitfensteransicht** (Stand 07.12.2026, #28): je Halle und Datum alle hinterlegten Zeitfenster mit Status frei oder belegt, ohne Anmeldung nutzbar; Zeiten aus den Startdaten.
- **Umgesetztes Buchen** (Stand 07.12.2026, #29): angemeldete Nutzer buchen ein freies Zeitfenster mit einem Klick auf „Buchen“; Doppelbuchungen schließt die Datenbankregel auch bei gleichzeitigen Anfragen aus; Buchen nur per POST mit CSRF-Schutz. Vergangene Kalendertage sind nicht buchbar, heute und zukünftige Tage schon; maßgeblich ist das Datum in der Zeitzone Europe/Berlin (REQ-04.4). Die Zeitzonendaten liefert das Paket `tzdata` aus `requirements.txt`, das unter Windows nötig ist.
- **Umgesetzte Buchungsverwaltung** (Stand 07.12.2026, #30): Angemeldete Nutzer sehen unter „Meine Buchungen“ ausschließlich ihre eigenen Buchungen mit Halle, Datum und Zeitfenster und können eine eigene Buchung stornieren; das Zeitfenster ist danach wieder frei. Stornieren nur per POST mit CSRF-Schutz; fremde oder nicht vorhandene Buchungen werden mit demselben neutralen Hinweis abgelehnt. Es gibt keine Stornierungsfrist.

## Projektstand
Repository, Labels, Milestones, Project und 45 Issues wurden am 30.11.2026 angelegt. Die Releases v0.1 (Anforderungen), v0.2 (Architektur) und v0.3 (Detailentwurf) sind veröffentlicht; Details im [CHANGELOG](CHANGELOG.md). Release v0.9 (Implementierung und Tests) ist vorbereitet (#39, 11.12.2026) und wird nach dem Merge auf `main` veröffentlicht; Inhalt und bekannte Einschränkungen stehen in den [Release Notes v0.9](docs/release-notes-v0.9.md). Die lauffähige Anwendung umfasst REQ-01 bis REQ-05; die folgenden Absätze dokumentieren die Zwischenstände der Implementierung als Verlauf.

Stand 05.12.2026 (Release v0.9 in Arbeit): Auf dem Branch `datenbank-repositories` ist die Datenzugriffsschicht (#25) mit 55 bestandenen Integrationstests umgesetzt. Services, Routen und Oberfläche sind noch nicht implementiert.

Stand 06.12.2026: Auf dem Branch `req-01-anmeldung` ist die Anmeldung (REQ-01, #26) mit Abmelden und vorläufiger Startseite umgesetzt; 77 automatisierte Testfälle bestehen. Die Hallenübersicht und die Buchungsfunktionen folgen.

Stand 06.12.2026: Auf dem Branch `req-02-hallenuebersicht` ist die Hallenübersicht mit Stadtfilter (REQ-02, #27) als Startseite umgesetzt; 93 automatisierte Testfälle bestehen. Zeitfenster und Buchungsfunktionen folgen.

Stand 07.12.2026: Auf dem Branch `req-03-zeitfenster` ist die Zeitfensteransicht mit Belegungsstatus (REQ-03, #28) umgesetzt; 122 automatisierte Testfälle bestehen, NFR-01 ist unter dokumentierten Bedingungen gemessen. Buchen und Stornieren folgen.

Stand 07.12.2026: Auf dem Branch `req-04-buchung` ist das Buchen freier Zeitfenster ohne Doppelbuchungen (REQ-04, #29) umgesetzt; 159 automatisierte Testfälle bestehen. NFR-02 (3 Klicks), NFR-04 (wiederholte Gleichzeitigkeitstests), NFR-05 (100 % Zweigüberdeckung im BuchungService) und NFR-06 (Buchen mit anderer Zeitfenstereinteilung) sind automatisiert nachgewiesen. Eigene Buchungen und Stornieren folgen.

Stand 07.12.2026 (Ergänzung #29): Buchungen für vergangene Tage werden serverseitig abgelehnt (REQ-04.4, Europe/Berlin); 171 automatisierte Testfälle bestehen, AK-04.5 bis AK-04.7 sind automatisiert nachgewiesen. Nach dem Aktualisieren des Branches die Abhängigkeiten erneut installieren (`pip install -r requirements-dev.txt`), damit `tzdata` vorhanden ist; sonst bricht der Start mit einem Hinweis ab.

Stand 07.12.2026: Auf dem Branch `req-05-buchungsverwaltung` sind die eigene Buchungsübersicht und das Stornieren (REQ-05, #30) umgesetzt; 216 automatisierte Testfälle bestehen, AK-05.1 bis AK-05.3 sind automatisiert und in einem automatisierten Browserlauf (AT-05) nachgewiesen. Damit sind alle fünf funktionalen Must-Anforderungen REQ-01 bis REQ-05 umgesetzt; die menschlichen Prüfungen stehen aus.

Stand 07.12.2026 (#71): Auf dem Branch `reale-hallendaten` enthalten die Startdaten zusätzlich 30 reale Sporthallen in Schleswig-Holstein mit Postleitzahl und Adresse; die Übersicht zeigt beides, und jede Seite weist auf das Studienprojekt hin. Diese nachträgliche Erweiterung hat der Projektverantwortliche freigegeben. 240 automatisierte Testfälle bestehen.

Stand 07.12.2026 (#73): Auf dem Branch `plz-suche` lässt sich die Hallenübersicht zusätzlich nach einer exakten fünfstelligen Postleitzahl filtern, auch zusammen mit dem Stadtfilter (z. B. `/?plz=25746` oder `/?stadt=Kiel&plz=24118`). Ungültige Eingaben werden mit einem Hinweis abgelehnt; „Filter zurücksetzen“ hebt beide Filter auf. Auch diese nachträgliche Erweiterung hat der Projektverantwortliche freigegeben. 297 automatisierte Testfälle bestehen.

Stand 09.12.2026 (#75): Auf dem Branch `professionelles-webdesign` hat die Anwendung ein durchgehendes, responsives Erscheinungsbild: eigenes Logo, Hallenkarten statt Tabelle, Datums-Chips, Zeitfenster mit Status als Text und Symbol, Buchungskarten, eine deutsche 404-Seite und durchgehende Du-Ansprache. Grundlage ist das [Gestaltungskonzept](docs/design/gestaltungskonzept.md), eine Projektentscheidung des Projektverantwortlichen. Funktionen, Formulare und Sicherheitsmechanismen sind unverändert. Es gibt keine Frameworks, kein CDN und keine Webfonts. Die menschliche Prüfung steht aus. Zum Abschluss von #75 wurden die fiktiven Demo-Hallen aus den Startdaten entfernt; die Übersicht zeigt nur noch die 30 realen Hallen. Die automatisierten Akzeptanztests AT-01 bis AT-08 laufen ohne Abweichung; insgesamt 328 Testausführungen.

## Installation und Start
Lauffähig sind die Anmeldung, die Hallenübersicht mit Stadt- und Postleitzahlfilter, die Zeitfensteransicht, das Buchen und die Verwaltung eigener Buchungen mit Stornieren (Stand 09.12.2026, Windows, Python 3.12.10).

Entwicklungsumgebung einrichten und Prüfungen ausführen (PowerShell, im Projektverzeichnis):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m pytest --cov=hallenbuchung --cov-branch
```

`requirements.txt` enthält die Laufzeitabhängigkeiten, `requirements-dev.txt` zusätzlich die Prüfwerkzeuge, jeweils mit festen Versionen. `pyproject.toml` konfiguriert Ruff und pytest; `PYTHONPATH` muss nicht gesetzt werden. Die GitHub-Actions-CI verwendet dieselben Dateien.

Anwendung lokal starten (PowerShell, im Projektverzeichnis). Der `SECRET_KEY` wird ausschließlich über eine Umgebungsvariable gesetzt; ohne ihn startet die Anwendung nicht. Einen eigenen zufälligen Wert verwenden und nicht ins Repository übernehmen:

```powershell
$env:PYTHONPATH = "src"
$env:HALLENBUCHUNG_SECRET_KEY = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))")
.\.venv\Scripts\flask.exe --app hallenbuchung run
```

Ist Port 5000 bereits belegt, etwa durch einen anderen lokalen Server, kann die Anwendung auf einem anderen Port starten, z. B. mit `.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001`; dann `http://127.0.0.1:5001/` öffnen.

Danach im Browser `http://127.0.0.1:5000/` öffnen: Die Startseite zeigt die Hallenübersicht mit Stadtfilter, auch ohne Anmeldung. Über „Zeitfenster anzeigen“ und ein Datum (Datumslink oder Datumsfeld) erscheinen die Zeitfenster der Halle mit Status frei oder belegt. Angemeldete Nutzer sehen an jedem freien Zeitfenster den Button „Buchen“ und im Kopf den Menüpunkt „Meine Buchungen“ (`http://127.0.0.1:5000/buchungen`) mit ihren Buchungen und je einem Button „Stornieren“, der vor dem Absenden nachfragt. Die Anmeldung ist unter `http://127.0.0.1:5000/anmelden` erreichbar. Die Datenbank entsteht beim Start automatisch unter `src/instance/hallenbuchung.db` (von Git ignoriert); ein anderer Pfad kann über die Umgebungsvariable `HALLENBUCHUNG_DATENBANK` gesetzt werden.

### Hallendaten und Hinweis auf das Studienprojekt

Die Anwendung enthält 30 reale Sporthallen in Flensburg, Heide, Husum, Kiel, Rendsburg und Neumünster. Die drei fiktiven Demo-Hallen früherer Stände sind seit dem 09.12.2026 auf Entscheidung des Projektverantwortlichen entfernt (#75). Name, Postleitzahl und Adresse stammen aus öffentlich abrufbaren Quellen ([Quellenverzeichnis](docs/requirements/hallendaten-quellen.md), Stand 07.12.2026).

**Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.** Das ist der einheitliche Hinweis seit R75-11; Buchungen in der Anwendung reservieren keine echte Halle. Die Anwendung zeigt diesen Hinweis auf jeder Seite oben als Hinweisleiste und unten in der Fußzeile.

Eine bereits vorhandene lokale Datenbank wird beim nächsten Start automatisch um Postleitzahl, Adresse und die realen Hallen ergänzt. Vorhandene Buchungen bleiben dabei erhalten. Ein laufender Server zeigt die Änderung erst nach einem Neustart.

Seit #75 entfernt der nächste Start aus einer vorhandenen lokalen Datenbank die drei Demo-Hallen automatisch, sofern zu ihnen keine Buchung gespeichert ist. Eine Demo-Halle mit Buchungen bleibt mit diesen Buchungen erhalten, bis die Buchungen storniert sind; nichts wird ungefragt gelöscht. Eine solche Halle erscheint nicht in der Übersicht und ist nicht neu buchbar. Ihre Buchungen stehen unter „Meine Buchungen“ mit der Kennzeichnung „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ und lassen sich stornieren (R75-09).

Hinweis: Lokale SQLite-Datenbanken aus Versionen vor dem 04.12.2026 enthalten weder die Datumsprüfung noch die aktuellen Demo-Hashes. Sie sollten gelöscht und neu angelegt werden.

### Fiktive Testzugänge (REQ-01)

Die Testkonten sind ausschließlich fiktive Demo-Daten und keine echten Zugangsdaten. In der Datenbank werden nur Werkzeug-Passwort-Hashes gespeichert (NFR-03).

| E-Mail | Passwort |
|---|---|
| `demo1@example.test` | `Demo1-Passwort!` |
| `demo2@example.test` | `Demo2-Passwort!` |

Die Anmeldung (REQ-01) ist seit #26 umgesetzt. Die E-Mail-Adresse wird ohne Leerzeichen am Rand und in Kleinschreibung geprüft; bei falschen Zugangsdaten erscheint immer dieselbe neutrale Meldung. TC-36 und TC-37 prüfen die gespeicherten Hashes, TC-45 bis TC-57 die Anmeldung und Abmeldung. Der Akzeptanztest AT-01 lief automatisiert in Headless Chrome ohne Abweichung. Der Projektverantwortliche hat ihn am 10.12.2026 selbst ausgeführt (#36), außer Schritt 8 (Start ohne SECRET_KEY).

## Dokumentation
- [Produktvision](docs/requirements/01-einleitung.md)
- [Stakeholder und Nutzerrollen](docs/requirements/02-stakeholder.md)
- [Projektziele](docs/requirements/03-ziele.md)
- [Glossar](docs/requirements/glossar.md)
- [Versionsänderungen](CHANGELOG.md)
- [KI-Nutzung](docs/ki-nutzung.md) und [Promptprotokoll](docs/ki/prompts.md)
- [Coding-Standard](docs/coding-standard.md)
- [Testfälle](docs/testing/testfaelle.md), [Akzeptanztests](docs/testing/akzeptanztests.md) und Reviewprotokolle zu [#25/#31](docs/testing/reviewprotokoll-25-31.md), [#26](docs/testing/reviewprotokoll-26.md), [#27](docs/testing/reviewprotokoll-27.md), [#28](docs/testing/reviewprotokoll-28.md), [#29](docs/testing/reviewprotokoll-29.md) und [#30](docs/testing/reviewprotokoll-30.md)
- [Testkonzept](docs/testing/testkonzept.md), [Testbericht](docs/testing/testbericht.md) und weitere Reviewprotokolle im [Testing-Verzeichnis](docs/testing/README.md)
- [Release Notes v0.9](docs/release-notes-v0.9.md) und [Reviewprotokoll #39](docs/testing/reviewprotokoll-39.md)

## Projektphasen

| Phase | Beschreibung |
|---|---|
| 0 – Projekteinrichtung | Repository, Issues, Milestones und Entwicklungsumgebung |
| 1 – Anforderungen | Interviews, Stakeholder, Ziele und Anforderungen |
| 2 – Architektur | Softwarearchitektur und Architekturentscheidungen |
| 3 – Detailentwurf | UML-Diagramme und Datenmodell |
| 4 – Implementierung | Programmierung der Web-Anwendung |
| 5 – Änderung und Testing | Änderungsanforderung, Tests und Qualitätssicherung |
| 6 – Abschluss | Dokumentation, Reflexion und Abgabe |

## Releases
| Version | Inhalt | Ursprünglicher Zieltermin (Planung) | Status |
|---|---|---|---|
| v0.1 | Anforderungen | 03.12.2026 | veröffentlicht |
| v0.2 | Architektur | 06.12.2026 | veröffentlicht |
| v0.3 | Detailentwurf | 09.12.2026 | veröffentlicht |
| v0.9 | Implementierung und Tests | 15.12.2026 | vorbereitet (#39), Veröffentlichung nach dem Merge |
| v1.0 | Abschluss | 17.12.2026 | geplant |

Die Zieltermine sind die ursprünglichen Planwerte; die Veröffentlichungen sind im [CHANGELOG](CHANGELOG.md) und als GitHub-Releases dokumentiert.

Offizielle Abgabe: 18.12.2026, 23:59 Uhr. Bei privatem Repository muss der Lehrende Lesezugriff erhalten.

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
- Persönliche Prüfung der Überarbeitung durch den Projektverantwortlichen: **ausstehend**. Details: [KI-Protokoll](docs/ki-nutzung.md).
