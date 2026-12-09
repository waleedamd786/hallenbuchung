# Reviewprotokoll – Reale Hallenstandorte (Issue #71)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus) hat am 07.12.2026 den vollständigen Diff anhand der [Review-Checkliste](review-checkliste.md) (Abschnitte A–J) gelesen. Das geschah während der Implementierung und als Abschlussdurchgang vor dem Commit; die Befunde haben die IDs R71-01 bis R71-10.
> - **Automatisierte Browserläufe:** AT-06 (8/8) sowie die Regression mit AT-04 (13/13) und AT-05 (13/13) liefen in Headless Chrome 158 über das DevTools-Protokoll ([akzeptanztests.md](akzeptanztests.md)). Das ist keine menschliche Prüfung.
> - **Start der echten Anwendung:** Claude Code startete `flask --app hallenbuchung run` auf einer Datenbank im Stand vor #71 (Abschnitt 4.3).
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), pytest mit Zweigüberdeckung, getrennte NFR-05-Messung und neun Wirksamkeitsproben (M25 bis M33), alle ausgeführt durch Claude Code.
> - **Quellenrecherche:** Automatisierter Abruf und Abgleich durch Claude Code ([hallendaten-quellen.md](../requirements/hallendaten-quellen.md)); keine menschliche Prüfung.
> - **Noch ausstehend:** menschliche Quellcodeprüfung, Stichprobe der Quellen, persönliche Testausführung und menschliche Ausführung von AT-06. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `reale-hallendaten` (Basis `f1a2892`, Merge von PR #70) vor dem Commit |
| Dateien (Code) | geändert: `models.py` (`Halle.plz`, `Halle.adresse`), `schema.sql` (Spalten, Index, 30 Hallen), `repositories/datenbank.py` (Aktualisierung bestehender Datenbanken), `repositories/sqlite_repository.py` (Spaltenliste), `templates/start.html` (PLZ, Adresse), `templates/base.html` (Hinweis) |
| Dateien (Tests) | neu: `tests/integration/test_reale_hallen.py` (TC-130 bis TC-145); begründet angepasst: `test_hallen_routen.py` (Fixture), `test_sqlite_repository.py` (TC-29, TC-30, TC-43) |
| Grundlage | Implementierungsauftrag des Projektverantwortlichen zu #71 (nachträgliche, freigegebene Erweiterung); REQ-02 bis REQ-05; NFR-01, NFR-02, NFR-04 bis NFR-06; Entwurf §2, §5; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md) |
| Unverändert | Schnittstellen, Services, Routen, `__init__.py`, Zeitfenster, Abhängigkeiten, Linter-Konfiguration |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md) bis [#30](reviewprotokoll-30.md). Deren offene menschliche Prüfungen bleiben offen |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf | Projektkonfiguration | 1× ISC004: implizit verbundene Zeichenkette in einem Tupel, `datenbank.py` (R71-07) |
| erster erweiterter Lauf | `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | 1× RUF001: Halbgeviertstrich im Test (R71-07); nach TC-145 zusätzlich 1× E501 (behoben) |
| Abschlusslauf 07.12.2026 | Projektkonfiguration und erweitert | je **0 Meldungen** („All checks passed!“) |
| Templates und `schema.sql` | Zeilenlänge per Skript | keine Zeile über 79 Zeichen außer den beiden bekannten Hash-Zeilen in `schema.sql`; diese Ausnahme ist im Coding-Standard dokumentiert |
| `ruff format --check` (informativ, nicht Teil von CI und Projektregeln) | Standard | würde 10 Dateien umformatieren, darunter bereits vor #71 `sqlite_repository.py` und `test_sqlite_repository.py`; keine Änderung, siehe R71-08 |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 5.

## 2. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Maßnahme | Status |
|---|---|---|---|---|---|
| R71-01 | Mittel | Hallendaten | Die vorgegebene Verteilung (Flensburg 5, Heide 5, Husum 4, Kiel 6, Rendsburg 4, Neumünster 6) war mit vollständig belegten Anschriften nicht erreichbar | Verteilung begründet angepasst: Flensburg 3, Heide 5, Husum 1, Kiel 6, Rendsburg 7, Neumünster 8, zusammen 30. Verworfene Kandidaten und Gründe stehen in hallendaten-quellen.md, Abschnitte 4 und 5. Keine Angabe geschätzt | angepasst; **vom Projektverantwortlichen am 07.12.2026 akzeptiert** (Abschnitt 2a) |
| R71-02 | Mittel | `datenbank.py` | `CREATE TABLE IF NOT EXISTS` lässt eine vorhandene Tabelle `halle` unverändert. In einer Datenbank von vor #71 wäre das Einfügen der realen Hallen gescheitert, und die Anwendung hätte nicht starten können | `_ergaenze_hallenspalten` ergänzt fehlende Spalten vor dem Schema-Skript. Ein Zusammensetzen der SQL-Anweisung aus Konstanten ist begründet: SQLite erlaubt für Spaltennamen keine Parameter. Nachweis: TC-136, Mutation M25 und der Start der echten Anwendung (Abschnitt 4.3) | behoben |
| R71-03 | Niedrig | `schema.sql`, `datenbank.py` | Die Spaltenregeln stehen zweimal: in `schema.sql` für neue und in `HALLE_NEUE_SPALTEN` für bestehende Datenbanken. Sie könnten auseinanderlaufen | Kommentar an beiden Stellen. TC-136 prüft beide Regeln in einer aktualisierten Datenbank (M32 erkannt), TC-134 die PLZ-Regel in einer neuen (M31 erkannt) | abgesichert |
| R71-04 | Hinweis | `datenbank.py` | Die Spaltenergänzung wird sofort festgeschrieben, das Schema-Skript läuft danach in eigener Transaktion. Scheitert das Skript, bleiben leere Spalten zurück | Unschädlich: Der nächste Start ergänzt nichts doppelt und führt das Skript erneut aus. Im Docstring unter `Raises` beschrieben | akzeptiert |
| R71-05 | Hinweis | `schema.sql` | Feste IDs mit `ON CONFLICT(id) DO NOTHING`. Eine Datenbank, die unter den IDs 4 bis 33 schon andere Hallen enthält, behält diese; eine spätere Korrektur einer realen Halle erreicht bestehende Datenbanken nicht automatisch. Bei gleichem Namen in gleicher Stadt unter anderer ID bricht die Initialisierung ab | Ohne Hallenverwaltung entstehen Hallen nur aus den Startdaten; der Fall ist nur bei manuell veränderten Datenbanken möglich. Der Abbruch ist kontrolliert, und die Transaktion des Schema-Skripts wird zurückgerollt. In Entwurf §5.2 und im Quellenverzeichnis dokumentiert | akzeptiert |
| R71-06 | Niedrig | `start.html` | Mit fünf Spalten ist die Übersicht in Smartphone-Breite (390 px) breiter als der Bildschirm (472 px); der Browser verkleinert die Darstellung | Keine Anforderung an schmale Bildschirme für die Übersicht; Gestaltung war ausdrücklich nicht beauftragt. Vorschlag für ein späteres Gestaltungs-Issue | **behoben in #75** (09.12.2026): Hallenkarten statt Tabelle, kein waagerechtes Scrollen von 320 bis 1920 px, siehe [Reviewprotokoll #75](reviewprotokoll-75.md); zuvor vorgemerkt (Entscheidung vom 07.12.2026, Abschnitt 2a) |
| R71-07 | Niedrig | `datenbank.py`, Test | ISC004 und RUF001 (Abschnitt 1) | Zeichenkette geklammert; Halbgeviertstrich im Test als `"–"` wie in den bestehenden Tests | behoben |
| R71-08 | Hinweis | Projekt | `ruff format` würde mit Standardbreite 88 anders umbrechen | Der Formatter ist nicht Teil der Projektregeln und der CI; die Abweichungen bestehen teils schon vor #71. Keine Änderung ohne Auftrag | kein Handlungsbedarf |
| R71-09 | Mittel | bestehende Tests | Nach dem Einfügen der realen Hallen schlugen 13 Ausführungen fehl (TC-29, TC-30, TC-43, TC-62 bis TC-66), weil sie den Bestand der Demo-Hallen voraussetzten | Testdaten entkoppelt: Fixtures beschränken die isolierte Testdatenbank auf die Demo-Hallen; Orakel unverändert. TC-43 vergleicht mit dem vollständigen Bestand vor der erneuten Initialisierung, also strenger als vorher. Kein Test gelöscht oder abgeschwächt ([testfaelle.md](testfaelle.md), Abschnitt 3.8) | behoben |
| R71-10 | Niedrig | `test_reale_hallen.py` | Wirksamkeitsprobe M33 (andere ID für eine reale Halle) überlebte zunächst | TC-130 prüft zusätzlich die festen IDs 4 bis 33 (Entwurf §5.2); M33 danach erkannt | behoben |

**Weitere Prüfungen ohne Befund:**

- Der Hinweistext enthält den vorgegebenen Wortlaut und zusätzlich „Es besteht keine Kooperation mit den Hallenbetreibern.“; er behauptet keine Kooperation.
- `start.html` erkennt Demo-Hallen an der fehlenden PLZ. Reale Hallen haben laut TC-132 immer PLZ und Adresse.
- Hallennamen und Adressen aus fremden Quellen werden nur über Jinja-Autoescaping ausgegeben.

## 2a. Entscheidungen des Projektverantwortlichen (07.12.2026)

Der Projektverantwortliche hat nach dem ersten Abschlussbericht zu #71 die folgenden Entscheidungen mitgeteilt. Claude Code hat sie hier dokumentiert; es handelt sich um Entscheidungen zu den Befunden, nicht um eine menschliche Prüfung von Code, Quellen oder Tests.

| Befund | Entscheidung | Folge |
|---|---|---|
| R71-01 (angepasste Verteilung) | Die geänderte regionale Verteilung der 30 realen Sporthallen (Flensburg 3, Heide 5, Husum 1, Kiel 6, Rendsburg 7, Neumünster 8) wird akzeptiert | Keine Änderung an Daten oder Tests; TC-130 prüft weiterhin diese Verteilung. Vermerk im [Quellenverzeichnis](../requirements/hallendaten-quellen.md), Abschnitt 4 |
| R71-06 (Übersicht auf schmalen Bildschirmen) | Zur späteren Bearbeitung im separaten Issue für professionelles und responsives Webdesign vorgemerkt | Keine Änderung in #71; Vermerk in AT-06 ([akzeptanztests.md](akzeptanztests.md)) |

**Ausdrücklich weiterhin offen:** die menschliche Quellenprüfung (Stichprobe), die menschliche Codeprüfung und die persönliche Ausführung von AT-06. Es wurden keine weiteren funktionalen Änderungen vorgenommen; der Nachtrag betrifft nur die Dokumentation.

## 3. Dynamische Prüfung

**Abschlusslauf 07.12.2026:** `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **240 passed in 101,34 s**, Exitcode 0. Davon sind 216 bisherige und 24 neue Ausführungen (16 Testfunktionen).

| Modul | Zeilen | Zweige |
|---|---|---|
| `repositories/datenbank.py` | 28 / 28 | 6 / 6 |
| `repositories/sqlite_repository.py` | 79 / 79 | 6 / 6 |
| `models.py` | 26 / 26 | 0 / 0 |
| übrige Module | unverändert 100 % | unverändert 100 % |
| **Gesamt** | **439 / 439 = 100 %** | **58 / 58 = 100 %** |

**Wirksamkeitsproben M25 bis M33:** alle neun erkannt. Einzelheiten stehen in [testfaelle.md](testfaelle.md), Abschnitt 3.8. Die Originaldateien wurden nach jeder Probe aus einer Sicherung zurückgeschrieben; `git diff --stat` war danach unverändert.

## 4. Qualitätsnachweise

### 4.1 Anforderungen des Auftrags

| Auftragspunkt | Nachweis |
|---|---|
| 30 zusätzliche Hallen; eindeutige Einträge | TC-130, TC-131, TC-137 |
| Vollständige Adressen; gültige fünfstellige PLZ als Text | TC-132, TC-133, TC-134 |
| Neue Datenbank korrekt; bestehende Datenbank aktualisiert | TC-135, TC-136, Abschnitt 4.3 |
| Wiederholte Initialisierung ohne Duplikate; Daten und Buchungen erhalten | TC-136, TC-137, TC-138, Abschnitt 4.3 |
| Stadtfilter für neue Städte | TC-139, AT-06 Schritt 3 |
| Zeitfenster neuer Hallen | TC-141, AT-06 Schritt 4 |
| Buchen und Stornieren neuer Hallen | TC-142, TC-143, AT-06 Schritte 5 bis 8 |
| Hinweis auf das Studienprojekt | TC-144, AT-06 Schritt 1 |
| Übersicht mit Name, Stadt, PLZ, Adresse, Link | TC-140, AT-06 Schritt 1 |

### 4.2 NFR-01 bis NFR-06

| NFR | Ergebnis |
|---|---|
| NFR-01 (≤ 1 s) | TC-85 unverändert bestanden. Neu misst TC-145 die Übersicht mit 33 Hallen: 20 Messungen, Median 0,96 ms, Maximum 1,19 ms (Testclient, Windows 10, Python 3.12.10) |
| NFR-02 (≤ 3 Klicks) | AT-04 weiterhin 3 Klicks. Der Hinweis fügt keinen Klick hinzu; auch bei einer realen Halle sind es Hallenlink, Datumslink und „Buchen“ (AT-06 Schritt 4 und 5) |
| NFR-03 (nur Hashes) | unverändert; keine neuen Konten |
| NFR-04 (Doppelbuchung) | UNIQUE-Regel unverändert; TC-93/TC-94 im Gesamtlauf bestanden; gilt ohne Änderung auch für reale Hallen |
| NFR-05 (≥ 80 % Zweige BuchungService) | getrennt gemessen: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch` → 61 passed, **10 / 10 = 100 %** |
| NFR-06 (andere Zeitfenster ohne Codeänderung) | TC-44, TC-84, TC-95, TC-124 bestanden; die Erweiterung ändert keine Zeitfensterlogik |

### 4.3 Start der echten Anwendung auf einer bestehenden Datenbank

- **Datenbank:** Im Scratchpad wurde aus `git show main:src/hallenbuchung/schema.sql` eine Datenbank im Stand vor #71 erzeugt (Spalten `id, name, stadt`, 3 Hallen). Darin lag eine Buchung von demo2 für Demo-Halle West, 15.01.2027, Nr. 4.
- **Start:** `flask --app hallenbuchung run --port 5001` mit zufälligem `HALLENBUCHUNG_SECRET_KEY`. Port 5000 war durch einen anderen, lokal gestarteten Server belegt; dieser wurde nicht beendet.
- **Ergebnis:** Nach Anmeldung als demo1 zeigte die Übersicht 33 Hallen mit PLZ und Adresse und den Hinweis. Danach hatte die Datenbank die Spalten `id, name, stadt, plz, adresse` und 33 Hallen. Die Buchung war unverändert `(1, 2, 3, '2027-01-15', 4)`. Gesamt: 4/4 Prüfungen bestanden.
- **Belege:** Screenshots der erweiterten Übersicht liegen im Scratchpad, nicht im Repository.

## 5. Bewertung der Prüfpunkte A–J

| Punkt | Bewertung | Begründung / Nachweis | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | `_ergaenze_hallenspalten` hat eine Aufgabe und eine frühe Rückgabe; `_halle` bleibt reine Umwandlung | KI | ausstehend |
| A2 | erfüllt | Keine zusätzliche Verschachtelung; Template mit einer Bedingung | KI | ausstehend |
| A3 | erfüllt | `HALLE_NEUE_SPALTEN`, `HALLE_SPALTEN` mit Begründung; Tests mit `ANZAHL_REALE_HALLEN`, `VERTEILUNG`, `NFR01_*`, `OHNE_PLZ` | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Neues Testmodul mit vollständigem Kopf; bestehende Köpfe (`models.py`, `datenbank.py`, `sqlite_repository.py`, `schema.sql`, beide Templates, beide angepassten Testmodule) nur um „Überarbeitet … #71“ ergänzt | KI | ausstehend |
| B2 | erfüllt | Docstrings für neue Funktion, Fixtures, Hilfsfunktionen und alle Tests; `Halle` mit `Attributes` | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `initialisiere_datenbank`: Nebenwirkung der Aktualisierung und Verhalten bei Fehlern (`Raises`) beschrieben | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: warum ALTER TABLE nötig ist, warum dynamisches SQL hier unbedenklich ist, warum der Index statt einer Tabellenregel, warum PLZ als Text, warum feste IDs | KI | ausstehend |
| B5 | erfüllt | Keine überflüssigen Inline-Kommentare | KI | ausstehend |
| B6 | erfüllt | Docstring von `initialisiere_datenbank` an das neue Verhalten angepasst; Testkommentare zur Entkopplung aktualisiert | KI | ausstehend |
| C1 | erfüllt | E501/W505 0 Meldungen; Template- und Schemazeilen ≤ 79 außer dokumentierter Ausnahme | Werkzeug | ausstehend |
| C2 | erfüllt | Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Deutsche Bezeichner (`plz`, `adresse`, `_ergaenze_hallenspalten`) konsistent zu Entwurf und Glossar | KI | ausstehend |
| C4 | erfüllt | Typangaben `str \| None`; Ruff `ANN` 0 Meldungen | Werkzeug | ausstehend |
| D1 | erfüllt | Gemeinsame Spaltenliste statt dreifacher Wiederholung. Die doppelte Spaltendefinition ist bewusst und durch Tests abgesichert (R71-03) | KI | ausstehend |
| D2 | erfüllt | Aktualisierung in der Datenzugriffsschicht; Anzeige nur im Template | KI | ausstehend |
| D3 | erfüllt | Explizite Spaltennamen in `_halle`; kein `**dict(row)` | KI | ausstehend |
| E1 | nicht betroffen | Keine neuen fachlichen Fehler | KI | ausstehend |
| E2 | erfüllt | Keine Ausnahme abgefangen; `sqlite3.Error` erreicht den Aufrufer | KI | ausstehend |
| E3 | erfüllt | Nur das vorhandene `verbindung()`; Schema-Skript weiter mit BEGIN/COMMIT (R71-04) | KI | ausstehend |
| E4 | nicht betroffen | Keine neuen Meldungen | KI | ausstehend |
| F1 | erfüllt | Alle Werte gebunden; dynamisch nur Konstanten (Spaltenliste, Spaltendefinitionen) mit Begründung; kein SQL außerhalb von `repositories/` und `schema.sql` | KI | ausstehend |
| F2 | erfüllt | Fremdschlüssel weiter pro Verbindung; Buchungen auf reale Hallen referenzieren gültige IDs (TC-138, TC-142) | KI, Werkzeug | ausstehend |
| F3 | erfüllt | UNIQUE der Buchungen unverändert; neue UNIQUE-Regel für Hallen (TC-131) | KI, Werkzeug | ausstehend |
| F4 | erfüllt | Neue CHECK-Regeln für PLZ und Adresse (TC-134, TC-136); bestehende Regeln unverändert | Werkzeug | ausstehend |
| F5 | erfüllt | Keine neuen Konten; nur fiktive Demo-Zugangsdaten | KI | ausstehend |
| F6 | nicht betroffen | Eigentümerprüfung unverändert; Stornieren realer Hallen über denselben Weg (TC-143) | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Keine Änderung an Routen und Services; Schichten unverändert | KI | ausstehend |
| G2 | erfüllt | Klassen- und ER-Diagramm in Entwurf §2 und §5 um `plz`, `adresse` ergänzt; Methodensignaturen unverändert | KI | ausstehend |
| G3 | erfüllt | Zeitfenster unverändert aus den Startdaten (TC-141) | KI, Werkzeug | ausstehend |
| G4 | erfüllt | Erweiterung im Entwurf, in 04-1 und der Traceability als nachträgliche, freigegebene Verbesserung dokumentiert | KI | ausstehend |
| H1 | erfüllt | „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-130 bis TC-145 mit Bezug und Orakel aus dem Auftrag, REQ-02 bis REQ-05 und dem Entwurf | KI | ausstehend |
| I2 | erfüllt | 240/240; Zeilen und Zweige je Modul; NFR-05 getrennt | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztests, Entwurf, 04-1, Quellenverzeichnis, README-Dateien, CHANGELOG und KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Keine neuen Formulare; Buchen und Stornieren realer Hallen mit CSRF-Token (TC-142, TC-143) | KI, Werkzeug | ausstehend |
| J2 | nicht betroffen | Session unverändert | KI | ausstehend |
| J3 | erfüllt | Keine Geheimnisse, keine Datenbanken im Repository; Schlüssel in AT-06 zufällig | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Autoescaping aktiv für Daten aus externen Quellen | KI | ausstehend |
| J6 | nicht betroffen | Keine neuen Weiterleitungen | KI | ausstehend |

## 6. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Stichprobe der Quellen, mindestens eine Halle je Stadt ([hallendaten-quellen.md](../requirements/hallendaten-quellen.md)). ~~Bestätigung der angepassten Verteilung (R71-01)~~ – akzeptiert am 07.12.2026 (Abschnitt 2a).
3. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
4. Menschliche Ausführung von AT-06 im Browser ([akzeptanztests.md](akzeptanztests.md)).
5. R71-06: Darstellung der Übersicht auf schmalen Bildschirmen – vorgemerkt für das separate Issue zu professionellem und responsivem Webdesign (Abschnitt 2a); nicht Teil von #71. Nachtrag 09.12.2026: in #75 behoben.
6. GitHub-Actions-Lauf nach dem Push.
7. Ein bereits laufender lokaler Server zeigt die Erweiterung erst nach einem Neustart. Beim Neustart wird dessen Datenbank wie in Abschnitt 4.3 aktualisiert.
8. Offene menschliche Prüfungen aus #25 bis #30 bleiben unverändert offen.

---

**KI-Nutzung:** Review, Werkzeugläufe, Browserläufe und dieses Protokoll mit Claude Code (Opus) am 07.12.2026 nach dem Implementierungsauftrag zu #71; Abschnitt 2a nach den mitgeteilten Entscheidungen des Projektverantwortlichen ergänzt. Keine menschliche Prüfung behauptet. Details: [KI-Nutzung](../ki-nutzung.md).
