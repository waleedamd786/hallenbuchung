# Release Notes v0.9 – Implementierung und Tests

**Status:** vorbereitet am 11.12.2026 auf dem Branch `release-v09-39` (#39). Git-Tag `v0.9` und GitHub-Release werden erst nach dem Merge auf `main` aus dem Merge-Commit erstellt; siehe [Reviewprotokoll #39](testing/reviewprotokoll-39.md), Abschnitt 7.

**Nachtrag 15.12.2026 (#43):** Pull Request #39 wurde am 12.12.2026 gemergt; das Git-Tag `v0.9` liegt auf dem Merge-Commit `665bc04`. Das GitHub-Release „v0.9 – Implementierung und Tests“ ist mit diesem Tag als Pre-release veröffentlicht; die Releaseseite hat der Projektverantwortliche am 15.12.2026 geprüft. Von den unter „Abgabedokumentation folgt mit v1.0“ genannten Issues sind #40 (Traceability und MoSCoW), #41 (KI-Nutzung) und #42 (Reflexion) inzwischen auf `main` gemergt. #43 (README und CHANGELOG) und #44 (abschließende QS) sind in Bearbeitung; #45 (Release v1.0) steht aus. Der übrige Text gibt unverändert den Stand vom 11.12.2026 wieder.

**Nachtrag 15.12.2026 (#44, Phase 2):** #43 ist inzwischen auf `main` gemergt (`b47f228`). Nach v0.9 hat #44 eine deutsche Fehlerseite für abgelehnte CSRF-Prüfungen ergänzt (R26-05). Für das Release v0.9 selbst bleibt die unten genannte Einschränkung bestehen; für den Entwicklungsstand danach gilt sie nicht mehr. Abschlusslauf auf dem integrierten Stand (15.12.2026, Commit `ab7bb7a`): 371 von 371 Testausführungen bestanden, 490 von 490 Anweisungen und 66 von 66 Zweigen abgedeckt, NFR-05 erfüllt. #44 bleibt bis zur Freigabe durch den Projektverantwortlichen in Bearbeitung; #45 steht aus. Der übrige Text gibt unverändert den Stand vom 11.12.2026 wieder.

Der folgende Text ist zum Kopieren in das GitHub-Release bestimmt. Die Abschnitte „Qualitätssicherung“ und „Bekannte Einschränkungen“ geben den **historischen Messstand** vom 09. und 10.12.2026 wieder (#34 bis #38). Der Anwendungscode ist seit Commit `46d2ec4` unverändert; die Messungen gelten deshalb auch für diesen Stand. Für das Release wurden sie nicht wiederholt.

---

## Ziel

v0.9 schließt die Implementierungs- und Testphase des MVP von HallenBuchung ab. Das Release enthält die lauffähige Web-Anwendung mit allen fünf funktionalen Must-Anforderungen (REQ-01 bis REQ-05) sowie die automatisierte und dokumentierte Qualitätssicherung. Die Abschlussdokumentation und die Abgabe folgen mit v1.0.

## Enthaltene Funktionen

- **Anmeldung und Abmeldung** mit vorhandenen fiktiven Testkonten (REQ-01). Bei falschen Zugangsdaten erscheint immer dieselbe neutrale Meldung.
- **Hallenübersicht** mit 30 realen Sporthallen in sechs Städten: Flensburg, Heide, Husum, Kiel, Rendsburg und Neumünster, jeweils mit Postleitzahl und Adresse (REQ-02, #71).
- **Stadtfilter** und **Postleitzahlsuche**, auch kombiniert; ungültige Postleitzahlen werden mit einem Hinweis abgelehnt (REQ-02, #73).
- **Zeitfenster je Halle und Datum** mit Status frei oder belegt; fünf Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr, aus den Startdaten statt fest programmiert (REQ-03, NFR-06).
- **Buchen** eines freien Zeitfensters nach der Anmeldung mit höchstens drei Klicks (REQ-04, NFR-02).
- **Schutz vor Doppelbuchungen**, auch bei gleichzeitigen Anfragen, durch eine Eindeutigkeitsregel der Datenbank (REQ-04, NFR-04).
- **Ablehnung vergangener Buchungstage**; maßgeblich ist das Datum in Europe/Berlin (REQ-04.4).
- **Meine Buchungen:** Angemeldete Nutzer sehen nur ihre eigenen Buchungen (REQ-05).
- **Stornieren** eigener Buchungen mit Rückfrage; das Zeitfenster ist danach wieder frei. Fremde Buchungen lassen sich nicht ändern (REQ-05).
- **Responsive Oberfläche** mit einheitlicher Gestaltung, deutscher 404-Seite und Hinweis auf das Studienprojekt auf jeder Seite (#75).

## Technische Umsetzung

- **Schichtenarchitektur** nach ADR-01 bis ADR-03: Routen und Templates → Services → abstrakte Repository-Schnittstellen → SQLite-Repositorys. Routen und Services enthalten kein SQL.
- **Python 3.12, Flask und Jinja**, Datenhaltung in **SQLite**:
  - parametrisierte Abfragen;
  - Fremdschlüssel je Verbindung aktiviert;
  - UNIQUE-Regel auf Halle, Datum und Zeitfenster.
- **Sicherheit:**
  - Passwörter nur als Werkzeug-Hash (NFR-03);
  - Nutzer-ID aus der Session und Berechtigungsprüfung auf dem Server;
  - **CSRF-Schutz** aller zustandsändernden Formulare mit Flask-WTF;
  - `SECRET_KEY` nur aus einer Umgebungsvariable.
- **Automatisierte Qualitätssicherung:**
  - pytest mit pytest-cov (Anweisungs- und Zweigüberdeckung);
  - Ruff für die statische Analyse;
  - automatisierte Browser-Akzeptanzläufe in Headless Chrome.
- **GitHub Actions** (`.github/workflows/ci.yml`) führt drei Prüfungen aus:
  - Ruff;
  - die vollständige Testsuite mit Zweigüberdeckung;
  - eine eigene NFR-05-Prüfung: Zweigüberdeckung des BuchungService allein mit Unit-Tests, mindestens 80 %.

## Qualitätssicherung

Historischer Messstand aus #34 bis #37 (Windows 10, Python 3.12.10, pytest 9.2.0, Coverage.py 7.18.0, Ruff 0.17.6):

| Prüfung | Ergebnis |
|---|---|
| Unit-Tests | 110 bestanden |
| Integrationstests | 251 bestanden |
| pytest gesamt | 361 / 361 bestanden |
| Automatisierte Browserprüfschritte | 93 / 93 bestanden |
| Akzeptanzkriterien automatisiert | 21 / 21 |
| Akzeptanzkriterien zusätzlich vom Projektverantwortlichen bestätigt | 19 / 21, teils nur auf Oberflächenebene |
| Anweisungsüberdeckung | 485 / 485 = 100 % |
| Zweigüberdeckung | 66 / 66 = 100 % |
| NFR-05: Zweigüberdeckung BuchungService, nur Unit-Tests | 10 / 10 = 100 % (Soll ≥ 80 %), in CI abgesichert |
| Prüffälle des CI-Mechanismus für NFR-05 | 16 / 16 |
| Ruff | 0 Befunde |
| REQ-01 bis REQ-05 | alle erfüllt |
| NFR-01 bis NFR-06 | alle unter den dokumentierten Bedingungen erfüllt |

Einzelheiten stehen im [Testbericht](testing/testbericht.md), im [Testkonzept](testing/testkonzept.md) und in den Reviewprotokollen. 100 % Überdeckung bedeutet keine Fehlerfreiheit (Testbericht, Abschnitt 9).

## Bekannte Einschränkungen

- **Studienprojekt:** Die angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert, und es besteht keine Kooperation mit den Hallenbetreibern. Eine Buchung reserviert keine echte Halle.
- **Nur der MVP-Umfang:** Es gibt keine Registrierung, keine Hallenverwaltung, keine Zahlung, keine E-Mail und keine Karte. Die Zeitfenster sind fest auf fünf Stunden von 17:00 bis 22:00 Uhr gelegt.
- **Menschliche Prüfungen teilweise offen:**
  - Der Projektverantwortliche hat alle Browserprüfschritte bestätigt.
  - Kein menschliches Quellcode-Review.
  - Keine menschlichen Sonderprüfungen: echte Gleichzeitigkeit, manipulierte HTTP-Anfragen, Datenbankprüfungen, echte Mobilgeräte, Screenreader, Tastatur, Graustufen und Zoom, Start ohne `SECRET_KEY`.
  - Tests und Reviews sind überwiegend KI-unterstützt entstanden.
- **Noch kein Online-Deployment:** Die Anwendung läuft lokal mit dem Flask-Entwicklungsserver.
- **Abgabedokumentation folgt mit v1.0:**
  - Traceability und MoSCoW (#40);
  - KI-Nutzung (#41);
  - Reflexion (#42);
  - README und CHANGELOG (#43);
  - abschließende QS (#44);
  - Release v1.0 (#45).
- **Offene Befunde ohne Fehler im Anwendungsverhalten:**
  - **R26-05:** Bei abgelaufenem oder fehlendem CSRF-Token erscheint die englische Standardseite „400 Bad Request“. Das ist keine Sicherheitslücke, weil die Anfrage ohne Zustandsänderung abgelehnt wird. Über die Darstellung wird in #44 entschieden.
  - **R30-14 / R75-07:** Die Rückfrage vor dem Stornieren erfordert JavaScript; der Server prüft unabhängig davon.
- **Grenzen der automatisierten Prüfungen:**
  - Gleichzeitigkeit mit je 30 Wiederholungen, kein Lastnachweis;
  - Antwortzeiten nur lokal mit einem Nutzer;
  - Browserläufe nur in Chrome unter Windows;
  - keine Last-, Penetrations- oder Barrierefreiheitstests.
- **Nur KI-geprüft bzw. unbestätigt:**
  - Den Status der GitHub-Actions-Läufe muss der Projektverantwortliche bestätigen (R38-01).
  - Die Originaltexte der Issues #37 bis #39 lagen der KI nicht vor (R37-01, R38-02, R39-01).

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 11.12.2026 nach dem Arbeitsauftrag zu #39, ausschließlich aus vorhandenen Nachweisen; keine Tests erneut ausgeführt. Nachtrag zum Stand am 15.12.2026 mit Claude Code (Opus 5.5) für #43. Eine menschliche Prüfung dieser Release Notes steht aus. Zweiter Nachtrag am 15.12.2026 mit Claude Code (Opus 5.5) für #44 (Phase 2).
