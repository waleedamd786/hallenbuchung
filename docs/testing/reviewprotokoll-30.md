# Reviewprotokoll – Eigene Buchungen verwalten REQ-05 (Issue #30)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus), 07.12.2026, in zwei Durchgängen anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J. Der erste Durchgang lief während und nach der Implementierung (R30-01 bis R30-08), der zweite über den korrigierten Stand einschließlich Kommentaren, Templates und Dokumentation (R30-09 bis R30-11). Ein dritter Durchgang am 07.12.2026 prüfte die Abschlusskorrekturen nach den Entscheidungen des Projektverantwortlichen zu R30-03, R30-04 und R30-09 (Abschnitt 2a, Befunde R30-12 bis R30-14).
> - **Automatisierter Browserlauf AT-05:** Claude Code mit Headless Chrome 158 über das DevTools-Protokoll, mit echten Mausereignissen, getrennten Browser-Kontexten für Nutzer A und B und isolierter Datenbank. Erster Lauf 12/12; nach den Abschlusskorrekturen 13/13 einschließlich Rückfrage mit Abbrechen (6a) und Bestätigen (6b) ([akzeptanztests.md](akzeptanztests.md)). Das ist keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), pytest mit Zweigüberdeckung, getrennte Messung der Zweigüberdeckung des BuchungService aus Unit-Tests und Gleichzeitigkeitsläufe (TC-122), ausgeführt durch Claude Code (Abschnitte 1, 3 und 4).
> - **Skriptgestützte Analysen:** Zeilenlänge der Templates und zwölf Wirksamkeitsproben (M13 bis M20, nach den Abschlusskorrekturen M21 bis M24) mit absichtlich fehlerhaftem Code. Die Proben wurden jeweils kurz in der Arbeitskopie eingespielt; danach wurde das Original aus einer Sicherung zurückgeschrieben und byteweise verglichen. Die Skripte liegen nicht im Repository.
> - **Start der vollständigen Anwendung:** Claude Code hat die Anwendung wie im README mit `flask --app hallenbuchung run` (Port 5000, Systemdatum, isolierte Datenbank) gestartet und REQ-01 bis REQ-05 im Headless Chrome aufgerufen. Abschnitt 4.5 beschreibt den Lauf.
> - **Menschliche Quellcodeprüfung, persönliche Testausführung und menschliche Ausführung von AT-05:** **ausstehend**. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `req-05-buchungsverwaltung` (Basis `370c897`, Merge von PR #69) vor dem Commit `b77feea`; Abschlusskorrekturen auf Basis von `b77feea` |
| Dateien (Code) | neu `templates/meine_buchungen.html`; geändert `services/buchung_service.py`, `routes.py`, `templates/base.html`, `templates/fehler.html`, `fehler.py` (nur Modulkommentar). Abschlusskorrekturen: `routes.py` (Obergrenze aller Pfad-IDs, Rückfragetext), `templates/meine_buchungen.html` (Rückfrage) |
| Dateien (Tests) | neu `tests/unit/test_buchungsverwaltung_service.py` (TC-09, TC-10, TC-106 bis TC-109) und `tests/integration/test_buchungsverwaltung_routen.py` (TC-110 bis TC-124); `tests/integration/test_sqlite_repository.py` nur im Modulkommentar geändert. Abschlusskorrekturen: TC-125, TC-126 in `test_zeitfenster_routen.py`, TC-127, TC-128 in `test_buchung_routen.py`, TC-129 in `test_buchungsverwaltung_routen.py`; bestehende Testfälle unverändert |
| Grundlage | Arbeitsauftrag des Projektverantwortlichen zu #30; REQ-05.1 bis REQ-05.3, US-05, UC-05, UC-06, AK-05.1 bis AK-05.3; NFR-01 bis NFR-06; Entwurf §2, §2.1, §4; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md); Vorlesung Kapitel 5 |
| Wiederverwendet | `BuchungRepository.liste_fuer_nutzer` und `loesche_eigene` (Eigentümerprüfung und Löschen in einer Anweisung) mit SQLite-Implementierung, unverändert; `BuchungNichtVerfuegbarError` aus `fehler.py`; `HallenService.hallen_anzeigen` und `zeitfenster_anzeigen`; CSRF-Schutz aus #26; Fehlerseite aus #29; kein neues SQL, kein Schemawechsel, keine neue Abhängigkeit |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md), [#27](reviewprotokoll-27.md), [#28](reviewprotokoll-28.md), [#29](reviewprotokoll-29.md). Befunde dieses Protokolls haben die IDs R30-xx. Offene menschliche Prüfungen früherer Issues bleiben offen |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf nach den Tests | Projektkonfiguration (`pyproject.toml`: E501 79, W505 72) | 5× W505 (R30-06) |
| erster erweiterter Lauf | informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | zusätzlich 8× RUF002, 7× RUF001, 1× PLR2004 (R30-06) |
| Abschlusslauf 07.12.2026 | Projektkonfiguration, `ruff check --no-cache .` | **0 Meldungen** („All checks passed!“), Exitcode 0 |
| Abschlusslauf 07.12.2026 | erweitert wie oben, `src` und `tests` | **0 Meldungen** |
| nach den Abschlusskorrekturen 07.12.2026 | Projektkonfiguration und erweitert wie oben | je **0 Meldungen** („All checks passed!“) |
| Templates | Zeilenlänge per Skript (`awk 'length > 79'`) | keine Zeile über 79 Zeichen |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 5.

## 2. Befunde

| ID | Grad | Datei | Befund und Auswirkung | Korrektur / Entscheidung | Nachweis | Status |
|---|---|---|---|---|---|---|
| R30-01 | Hinweis | `testfaelle.md` | Der Gesamtplan sieht TC-09 und TC-10 für das Stornieren vor; die höchste bisher vergebene ID ist TC-105. Weitere Fälle brauchen neue, nicht vergebene IDs | TC-09 und TC-10 wie geplant (Service-Unit-Tests); ergänzende Fälle fortlaufend **TC-106 bis TC-124**. Vorher wurde in `docs/`, `tests/`, `src/`, README und CHANGELOG nach TC-106 und höher gesucht: nicht vergeben | ID-Tabelle in [testfaelle.md](testfaelle.md) | dokumentiert |
| R30-02 | Mittel | `routes.py` | Die neue Route `/buchungen/<int:buchung_id>/stornieren` hätte jede beliebig große Zahl angenommen. Bei IDs über 2^63 - 1 meldet `sqlite3` einen `OverflowError` statt „nicht gefunden“: Das ergibt einen Serverfehler (500) statt einer Ablehnung. An einer bestehenden Route nachgestellt, siehe R30-03 | Pfadkonverter `int(max=GROESSTE_BUCHUNGS_ID)` mit `GROESSTE_BUCHUNGS_ID = 2**63 - 1`; ein Blockkommentar begründet den Wert. Mit R30-03 umbenannt in `GROESSTE_ID` und `ID_IM_PFAD`, weil die Obergrenze nun für alle Pfad-IDs gilt. Größere, negative und nicht numerische IDs ergeben 404 | TC-118 (4 Klassen), TC-117 (Grenzwert 2^63 - 1 und 0); Probe M17 | behoben |
| R30-03 | Mittel | `routes.py` (Routen aus #28/#29) | **Vorbestehend, nicht durch #30 verursacht.** `GET /hallen/99999999999999999999/zeitfenster` führt zu `OverflowError` und HTTP 500 mit der allgemeinen Fehlerseite. Dasselbe gilt sinngemäß für zu große Halle- oder Zeitfensternummern in der Buchungsroute. Es werden keine Details preisgegeben und keine Daten geändert; erwartet wäre aber 404 | Zunächst nicht geändert, weil außerhalb des Auftrags. **Korrektur am 07.12.2026 vom Projektverantwortlichen freigegeben** und umgesetzt (Abschnitt 2a): Konverter `ID_IM_PFAD` mit Obergrenze `GROESSTE_ID = 2**63 - 1` an `halle_id` der Zeitfensteransicht sowie an `halle_id` und `nummer` der Buchungsroute | Vorher nachgestellt: alle vier Varianten (Ansicht mit/ohne Datum, Buchen mit zu großer Halle bzw. Nummer) ab 2^63 HTTP 500; nachher TC-125 bis TC-128, Proben M21, M22 | behoben |
| R30-04 | Hinweis | `routes.py` (`_buchungszeilen`) | Die Übersicht braucht Hallenname, Stadt und Uhrzeiten. Eine `Buchung` enthält nur IDs (Entwurf §2.1), und das Klassendiagramm sieht dafür keine eigene Service-Methode vor | Ohne neue öffentliche Methode: Die Route kombiniert wie in #28 vorhandene Service-Methoden. `HallenService.hallen_anzeigen(None)` liefert die Hallen. `zeitfenster_anzeigen` wird einmal aufgerufen, weil die Zeitfenster für alle Hallen und Tage gleich sind (ADR-03; so auch im Docstring von `zeitfenster_anzeigen`). Ein Blockkommentar begründet das. Signaturen und Klassendiagramm bleiben unverändert. **Vom Projektverantwortlichen am 07.12.2026 unter Bedingungen akzeptiert**; die Prüfung der Bedingungen steht in Abschnitt 2a | TC-110, TC-111, TC-124 | akzeptiert, Bedingungen geprüft und erfüllt |
| R30-05 | Hinweis | `routes.py`, `buchung_service.py` | REQ-05.3: Es darf nicht erkennbar sein, ob eine fremde Buchungs-ID existiert | Fehlende und fremde Buchungen ergeben dieselbe Ausnahme (`BuchungNichtVerfuegbarError`), dieselbe Meldung (`MELDUNG_NICHT_VERFUEGBAR`), denselben Status (303) und dasselbe Ziel (`/buchungen`). Der Service lädt die Buchung vorher nicht | TC-10, TC-107, TC-116, TC-117 | umgesetzt |
| R30-06 | Niedrig | neue Testdateien, `buchung_service.py` | Ruff-Projektlauf: 5× W505 (Docstring-Zeilen 73–75 Zeichen). Erweiterter Lauf: 15× Halbgeviertstrich in Zeichenketten und Docstrings (RUF001/RUF002) sowie eine Zahl im Vergleich (PLR2004) | Docstrings gekürzt. Halbgeviertstrich wie in `test_zeitfenster_routen.py` als Konstante `BIS = "–"`; in Docstrings „bis“. Vergleich gegen die Zahl der Datenbankzeilen statt gegen `3` | Abschnitt 1 | behoben |
| R30-07 | Niedrig | `buchung_service.py`, `fehler.py`, `test_sqlite_repository.py`, `fehler.html` | Veraltete Kommentare: „Eigene Buchungen … folgen mit Issue #30“, „Routen übersetzen sie später …“, „TC-01 bis TC-10 … folgen später“; der Hinweis der Fehlerseite nannte nur die Zeitfensteransicht | Kommentare aktualisiert; die bestehenden Modulköpfe wurden nur um eine Zeile „Überarbeitet“ ergänzt, Urheberschaft und Daten bleiben erhalten. Die Fehlerseite nennt auch „Meine Buchungen“ | Diff | behoben |
| R30-08 | Hinweis | `routes.py`, Testdateien | Die Weiterleitung von Gästen zur Anmeldung wäre in drei Routen wörtlich wiederholt worden. Die Testhilfen (Anmelden, CSRF-Token) stehen in mehreren Testdateien | Kleine Hilfsfunktion `_zur_anmeldung`, auch in `buchen` genutzt; das Verhalten bleibt unverändert (Regression TC-87, AT-04 Schritt 10). Die Doppelung der Testhilfen ist im Modulkopf begründet (jede Testdatei bleibt eigenständig lesbar); ein gemeinsames `conftest.py` wäre ein Refactoring ohne Auftrag | TC-87, TC-113 | behoben bzw. begründet |
| R30-09 | Hinweis | `meine_buchungen.html` | Zweiter Durchgang: Ein Klick auf „Stornieren“ löscht ohne Rückfrage | Zunächst nicht ergänzt, weil nicht gefordert. **Am 07.12.2026 vom Projektverantwortlichen als Bedienbarkeitsverbesserung freigegeben** und umgesetzt (Abschnitt 2a): Rückfrage „Möchtest du diese Buchung wirklich stornieren?“ per `confirm()` vor dem Absenden | TC-129, AT-05 Schritte 6a und 6b, Proben M23, M24 | behoben |
| R30-10 | Hinweis | `buchung_service.py` | Zweiter Durchgang: Gilt die Datumsregel aus REQ-04.4 auch für Stornierungen? | Nein. REQ-05 legt keine Frist fest, und Entwurf §4 schließt eine erfundene Frist aus. `storniere` und `eigene_buchungen` befragen den Datumsgeber nicht. Die Übersicht zeigt alle eigenen Buchungen, auch vergangene | TC-109 (Datumsgeber würde einen Fehler auslösen) | umgesetzt |
| R30-11 | Hinweis | `test_buchungsverwaltung_routen.py` | Zweiter Durchgang: Weist TC-122 die Atomarität tatsächlich nach? | Probe M20 mit nicht atomarem Prüfen und Löschen (SELECT, 50 ms künstliche Wartezeit, DELETE nur nach ID) wird erkannt. Grenze: Ohne die künstliche Wartezeit wäre das Zeitfenster zwischen Prüfen und Löschen sehr klein; TC-122 belegt das Verhalten des atomaren `DELETE … WHERE id = ? AND nutzer_id = ?`, ist aber kein formaler Beweis | Abschnitt 4.2 | dokumentiert |

## 2a. Abschlusskorrekturen (dritter Durchgang, 07.12.2026)

Grundlage: Auftrag „Abschlusskorrekturen – Issue #30“ des Projektverantwortlichen mit den Entscheidungen zu R30-03 (Korrektur freigegeben), R30-04 (akzeptiert unter Bedingungen) und R30-09 (Rückfrage freigegeben).

**R30-03 – vorbestehender Fehler aus #28/#29.** Alle Routen mit IDs im Pfad wurden geprüft: `GET /hallen/<halle_id>/zeitfenster` (#28), `POST /hallen/<halle_id>/zeitfenster/<nummer>/buchen` (#29) und `POST /buchungen/<buchung_id>/stornieren` (#30, schon mit R30-02 abgesichert). Vor der Korrektur ergaben 2^63 und 10^30 in allen vier Varianten der beiden älteren Routen HTTP 500 (Flask-Testclient, CSRF-Token gültig); 2^63 - 1 wurde schon vorher korrekt als unbekannt behandelt. Korrektur: Ein gemeinsamer Pfadkonverter `ID_IM_PFAD = f"int(max={GROESSTE_ID})"` gilt für alle drei Routen; ein Blockkommentar begründet den Wert. Zu große IDs ergeben 404, bevor ein Service oder die Datenbank aufgerufen wird; die Antwort enthält keine technischen Details. Der Grenzwert 2^63 - 1 bleibt zulässig und wird wie jede unbekannte Halle bzw. ungültige Auswahl behandelt. Grenze: Die 404-Antwort ist die englische Standardseite von Werkzeug (R30-13).

**R30-04 – Prüfung der Bedingungen.** `_buchungszeilen` und `meine_buchungen` in `routes.py` wurden gegen die vier Bedingungen gelesen:

| Bedingung | Befund |
|---|---|
| Keine direkte SQL-Abhängigkeit | `routes.py` importiert weder `sqlite3` noch Repositorys oder `verbindung`; Daten kommen nur aus `BuchungService.eigene_buchungen`, `HallenService.hallen_anzeigen` und `HallenService.zeitfenster_anzeigen` |
| Keine fachliche Geschäftslogik in der Route | Die Route ordnet nur IDs Anzeigeobjekten zu (Halle, Zeitfenster). Welche Buchungen sichtbar sind, entscheidet der Service über die Nutzer-ID aus der Session; Eigentum, Datum und Belegung werden in der Route nicht geprüft |
| Keine Umgehung der Services | Die Route ruft nur öffentliche Service-Methoden über `_buchung_service()` und `_hallen_service()` auf |
| ADR-01 | Schichtung Route → Service → abstraktes Repository → SQLite unverändert; Ruff und TC-110, TC-111, TC-124 bestanden |

Alle Bedingungen sind erfüllt; damit ist R30-04 in der Fassung des Codes akzeptiert. Diese Prüfung ist ein KI-Review, keine menschliche Prüfung.

**R30-09 – Rückfrage.** Jedes Stornieren-Formular in `meine_buchungen.html` trägt `data-rueckfrage` mit dem vorgegebenen Wortlaut (Konstante `RUECKFRAGE_STORNIEREN` in `routes.py`) und `onsubmit="return confirm(this.dataset.rueckfrage)"`. Abbrechen verhindert das Absenden, sodass keine Anfrage an den Server geht. Bestätigen sendet die bisherige POST-Anfrage mit CSRF-Token. Keine neue Abhängigkeit, kein Framework, keine Änderung an Route oder Service. Die Rückfrage ist keine Sicherheitsgrenze: CSRF-Prüfung, Session-Nutzer-ID und Eigentümerprüfung bleiben unverändert wirksam (TC-114, TC-116, TC-119).

| ID | Grad | Datei | Befund und Auswirkung | Korrektur / Entscheidung | Nachweis | Status |
|---|---|---|---|---|---|---|
| R30-12 | Hinweis | `routes.py` (`RUECKFRAGE_STORNIEREN`) | Die vorgegebene Rückfrage duzt („Möchtest du …“), alle übrigen Texte der Anwendung siezen | Wortlaut unverändert wie vorgegeben übernommen; keine eigenmächtige Umformulierung. Vereinheitlichung der Anrede durch den Projektverantwortlichen zu entscheiden, etwa im späteren Gestaltungs-Issue | TC-129 prüft den vorgegebenen Wortlaut | **behoben in #75** (09.12.2026): Oberfläche durchgehend in Du-Form, siehe [Reviewprotokoll #75](reviewprotokoll-75.md) |
| R30-13 | Hinweis | `routes.py` | Zu große IDs ergeben die englische Standardseite „404 Not Found“ von Werkzeug ohne Navigation; das gilt wie bisher auch für nicht numerische IDs (TC-118). Keine technischen Details | Eine eigene deutsche 404-Seite ist Gestaltung und nicht beauftragt; Vorschlag für das spätere Gestaltungs-Issue | TC-125, TC-127 | **behoben in #75** (09.12.2026): eigene deutsche 404-Seite, siehe [Reviewprotokoll #75](reviewprotokoll-75.md) |
| R30-14 | Hinweis | `meine_buchungen.html` | Ohne JavaScript entfällt die Rückfrage, und das Formular wird direkt gesendet | Hingenommen, weil die Rückfrage nur vor Fehlklicks schützt; der Server prüft unabhängig davon. Inline-Handler, weil die Anwendung bisher kein JavaScript und keine Content-Security-Policy hat; bei einer späteren CSP wäre er in eine Skriptdatei zu verlagern | AT-05 Schritte 6a, 6b, 9 | dokumentiert; am 09.12.2026 vom Projektverantwortlichen als bekannte Einschränkung akzeptiert (siehe R75-07 in [reviewprotokoll-75.md](reviewprotokoll-75.md), Abschnitt 8) |

## 3. Dynamische Prüfung

### Lauf nach den Abschlusskorrekturen (07.12.2026)

`pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing -p no:cacheprovider` → **216 passed in 103,21 s**, 0 fehlgeschlagen (vorher 206; neu TC-125 mit 3, TC-126 mit 1, TC-127 mit 3, TC-128 mit 2 und TC-129 mit 1 Ausführung).

| Modul | Anweisungen | Zweige |
|---|---|---|
| `routes.py` | 155 / 155 | 24 / 24 |
| übrige Module | unverändert wie in der Tabelle unten | unverändert |
| **Gesamt** | **427 / 427 = 100 %** | **52 / 52 = 100 %** |

**Wirksamkeitsproben der Abschlusskorrekturen** (je kurz eingespielt, danach Original zurückgeschrieben): (M21) Konverter ohne Obergrenze, also der Stand vor R30-03 → TC-125 und TC-127 schlagen fehl (6 von 6 Ausführungen). (M22) Obergrenze um eins zu klein → TC-117, TC-126 und TC-128 schlagen fehl (4 von 7). (M23) `onsubmit` entfernt → TC-129. (M24) anderer Rückfragetext → TC-129. **Alle vier wurden erkannt.**

**Regression nach den Abschlusskorrekturen:** alle 206 bisherigen Testfälle bestanden; AT-04 im Browser erneut 13/13, NFR-02 weiterhin 3 Klicks; AT-05 13/13.

### Abschlusslauf vor dem Commit `b77feea` (07.12.2026)

`pytest -s --cov=hallenbuchung --cov-branch --cov-report=term-missing -p no:cacheprovider` → **206 passed in 94,34 s**, 0 fehlgeschlagen, Exitcode 0 (vorher 171; neu 10 Unit- und 25 Integrationsfälle).

| Modul | Anweisungen | Zweige |
|---|---|---|
| `__init__.py` | 34 / 34 | 4 / 4 |
| `routes.py` | 153 / 153 | 24 / 24 |
| `services/buchung_service.py` | 39 / 39 | 10 / 10 |
| `services/hallen_service.py` | 22 / 22 | 2 / 2 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 74 / 74 | 0 / 0 |
| **Gesamt** | **425 / 425 = 100 %** | **52 / 52 = 100 %** |

Ein früherer Gesamtlauf auf demselben Codestand (vor den Kommentarkorrekturen R30-07) ergab ebenfalls 206 passed (88,34 s), 425/425 und 52/52.

**Wirksamkeitsproben** (Testdateien zu #30 ohne TC-122, bei M20 nur TC-122): (M13) `storniere` meldet Erfolg trotz `False` → TC-10, TC-107, TC-116, TC-117 schlagen fehl. (M14) Route nimmt die Nutzer-ID aus dem Formular → TC-116. (M15) Repository löscht ohne Eigentümerprüfung → TC-114, TC-116, TC-117. (M16) Übersicht ohne Gastprüfung → TC-113. (M17) Pfadkonverter ohne Obergrenze → TC-118. (M18) Übersicht mit fremder Nutzer-ID → TC-110, TC-111, TC-112, TC-114, TC-116, TC-124. (M19) Menüpunkt fehlt → TC-123. (M20) nicht atomares Prüfen und Löschen → TC-122. **Alle acht Mutationen wurden erkannt.**

**Regression:** Alle 171 Testfälle aus #25 bis #29 bestehen unverändert. Der automatisierte Browserlauf AT-04 wurde nach der Menüänderung erneut ausgeführt: 13/13 wie erwartet, Klickpfad NFR-02 weiterhin 3 Klicks.

## 4. Qualitätsnachweise

### 4.1 AK-05.1 bis AK-05.3

| Kriterium | Automatisierte Nachweise | Browser (AT-05) |
|---|---|---|
| AK-05.1 – nur eigene Buchungen mit Halle, Datum und Zeitfenster | TC-106 (Service: keine, eine, mehrere), TC-110 (A und B mit je einer Buchung; gegenseitig nicht sichtbar), TC-111 (mehrere, sortiert), TC-112 (leer, Hinweis) | Schritte 3 bis 5 |
| AK-05.2 – Stornieren, aus der Übersicht und der Datenbank entfernt, Zeitfenster frei | TC-09, TC-109, TC-114 (Übersicht, Datenbank, Zeitfensteransicht „frei“, PRG), TC-115 (danach von B erneut buchbar), TC-129 (Rückfrage) | Schritte 6a (Abbrechen ändert nichts), 6b (Bestätigen) bis 8 |
| AK-05.3 – fremde Buchung: abgelehnt, unverändert, belegt, keine fremden Daten | TC-10, TC-116 (direkt und mit untergeschobener `nutzer_id`), TC-117, TC-118, TC-120 (GET), TC-113 (Gast), TC-119 (CSRF) | Schritte 9 bis 11 |

### 4.2 Gleichzeitige Stornierungen (TC-122)

Zwei Testclients mit eigenen Sessions desselben Nutzers; eine `threading.Barrier` gibt beide Stornierungen derselben Buchung gleichzeitig frei; je Wiederholung ein neuer Tag; 30 Wiederholungen je Lauf. Erwartet je Wiederholung: genau eine Bestätigung, genau ein neutraler Hinweis, kein Serverfehler, Buchung gelöscht.

| Lauf (Code dieses Prüfgegenstands) | Bestätigungen Client 1/2 | Versuchspaare |
|---|---|---|
| Einzellauf der Integrationsdatei mit `-s` | 1/29 | 30 |
| Gesamtlauf ohne Ausgabe der Verteilung (206 passed) | nicht ausgegeben, 30/30 bestanden | 30 |
| Abschlusslauf mit `-s` (206 passed) | 0/30 | 30 |
| nach den Abschlusskorrekturen, Einzellauf mit `-s` | 0/30 | 30 |
| **Summe** | – | **120** |

Alle 120 Versuchspaare ergaben genau eine erfolgreiche Stornierung. Die ungleiche Verteilung zeigt nur, welche Anfrage zuerst die Schreibsperre erhielt, und ist für das Urteil unerheblich. In den Läufen der Wirksamkeitsproben M13 bis M19 war TC-122 abgewählt; M20 ist ein Lauf mit absichtlich fehlerhaftem Code und zählt nicht mit.

### 4.3 NFR-01 bis NFR-06

| NFR | Betroffenheit durch #30 | Nachweis | Urteil |
|---|---|---|---|
| NFR-01 | Anzeige der freien Zeitfenster unverändert; nach dem Stornieren erscheint das Zeitfenster wieder frei | TC-85 im Abschlusslauf: Median 3,85 ms, Maximum 4,53 ms; nach den Abschlusskorrekturen Median 3,01 ms, Maximum 3,27 ms (Testclient, 1.000 Buchungen) | weiterhin erfüllt |
| NFR-02 | Buchungsablauf unverändert; der Menüpunkt kommt hinzu, ohne den Klickpfad zu verlängern. Die Rückfrage betrifft nur das Stornieren, für das NFR-02 keine Klickzahl vorgibt | AT-04-Regression vor und nach den Abschlusskorrekturen: 3 Klicks | weiterhin erfüllt |
| NFR-03 | Keine Änderung an Anmeldung und Hashes; die Übersicht zeigt keine Nutzerdaten außer der bisherigen E-Mail-Anzeige im Kopf | TC-36/TC-37, TC-45 bis TC-57 unverändert bestanden | weiterhin erfüllt |
| NFR-04 | UNIQUE-Regel und `speichere` unverändert. Nach dem Stornieren ist das Zeitfenster genau einmal neu buchbar | TC-93 im Abschlusslauf 5/25, TC-94 30/30; nach den Abschlusskorrekturen TC-93 3/27, TC-94 30/30, TC-122 0/30; TC-115 | weiterhin erfüllt |
| NFR-05 | BuchungService um zwei Methoden und einen Zweig erweitert; durch die Abschlusskorrekturen nicht geändert | Abschnitt 4.4 | erfüllt |
| NFR-06 | Uhrzeiten in der Übersicht kommen aus den Daten | TC-124 (vier Zeitfenster à 90 Minuten; Anzeige 20:30–22:00, nach dem Stornieren frei), ohne Code- oder Template-Änderung | nachgewiesen |

### 4.4 NFR-05 (QS-05) – Zweigüberdeckung BuchungService

`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch --cov-report=term-missing` → 61 passed; nur Unit-Tests mit Testattrappen. Nach den Abschlusskorrekturen erneut gemessen: 61 passed, 39/39 Anweisungen, 10/10 Zweige.

| Kennzahl | Wert |
|---|---|
| Mögliche Zweige | 10 (je zwei Ausgänge der fünf Entscheidungen: Datum vor heute, Halle vorhanden, Zeitfenster vorhanden, bereits belegt, eigene Buchung gelöscht) |
| Ausgeführte Zweige | 10 |
| Zweigüberdeckung | 10 / 10 = **100 %** (Ziel mindestens 80 %) |
| Anweisungen | 39 / 39 |

NFR-05 ist **erfüllt**. Bewertet wird die Zweigüberdeckung des BuchungService allein aus Unit-Tests, nicht die Gesamtüberdeckung.

### 4.5 Start der vollständigen Anwendung

Gestartet wie im README mit `flask.exe --app hallenbuchung run` (Port 5000), mit zufälligem `HALLENBUCHUNG_SECRET_KEY`, Systemdatum 07.12.2026 und isolierter Datenbank im Scratchpad (`HALLENBUCHUNG_DATENBANK`). Im Headless Chrome 158 wurde nacheinander aufgerufen:

- REQ-01: Anmeldung als demo1.
- REQ-02: 3 Hallen; Filter „Heide“ ergibt nur „Demo-Halle West“.
- REQ-03: fünf Zeitfenster mit Status am 07.12.2026.
- REQ-04: Buchung 19:00–20:00 mit Bestätigung.
- REQ-05: „Meine Buchungen“ mit dieser Buchung; nach dem Stornieren ist die Liste leer.

Alle fünf Anforderungen waren erreichbar. Die Screenshots stammen aus diesem Lauf und liegen außerhalb des Repositorys.

## 5. Bewertung der Prüfpunkte A–J

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf · **Skript** = skriptgestützte Analyse (siehe Kopf).

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung).

| Punkt | Urteil | Nachweis / Begründung (neue und geänderte Dateien von #30) | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | `eigene_buchungen` delegiert, `storniere` mit einer Entscheidung; Routen `meine_buchungen` und `stornieren` mit je einer frühen Rückgabe; Anzeigezeilen in `_buchungszeilen` gebündelt | KI | ausstehend |
| A2 | erfüllt | Höchstens eine Verschachtelungsebene; `try`/`except`/`else` wie in `buchen` | KI | ausstehend |
| A3 | erfüllt | `MELDUNG_*`, `GROESSTE_ID`/`ID_IM_PFAD` (vorher `GROESSTE_BUCHUNGS_ID`) und `RUECKFRAGE_STORNIEREN` mit Begründung; Tests mit `GROESSTE_ID`, `WIEDERHOLUNGEN`, `BIS`, `FENSTER_*`; PLR2004 behoben (R30-06) | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Neue Testmodule und Template mit vollständigem Kopf; bestehende Köpfe (`buchung_service.py`, `routes.py`, `fehler.py`, `base.html`, `fehler.html`, `test_sqlite_repository.py`) nur um „Überarbeitet“ ergänzt; bei den Abschlusskorrekturen ebenso `test_zeitfenster_routen.py`, `test_buchung_routen.py` und die Vorlage | KI | ausstehend |
| B2 | erfüllt | Google-Docstrings für beide Service-Methoden, beide Routen, Hilfsfunktionen und Testattrappen; erweiterter Ruff-Lauf (`D`) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `storniere`: Nebenwirkung, keine Frist, `Raises` für `BuchungNichtVerfuegbarError` und `sqlite3.Error`; `eigene_buchungen`: Vorbedingung Session; Routen: Weiterleitungsziele und Nebenwirkung | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: warum nicht vorher geladen wird (Atomarität, Entwurf §4) und warum fehlend und fremd gleich sind; Obergrenze aller Pfad-IDs (R30-03); Rückfrage keine Sicherheitsgrenze (R30-09); ein Aufruf von `zeitfenster_anzeigen` (ADR-03); neutrale Meldung | KI | ausstehend |
| B5 | erfüllt | Ein Inline-Kommentar (PRG in `stornieren`); Jinja-Kommentar zu UC-06 3a | KI | ausstehend |
| B6 | erfüllt | Veraltete Kommentare im zweiten Durchgang korrigiert (R30-07) | KI | ausstehend |
| C1 | erfüllt | Ruff E501/W505 0 Meldungen; Templates höchstens 79 Zeichen je Zeile | Werkzeug, Skript | ausstehend |
| C2 | erfüllt | Namenskonventionen; Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Fachbezeichner wie im Entwurf (`eigene_buchungen`, `storniere`, `loesche_eigene`, `BuchungNichtVerfuegbarError`); Route `stornieren` wie im Aktivitätsdiagramm | KI | ausstehend |
| C4 | erfüllt | Typangaben an allen öffentlichen Schnittstellen; Ruff `ANN` 0 Meldungen | KI, Werkzeug | ausstehend |
| D1 | erfüllt | `_zur_anmeldung` statt dreifacher Wiederholung (R30-08); Eigentümerprüfung nur im Repository | KI | ausstehend |
| D2 | erfüllt | Route: Anmeldung, Pfadform, Meldungen, Weiterleitung, Anzeigezeilen; Service: fachliche Entscheidung; Repository: atomares Löschen | KI | ausstehend |
| D3 | erfüllt | Vorlage erhält nur `zeilen` mit Fachobjekten; keine Spaltennamen außerhalb des Repositorys | KI | ausstehend |
| E1 | erfüllt | `BuchungNichtVerfuegbarError` als Hinweis; `sqlite3.Error` getrennt als allgemeine Fehlerseite (TC-108, TC-121) | KI, Werkzeug | ausstehend |
| E2 | erfüllt | Nur die fachliche Ausnahme wird abgefangen; technische Fehler erreichen unverändert die Fehlerbehandlung (TC-108: dieselbe Ausnahme) | KI, Werkzeug | ausstehend |
| E3 | erfüllt | Datenzugriff nur über das vorhandene `verbindung()` mit Commit/Rollback und `close()` | KI | ausstehend |
| E4 | erfüllt | Keine Bestätigung bei technischem Fehler oder fremder Buchung (TC-116, TC-121) | KI, Werkzeug | ausstehend |
| F1 | erfüllt | Kein SQL in Service und Route; jede ID als `int` aus dem Pfad mit Obergrenze (R30-02, R30-03; TC-118, TC-125 bis TC-128); Parameterbindung im vorhandenen Repository | KI | ausstehend |
| F2 | nicht betroffen | Verbindungsaufbau unverändert | KI | ausstehend |
| F3 | erfüllt | UNIQUE-Regel unverändert; nach dem Stornieren genau eine neue Buchung möglich (TC-115) | KI, Werkzeug | ausstehend |
| F4 | nicht betroffen | CHECK-Regeln unverändert | KI | ausstehend |
| F5 | erfüllt | Nur fiktive Demo-Konten in Tests, AT-05 und Vorführung | KI | ausstehend |
| F6 | erfüllt | Eigentümerprüfung und Löschen in einer Anweisung (`loesche_eigene`); Nutzer-ID nur aus der Session (TC-116, M14, M15); gleichzeitige Stornierungen genau einmal erfolgreich (TC-122, M20) | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Route → BuchungService/HallenService → abstrakte Repositorys → SQLite | KI | ausstehend |
| G2 | erfüllt | `eigene_buchungen(nutzer_id) -> list[Buchung]` und `storniere(buchung_id, nutzer_id) -> None` wie im Klassendiagramm; Ablauf wie im Aktivitätsdiagramm §4 (Anmeldung, `storniere`, atomares Löschen, drei Ausgänge) | KI | ausstehend |
| G3 | erfüllt | Uhrzeiten nur aus den Daten (TC-124) | KI, Werkzeug | ausstehend |
| G4 | erfüllt | R30-04 im Entwurf und hier dokumentiert; vom Projektverantwortlichen unter Bedingungen akzeptiert, Bedingungen in Abschnitt 2a geprüft | KI | ausstehend |
| H1 | erfüllt | `ruff check --no-cache .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-09, TC-10, TC-106 bis TC-129 mit Bezug und Orakel aus REQ-05, AK-05.1 bis AK-05.3, UC-05, UC-06, NFR-06 und dem Entwurf | KI | ausstehend |
| I2 | erfüllt | 206/206, nach den Abschlusskorrekturen 216/216; Anweisungen und Zweige je Modul; BuchungService getrennt (Abschnitte 3 und 4.4) | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztest, Entwurf, README-Dateien, CHANGELOG und KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Stornieren nur per POST mit CSRF-Token (TC-119: 400 ohne oder mit falschem Token); GET → 405 (TC-120); die Rückfrage (R30-09) ändert daran nichts und ist keine Sicherheitsgrenze | KI, Werkzeug | ausstehend |
| J2 | erfüllt | Nutzer-ID nur aus der geprüften Session; Gäste werden abgewiesen (TC-113, AT-05 Schritt 11) | KI, Werkzeug | ausstehend |
| J3 | erfüllt | Keine neuen Geheimnisse; Testschlüssel nur in Testdateien, in AT-05 und Vorführung zufällig erzeugt | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Autoescaping aktiv; keine internen Fehlerdetails (TC-121; bei zu großen IDs TC-125, TC-127); keine fremden Buchungsdaten in Antworten (TC-110, TC-116, TC-120) | KI, Werkzeug | ausstehend |
| J6 | erfüllt | Weiterleitungsziele nur über `url_for` ohne frei übergebene Ziele | KI | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: Alle betroffenen Punkte erfüllt; F2, F4 und J4 sind von #30 nicht betroffen. Menschlich geprüft: ausstehend.

## 6. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-05 im Browser einschließlich Rückfrage ([akzeptanztests.md](akzeptanztests.md)); der automatisierte Browserlauf (13/13) ersetzt sie nicht.
4. ~~Abstimmung zu R30-04~~ – akzeptiert unter Bedingungen, Bedingungen geprüft (Abschnitt 2a).
5. ~~R30-03~~ – behoben nach Freigabe (Abschnitt 2a).
6. ~~R30-09~~ – Rückfrage umgesetzt (Abschnitt 2a).
7. R30-12: Anrede der Rückfrage („du“) gegenüber „Sie“ in der übrigen Anwendung; Entscheidung des Projektverantwortlichen. Nachtrag 09.12.2026: in #75 behoben.
8. R30-13: eigene deutsche 404-Seite als Vorschlag für das spätere Gestaltungs-Issue. Nachtrag 09.12.2026: in #75 behoben.
9. GitHub-Actions-Lauf nach dem Push.
10. Offene menschliche Prüfungen aus #25 bis #29 bleiben unverändert offen.
