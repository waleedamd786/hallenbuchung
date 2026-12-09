# Reviewprotokoll – Unit-Tests abschließend prüfen und vervollständigen (Issue #34)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus) hat am 09.12.2026 alle Unit-Testdateien vollständig gelesen. Grundlage waren die [Review-Checkliste](review-checkliste.md) (Abschnitte A–J, soweit für Tests anwendbar), die Anforderungen, der Entwurf und [testfaelle.md](testfaelle.md).
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), getrennter Unit-Testlauf mit Anweisungs- und Zweigüberdeckung, getrennte NFR-05-Messung, vollständiger Regressionslauf, Prüfungen auf Reihenfolge und Wiederholbarkeit sowie eine Mutationsprobe mit 26 Eingriffen (U01 bis U26) nur gegen die Unit-Tests. Alle Läufe hat Claude Code ausgeführt.
> - **Noch ausstehend:** menschliche Prüfung der Unit-Tests und dieses Protokolls sowie eine persönliche Testausführung. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus. Die offenen menschlichen Prüfungen früherer Issues bleiben offen.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Unit-Tests in `tests/unit/` auf Branch `unit-tests-34` (Basis `960e7eb`, Merge von PR #76) |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #34 vom 09.12.2026: Bestandsaufnahme, Vollständigkeitsprüfung, nur fachlich begründete Ergänzungen, Review der Testqualität |
| Issue-Text | Bei der ersten Bearbeitung nicht abrufbar (privates Repository, kein `gh`). Am 09.12.2026 hat der Projektverantwortliche den Originaltext per GitHub-Screenshot bestätigt: „Automatisierte Tests für die Kernlogik einschließlich Äquivalenzklassen und Grenzwerten erstellen.“ Abgleich in Abschnitt 6a |
| Grundlage | REQ-01 bis REQ-05, AK aus [04-1](../requirements/04-1-epics-user-stories.md), NFR-03 bis NFR-06 ([05](../requirements/05-nfr.md)), [Entwurf](../design/entwurf.md) §2 bis §5, ADR-01 bis ADR-03, Vorgehen in [testfaelle.md](testfaelle.md) Abschnitt 1, CLAUDE.md (Kapitel 5, QS-Regeln) |
| Geändert | `tests/unit/test_anmeldung_service.py` (TC-204) |
| Unverändert | gesamter Anwendungscode, alle übrigen Tests, Linter- und pytest-Konfiguration, Abhängigkeiten |
| Abgrenzung | Kein Vorgriff auf #35 (Integrationstests), #36 (Akzeptanztests), #37 (Gesamtüberdeckung), #38 (Testbericht) und #39 (Release) |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Bestand der Unit-Tests

Unit-Tests prüfen Services, Prüffunktionen und Modelle isoliert, mit Testattrappen der abstrakten Repository-Schnittstellen (ADR-01) und ohne Datenbank, Flask oder Browser. Integrationstests (`tests/integration/`, echte SQLite-Datenbank und Flask-Testclient) und Akzeptanztests (AT-01 bis AT-08, Browser) gehören nicht dazu.

| Datei | Geprüfte Einheiten | Funktionen | Ausführungen | Testfälle | Anforderungen |
|---|---|---|---|---|---|
| `test_anmeldung_service.py` | `AnmeldungService.anmelden`, `angemeldeter_nutzer`, `_dummy_hash` | 7 (bisher 6) | 13 (bisher 12) | TC-45 bis TC-50, **TC-204 (neu)** | REQ-01.1, REQ-01.2; AK-01.1, AK-01.2; NFR-03 |
| `test_buchung_service.py` | `BuchungService.buche`, `heute`; `heute_in_anwendungszeitzone`, `anwendungszeitzone` | 14 | 31 | TC-01 bis TC-08, TC-99 bis TC-101, TC-105, TC-194, TC-195 | REQ-04.1, REQ-04.2, REQ-04.4; AK-04.1, AK-04.2, AK-04.4 bis AK-04.7; NFR-04 (Fehlerweitergabe), NFR-05, NFR-06; R75-09 |
| `test_buchungsverwaltung_service.py` | `BuchungService.eigene_buchungen`, `storniere` | 6 | 10 | TC-09, TC-10, TC-106 bis TC-109 | REQ-05.1 bis REQ-05.3; AK-05.1 bis AK-05.3 |
| `test_hallen_service.py` | `HallenService.hallen_anzeigen`, `halle_anzeigen`, `halle_einer_buchung`, `zeitfenster_anzeigen`, `ist_belegt`; `Halle.ist_ehemalige_demo_halle` | 11 | 26 | TC-58 bis TC-61, TC-68 bis TC-72, TC-196, TC-197 | REQ-02.1, REQ-02.2, REQ-03.1, REQ-03.2; NFR-06; R75-09 |
| `test_plz_suche_service.py` | `pruefe_postleitzahl`, `HallenService.hallen_anzeigen` mit PLZ | 8 | 30 | TC-146 bis TC-153 | REQ-02.3 bis REQ-02.5; AK-02.3 bis AK-02.6 |
| **Summe** | | **46** (bisher 45) | **110** (bisher 109) | | |

Zusätzlich prüft TC-99, dass `VergangenerTagError` eine `UngueltigeAuswahlError` ist (`fehler.py`). Die Datenklassen in `models.py` enthalten außer `ist_ehemalige_demo_halle` keine Logik.

## 2. Vollständigkeit je Fachbereich

| Bereich | Fachliche Regeln | Unit-Tests | Bewertung |
|---|---|---|---|
| Anmeldung | gültige Zugangsdaten; falsches Passwort (4 Klassen); kein Konto mit Dummy-Prüfung; E-Mail normalisiert, Passwort nicht; Nutzer zur Session-ID | TC-45 bis TC-50 | vollständig; **Lücke beim Aufwand der Dummy-Prüfung**, geschlossen mit TC-204 (R34-01) |
| Benutzerverwaltung | im MVP nicht vorhanden (keine Registrierung) | – | keine Regel, kein Test nötig |
| Hallenübersicht, Stadtfilter | alle Hallen; Filter mit einem und mehreren Treffern; leeres Ergebnis; leere Angabe ist kein Filter; Randleerzeichen | TC-58 bis TC-61 | vollständig |
| Postleitzahlsuche, Eingabeprüfung | fünf ASCII-Ziffern mit Grenzwerten 00000 und 99999, führende Null, Randleerzeichen; leer bzw. `None` ist kein Filter; 10 ungültige Klassen einschließlich Unicode-Ziffern und SQL; exakter Vergleich ohne Präfix; Prüfung vor dem Repository; UND-Verknüpfung mit der Stadt | TC-146 bis TC-153 | vollständig |
| Datumsprüfung | gestern (Grenzwert) und vor einem Jahr abgelehnt; heute (Grenzwert) und morgen buchbar; Prüfung vor jedem Repository-Zugriff; Berliner Kalenderdatum im Winter und Sommer; fehlende Zeitzonendaten | TC-99 bis TC-101, TC-105 | vollständig |
| Zeitfenster | Zeitfenster aus den Daten; erste und letzte hinterlegte Nummer; Nummern außerhalb; unbekannte Halle; leere Zeitfenstertabelle | TC-03, TC-04, TC-68, TC-69, TC-72 | vollständig |
| Buchen | freies Zeitfenster; unbekannte Halle; belegt; UNIQUE-Konflikt bei Gleichzeitigkeit; technische Fehler getrennt; Belegung nur für die Kombination | TC-01 bis TC-08, TC-70 | vollständig |
| Stornieren | eigene Buchung; fremde und fehlende Buchung gleich behandelt; zweimal stornieren; technische Fehler; keine Stornierungsfrist | TC-09, TC-10, TC-107 bis TC-109 | vollständig |
| Berechtigung | nur eigene Buchungen sichtbar und stornierbar (Service-Ebene). Session, Anmeldung und CSRF gehören zur Routenebene und sind dort mit Integrationstests nachgewiesen (u. a. TC-22, TC-87, TC-110 bis TC-116) | TC-10, TC-106 | auf Unit-Ebene vollständig |
| Ehemalige Demo-Hallen | nicht buchbar, nicht in der Übersicht, keine Zeitfensteransicht, für Buchungen weiter lesbar; Kennzeichnung nur bei exakter Übereinstimmung (9 Klassen); ähnliche Hallen buchbar | TC-194 bis TC-197 | vollständig |
| Fehler- und Grenzfälle | technische Fehler werden nicht umgedeutet (Buchen, Anzeigen, Stornieren); ID 0 und unbekannte ID; leere Tabellen | TC-07, TC-69, TC-72, TC-105, TC-108 | vollständig |

## 3. Geprüfte Testverfahren

| Verfahren | Befund |
|---|---|
| Äquivalenzklassen, je negativem Fall eine ungültige Klasse | durchgängig über parametrisierte Fälle mit sprechenden IDs (z. B. TC-46, TC-47, TC-148, TC-197) |
| Grenzwertanalyse | Zeitfenster (erste und letzte Nummer, je eine außerhalb), Datum (gestern, heute), PLZ (00000, 99999, vier und sechs Ziffern), Anzahl eigener Buchungen (keine, eine, mehrere) |
| Positiv- und Negativfälle | in jedem Fachbereich vorhanden |
| Fehlerbehandlung | fachliche Ausnahmen getrennt von `sqlite3.Error` (TC-07, TC-108); Ursache bleibt erhalten (TC-105) |
| Anweisungs- und Zweigüberdeckung | Services, Prüffunktion und Modell je 100 % durch Unit-Tests allein (Abschnitt 4) |
| Testorakel | aus Anforderungen, AK und Entwurf, im Docstring je Test genannt; alle 46 Funktionen haben Zusicherungen und ein „Erwartet“ im Docstring (per Skript geprüft) |
| Wirksamkeit (Mutationsprobe) | 26 Eingriffe in fachliche Regeln, jeweils nur gegen die Unit-Tests (Abschnitt 4) |

## 4. Werkzeugläufe (Claude Code, 09.12.2026)

| Lauf | Ergebnis |
|---|---|
| Ruff, Projektkonfiguration | 0 Meldungen |
| Ruff, erweitert (`--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL`, Google-Konvention, 79/72 Zeichen) | 0 Meldungen |
| Unit-Tests getrennt (`pytest tests/unit --cov=hallenbuchung --cov-branch`) | **110 passed**; `anmeldung_service.py` 25/25 Anweisungen, 6/6 Zweige; `buchung_service.py` 40/40, 10/10; `hallen_service.py` 38/38, 8/8; `models.py` 30/30; `fehler.py` 5/5; `schnittstellen.py` 27/27. Gesamtwert der Unit-Tests 293/485 Anweisungen: `routes.py`, `__init__.py` und die SQLite-Repositorys sind bewusst Gegenstand der Integrationstests (R34-06) |
| NFR-05 getrennt (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`) | 110 passed; **10/10 Zweige = 100 %** (gefordert ≥ 80 %), 40/40 Anweisungen |
| Vollständiger Regressionslauf (`pytest --cov=hallenbuchung --cov-branch`) | **355 passed** (bisher 354); 485/485 Anweisungen, 66/66 Zweige = 100 % |
| Unabhängigkeit und Wiederholbarkeit | jede Unit-Testdatei einzeln grün (13, 31, 10, 26, 30); umgekehrte Datei- und Testreihenfolge je 110 passed; drei Wiederholungen je 110 passed. Kein Test hängt von der Systemuhr ab (fester Datumsgeber oder feste Uhr) |

**Mutationsprobe gegen die Unit-Tests allein** (je ein Eingriff, danach byteweise zurückgesetzt und mit einer Sicherung verglichen):

| Nr. | Eingriff | Ergebnis |
|---|---|---|
| U01 | leere E-Mail fragt das Repository trotzdem ab | **nicht erkannt** (R34-02) |
| U02, U03 | E-Mail ohne `strip` bzw. ohne `lower` | erkannt (TC-48) |
| U04 | keine Dummy-Prüfung | erkannt (TC-47) |
| U05 | Passwort nicht geprüft | erkannt (TC-46, TC-49) |
| U06 | Dummy-Hash mit anderem Verfahren (`scrypt`) | vor TC-204 **nicht erkannt**; jetzt erkannt (TC-204, R34-01) |
| U07 | Passwort normalisiert | erkannt (TC-49) |
| U08, U09 | heute nicht buchbar bzw. keine Datumsregel | erkannt (TC-01 u. a., TC-99) |
| U10 | Demo-Regel fehlt in `buche` | erkannt (TC-194) |
| U11, U12 | keine Zeitfenster- bzw. Belegungsprüfung | erkannt (TC-04; TC-01, TC-05) |
| U13 | fehlgeschlagene Stornierung nicht gemeldet | erkannt (TC-10, TC-107) |
| U14 | Datumsgeber in UTC statt Europe/Berlin | erkannt (TC-101) |
| U15, U16 | Stadt ohne `strip`; leere Stadt als Filter | erkannt (TC-61, TC-152; TC-58 u. a.) |
| U17, U18, U19 | PLZ mit `match` statt `fullmatch`; `\d` statt `[0-9]`; ohne `strip` | erkannt (TC-148; TC-148; TC-146, TC-147) |
| U20, U21 | Übersicht ohne Ausschluss; `halle_anzeigen` ohne Demo-Regel | erkannt (TC-196) |
| U22, U23 | Zeitfenster ohne Hallenprüfung; Belegung immer frei | erkannt (TC-69; TC-70) |
| U24, U25 | Kennzeichnung ohne Adress- bzw. Namensbedingung | erkannt (TC-195, TC-197; viele) |
| U26 | Dummy-Hash mit geringerem Aufwand (`pbkdf2:sha256:1000`) | erkannt (TC-204) |

Ergebnis nach der Ergänzung: 25 von 26 Eingriffen erkannt; U01 ist begründet hingenommen.

## 5. Checkliste A–J für die Unit-Tests (KI-Review) mit Spalte für die menschliche Prüfung

| Punkt | Ergebnis KI-Review (Claude Code) | Nachweis | Menschliche Prüfung |
|---|---|---|---|
| A Verständlichkeit | Testnamen nennen TC-ID und Ziel (`test_tc204_dummy_hash_mit_aufwand_der_konten`); Anordnung Vorbereitung, Aufruf, Prüfung; sprechende Parameter-IDs | Lesen aller Dateien | ausstehend |
| B Kommentare, Docstrings | Modul-Docstrings mit Zweck, Autor, Datum, Bezug, KI-Hinweis und Überarbeitungsvermerken; jeder Test mit TC-ID, Bezug und Orakel („Erwartet“); Blockkommentare begründen Konstanten (z. B. geringer Hashaufwand der Testkonten) | Skript, Ruff `D` | ausstehend |
| C Coding-Standard | PEP 8, Typangaben, 79/72 Zeichen | Ruff erweitert 0 Meldungen | ausstehend |
| D Code Smells | gleichnamige Testattrappen in mehreren Dateien (R34-04); sonst kurze, kohäsive Tests ohne Logik in Schleifen außer TC-150 | Lesen | ausstehend |
| E Fehlerbehandlung, Ressourcen | `pytest.raises` mit konkreter Ausnahme; Identität des technischen Fehlers geprüft (TC-07, TC-108); keine Dateien oder Verbindungen offen | Lesen | ausstehend |
| F Datenintegrität, Sicherheit | Attrappen prüfen, dass bei Ablehnung weder geprüft noch gespeichert oder gelöscht wird; keine echten Zugangsdaten (fiktive Testkonten) | Lesen | ausstehend |
| G Entwurfstreue | Attrappen implementieren die abstrakten Schnittstellen (ADR-01); kein SQL in Unit-Tests | Lesen | ausstehend |
| H Ruff | beide Läufe ohne Befunde; kein `noqa` in `tests/unit` | Ruff | ausstehend |
| I Tests, Traceability | alle 46 Unit-Testfunktionen sind mit ihrer TC-ID in [testfaelle.md](testfaelle.md) dokumentiert (per Skript abgeglichen); TC-204 neu eingetragen | Skript | ausstehend |
| J Web, Session | auf Unit-Ebene nicht anwendbar; Nachweise in den Integrationstests | – | ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Korrektur | Nachweis | Status |
|---|---|---|---|---|---|---|
| R34-01 | Mittel | `test_anmeldung_service.py` | Die Dummy-Prüfung (AK-01.2, Entscheidung 4) schützt nur, wenn ihr Hash denselben Aufwand hat wie die gespeicherten Kontenhashes. TC-47 prüft nur, dass sie läuft; ein billigeres Verfahren blieb unbemerkt (U06) | **TC-204 ergänzt:** vergleicht die Hashparameter (Verfahren, Hashfunktion, Iterationen) des Dummy-Hashs mit denen der Konten in `schema.sql`. Deterministisch, ohne Zeitmessung | U06, U26 erkannt | behoben |
| R34-02 | Hinweis | `anmeldung_service.py`, TC-47 | Dass bei leerer E-Mail das Repository nicht abgefragt wird, ist ungetestet (U01) | Hingenommen: Die Regel stammt aus dem Implementierungsplan zu #26, nicht aus Anforderungen oder Entwurf. Nach außen ist das Verhalten gleich (Ergebnis `None`, Dummy-Prüfung läuft). Ein Test dafür wäre künstlich | U01 | akzeptiert mit der dokumentierten Begründung (Entscheidung des Projektverantwortlichen vom 09.12.2026) |
| R34-03 | Hinweis | TC-204 | Der Unit-Test liest `schema.sql` über die Konstante `SCHEMA_DATEI` aus `repositories/datenbank.py`. Es wird keine Datenbank geöffnet | Hingenommen: Die Kontenhashes der Startdaten sind das Orakel. Eine Kopie des Werts im Test würde bei geänderten Startdaten veralten | Lesen | akzeptiert mit der dokumentierten Begründung (Entscheidung des Projektverantwortlichen vom 09.12.2026) |
| R34-04 | Hinweis | `tests/unit/` | Gleichnamige Testattrappen (z. B. `HalleRepositoryAttrappe`) in drei Dateien | Hingenommen: Sie zeichnen je Testziel Unterschiedliches auf; ein Zusammenlegen wäre ein Refactoring ohne Auftrag | Lesen | akzeptiert mit der dokumentierten Begründung (Entscheidung des Projektverantwortlichen vom 09.12.2026) |
| R34-05 | Hinweis | TC-47, TC-204 | Zugriff auf die private Funktion `_dummy_hash` | Bewusster Whitebox-Zugriff auf eine Sicherheitsmaßnahme ohne öffentliche Schnittstelle | Lesen | akzeptiert mit der dokumentierten Begründung (Entscheidung des Projektverantwortlichen vom 09.12.2026) |
| R34-06 | Hinweis | Überdeckung | Die Unit-Tests allein erreichen 293/485 Anweisungen, weil Routen, App-Factory und SQLite-Repositorys Integrationsgegenstand sind | Keine Lücke: Die fachliche Logik (Services, Prüffunktion, Modell) ist durch Unit-Tests vollständig überdeckt; die Gesamtmessung bleibt #37 vorbehalten | Abschnitt 4 | akzeptiert mit der dokumentierten Begründung (Entscheidung des Projektverantwortlichen vom 09.12.2026) |
| R34-07 | Hinweis | Dokumentation | Es gibt kein eigenes Testkonzept-Dokument; das Vorgehen steht in [testfaelle.md](testfaelle.md), Abschnitt 1, und in CLAUDE.md. Der Text von Issue #34 war zunächst nicht einsehbar | Der Abgleich mit dem Issue-Text ist erledigt (Abschnitt 6a). Die Vollständigkeit des Testkonzepts prüft der Projektverantwortliche spätestens mit #38 abschließend | Abschnitt 6a | teilweise erledigt: Abgleich erledigt; Testkonzept offen bis #38 |

Es gibt keine sicherheitsrelevanten Befunde im Anwendungscode; dieser wurde nicht geändert.

## 6a. Abgleich mit der ursprünglichen Aufgabenstellung von Issue #34

Originaltext laut GitHub-Screenshot, bestätigt vom Projektverantwortlichen am 09.12.2026: „Automatisierte Tests für die Kernlogik einschließlich Äquivalenzklassen und Grenzwerten erstellen.“

| Bestandteil der Aufgabe | Nachweis in den Unit-Tests | Ergebnis |
|---|---|---|
| Automatisierte Tests | 46 pytest-Testfunktionen mit 110 Ausführungen in `tests/unit/`, ausgeführt in jedem Testlauf und in der CI (`ci.yml`) | erfüllt |
| Kernlogik | Alle fachlichen Services und Regeln ohne Web- und Datenbankschicht: `AnmeldungService`, `BuchungService` (Buchen, Datumsregel, eigene Buchungen, Stornieren), `HallenService`, `pruefe_postleitzahl`, `Halle.ist_ehemalige_demo_halle`; je 100 % Anweisungen und Zweige durch Unit-Tests allein (Abschnitt 4) | erfüllt |
| Äquivalenzklassen | parametrisierte Klassen mit je einer ungültigen Klasse pro Negativfall, z. B. falsches Passwort (TC-46, 4 Klassen), fehlendes Konto (TC-47, 3), ungültige Zeitfensternummern (TC-04, 3), Belegung je Kombination (TC-08, 4), ungültige Postleitzahlen (TC-148, 10), Kennzeichnung ehemaliger Demo-Hallen (TC-197, 9) | erfüllt |
| Grenzwerte | erste und letzte hinterlegte Zeitfensternummer und je eine außerhalb (TC-03, TC-04); gestern und heute (TC-99, TC-100); Mitternacht in Europe/Berlin im Winter und Sommer (TC-101); Postleitzahlen 00000 und 99999, vier und sechs Ziffern (TC-146, TC-148); keine, eine, mehrere eigene Buchungen (TC-106); Halle mit ID 0 (TC-69) | erfüllt |
| „erstellen“ | Die Tests entstanden mit #26 bis #30, #73 und #75; #34 hat sie geprüft und um TC-204 ergänzt (R34-01) | erfüllt |

Ergebnis: Die ursprüngliche Aufgabenstellung von #34 ist durch die vorhandenen Unit-Tests und TC-204 erfüllt (KI-Bewertung). Die abschließende Prüfung der Vollständigkeit des Testkonzepts bleibt Issue #38 vorbehalten (R34-07). Die menschliche Prüfung steht aus.

## 7. Offene Punkte

1. Menschliche Prüfung der Unit-Tests und Eintrag in die Spalte „Menschliche Prüfung“ (Abschnitt 5).
2. Persönliche Ausführung des Unit-Testlaufs und der NFR-05-Messung.
3. ~~Abgleich mit dem Text von Issue #34.~~ Erledigt am 09.12.2026 (Abschnitt 6a). Offen bleibt die abschließende Prüfung der Vollständigkeit des Testkonzepts spätestens mit #38 (R34-07).
4. GitHub Actions nach dem Push prüfen.
5. Die offenen menschlichen Prüfungen früherer Issues bleiben offen.

---

**KI-Nutzung:** Bestandsaufnahme, Mutationsprobe, TC-204 und dieses Protokoll mit Claude Code (Opus) am 09.12.2026 nach dem Arbeitsauftrag zu #34. Es wurde keine menschliche Prüfung durchgeführt oder vorgetäuscht.
