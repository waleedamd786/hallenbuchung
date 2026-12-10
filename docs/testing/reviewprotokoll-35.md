# Reviewprotokoll – Integrationstests abschließend prüfen und vervollständigen (Issue #35)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus) hat am 10.12.2026 alle Integrationstestdateien und den geprüften Anwendungscode (`__init__.py`, `routes.py`, `repositories/datenbank.py`, `repositories/sqlite_repository.py`, `schema.sql`) gelesen. Grundlage waren die [Review-Checkliste](review-checkliste.md) (Abschnitte A–J, soweit für Tests anwendbar), die Anforderungen, der Entwurf und [testfaelle.md](testfaelle.md).
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), getrennter Integrationstestlauf mit Anweisungs- und Zweigüberdeckung, NFR-bezogener Teillauf, NFR-05-Messung, vollständiger Regressionslauf sowie eine **bewusst begrenzte** Mutationsprobe (Abschnitt 4). Alle Läufe hat Claude Code ausgeführt.
> - **Noch ausstehend:** menschliche Prüfung der Integrationstests und dieses Protokolls sowie eine persönliche Testausführung. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus. Die offenen menschlichen Prüfungen früherer Issues bleiben offen.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Integrationstests in `tests/integration/` auf Branch `integrationstests-35` (Basis `a3a7cf1`, Merge von PR #77) |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #35 vom 10.12.2026 sowie die Anweisung „Beschleunigung und Abschluss von Issue #35“ (Mutationsprobe begrenzen, jede QS-Prüfung einmal) |
| Issue-Text | Nicht abrufbar (privates Repository, kein `gh`). Grundlage ist der Arbeitsauftrag. Am 10.12.2026 hat der Projektverantwortliche den Originaltext per GitHub-Screenshot bestätigt: „Zusammenspiel von Datenbank, Repositories und Web-Anwendung testen. Gleichzeitige Buchungen prüfen.“ Abgleich in Abschnitt 6a (R35-08) |
| Grundlage | REQ-01 bis REQ-05, AK aus [04-1](../requirements/04-1-epics-user-stories.md), NFR-01 bis NFR-06 ([05](../requirements/05-nfr.md)), [Entwurf](../design/entwurf.md) §2 bis §5, ADR-01 bis ADR-03, Checkliste J (Web, Session, Formulare), Vorgehen in [testfaelle.md](testfaelle.md) Abschnitt 1, CLAUDE.md |
| Geändert | `tests/integration/test_sqlite_repository.py` (TC-205, TC-206; Abschlusskorrektur: TC-209), `tests/integration/test_anmeldung_routen.py` (TC-207, TC-208) |
| Unverändert | gesamter Anwendungscode, alle übrigen Tests, Linter- und pytest-Konfiguration, Abhängigkeiten |
| Abgrenzung | Kein Vorgriff auf #36 (Akzeptanztests), #37 (Gesamtüberdeckung), #38 (Testbericht, Testkonzept, R34-07) und #39 (Release) |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Bestand der Integrationstests

Integrationstests prüfen das Zusammenspiel der Schichten mit einer echten, isolierten SQLite-Datenbank unter `tmp_path` und dem Flask-Testclient mit aktivem CSRF-Schutz. Alle zehn Dateien legen ihre Datenbank unter `tmp_path` an; keine Datei greift auf `instance/` oder eine lokale Datenbank zu (per Suche geprüft). Unit-Tests (`tests/unit/`) und Akzeptanztests (AT-01 bis AT-08, Browser) gehören nicht dazu.

| Datei | Funktionen | Ausführungen | Testfälle |
|---|---|---|---|
| `test_anmeldung_routen.py` | 9 (bisher 7) | 12 (bisher 10) | TC-51 bis TC-57, **TC-207, TC-208 (neu)** |
| `test_buchung_routen.py` | 19 | 31 | TC-22, TC-86 bis TC-98, TC-102 bis TC-104, TC-127, TC-128 |
| `test_buchungsverwaltung_routen.py` | 16 | 26 | TC-110 bis TC-124, TC-129 |
| `test_demo_hallen_entfernt.py` | 14 | 20 | TC-186 bis TC-193, TC-198 bis TC-203 |
| `test_hallen_routen.py` | 6 | 9 | TC-62 bis TC-67 |
| `test_plz_suche_routen.py` | 18 | 27 | TC-154 bis TC-171 |
| `test_reale_hallen.py` | 16 | 24 | TC-130 bis TC-145 |
| `test_sqlite_repository.py` | 27 (bisher 24) | 59 (bisher 55) | TC-20, TC-21, TC-23 bis TC-44, **TC-205, TC-206, TC-209 (neu)** |
| `test_webdesign.py` | 14 | 19 | TC-172 bis TC-185 |
| `test_zeitfenster_routen.py` | 15 | 24 | TC-73 bis TC-85, TC-125, TC-126 |
| **Summe** | **154** (bisher 149) | **251** (bisher 245) | |

Hilfsmodul `demo_hallen.py` (`fuege_demo_hallen_ein`, `fuege_testhallen_ein`) ohne eigene Tests.

## 2. Vollständigkeit je Bereich

| Bereich | Geprüfte Schnittstellen und Regeln | Integrationstests | Bewertung |
|---|---|---|---|
| Datenbank: Initialisierung und Aktualisierung | neue Datenbank mit Startdaten; erneute Initialisierung erhält Buchungen; alte Datenbank bekommt neue Spalten; Bereinigung der Demo-Hallen nur ohne Buchungen | TC-20, TC-21, TC-43, TC-136, TC-186 bis TC-193 | vollständig |
| Datenbank: Regeln (`schema.sql`) | UNIQUE (halle_id, datum, zeitfenster_nummer); Fremdschlüssel; Datum; Zeitformat; PLZ; Adresse; UNIQUE (name, stadt) | TC-23 bis TC-35, TC-44, TC-131 bis TC-135 | **Lücke:** UNIQUE `email` und CHECK `nummer > 0` ungeprüft (I38, I39), geschlossen mit TC-206 (R35-02) |
| Datenbank: atomare Schreibvorgänge | ein Schreibvorgang je Transaktion; gleichzeitige Schreibvorgänge; Zurückrollen bei Fehler | TC-23, TC-93, TC-94, TC-122 | **Lücke:** Zurückrollen ungeprüft (I37), geschlossen mit TC-205 (R35-01) |
| Repositorys | Nutzer, Hallen (Stadt, PLZ), Zeitfenster, Buchungen (anlegen, Belegung, eigene Liste, löschen nur mit Eigentümer) | TC-24 bis TC-44, TC-154 bis TC-157 | vollständig; Reihenfolge der Zeitfenster bei nicht chronologischen Nummern mit TC-209 ergänzt (R35-05) |
| Anmeldung und Sicherheit | Formular, gültige und ungültige Anmeldung, neutrale Meldung, CSRF, Methoden, Abmelden, unbekannte Session-ID, SECRET_KEY vor der Datenbank, Session-Cookie, Session nach der Anmeldung | TC-51 bis TC-57, TC-102 | **Lücken:** SameSite (I12) und Altdaten der Gast-Session (I17) ungeprüft, geschlossen mit TC-207 und TC-208 (R35-03, R35-04) |
| Berechtigung und manipulierte Anfragen | Gast darf nicht buchen und nicht stornieren; Nutzer-ID aus dem Formular wird ignoriert; fremde Buchungen; zu große Pfad-IDs; ungültige Daten und Nummern | TC-22, TC-87, TC-90, TC-113, TC-116, TC-125 bis TC-128 | vollständig |
| Hallenübersicht, Stadtfilter, PLZ | Übersicht, Filter, PLZ-Suche, Kombination, Zurücksetzen | TC-62 bis TC-67, TC-137 bis TC-140, TC-154 bis TC-171 | vollständig |
| Zeitfenster und Belegung | fünf Zeitfenster aus den Daten, Status, Datumslinks, Belegung nur für Halle und Tag, NFR-06 | TC-73 bis TC-85, TC-141 | vollständig |
| Buchen (REQ-04, REQ-04.4) | freies Zeitfenster, belegt, Doppelbuchung, Gleichzeitigkeit, vergangener Tag, Zeitzone | TC-22, TC-86 bis TC-98, TC-102 bis TC-104 | vollständig |
| Eigene Buchungen und Stornieren | nur eigene sichtbar und stornierbar, Sortierung, Rückfrage, gleichzeitiges Stornieren | TC-110 bis TC-124, TC-129 | vollständig |
| Ehemalige Demo-Hallen | nicht in der Übersicht, nicht buchbar, Altbuchungen lesbar und stornierbar, Hinweis | TC-186 bis TC-193, TC-198 bis TC-203 | vollständig |
| Web und Fehlerbehandlung | Statuscodes, 404-Seite, Hinweis, Stylesheet, lokale Grafiken (SVG), Formularsicherheit, Du-Ansprache, Barrierearmut-Grundlagen | TC-172 bis TC-185 | vollständig; Wirksamkeit nicht per Mutation geprüft (R35-06) |

## 3. Geprüfte Testverfahren

| Verfahren | Befund |
|---|---|
| Äquivalenzklassen, je negativem Fall eine ungültige Klasse | parametrisierte Fälle mit sprechenden IDs (z. B. TC-27, TC-54, TC-87, TC-131, TC-206) |
| Grenzwerte | Zeitfensternummer 0 (neu, TC-206); erste und letzte Nummer; gestern und heute; PLZ 00000 und 99999; maximale Pfad-ID |
| Positiv- und Negativfälle | in jedem Bereich vorhanden |
| Zustandsprüfung nach Ablehnung | Datenbankzustand nach abgelehnten Anfragen unverändert (z. B. TC-90, TC-116, TC-205, TC-206) |
| Gleichzeitigkeit | echte parallele Anfragen gegen dieselbe Datei (TC-23, TC-93, TC-94, TC-122) |
| Isolation | jede Datei mit eigener Datenbank unter `tmp_path`; festes Anwendungsdatum über `HEUTE` |
| Testorakel | aus Anforderungen, AK, Entwurf und Entscheidungen, im Docstring je Test als „Erwartet“ genannt |
| Wirksamkeit (Mutationsprobe) | 21 Eingriffe gegen alle Integrationstests, 3 gezielte Eingriffe gegen `test_sqlite_repository.py`; weitere 15 geplante Eingriffe abgebrochen (Abschnitt 4) |

## 4. Werkzeugläufe (Claude Code, 10.12.2026)

Jede Prüfung wurde einmal ausgeführt; wiederholt wurde nur Ruff nach der Korrektur eines Befunds.

| Lauf | Ergebnis |
|---|---|
| Ruff, Projektkonfiguration | erster Lauf nach den neuen Tests: ISC004 (implizite Zeichenkettenverkettung in der Parameterliste von TC-206); korrigiert; danach 0 Meldungen |
| Ruff, erweitert (`--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL`, Google-Konvention, 79/72 Zeichen) | 0 Meldungen |
| Integrationstests getrennt (`pytest tests/integration --cov=hallenbuchung --cov-branch`) | **250 passed**; 485/485 Anweisungen, **65/66 Zweige**. Der fehlende Zweig ist die leere E-Mail in `anmeldung_service.py`, abgedeckt durch Unit-Test TC-47 (R35-07) |
| NFR-bezogener Teillauf (TC-85, TC-145, TC-171; TC-93, TC-94, TC-122; TC-44, TC-84, TC-95, TC-124; TC-36, TC-53) | 14 passed in 28,19 s; langsamste Tests TC-122 (11,34 s), TC-93 (4,99 s), TC-94 (3,98 s) |
| NFR-05 getrennt (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`) | 110 passed; 40/40 Anweisungen, **10/10 Zweige = 100 %** (gefordert ≥ 80 %) |
| Vollständiger Regressionslauf (`pytest --cov=hallenbuchung --cov-branch`) | **360 passed** (bisher 355); 485/485 Anweisungen, 66/66 Zweige = 100 % |
| Unabhängigkeit und Wiederholbarkeit | **nicht gesondert ausgeführt** (Anweisung: jede Prüfung einmal). Grundlage der Bewertung: Jede Datei nutzt eine eigene Datenbank unter `tmp_path`; der getrennte Lauf und der Regressionslauf haben die Integrationstests in unterschiedlicher Zusammensetzung ausgeführt |

**Mutationsprobe** (jeder Eingriff in einer eigenen Kopie von `src`, `tests` und `pyproject.toml` im Scratchpad; der Arbeitsbaum wurde nie verändert; Kopien danach gelöscht; `git status` zeigt nur die beabsichtigten Änderungen):

| Nr. | Eingriff | Geprüft gegen | Ergebnis |
|---|---|---|---|
| I01 | Fremdschlüssel nicht aktiviert | alle Integrationstests | erkannt (TC-26, TC-44 u. a.) |
| I02 | UNIQUE-Konflikt nicht als „belegt“ gemeldet | alle | erkannt (TC-23 u. a.) |
| I03 | jede Integritätsverletzung als „belegt“ | alle | erkannt (TC-26, TC-44 u. a.) |
| I04 | Löschen ohne Eigentümerbedingung | alle | erkannt (TC-41, TC-116) |
| I05 | eigene Buchungen ohne Nutzerfilter | alle | erkannt (TC-82, TC-110 u. a.) |
| I06 | PLZ-Filter im Repository ignoriert | alle | erkannt (TC-154, TC-155 u. a.) |
| I07 | Belegung ohne Datum | alle | erkannt (TC-77, TC-85 u. a.) |
| I08 | Zeitfenster nur nach Nummer statt nach Beginn sortiert | alle | **nicht erkannt**; TC-209 ergänzt (R35-05), Mutation nicht wiederholt |
| I09 | eigene Buchungen absteigend sortiert | alle | erkannt (TC-111 u. a.) |
| I10 | alte Datenbank ohne neue Spalten | alle | erkannt (TC-136) |
| I11 | Demo-Bereinigung ohne Buchungsbedingung | alle | erkannt (TC-43, TC-136 u. a.) |
| I12 | Session-Cookie ohne SameSite | alle | **nicht erkannt**; TC-207 ergänzt (R35-03) |
| I13 | kein CSRF-Schutz | alle | erkannt (TC-129 u. a.) |
| I14 | Start ohne SECRET_KEY | alle | erkannt (TC-57) |
| I15 | Datenbank vor der Schlüsselprüfung | alle | erkannt (TC-102 u. a.) |
| I16 | unbekannte Session-ID bleibt | alle | erkannt (TC-56) |
| I17 | Gast-Session bei der Anmeldung übernommen | alle | **nicht erkannt**; TC-208 ergänzt (R35-04) |
| I18 | Abmelden entfernt nur die Nutzer-ID | alle | erkannt (TC-55) |
| I19 | Nutzer-ID aus dem Formular | alle | erkannt (TC-90) |
| I20 | Buchen ohne Anmeldung | alle | erkannt (TC-87) |
| I21 | Stornieren ohne Anmeldung | alle | erkannt (TC-113) |
| I22 bis I36 | Meldung zum vergangenen Tag, Statuscodes bei ungültiger PLZ und ungültigem Datum, 404- und 500-Handler, 303-Weiterleitungen, `next`-Parameter, maximale Pfad-ID, kanonisches Datum, Kennzahl, Datumslinks, Escaping, CSRF-Token in Formularen | – | **abgebrochen bzw. nicht ausgeführt** auf Anweisung des Projektverantwortlichen (Laufzeit); keine Aussage zur Wirksamkeit (R35-06) |
| I37 | Transaktion auch bei Fehler bestätigt (`commit` statt Zurückrollen) | nur `test_sqlite_repository.py` | vor TC-205 **nicht erkannt**; danach erkannt (TC-205) |
| I38 | UNIQUE auf `nutzer.email` entfernt | nur `test_sqlite_repository.py` | vor TC-206 **nicht erkannt**; danach erkannt (TC-206, `e-mail-doppelt`) |
| I39 | CHECK `nummer > 0` entfernt | nur `test_sqlite_repository.py` | vor TC-206 **nicht erkannt**; danach erkannt (TC-206, `zeitfensternummer-null`) |

In der Spalte „Ergebnis“ stehen nur Tests, die im gesicherten, je Zeile gekürzten Laufprotokoll als fehlgeschlagen erscheinen; „u. a.“ kennzeichnet weitere, dort nicht aufgeführte Fehlschläge.

Ergebnis: Von I01 bis I21 wurden 18 erkannt, 3 nicht (I08, I12, I17). I37 bis I39 waren die höchstens drei zusätzlichen, gezielten Prüfungen; alle drei wurden nach der Ergänzung erkannt. **I12 und I17 wurden nach dem Ergänzen von TC-207 und TC-208 nicht erneut als Mutation ausgeführt** (Begrenzung auf drei Prüfungen); die beiden Tests prüfen die betroffenen Eigenschaften direkt und bestehen auf dem unveränderten Code.

**Abschlusskorrekturen (Claude Code, 10.12.2026):** TC-209 gezielt: 1 passed. Ruff (Projektkonfiguration und erweitert): 0 Meldungen. Vollständiger Lauf (`pytest --cov=hallenbuchung --cov-branch`): **361 passed**; 485/485 Anweisungen, 66/66 Zweige = 100 %; `buchung_service.py` 40/40 und 10/10. Keine weiteren Mutationstests.

## 5. Checkliste A–J für die Integrationstests (KI-Review) mit Spalte für die menschliche Prüfung

| Punkt | Ergebnis KI-Review (Claude Code) | Nachweis | Menschliche Prüfung |
|---|---|---|---|
| A Verständlichkeit | Testnamen nennen TC-ID und Ziel; Anordnung Vorbereitung, Aufruf, Prüfung; sprechende Parameter-IDs | Lesen aller Dateien | ausstehend |
| B Kommentare, Docstrings | Modul-Docstrings mit Überarbeitungsvermerk zu #35; jeder neue Test mit TC-ID, Bezug und „Erwartet“ | Lesen, Ruff `D` | ausstehend |
| C Coding-Standard | PEP 8, Typangaben, 79/72 Zeichen | Ruff erweitert 0 Meldungen | ausstehend |
| D Code Smells | kurze, kohäsive Tests; Hilfsfunktionen je Datei (`_anmelden`, `_session`) wiederverwendet | Lesen | ausstehend |
| E Fehlerbehandlung, Ressourcen | `pytest.raises` mit konkreter Ausnahme und Meldung; Verbindungen über den Kontextmanager `verbindung` | Lesen | ausstehend |
| F Datenintegrität | Zustand nach Fehlern und Ablehnungen geprüft (TC-205, TC-206); Gleichzeitigkeit (TC-23, TC-93, TC-94, TC-122) | Lesen, Läufe | ausstehend |
| G Entwurfstreue | SQL nur in Repository-Tests; Routentests über den Flask-Testclient | Lesen | ausstehend |
| H Ruff | beide Läufe ohne Befunde nach Korrektur von ISC004 | Ruff | ausstehend |
| I Tests, Traceability | TC-205 bis TC-208 in [testfaelle.md](testfaelle.md) und [traceability.md](../traceability.md) eingetragen | Lesen | ausstehend |
| J Web, Session | CSRF, Session nur mit Nutzer-ID, Leeren bei An- und Abmeldung, SECRET_KEY, Cookie-Attribute, keine offenen Weiterleitungen geprüft | TC-52 bis TC-57, TC-207, TC-208 | ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Korrektur | Nachweis | Status |
|---|---|---|---|---|---|---|
| R35-01 | Mittel | `datenbank.py` `verbindung`, Tests | Das Zurückrollen einer Transaktion bei einem Fehler (atomare Schreibvorgänge, ADR-02, Entwurf §3) war ungetestet; ein `commit` trotz Fehler blieb unbemerkt (I37) | **TC-205 ergänzt:** Schreibvorgang, danach Fehler im selben Kontext; die Buchung darf nicht gespeichert sein | I37 erkannt | behoben |
| R35-02 | Niedrig | `schema.sql`, Tests | UNIQUE `nutzer.email` und CHECK `zeitfenster.nummer > 0` waren ungetestet (I38, I39) | **TC-206 ergänzt** (zwei ungültige Klassen, Grenzwert 0); Zustand danach unverändert | I38, I39 erkannt | behoben |
| R35-03 | Mittel | `__init__.py`, Tests | `SESSION_COOKIE_SAMESITE="Lax"` war ungetestet (I12) | **TC-207 ergänzt:** Session-Cookie nach der Anmeldung mit `HttpOnly` und `SameSite=Lax` | Test besteht; Mutation nicht wiederholt | behoben; Mutationsnachweis offen |
| R35-04 | Mittel | `routes.py` Anmeldung, Tests | Das Leeren der Gast-Session vor dem Setzen der Nutzer-ID (Checkliste J2) war ungetestet (I17) | **TC-208 ergänzt:** Gasteintrag fehlt nach der Anmeldung | Test besteht; Mutation nicht wiederholt | behoben; Mutationsnachweis offen |
| R35-05 | Hinweis | `SqliteZeitfensterRepository.liste` | Die zugesicherte zeitliche Reihenfolge ist nur mit Startdaten geprüft, deren Nummern chronologisch sind; eine Sortierung nur nach Nummer bleibt unbemerkt (I08) | Auf Anweisung des Projektverantwortlichen (Abschlusskorrekturen, 10.12.2026) **TC-209 ergänzt:** isolierte Testdatenbank mit Nummern 1, 3, 2 für 20:00, 18:00, 17:00 Uhr; erwartet Reihenfolge 2, 3, 1. Der Test besteht auf dem unveränderten Code (`ORDER BY beginn, nummer`); kein Fehler im Anwendungscode. Eine Sortierung nur nach Nummer ergäbe 1, 2, 3; I08 wurde nicht erneut als Mutation ausgeführt (Anweisung: keine weiteren Mutationstests) | TC-209 | behoben |
| R35-06 | Hinweis | Mutationsprobe | I22 bis I36 (Fehlerbehandlung, Weiterleitungen, Escaping, CSRF-Token in Formularen u. a.) wurden auf Anweisung abgebrochen bzw. nicht ausgeführt | Keine Aussage zur Wirksamkeit dieser Tests; die Tests selbst bestehen | Abschnitt 4 | akzeptiert (Entscheidung des Projektverantwortlichen vom 10.12.2026) |
| R35-07 | Hinweis | Überdeckung | Integrationstests allein: 65/66 Zweige; fehlt die leere E-Mail in `anmeldung_service.py` | Keine Lücke: fachliche Regel des Service, durch Unit-Test TC-47 abgedeckt; Gesamtlauf 66/66 | Abschnitt 4 | akzeptiert (Entscheidung des Projektverantwortlichen vom 10.12.2026) |
| R35-08 | Hinweis | Dokumentation | Der Text von Issue #35 war nicht abrufbar | Entscheidung des Projektverantwortlichen vom 10.12.2026: Der Abgleich erfolgt anhand der von ihm bereitgestellten Beschreibung. Originaltext am 10.12.2026 per Screenshot bestätigt; Abgleich in Abschnitt 6a: alle Bestandteile durch vorhandene Integrationstests nachgewiesen | Abschnitt 6a | erledigt (KI-Abgleich; menschliche Prüfung ausstehend) |

Es gibt keine Befunde im Anwendungscode; dieser wurde nicht geändert. Alle vier Lücken lagen in den Tests.

## 6a. Abgleich mit der ursprünglichen Aufgabenstellung von Issue #35

Originaltext laut GitHub-Screenshot, bestätigt vom Projektverantwortlichen am 10.12.2026: „Zusammenspiel von Datenbank, Repositories und Web-Anwendung testen. Gleichzeitige Buchungen prüfen.“

| Bestandteil der Aufgabe | Nachweis in den Integrationstests | Ergebnis |
|---|---|---|
| Datenbank | Echte SQLite-Datei je Test unter `tmp_path`, erzeugt mit `initialisiere_datenbank` und `schema.sql`: Initialisierung und Aktualisierung (TC-20, TC-21, TC-43, TC-136, TC-186 bis TC-193), Datenbankregeln wie UNIQUE, Fremdschlüssel, CHECK (TC-23 bis TC-35, TC-131 bis TC-135, TC-206), atomare Schreibvorgänge (TC-205) | erfüllt |
| Repositories | Alle vier SQLite-Repositorys gegen die echte Datenbank: Nutzer (TC-36 bis TC-38), Hallen mit Stadt und PLZ (TC-29, TC-30, TC-154 bis TC-157), Zeitfenster einschließlich zeitlicher Reihenfolge und NFR-06 (TC-34, TC-44, TC-209), Buchungen mit Belegung, eigener Liste und Löschen nur mit Eigentümer (TC-39 bis TC-42) | erfüllt |
| Web-Anwendung | `create_app` mit Flask-Testclient und aktivem CSRF-Schutz über Routen, Services, Repositorys und Datenbank: Anmeldung und Session (TC-51 bis TC-57, TC-207, TC-208), Übersicht und Filter (TC-62 bis TC-67, TC-158 bis TC-171), Zeitfenster (TC-73 bis TC-85), Buchen (TC-22, TC-86 bis TC-98, TC-102 bis TC-104), Stornieren (TC-110 bis TC-124, TC-129), Pfad-IDs (TC-125 bis TC-128), reale Hallen (TC-130 bis TC-145), Webdesign und 404 (TC-172 bis TC-185), ehemalige Demo-Hallen (TC-198 bis TC-203) | erfüllt |
| Zusammenspiel | Prüfung des gespeicherten Zustands nach Webanfragen, z. B. Buchung über HTTP und Datensatz in der Datenbank (TC-22), zweite Buchung desselben Zeitfensters abgelehnt (TC-86), manipulierte Nutzer-ID ohne Wirkung (TC-90), fremde Buchung bleibt erhalten (TC-116), Anzeige verändert keine Buchung (TC-82) | erfüllt |
| Gleichzeitige Buchungen | **TC-93:** zwei angemeldete Testclients senden per `threading.Barrier` gleichzeitig `POST` für dasselbe freie Zeitfenster, 30 Wiederholungen: je genau eine Bestätigung, genau ein Hinweis „belegt“, kein Serverfehler, genau ein Datensatz. **TC-94:** zwei BuchungService-Instanzen mit eigenen SQLite-Repositorys, beide Vorprüfungen melden „frei“, danach gleichzeitiges Speichern, 30 Wiederholungen: genau ein Erfolg, genau ein `ZeitfensterBelegtError`, genau ein Datensatz (UNIQUE entscheidet, ADR-02). Ergänzend TC-23 (Repository-Ebene) und TC-122 (gleichzeitiges Stornieren). Damit ist **NFR-04** („bei zwei gleichzeitigen gültigen Anfragen genau eine Buchung“) nachgewiesen | erfüllt |

Nachweisläufe (Claude Code, 10.12.2026, Abschnitt 4): NFR-bezogener Teillauf mit TC-93, TC-94 und TC-122: 14 passed; vollständiger Lauf nach den Abschlusskorrekturen: 361 passed, 485/485 Anweisungen, 66/66 Zweige. Für diesen Abgleich wurden keine neuen Läufe ausgeführt; Tests und Anwendungscode sind unverändert.

Ergebnis: Die ursprüngliche Aufgabenstellung von #35 ist durch die vorhandenen Integrationstests erfüllt (KI-Bewertung); R35-08 ist abgeschlossen. Die menschliche Prüfung steht aus. Die Vollständigkeit des Testkonzepts bleibt Issue #38 vorbehalten (R34-07).

## 7. Offene Punkte

1. Menschliche Prüfung der Integrationstests und Eintrag in die Spalte „Menschliche Prüfung“ (Abschnitt 5).
2. Persönliche Ausführung des Integrationstestlaufs und des Regressionslaufs.
3. ~~Abgleich mit der Beschreibung von Issue #35 (R35-08).~~ Erledigt am 10.12.2026 (Abschnitt 6a).
4. ~~Entscheidung zu R35-05 und R35-06.~~ Erledigt am 10.12.2026: R35-05 mit TC-209 behoben; R35-06 und R35-07 akzeptiert.
5. R34-07 (Testkonzept) bleibt offen bis #38.
6. GitHub Actions nach dem Push prüfen.
7. Die offenen menschlichen Prüfungen früherer Issues bleiben offen.

---

**KI-Nutzung:** Bestandsaufnahme, Mutationsprobe, TC-205 bis TC-209 und dieses Protokoll erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag des Projektverantwortlichen. Die Ergebnisse stammen aus tatsächlichen Läufen. Eine menschliche Prüfung hat nicht stattgefunden.
