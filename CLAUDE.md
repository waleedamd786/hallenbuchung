# HallenBuchung – verbindliche Arbeitsanweisungen für Claude Code

## Projekt und Quellen

Einzelprojekt Software Engineering, HS Flensburg, WS 2026/27. Ziel ist eine verständliche, wartbare, überprüfbare und nachvollziehbare Implementierung, keine möglichst große Anwendung. Der Projektverantwortliche prüft und genehmigt alle Änderungen selbst.

Lies vor jeder Aufgabe den aktuellen Stand des Repositorys und insbesondere:

- `docs/requirements/04-1-epics-user-stories.md`, `04-2-use-cases.md`, `05-nfr.md` und das Glossar im selben Ordner;
- `docs/architecture/architektur.md`, `qualitaetsszenarien.md` und die ADRs in `docs/architecture/adr/`;
- `docs/design/entwurf.md`, `docs/traceability.md`, `docs/coding-standard.md`;
- vorhandenen Code, Tests, `.github/workflows/ci.yml`, `.gitignore`, README, CHANGELOG und `docs/ki-nutzung.md`.

Fachliche Basis: freigegebene Anforderungen und Architektur, Detailentwurf sowie die offizielle Projektaufgabe, S. 3. Implementierungsregeln: Vorlesung Kai Petersen, Kapitel 5, insbesondere Folien 32–37 (Kommentare), 39–45 (Verständlichkeit), Übungsblatt 5, Aufgabe 3. Ergänzende QS-Regeln orientieren sich am aktuellen Projektplan für Kapitel 6.1/6.2; genaue Folienvorgaben sind beim späteren Abgleich zu ergänzen. Melde Widersprüche, statt Anforderungen eigenständig zu ändern.

## Unveränderter MVP

- REQ-01: Anmeldung mit vorhandenen Testkonten.
- REQ-02: Hallenübersicht und Stadtfilter; REQ-03: Zeitfenster und Belegungsstatus.
- REQ-04: angemeldeter Nutzer bucht ein freies Zeitfenster, Doppelbuchungen ausgeschlossen.
- REQ-05: eigene Buchungen anzeigen und stornieren; keine fremden Buchungen ändern.
- Fünf feste Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr. Zeiten aus Startdaten, nicht aus fest programmierten Slotregeln. Keine Registrierung, Hallenverwaltung, Zahlung, E-Mail oder Karte. Keine zusätzliche Stornierungsfrist erfinden. Keine künstliche CR-01 umsetzen; NFR-06 mit alternativen Test-Startdaten nachweisen.

## Architektur und Implementierung

Python 3.12, Flask, Jinja, SQLite. Schichtenarchitektur gemäß ADR-01 bis ADR-03: Routen und Templates → Services → abstrakte Repository-Schnittstellen → SQLite-Repositorys. Bestehende Klassen, Methodensignaturen und Datenmodell beibehalten; Änderungen am Entwurf begründen und mit dem Projektverantwortlichen abstimmen. Keine direkte SQL-Logik in Routen oder Services. Datenbankzugriffe parametrisieren; Fremdschlüssel pro Verbindung aktivieren; UNIQUE (halle_id, datum, zeitfenster_nummer) und atomare Schreibvorgänge erhalten. Passwörter nur als Hash, verifizierte Nutzer-ID aus der Session, Berechtigungsprüfung serverseitig. Keine echten Zugangsdaten oder Geheimnisse committen. Bei zustandsändernden Webformularen CSRF-Schutz berücksichtigen. Keine unnötigen Abhängigkeiten oder Frameworkwechsel.

## Coding-Standard und Dokumentation (Kapitel 5)

- PEP 8 und PEP 257; Typangaben an öffentlichen Schnittstellen; PascalCase für Klassen, snake_case für Methoden und Variablen, UPPER_CASE für Konstanten. Bestehende deutschsprachige Fachbezeichner konsistent fortführen. Beschreibende Namen, kurze kohäsive Funktionen, keine unklaren Abkürzungen oder magischen Zahlen. Folie 39 nennt 79 Zeichen für Code und 72 für Kommentare/Docstrings; als Lesbarkeitsziel beachten, begründete Ausnahmen dokumentieren. Keine bestehende Linter-Konfiguration ungefragt verschärfen.
- Modulkommentar am Dateianfang (als Modul-Docstring möglich): Modulname, Zweck und Verantwortung, Autor/Projektverantwortlicher und tatsächliches Erstellungsdatum soweit bekannt, zugehörige REQ-/NFR-IDs und tatsächliche KI-Unterstützung. Unbekannte Angaben nicht erfinden; vorhandene Urheberschaft und Daten erhalten.
- Docstrings für Module, Klassen, öffentliche Funktionen und Methoden, einschließlich abstrakter Schnittstellen und öffentlicher Implementierungen. Docstring steht als erste Anweisung im jeweiligen Objekt. Zweck, Parameter, Rückgabe und relevante Ausnahmen verständlich beschreiben; bei einfachen Schnittstellen kurz bleiben. Nebenwirkungen und Vorbedingungen nennen, wenn wesentlich. Einheitliche Konvention im Projekt verwenden.
- Inline-Kommentare nur bei nicht intuitiven Operationen, Blockkommentare für Kontext, Begründungen und Annahmen komplexerer Abschnitte. Das Warum erläutern, nicht das Offensichtliche. Beispiel: Warum die Datenbank-Eindeutigkeitsregel zusätzlich zur Verfügbarkeitsprüfung notwendig ist. Keine künstliche Kommentarmenge erzwingen. Kommentare bei Codeänderungen aktuell halten.
- Code Smells und Verständlichkeit prüfen: Wiederholungen, überlange Methoden, unklare Verantwortung, unnötige Komplexität, veraltete Kommentare. Keine umfangreichen Refactorings ohne Auftrag.

## Qualitätssicherung – für jedes Feature vor Freigabe

### Statische QS

- Code und Diff checklistenbasiert lesen: Entwurfsübereinstimmung, Verantwortlichkeiten, Typen, Namen, Kommentararten, Docstrings, Fehlerbehandlung, Ressourcenfreigabe, Datenintegrität, Sicherheit und Verständlichkeit.
- Ruff ausführen. Befunde konkret mit Datei/Zeile, Problem, Bewertung und Korrektur dokumentieren. Warnungen nicht pauschal deaktivieren. Ein grüner Linter ersetzt kein Review. KI-Review und persönliche Eigenprüfung unterscheiden; keine menschliche Prüfung oder formale Inspektion behaupten, die nicht stattgefunden hat.

### Dynamische QS

- Unit-Tests für isolierte Fachlogik mit Testattrappen der Repository-Schnittstellen; Integrationstests mit echter temporärer SQLite-Datenbank und Flask-Testclient; System-/Akzeptanztests aus User Stories und Akzeptanzkriterien. Regressionstests bei jeder Änderung.
- Blackbox: Äquivalenzklassen und Grenzwerte aus der Spezifikation ableiten; pro negativem Test möglichst eine ungültige Klasse. Whitebox: Zweigüberdeckung ermitteln; NFR-05 fordert mindestens 80 % im BuchungService, nicht bloß eine hohe Gesamtüberdeckung. Keine Sollwerte aus dem beobachteten Ist-Verhalten ableiten.
- Testfälle mit eindeutiger ID, REQ/AK-Bezug, Eingabe/Vorbedingung, erwartetem Ergebnis (Testorakel), tatsächlichem Ergebnis und Urteil. Bestehende IDs TC-01 bis TC-10 und TC-20 bis TC-22 entsprechend dem Testplan respektieren; keine IDs doppelt vergeben. Fehlende Tests als offen markieren, keine Ergebnisse erfinden.
- NFR-01: Anzeige ≤ 1 s unter dokumentierten Bedingungen; NFR-02: Buchung nach Anmeldung ≤ 3 Klicks, Zählweise dokumentieren; NFR-03: nur Passwort-Hashes; NFR-04: bei zwei gleichzeitigen gültigen Anfragen genau eine Buchung; NFR-05: ≥80 % Zweigüberdeckung im BuchungService; NFR-06: andere gültige Slot-Startdaten ohne Änderung von Klassen/Methoden. Anforderungen nicht abschwächen, wenn Tests scheitern.

## Lokale Befehle (Windows / PowerShell)

```powershell
 git branch --show-current
 git status --short
 .\.venv\Scripts\python.exe -m ruff check .
 $env:PYTHONPATH = "src"
 .\.venv\Scripts\python.exe -m pytest --cov=hallenbuchung --cov-branch
```

Verwende die lokale `.venv`; keine globale Paketinstallation. Prüfe, wie Abhängigkeiten im Repository festgelegt sind; fehlende reproduzierbare Installationsanweisungen melden. Keine `.venv`, `.coverage`, Cache-Dateien, lokalen SQLite-Datenbanken oder Secrets committen. Führe Tests nur in isolierten Testdatenbanken aus. Bei fehlender App-Funktionalität nicht behaupten, die vollständige Anwendung gestartet oder getestet zu haben.

## Arbeitsprozess, Git und Traceability

- Nur das konkret beauftragte Issue bearbeiten. Vor Änderungen Branch und Arbeitsstand prüfen; niemals direkt auf `main` schreiben. Bei falschem Branch oder unerwarteten lokalen Änderungen anhalten und berichten. Keine Commits, Pushes, PRs, Merges, Branchlöschungen, Releases oder Issue-Schließungen ohne ausdrückliche Freigabe. Keine destruktiven Git-Befehle.
- Code, zugehörige Tests und nachvollziehbare Dokumentation gemeinsam entwickeln. REQ-, UC-, NFR-, ADR-, QS- und Test-IDs im passenden Kontext verlinken. Code-/Test-Zuordnungen in `docs/traceability.md` nur für tatsächlich vorhandene Artefakte eintragen; offene Nachweise offen lassen. Wichtige Prompttexte unter `docs/ki/` und tatsächliche KI-Nutzung in `docs/ki-nutzung.md` dokumentieren, soweit beauftragt. Keine bereits freigegebenen Anforderungen oder Release-Tags eigenmächtig ändern.
- Nach jeder Aufgabe auf Deutsch berichten: geänderte Dateien, Bezug zu Issue und Anforderungen, Designentscheidungen/Abweichungen, Reviewbefunde, ausgeführte Befehle und tatsächliche Ergebnisse, bekannte Einschränkungen, persönliche Prüfschritte für den Projektverantwortlichen. Vorschlag für Commit Message und Extended Description liefern. Eigene Freigabe durch den Projektverantwortlichen und GitHub Actions nachweisen, bevor ein Issue geschlossen wird.

## Reihenfolge v0.9

#25 Datenbank/Repositorys und #31 Coding-Standard; #26 Anmeldung; #27 Hallenübersicht/Stadtfilter; #28 Zeitfenster; #29 Buchen; #30 eigene Buchungen/Stornieren. #34–#38 Tests, Abdeckung, Bericht; #39 Release. #32/#33 sind aufgrund der berichteten Änderung der Kursvorgabe gesondert zu klären; keine fiktive Änderungsanforderung erstellen.
