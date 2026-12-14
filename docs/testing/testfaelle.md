# Testfälle – HallenBuchung

**Stand:** Testfälle TC-20 bis TC-44 vom 05.12.2026 (Branch `datenbank-repositories`, Issues #25, #35); Testfälle TC-45 bis TC-57 vom 06.12.2026 (Branch `req-01-anmeldung`, Issue #26); Testfälle TC-58 bis TC-67 vom 06.12.2026 (Branch `req-02-hallenuebersicht`, Issue #27); Testfälle TC-68 bis TC-85 vom 07.12.2026 (Branch `req-03-zeitfenster`, Issue #28); Testfälle TC-01 bis TC-08, TC-22 und TC-86 bis TC-98 vom 07.12.2026 (Branch `req-04-buchung`, Issue #29); Testfälle TC-99 bis TC-105 vom 07.12.2026 zu REQ-04.4 (Branch `req-04-buchung`, Issue #29); Testfälle TC-09, TC-10 und TC-106 bis TC-124 vom 07.12.2026 zu REQ-05 (Branch `req-05-buchungsverwaltung`, Issue #30); Testfälle TC-125 bis TC-129 vom 07.12.2026 zu den Abschlusskorrekturen von #30 (R30-03, R30-09); Testfälle TC-130 bis TC-145 vom 07.12.2026 zu den realen Hallenstandorten (Branch `reale-hallendaten`, Issue #71); Testfälle TC-146 bis TC-171 vom 07.12.2026 zur Postleitzahlsuche (Branch `plz-suche`, Issue #73). Testfälle TC-172 bis TC-185 vom 09.12.2026 zum Webdesign (Branch `professionelles-webdesign`, Issue #75). Unit-Tests am 09.12.2026 abschließend geprüft und um TC-204 ergänzt (Branch `unit-tests-34`, Issue #34). Integrationstests am 10.12.2026 abschließend geprüft und um TC-205 bis TC-208 ergänzt (Branch `integrationstests-35`, Issue #35). Diese Datei beschreibt die automatisierten Testfälle mit ID, Anforderungsbezug, Vorbedingung/Eingabe, erwartetem Ergebnis (Testorakel), tatsächlichem Ergebnis und Urteil.

## 1. Vorgehen

- **Testorakel:** Erwartete Ergebnisse stammen aus den Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)), dem [Detailentwurf](../design/entwurf.md) §2, §4 und §5 sowie ADR-02/ADR-03, nicht aus dem beobachteten Verhalten des Codes.
- **Blackbox:** Äquivalenzklassen und Grenzwerte, pro negativem Testfall genau eine ungültige Klasse (parametrisierte Fälle).
- **Whitebox:** Zweigüberdeckung mit `pytest --cov=hallenbuchung --cov-branch`; gezielter Test des zuvor ungedeckten Fehlerzweigs (TC-25).
- **Umgebung:** Windows 10, Python 3.12.10 in `.venv`, pytest 9.2.0, pytest-cov 7.1.0, SQLite 3.49.1. Jeder Test verwendet eine eigene temporäre Datenbank (`tmp_path`).
- **Teststufe:** TC-20 bis TC-44 sind Integrationstests der Datenzugriffsschicht mit echter SQLite-Datenbank ([test_sqlite_repository.py](../../tests/integration/test_sqlite_repository.py)). Seit #26: TC-45 bis TC-50 sind Unit-Tests des AnmeldungService mit einer Testattrappe des `NutzerRepository` ([test_anmeldung_service.py](../../tests/unit/test_anmeldung_service.py)); TC-51 bis TC-57 sind Integrationstests über den Flask-Testclient mit isolierter SQLite-Datenbank und aktivem CSRF-Schutz ([test_anmeldung_routen.py](../../tests/integration/test_anmeldung_routen.py)). Seit #27: TC-58 bis TC-61 sind Unit-Tests des HallenService mit einer Testattrappe des `HalleRepository` ([test_hallen_service.py](../../tests/unit/test_hallen_service.py)); TC-62 bis TC-67 sind Integrationstests der Hallenübersicht über den Flask-Testclient ([test_hallen_routen.py](../../tests/integration/test_hallen_routen.py)). Seit #28: TC-68 bis TC-72 sind Unit-Tests der Zeitfensteranzeige im HallenService mit Testattrappen aller drei Repositorys ([test_hallen_service.py](../../tests/unit/test_hallen_service.py)); TC-73 bis TC-85 sind Integrationstests der Zeitfensteransicht über den Flask-Testclient einschließlich NFR-06 (TC-84) und der Zeitmessung NFR-01 (TC-85) ([test_zeitfenster_routen.py](../../tests/integration/test_zeitfenster_routen.py)). Seit #29: TC-01 bis TC-08 sind Unit-Tests des BuchungService mit Testattrappen aller drei Repositorys ([test_buchung_service.py](../../tests/unit/test_buchung_service.py)); TC-22 und TC-86 bis TC-98 sind Integrationstests des Buchens über den Flask-Testclient mit isolierter SQLite-Datenbank, aktivem CSRF-Schutz und echten Datenbankverbindungen, einschließlich der Gleichzeitigkeitstests TC-93/TC-94 (NFR-04) und NFR-06 (TC-95) ([test_buchung_routen.py](../../tests/integration/test_buchung_routen.py)). Zu REQ-04.4: TC-99 bis TC-101 und TC-105 sind Unit-Tests des BuchungService mit festem Datumsgeber, TC-102 bis TC-104 Integrationstests über den Flask-Testclient mit festem Anwendungsdatum `HEUTE`. Seit #30: TC-09, TC-10 und TC-106 bis TC-109 sind Unit-Tests der Buchungsverwaltung im BuchungService mit Testattrappen ([test_buchungsverwaltung_service.py](../../tests/unit/test_buchungsverwaltung_service.py)); TC-110 bis TC-124 sind Integrationstests von Übersicht und Stornieren über den Flask-Testclient, einschließlich gleichzeitiger Stornierungen (TC-122) und NFR-06 (TC-124) ([test_buchungsverwaltung_routen.py](../../tests/integration/test_buchungsverwaltung_routen.py)). Seit #71: TC-130 bis TC-145 sind Integrationstests der realen Hallenstandorte mit echter SQLite-Datenbank und Flask-Testclient, einschließlich der Aktualisierung bestehender Datenbanken und einer Zeitmessung NFR-01 der Übersicht ([test_reale_hallen.py](../../tests/integration/test_reale_hallen.py)). Seit #73: TC-146 bis TC-153 sind Unit-Tests der Postleitzahlprüfung und des HallenService mit Testattrappen ([test_plz_suche_service.py](../../tests/unit/test_plz_suche_service.py)); TC-154 bis TC-171 sind Integrationstests von Repository und Hallenübersicht mit echter SQLite-Datenbank und Flask-Testclient ([test_plz_suche_routen.py](../../tests/integration/test_plz_suche_routen.py)). Die Akzeptanztests AT-01 bis AT-07 stehen in [akzeptanztests.md](akzeptanztests.md).

## 2. ID-Vergabe

| Bereich | IDs | Status |
|---|---|---|
| Unit-Tests BuchungService (REQ-04, Äquivalenzklassen/Grenzwerte) | TC-01 bis TC-08 | ausgeführt (Gesamtplan; umgesetzt mit #29) |
| Eigene Buchung stornieren (Service) | TC-09 | ausgeführt (Gesamtplan; umgesetzt mit #30) |
| Fremde Buchung ablehnen (Service) | TC-10 | ausgeführt (Gesamtplan; umgesetzt mit #30) |
| Repository speichert in SQLite | TC-20 | ausgeführt (Gesamtplan) |
| UNIQUE-Regel verhindert Doppelbuchungen | TC-21 | ausgeführt (Gesamtplan) |
| Buchungsseite über Flask-Testclient | TC-22 | ausgeführt (Gesamtplan; umgesetzt mit #29) |
| Ergänzende Repository-Integrationstests | TC-23 bis TC-44 | neu am 04.12.2026, fortlaufend vergeben |
| Anmeldung REQ-01: Unit-Tests AnmeldungService | TC-45 bis TC-50 | neu am 06.12.2026 (#26), ausgeführt |
| Anmeldung REQ-01: Integrationstests Flask-Testclient | TC-51 bis TC-57 | neu am 06.12.2026 (#26), ausgeführt |
| Hallenübersicht REQ-02: Unit-Tests HallenService | TC-58 bis TC-61 | neu am 06.12.2026 (#27), ausgeführt |
| Hallenübersicht REQ-02: Integrationstests Flask-Testclient | TC-62 bis TC-67 | neu am 06.12.2026 (#27), ausgeführt |
| Zeitfenster REQ-03: Unit-Tests HallenService | TC-68 bis TC-72 | neu am 07.12.2026 (#28), ausgeführt |
| Zeitfenster REQ-03: Integrationstests Flask-Testclient, NFR-06, NFR-01 | TC-73 bis TC-85 | neu am 07.12.2026 (#28), ausgeführt |
| Buchen REQ-04: ergänzende Integrationstests Flask-Testclient, NFR-02, NFR-04, NFR-06 | TC-86 bis TC-98 | neu am 07.12.2026 (#29), ausgeführt |
| Vergangene Buchungstage REQ-04.4: Unit- und Integrationstests, Datumsgeber Europe/Berlin | TC-99 bis TC-105 | neu am 07.12.2026 (#29), ausgeführt |
| Eigene Buchungen REQ-05: ergänzende Unit- und Integrationstests, gleichzeitige Stornierungen, NFR-06 | TC-106 bis TC-124 | neu am 07.12.2026 (#30), ausgeführt |
| Abschlusskorrekturen #30: zu große Pfad-IDs (R30-03, vorbestehend aus #28/#29), Rückfrage vor dem Stornieren (R30-09) | TC-125 bis TC-129 | neu am 07.12.2026 (#30), ausgeführt |
| Reale Hallenstandorte #71 (nachträgliche Erweiterung): Startdaten, Aktualisierung bestehender Datenbanken, Übersicht, Stadtfilter, Zeitfenster, Buchen, Stornieren, Hinweis, NFR-01 | TC-130 bis TC-145 | neu am 07.12.2026 (#71), ausgeführt |
| Postleitzahlsuche #73 (nachträgliche Erweiterung): Prüfregel, Service, Repository, Übersicht, Kombination mit Stadtfilter, Zurücksetzen, Regression, NFR-01 | TC-146 bis TC-171 | neu am 07.12.2026 (#73), ausgeführt |
| Webdesign #75: Stylesheet, lokale Grafiken, Navigation, Hallenkarten, Trefferzahl, Kennzahlen, Hinweis, deutsche 404-Seite, Status als Text und Symbol, Du-Ansprache, Formularsicherheit, Grundlagen der Barrierearmut | TC-172 bis TC-185 | neu am 09.12.2026 (#75), ausgeführt |
| Entfernen der Demo-Hallen #75 (Abschlusskorrektur): neue und bestehende Datenbanken, Buchungen von Demo-Hallen, Idempotenz, exakte Bereinigung, direkte Anfragen, Übersicht mit 30 Hallen, Gesamtablauf | TC-186 bis TC-193 | neu am 09.12.2026 (#75), ausgeführt |
| Altbuchungen ehemaliger Demo-Hallen und einheitlicher Hinweis #75 (R75-09, R75-11): BuchungService, HallenService, Kennzeichnung, Übersicht, direkte Anfragen, Anzeige, Stornieren, Hinweis | TC-194 bis TC-203 | neu am 09.12.2026 (#75), ausgeführt |
| Unit-Tests abschließend #34: Aufwand der Dummy-Hashprüfung | TC-204 | neu am 09.12.2026 (#34), ausgeführt |
| Integrationstests abschließend #35: Zurückrollen, Datenbankregeln, Session-Cookie, Session nach Anmeldung | TC-205 bis TC-208 | neu am 10.12.2026 (#35), ausgeführt |
| Abschlusskorrektur #35: zeitliche Reihenfolge der Zeitfenster (R35-05) | TC-209 | neu am 10.12.2026 (#35), ausgeführt |
| Deutsche CSRF-Fehlerseite #44 (R26-05): ohne und mit ungültigem Token, gültige Formulare unverändert, PLZ-Prüfung unverändert | TC-210 bis TC-213 | neu am 14.12.2026 (#44), ausgeführt |

TC-11 bis TC-19 werden nicht verwendet, um Überschneidungen mit dem Gesamtplan auszuschließen. TC-09 und TC-10 sind mit #30 umgesetzt. Der Arbeitsauftrag zu #29 nannte für ergänzende Fälle den Beginn „ab TC-45“; TC-45 bis TC-85 sind jedoch bereits vergeben. Um keine ID doppelt zu vergeben, beginnen die ergänzenden Fälle zu #29 bei TC-86 (Reviewprotokoll #29, R29-01). Die Fälle zu REQ-04.4 schließen mit TC-99 an die höchste vergebene ID TC-98 an; TC-99 und höher waren vorher nirgends verwendet (Suche in `docs/`, `tests/`, `src/`, README und CHANGELOG). Die ergänzenden Fälle zu REQ-05 schließen mit TC-106 an die höchste vergebene ID TC-105 an; auch TC-106 und höher waren vorher nicht vergeben (Reviewprotokoll #30, R30-01). Die Fälle der Abschlusskorrekturen schließen mit TC-125 an TC-124 an; TC-125 und höher waren vorher nicht vergeben. Die Fälle zu #73 schließen mit TC-146 an die höchste vergebene ID TC-145 an; TC-146 und höher waren vorher nicht vergeben (Suche in `docs/`, `tests/` und `src/`).

## 3. Testfälle und Ergebnisse

Abschlusslauf am 05.12.2026 (Claude Code): `python -m pytest --cov=hallenbuchung --cov-branch` → **55 passed in 11,60 s** (24 Testfunktionen: 15 einfache und 9 parametrisierte mit zusammen 40 Fällen). Persönliche Ausführung durch den Projektverantwortlichen am 05.12.2026, vor den Korrekturen aus dem ChatGPT-Review: 51 von 51 bestanden, 100 % Überdeckung, 15,60 s. Die vier danach ergänzten Fälle (TC-27 Jahr 0000, TC-28 Jahr 0001 und 9999, TC-35 Neuzuschnitt) sind persönlich noch nicht ausgeführt.

**Abschlusslauf am 06.12.2026** (Claude Code, aktueller Arbeitsstand des Branches, `.venv` mit Python 3.12.10):

- Ruff 0.17.6 mit Projektkonfiguration (`ruff check --no-cache .`): keine Befunde („All checks passed!“), Exitcode 0.
- pytest 9.2.0 (`pytest -p no:cacheprovider --cov=hallenbuchung --cov-branch --cov-report=term-missing`): **55 passed in 13,85 s**, 0 fehlgeschlagen, Exitcode 0; 55 gesammelte Testfälle in 24 Testfunktionen.
- Ohne gesetztes `PYTHONPATH` (Einstellung `pythonpath` in `pyproject.toml`). Coverage-Datei und Caches lagen außerhalb des Projekts; das Ergebnis beeinflusst das nicht.

**Persönliche Ausführung des aktuellen Stands** durch den Projektverantwortlichen am 06.12.2026 (Python 3.12.10): Ruff „All checks passed!“; pytest **55 passed in 12,42 s**. Damit sind auch die vier am 05.12.2026 ergänzten Fälle persönlich ausgeführt. Überdeckungswerte wurden bei diesem Lauf nicht dokumentiert.

Die Spalte „Tatsächliches Ergebnis“ gilt für beide Abschlussläufe (05.12. und 06.12.2026) und für die persönliche Ausführung vom 06.12.2026.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-20 | REQ-04.1, AK-04.1 | Leere Buchungstabelle; Nutzer 1 bucht Halle 1, 01.01.2030, Zeitfenster 1 | Buchung erhält eine ID, erscheint genau einmal beim Nutzer, Zeitfenster belegt (AK-04.1) | wie erwartet | bestanden |
| TC-21 | REQ-04.2, AK-04.2, NFR-04, ADR-02 | Nutzer 1 hat gebucht; Nutzer 2 bucht dieselbe Kombination | `ZeitfensterBelegtError`, keine Buchung für Nutzer 2, erste Buchung unverändert (AK-04.2) | wie erwartet | bestanden |
| TC-23 | REQ-04.2, NFR-04, AK-04.4 (Repository-Ebene) | Zwei Threads mit eigenen Verbindungen prüfen „frei“ und speichern gleichzeitig (Barrier) | Genau ein Erfolg, eine Ablehnung, insgesamt eine Buchung (AK-04.4) | wie erwartet | bestanden |
| TC-24 | REQ-04.1, Entwurf §5.1 | Bestehende Buchung; zweite Buchung mit anderer Halle / anderem Tag / anderem Zeitfenster (3 Fälle) | Beide Buchungen gespeichert; UNIQUE gilt nur für die vollständige Kombination | 3/3 wie erwartet | bestanden |
| TC-25 | Entwurf §2.1 (Whitebox) | `speichere` mit gesetzter ID 7 | `ValueError`, kein Datensatz (nur neue Buchungen mit `id=None`) | wie erwartet | bestanden |
| TC-26 | ADR-02, Entwurf §5.1 | Unbekannter Nutzer, unbekannte Halle, Zeitfenster 0 und 6 (4 Fälle, je eine ungültige Klasse) | `sqlite3.IntegrityError` (technischer Fehler, kein `ZeitfensterBelegtError`), kein Datensatz | 4/4 wie erwartet | bestanden |
| TC-27 | Entwurf §5.1 (ISO-Datum), S-30 | Direktes INSERT mit 2030-02-29, 2030-04-31, 2030-01-32, 2030-01-00, 2030-13-01, 2030-00-10, 2030-1-01, 01.01.2030, 0000-01-01 (9 Fälle) | CHECK-Verletzung, kein Datensatz; das Jahr 0000 ist kein in Python lesbares Datum | 9/9 wie erwartet | bestanden |
| TC-28 | REQ-04.1, Entwurf §5.1 | Gültige Grenzdaten 29.02.2028, 31.01.2030, 31.12.2030, 01.01.0001, 31.12.9999 (5 Fälle) | Gespeichert und unverändert gelesen | 5/5 wie erwartet | bestanden |
| TC-29 | REQ-02.1, AK-02.1, Entwurf §5.2 | Initialisierte Startdaten, kein Filter | Drei Hallen in zwei Städten mit Name und Stadt | wie erwartet | bestanden |
| TC-30 | REQ-02.2, AK-02.2 | Filter „Flensburg“, „Heide“, „Kiel“ (3 Fälle) | Nur Hallen der Stadt: [1, 2], [3], [] | 3/3 wie erwartet | bestanden |
| TC-31 | REQ-02, Entwurf §2 | `finde(1)`, `finde(999)` | Halle „Demo-Halle Nord, Flensburg“ bzw. `None` | wie erwartet | bestanden |
| TC-32 | REQ-03.1, AK-03.1, ADR-03, Entwurf §5.2 | Initialisierte Startdaten | Fünf Zeitfenster 17–18, 18–19, 19–20, 20–21, 21–22 Uhr in zeitlicher Reihenfolge | wie erwartet | bestanden |
| TC-33 | REQ-03, Entwurf §5.2 | `finde` mit 1, 5 (Grenzen), 0, 6 (außerhalb) (4 Fälle) | 17–18 Uhr, 21–22 Uhr, `None`, `None` | 4/4 wie erwartet | bestanden |
| TC-34 | Entwurf §5.1, S-25 | Initialisierte Startdaten | Zeitfenster überschneiden sich nicht (Ende ≤ nächster Beginn) | wie erwartet | bestanden |
| TC-35 | Entwurf §5.1 | Je Fall genau eine ungültige Eigenschaft (6 Fälle): 18:00–18:00 (Dauer null), 19:00–18:00 (Ende vor Beginn), 08.00–09:00 (Trennzeichen), 08:00–09:0 (einstellige Minute), 17:60–18:00 (Minute 60), 23:00–24:00 (Stunde 24) | CHECK-Verletzung | 6/6 wie erwartet | bestanden |
| TC-36 | REQ-01.1, AK-01.1, NFR-03 | Demo-Konten demo1/demo2 mit dokumentiertem fiktivem Passwort (2 Fälle) | Gespeicherter Wert ist kein Klartext; `check_password_hash` → `True` | 2/2 wie erwartet | bestanden |
| TC-37 | REQ-01.2, AK-01.2, NFR-03 | Konto demo1; leeres, falsch geschriebenes, fremdes und unvollständiges Passwort (4 Fälle) | `check_password_hash` → `False` | 4/4 wie erwartet | bestanden |
| TC-38 | REQ-01.2 | Unbekannte E-Mail | `None` | wie erwartet | bestanden |
| TC-39 | REQ-05.1, AK-05.1 | Nutzer A: zwei Buchungen in umgekehrter Reihenfolge angelegt; Nutzer B: eine | A sieht nur eigene, nach Datum/Zeitfenster sortiert; B nur seine | wie erwartet | bestanden |
| TC-40 | REQ-05.2, AK-05.2 | Nutzer A löscht eigene Buchung | `True`, Buchung nicht mehr gelistet, Zeitfenster frei | wie erwartet | bestanden |
| TC-41 | REQ-05.3, AK-05.3 | Nutzer A versucht Buchung von B zu löschen | `False`, Buchung von B unverändert, Zeitfenster weiterhin belegt | wie erwartet | bestanden |
| TC-42 | REQ-05.3, Entwurf §4 | Nie vergebene ID; zweites Löschen derselben Buchung | `False`; andere Buchung bleibt erhalten | wie erwartet | bestanden |
| TC-43 | Entwurf §5.2 | Bestehende Buchung, erneute Initialisierung | Buchung, Hallen und Zeitfenster unverändert, nichts doppelt | wie erwartet | bestanden |
| TC-44 | NFR-06, QS-06, ADR-03 | Separate Testdatenbank mit vier Zeitfenstern à 90 Minuten (16:00–22:00), Klassen und Methoden unverändert | Neue Zeiten werden geliefert; Buchung des Zeitfensters 4 gelingt; Zeitfenster 5 existiert nicht und wird abgewiesen | wie erwartet | bestanden |

TC-44 ist ein separater Änderbarkeitsnachweis. Der MVP bleibt bei fünf Zeitfenstern à 60 Minuten von 17 bis 22 Uhr.

### 3.1 Anmeldung (REQ-01, Issue #26)

Testorakel: AK-01.1/AK-01.2, UC-01, Entwurf §2.1 und die Entscheidungen des Projektverantwortlichen zu #26 (CSRF mit Flask-WTF, Abmelden, E-Mail-Normalisierung, neutrale Meldung, SECRET_KEY nur aus der Umgebung). Negativfälle enthalten je Variante genau eine ungültige Klasse.

**Abschlusslauf am 06.12.2026** (Claude Code, Branch `req-01-anmeldung`, `.venv` mit Python 3.12.10, Flask 3.1.3, Flask-WTF 1.3.0): Ruff ohne Befunde (Exitcode 0); `pytest -p no:cacheprovider --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **77 passed in 19,42 s**, 0 fehlgeschlagen, Exitcode 0. Davon sind 55 Ausführungen die unveränderten Fälle TC-20 bis TC-44 und 22 Ausführungen die neuen Fälle TC-45 bis TC-57.

**Kontrolllauf nach Review 2** (06.12.2026, Claude Code; Korrekturen R26-11/R26-12): Ruff ohne Befunde; `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **77 passed in 17,11 s**, Exitcode 0; Zeilen 241 / 241, Zweige 24 / 24 (`routes.py` 39 / 39).

**Zählweise:** 13 neue Testfunktionen mit 22 Ausführungen (6 Unit-Funktionen mit 12, 7 Integrationsfunktionen mit 10 Ausführungen). Gesamt: 37 Testfunktionen, 77 Ausführungen. Eine persönliche Ausführung durch den Projektverantwortlichen steht für diesen Stand aus.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-45 | REQ-01.1, AK-01.1 | Attrappe mit zwei Konten; korrekte E-Mail und korrektes Passwort | Das passende Konto wird zurückgegeben (AK-01.1) | wie erwartet | bestanden |
| TC-46 | REQ-01.2, AK-01.2, NFR-03 | Konto demo1; Passwort leer, falsche Groß-/Kleinschreibung, Passwort des anderen Kontos, unvollständig (4 Fälle) | `None` (AK-01.2) | 4/4 wie erwartet | bestanden |
| TC-47 | REQ-01.2, Entscheidung 4 | E-Mail unbekannt, leer, nur Leerzeichen (3 Fälle); Spion auf `check_password_hash` | `None` ohne Ausnahme; genau eine Hashprüfung gegen den Dummy-Hash | 3/3 wie erwartet | bestanden |
| TC-48 | Entscheidung 3 | `" Demo1@Example.TEST "` mit korrektem Passwort | Konto demo1; Repository mit `demo1@example.test` abgefragt | wie erwartet | bestanden |
| TC-49 | Entscheidung 3 (Grenzfall) | korrektes Passwort mit angehängtem Leerzeichen | `None`; das Passwort wird nicht normalisiert | wie erwartet | bestanden |
| TC-50 | Entwurf §2.1, Erweiterung #26 | `angemeldeter_nutzer` mit ID 1 bzw. 999 (2 Fälle) | Konto demo1 bzw. `None` | 2/2 wie erwartet | bestanden |
| TC-51 | UC-01 Schritt 1 | Gast, `GET /anmelden` | 200; Felder `email`, `passwort` und verstecktes CSRF-Token | wie erwartet | bestanden |
| TC-52 | REQ-01.1, AK-01.1 (teilweise) | demo1 meldet sich über `/anmelden?next=https://example.org` an | 302 auf `/` (kein `next`); Session mit `nutzer_id = 1`, ohne E-Mail und Hash; Startseite zeigt „Angemeldet als demo1@example.test“; erneutes `GET /anmelden` → 302 auf `/` | wie erwartet | bestanden |
| TC-53 | REQ-01.2, AK-01.2, Entscheidung 4, NFR-03 | Falsches Passwort bzw. unbekannte E-Mail (2 Fälle) | 200; dieselbe neutrale Meldung; keine `nutzer_id`; kein Hash (`pbkdf2:`) in der Antwort | 2/2 wie erwartet | bestanden |
| TC-54 | CSRF (Entscheidung 1), HTTP-Methode | `POST /anmelden` ohne Token (Gast); `POST /abmelden` ohne Token (angemeldet); `GET /abmelden` (angemeldet) (3 Fälle) | 400 bzw. 400 bzw. 405; Anmeldestatus jeweils unverändert | 3/3 wie erwartet | bestanden |
| TC-55 | Abmelden (Entscheidung 2) | Angemeldet; `POST /abmelden` mit gültigem Token | 302 auf `/`; Session leer; Startseite zeigt Gaststatus und Link „Anmelden“ | wie erwartet | bestanden |
| TC-56 | Entwurf §2.1, Erweiterung #26 | Session mit `nutzer_id = 999` (Konto existiert nicht) | Gaststatus; `nutzer_id` aus der Session entfernt | wie erwartet | bestanden |
| TC-57 | Entscheidung 5 | `create_app()` ohne `HALLENBUCHUNG_SECRET_KEY` und ohne Testkonfiguration; Datenbankpfad unter `tmp_path` | `RuntimeError`; weder Datenbankdatei noch Verzeichnis angelegt (Prüfung vor der Initialisierung) | wie erwartet | bestanden |

**Browserprüfung:** AT-01 wurde zusätzlich automatisiert in Headless Chrome 158 ausgeführt (8/8 Schritte wie erwartet); die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** Gleiche Antwortzeiten werden nicht automatisiert getestet, weil solche Tests zeitabhängig und unzuverlässig wären. TC-47 weist nur nach, dass die Dummy-Prüfung ausgeführt wird; eine informative Messung steht im [Reviewprotokoll #26](reviewprotokoll-26.md). AK-01.1 („darf die Buchungsfunktionen aufrufen“) ist nur für den Anmeldestatus nachgewiesen; die Buchungsfunktionen folgen mit #29.

### 3.2 Hallenübersicht und Stadtfilter (REQ-02, Issue #27)

Testorakel: REQ-02.1/REQ-02.2, AK-02.1/AK-02.2, UC-02 und UC-08 (Besucher ohne Anmeldung; Alternativszenario 3a: leere Ergebnisliste), die Startdaten in `schema.sql` (Nord und Süd in Flensburg, West in Heide) und die dokumentierte Entscheidung zu #27, dass eine leere Stadtangabe keinen Filter bedeutet ([Reviewprotokoll #27](reviewprotokoll-27.md), R27-05). Negativfälle enthalten je Variante genau eine ungültige Klasse.

**Abschlusslauf am 06.12.2026** (Claude Code, Branch `req-02-hallenuebersicht`, nicht committeter Arbeitsstand auf Basis `620e354`, `.venv` mit Python 3.12.10, Flask 3.1.3): Ruff ohne Befunde (Exitcode 0); `pytest -p no:cacheprovider --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **93 passed in 21,68 s**, 0 fehlgeschlagen, Exitcode 0. Davon sind 77 Ausführungen die unveränderten Fälle TC-20 bis TC-57 und 16 Ausführungen die neuen Fälle TC-58 bis TC-67.

**Zählweise:** 10 neue Testfunktionen mit 16 Ausführungen (4 Unit-Funktionen mit 7, 6 Integrationsfunktionen mit 9 Ausführungen). Gesamt: 47 Testfunktionen, 93 Ausführungen. Eine persönliche Ausführung durch den Projektverantwortlichen steht für diesen Stand aus.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-58 | REQ-02.1, AK-02.1 | Attrappe mit drei Hallen in zwei Städten; `hallen_anzeigen(None)` | Alle drei Hallen in der Reihenfolge des Repositorys; Repository einmal ohne Filter abgefragt | wie erwartet | bestanden |
| TC-59 | REQ-02.2, AK-02.2 | Stadt mit zwei Hallen bzw. mit einer Halle (2 Fälle) | Nur die Hallen dieser Stadt; Stadtname unverändert an `liste` weitergegeben | 2/2 wie erwartet | bestanden |
| TC-60 | REQ-02.2, UC-08 3a | Stadt ohne Halle („Kiel“) | Leere Liste ohne Ausnahme | wie erwartet | bestanden |
| TC-61 | Entscheidung zu #27 (R27-05), Grenzwerte | `""`, `"   "`, `" Heide "` (3 Fälle) | Leer und nur Leerzeichen: kein Filter (`liste(None)`); Randleerzeichen entfernt: `liste("Heide")` | 3/3 wie erwartet | bestanden |
| TC-62 | REQ-02.1, AK-02.1, UC-02 | Gast ohne Anmeldung, `GET /` | 200 ohne Weiterleitung; drei Hallen mit Name und Stadt; Flensburg und Heide wählbar; keine Stadt vorausgewählt, kein Zurücksetzen-Link, kein Leerhinweis | wie erwartet | bestanden |
| TC-63 | REQ-02.1, UC-02 (Akteur Nutzer) | Session mit `nutzer_id = 1`, `GET /` | Dieselben drei Hallen; „Angemeldet als demo1@example.test“ sichtbar | wie erwartet | bestanden |
| TC-64 | REQ-02.2, AK-02.2, UC-08 | `GET /?stadt=Flensburg` bzw. `?stadt=Heide` (2 Fälle) | Nur Nord und Süd bzw. nur West; die Stadt bleibt im Auswahlfeld gewählt; Link „Filter zurücksetzen“ vorhanden | 2/2 wie erwartet | bestanden |
| TC-65 | REQ-02.2, UC-02/UC-08 3a | `GET /?stadt=Kiel` | 200; keine Hallenzeile; Hinweis auf das leere Ergebnis; „Gefiltert nach Stadt: Kiel“; Zurücksetzen-Link | wie erwartet | bestanden |
| TC-66 | UC-08, Entscheidung zu #27 | `GET /`, `/?stadt=`, `/?stadt=+++` (3 Fälle) | Alle drei Hallen; kein Zurücksetzen-Link (Filter nicht aktiv) | 3/3 wie erwartet | bestanden |
| TC-67 | Checkliste J5 | `GET /?stadt=<script>x</script>` | Wert nur maskiert (`&lt;script&gt;…`) ausgegeben; keine Hallenzeile | wie erwartet | bestanden |

**Wirksamkeitsproben** (Scratchpad-Kopie, nicht im Repository): Ohne Behandlung der leeren Angabe im Service schlagen 10 der 16 neuen Ausführungen fehl; ignoriert die Route den Filter, schlagen TC-64 (2 Fälle), TC-65 und TC-67 fehl.

**Browserprüfung:** AT-02 wurde automatisiert in Headless Chrome 158 ausgeführt (8/8 Schritte wie erwartet); die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** Der Stadtvergleich ist exakt (Vertrag von `HalleRepository.liste`, TC-30); andere Schreibweisen werden nicht normalisiert (R27-08). Die bestehenden Repository-Tests TC-29 bis TC-31 bleiben der Nachweis auf Datenbankebene.

### 3.3 Zeitfenster und Belegungsstatus (REQ-03, Issue #28)

Testorakel: REQ-03.1/REQ-03.2, AK-03.1/AK-03.2 (Halle A = Demo-Halle Nord, 10.12.2026), UC-03 (Besucher ohne Anmeldung; Alternativszenario 3a: alle belegt ist kein Fehler; Nachbedingung: keine Buchung durch die Anzeige), NFR-01/QS-01, NFR-06/QS-06/ADR-03 und die Startdaten in `schema.sql` (fünf Zeitfenster 17–22 Uhr). Vorhandene Buchungen werden über das echte `SqliteBuchungRepository` angelegt. Negativfälle enthalten je Variante genau eine ungültige Klasse.

**Abschlusslauf am 07.12.2026** (Claude Code, Branch `req-03-zeitfenster`, Arbeitsstand vor dem Commit auf Basis `8c28c23`, `.venv` mit Python 3.12.10, Flask 3.1.3): Ruff ohne Befunde (Exitcode 0); `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **122 passed in 26,32 s**, 0 fehlgeschlagen, Exitcode 0. Davon sind 93 Ausführungen die bestehenden Fälle TC-20 bis TC-67 und 29 Ausführungen die neuen Fälle TC-68 bis TC-85.

**Zählweise:** 18 neue Testfunktionen mit 29 Ausführungen (5 Unit-Funktionen mit 9, 13 Integrationsfunktionen mit 20 Ausführungen). Gesamt: 65 Testfunktionen, 122 Ausführungen. Für #28 angepasst, aber inhaltlich unverändert: Fixture und Attrappe zu TC-58 bis TC-61 (Konstruktor mit drei Repositorys) und das Zeilenmuster zu TC-62 bis TC-67 (dritte Tabellenspalte); siehe [Reviewprotokoll #28](reviewprotokoll-28.md), R28-10. Eine persönliche Ausführung durch den Projektverantwortlichen steht für diesen Stand aus.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-68 | REQ-03.1, ADR-03 | Attrappe mit drei Zeitfenstern à 90 Minuten (nicht MVP); bekannte Halle | Genau diese Zeitfenster in der Reihenfolge des Repositorys; Repository einmal gelesen | wie erwartet | bestanden |
| TC-69 | UC-03 Vorbedingung | Halle 0 bzw. 999 (2 Fälle) | `UngueltigeAuswahlError` bei `zeitfenster_anzeigen` und `halle_anzeigen`; Zeitfenster nicht gelesen | 2/2 wie erwartet | bestanden |
| TC-70 | REQ-03.2, AK-03.2 | Belegt: Halle A, Tag, Nr. 2; Varianten anderes Zeitfenster, andere Halle, anderer Tag (4 Fälle) | `True` nur für die gebuchte Kombination; Anfrage unverändert an das Repository | 4/4 wie erwartet | bestanden |
| TC-71 | UC-03 Schritt 1, Erweiterung #28 (R28-04, freigegeben 07.12.2026) | `halle_anzeigen` mit bekannter ID | Halle mit Name und Stadt | wie erwartet | bestanden |
| TC-72 | ADR-03, Grenzfall | Leere Zeitfenstertabelle | Leere Liste ohne Ausnahme; keine eigenen Zeitfenster im Service | wie erwartet | bestanden |
| TC-73 | REQ-03.1, AK-03.1, UC-03 | Gast; Halle A am 10.12.2026 ohne Buchungen | 200; Hallenname, „Datum: 10.12.2026“, fünf Zeitfenster 17–18 bis 21–22 Uhr in zeitlicher Reihenfolge, alle frei | wie erwartet | bestanden |
| TC-74 | REQ-03.2, AK-03.2 | Buchung 18–19 Uhr (Nr. 2) | Nr. 2 belegt, übrige vier frei | wie erwartet | bestanden |
| TC-75 | REQ-03.2 | Buchungen Nr. 1, 3, 5 | Genau diese belegt, 2 und 4 frei | wie erwartet | bestanden |
| TC-76 | REQ-03.2, UC-03 3a | Alle fünf gebucht | 200; alle belegt; keine Fehlermeldung | wie erwartet | bestanden |
| TC-77 | REQ-03.2, Entwurf §5.1 | Halle A am 10.12. ausgebucht; Abruf Halle B am selben Tag bzw. Halle A am 11.12. (2 Fälle) | Alle fünf frei | 2/2 wie erwartet | bestanden |
| TC-78 | REQ-03, UC-03 (Akteur Nutzer) | Session mit `nutzer_id = 1`; Buchung Nr. 2 | Gleiche Belegung wie für Gäste; Anmeldestatus sichtbar | wie erwartet | bestanden |
| TC-79 | UC-03 Vorbedingung | Halle 0 bzw. 999 (2 Fälle) | 404; Meldung „Diese Halle gibt es nicht.“; keine Zeitfenster | 2/2 wie erwartet | bestanden |
| TC-80 | UC-03 Vorbedingung, R28-07, J5 | `2026-02-30`, `10.12.2026`, `2026-1-05`, `20261210`, `morgen`, `<b>x</b>` (6 Fälle) | 400; genau eine Meldung „Ungültiges Datum …“; keine Zeitfenster; Eingabe nie unmaskiert | 6/6 wie erwartet | bestanden |
| TC-81 | UC-03 Schritt 1 | Halle A ohne Datum | 200; Datumsfeld und „Bitte ein Datum wählen.“; keine Zeitfenster, keine Fehlermeldung | wie erwartet | bestanden |
| TC-82 | UC-03 Nachbedingung | Zwei Buchungen; vier Abrufe (frei, belegt, ungültig, unbekannt) und ein POST | Buchungen beider Nutzer unverändert; POST → 405 | wie erwartet | bestanden |
| TC-83 | UC-03 Schritt 1 | `GET /` | Jede der drei Hallen verlinkt `/hallen/<id>/zeitfenster` | wie erwartet | bestanden |
| TC-84 | NFR-06, QS-06, ADR-03 | Testdatenbank mit vier Zeitfenstern à 90 Minuten (16–22 Uhr, wie TC-44); Code unverändert | Ansicht zeigt genau die vier neuen Zeitfenster, alle frei | wie erwartet | bestanden |
| TC-85 | NFR-01, QS-01, ADR-02 | Genau 1.000 Buchungen; 20 Messungen nach einem Aufwärmabruf (Testclient, `time.perf_counter`) | Korrekte Belegung (Nr. 2 und 4 belegt); jede Messung ≤ 1 s | Median 2,78 ms, Maximum 2,99 ms; Kontrolllauf Median 2,71 ms, Maximum 3,01 ms | bestanden |

**Wirksamkeitsproben** (Scratchpad-Kopie, nicht im Repository): Fragt die Route immer Zeitfenster 1 ab, schlagen 4 Ausführungen fehl; fragt sie immer Halle 1 ab, schlägt TC-77 fehl; ohne Rückvergleich auf die kanonische Datumsform schlägt TC-80 fehl.

**Browserprüfung:** AT-03 wurde automatisiert in Headless Chrome 158 ausgeführt (10/10 Schritte wie erwartet), einschließlich einer informativen Browsermessung zu NFR-01; die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** Die Zeitmessung gilt für die lokale Demonstrationsumgebung (Hardware im [Reviewprotokoll #28](reviewprotokoll-28.md), Abschnitt 4). TC-84 ändert die Zeitfenster einer bereits initialisierten Testdatenbank; zum erneuten Initialisieren siehe R28-09.

### 3.4 Zeitfenster buchen (REQ-04, Issue #29)

Testorakel: REQ-04.1 bis REQ-04.3, AK-04.1 (Halle A = Demo-Halle Nord, 10.12.2026, 18–19 Uhr = Zeitfenster 2), AK-04.2 bis AK-04.4, UC-04 (Hauptszenario; 2a keine gültige Anmeldung; 3a vergangener Tag; 4a bereits belegt; 5a gleichzeitige Versuche – Nummerierung seit der Änderung vom 07.12.2026, vorher 3a/4a für belegt/gleichzeitig), UC-07, Entwurf §2.1 und §3 (Nutzer-ID nur aus der Session; fachliche Fehler getrennt von technischen Fehlern), NFR-02/QS-02, NFR-04/QS-04, NFR-05/QS-05, NFR-06/QS-06/ADR-03 sowie die Startdaten in `schema.sql`. Der Datenbankzustand wird in den Integrationstests direkt per SQL gelesen, nicht über den geprüften Code. Negativfälle enthalten je Variante genau eine ungültige Klasse.

**Äquivalenzklassen und Grenzwerte (TC-01 bis TC-08):** Die Attrappe enthält bewusst vier Zeitfenster à 90 Minuten (Nummern 1 bis 4) statt der MVP-Einteilung. Gültige Klassen: bekannte Halle; hinterlegte Nummer (Grenzwerte erste und letzte Nummer, 1 und 4); freie Kombination aus Halle, Tag und Nummer. Ungültige Klassen: unbekannte Halle; Nummer unter der ersten (0), über der letzten (5, im MVP gültig) und negativ (−1); Kombination bereits belegt; Konflikt erst beim Speichern (UNIQUE). Technischer Datenbankfehler ist keine fachliche Klasse und muss getrennt ankommen.

**Abschlusslauf am 07.12.2026** (Claude Code, Branch `req-04-buchung`, Arbeitsstand vor dem Commit auf Basis `50f9e7d`, `.venv` mit Python 3.12.10, Flask 3.1.3, Flask-WTF 1.3.0): `ruff check --no-cache .` ohne Befunde (Exitcode 0); `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **159 passed in 81,06 s**, 0 fehlgeschlagen, Exitcode 0 (Lauf nach dem zweiten Reviewdurchgang, R29-16). Frühere Läufe vor R29-16 mit gleichem Ergebnis dauerten 160,77 s und 51,06 s; die längsten Einzeltests sind TC-93 (5,38 s) und TC-94 (4,14 s). Die Gesamtlaufzeit schwankt mit der Auslastung der Umgebung und ist kein Testbefund. Davon sind 122 Ausführungen die bestehenden Fälle TC-20 bis TC-85 und 37 Ausführungen die neuen Fälle.

**Zählweise:** 21 neue Testfunktionen mit 37 Ausführungen (8 Unit-Funktionen mit 15, 13 Integrationsfunktionen mit 22 Ausführungen). Gesamt: 86 Testfunktionen, 159 Ausführungen. Bestehende Tests wurden nicht geändert. Eine persönliche Ausführung durch den Projektverantwortlichen steht für diesen Stand aus.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-01 | REQ-04.1, AK-04.1, UC-04, UC-07 | Attrappen; Halle A, Tag, Nr. 2 frei; Nutzer 1 | Genau eine Verfügbarkeitsprüfung, genau ein Speicherversuch mit `id=None` und den übergebenen Werten; Rückgabe mit vergebener ID | wie erwartet | bestanden |
| TC-02 | UC-04 Vorbedingung, Entwurf §2.1 | Halle 99 | `UngueltigeAuswahlError`; weder Prüfung noch Speicherversuch | wie erwartet | bestanden |
| TC-03 | REQ-04.1, ADR-03, NFR-06 | Nummer 1 bzw. 4 (erste und letzte hinterlegte; 2 Fälle) | Buchung gespeichert | 2/2 wie erwartet | bestanden |
| TC-04 | UC-04 Vorbedingung, ADR-03, NFR-06 | Nummer 0, 5, −1 (3 Fälle) | `UngueltigeAuswahlError`; weder Prüfung noch Speicherversuch | 3/3 wie erwartet | bestanden |
| TC-05 | REQ-04.2, AK-04.2, UC-04 4a | Kombination bereits belegt; Nutzer 2 | `ZeitfensterBelegtError`; kein Speicherversuch; Belegung bleibt | wie erwartet | bestanden |
| TC-06 | REQ-04.2, AK-04.4, NFR-04, UC-04 5a | Vorprüfung frei; `speichere` meldet UNIQUE-Konflikt als `ZeitfensterBelegtError` | Derselbe fachliche Fehler erreicht den Aufrufer | wie erwartet | bestanden |
| TC-07 | Entwurf §2.1, §3 | `sqlite3.OperationalError` bei der Prüfung bzw. beim Speichern (2 Fälle) | Derselbe technische Fehler erreicht unverändert den Aufrufer; keine Umdeutung in Belegung | 2/2 wie erwartet | bestanden |
| TC-08 | REQ-04.2, ADR-02 | Belegt: Halle A, Tag, Nr. 2; Anfragen mit anderem Tag, anderer Halle, anderem Zeitfenster, derselben Nutzer-ID mit anderem Zeitfenster (4 Fälle) | Jeweils gebucht, mit der übergebenen Nutzer-ID | 4/4 wie erwartet | bestanden |
| TC-22 | REQ-04.1, AK-04.1, UC-04 | demo1 angemeldet (Formular, CSRF aktiv); POST Halle 1, 10.12.2026, Nr. 2 | 303 zur Zeitfensteransicht desselben Tages; Bestätigung; Nr. 2 belegt und ohne Buchen-Button (Buttons 1, 3, 4, 5); genau eine Buchung für Nutzer 1; Neuladen per GET ohne weitere Buchung und ohne erneute Bestätigung | wie erwartet | bestanden |
| TC-86 | REQ-04.2, AK-04.2, UC-04 4a | demo1 hat gebucht; demo2 bucht dieselbe Kombination | Hinweis „bereits belegt“, keine Bestätigung; Ansicht zeigt belegt; nur die Buchung von Nutzer 1 | wie erwartet | bestanden |
| TC-87 | REQ-04.3, AK-04.3, UC-04 2a | Gast bzw. Session mit unbekannter Nutzer-ID 999 (2 Fälle); gültiges CSRF-Token | 303 zu `/anmelden` mit Hinweis „Zum Buchen bitte zuerst anmelden.“; keine Buchung | 2/2 wie erwartet | bestanden |
| TC-88 | CSRF, Checkliste J1 | angemeldet; POST ohne Token | 400; keine Buchung | wie erwartet | bestanden |
| TC-89 | Arbeitsauftrag #29 (kein GET) | angemeldet; GET auf die Buchungs-URL | 405; keine Buchung | wie erwartet | bestanden |
| TC-90 | REQ-04.3, Entwurf §2.1 | demo1 angemeldet; Formular enthält zusätzlich `nutzer_id=2` | Buchung gehört Nutzer 1 | wie erwartet | bestanden |
| TC-91 | UC-04 Vorbedingung | Halle 99; Nummer 0; Nummer 6; Datum leer; `2026-02-30`; `20261210` (6 Fälle) | Verständlicher Hinweis, keine Bestätigung, keine Buchung | 6/6 wie erwartet | bestanden |
| TC-92 | REQ-04.2, ADR-02 | demo1 hat gebucht; demo2 bucht andere Halle, anderen Tag bzw. anderes Zeitfenster (3 Fälle) | Bestätigung; beide Buchungen bestehen, die erste unverändert | 3/3 wie erwartet | bestanden |
| TC-93 | REQ-04.2, AK-04.4, NFR-04, UC-04 5a | Zwei Testclients (demo1, demo2), je ein Thread, `threading.Barrier` gibt beide POST gleichzeitig frei; 30 Wiederholungen auf je neuem Tag | Je Wiederholung genau eine Bestätigung, genau ein Hinweis „belegt“, kein Serverfehler, genau ein Datensatz für den bestätigten Nutzer; am Ende 30 Datensätze | 30/30 wie erwartet in jedem Lauf (Verteilung der Erfolge und Zahl der Läufe siehe unten) | bestanden |
| TC-94 | REQ-04.2, AK-04.4, NFR-04, ADR-02 | Zwei BuchungService-Instanzen mit echten SQLite-Repositorys; Barrier nach der Vorprüfung, sodass beide „frei“ sehen; 30 Wiederholungen | Je Wiederholung beide Vorprüfungen frei, genau ein Erfolg, genau ein `ZeitfensterBelegtError` aus `speichere`, genau ein Datensatz | 30/30 wie erwartet | bestanden |
| TC-95 | NFR-06, QS-06, ADR-03 | Testdatenbank mit vier Zeitfenstern à 90 Minuten nach `create_app` (R28-09); demo1 bucht Nr. 4, dann Nr. 5 | Nr. 4 gebucht und belegt (Ansicht zeigt genau 1–4); Nr. 5 mit Hinweis abgelehnt; genau eine Buchung | wie erwartet | bestanden |
| TC-96 | Entwurf §2.1, §3 | `speichere` löst `sqlite3.OperationalError` mit internem Text aus | 500 mit allgemeinem Hinweis; weder Bestätigung noch „belegt“, keine internen Details, keine Buchung | wie erwartet | bestanden |
| TC-97 | REQ-04.1, REQ-04.3, UC-04 Auslöser | Nr. 2 belegt; Abruf als Gast und als demo1 | Gast: keine Buchen-Formulare, Anmeldehinweis. Angemeldet: genau für 1, 3, 4, 5 je ein POST-Formular mit CSRF-Token und Datum, ohne `nutzer_id` | wie erwartet | bestanden |
| TC-98 | NFR-02, QS-02, REQ-04.4, Entwurf §2.2, §7 | Anwendungsdatum fest 10.12.2026 (bis zur REQ-04.4-Umsetzung per Monkeypatch von `_heute`, seitdem über die Konfiguration `HEUTE`); Halle ohne Datum | Sieben Datumslinks ab heute in Reihenfolge; der erste Link führt zur Ansicht mit fünf Buchen-Buttons | wie erwartet | bestanden |

**Wiederholte Gleichzeitigkeitsläufe (NFR-04).** **Historischer Nachweis (Prüfstand vor Commit `a5e6306`):** Mit Ausgabe der Verteilung (`pytest -s`) liefen TC-93 und TC-94 in sechs Läufen zu je 30 Wiederholungen, also je 180 Versuchspaare. Erfolge Nutzer A/B in TC-93: 3/27 (Lauf der gesamten Integrationsdatei), 9/21, 5/25 und 10/20 (Einzelläufe mit einer Vorfassung von TC-93 ohne die Zustandsausgabe je Wiederholung), 6/24 und 8/22 (Einzelläufe mit der Fassung von `a5e6306`). TC-94 in allen sechs Läufen 30/30 mit beiden Vorprüfungen „frei“. Jede Wiederholung endete mit genau einer Buchung und genau einer Ablehnung. Zusätzlich liefen beide Tests in den Gesamtläufen (darunter der Abschlusslauf mit 159 passed) mit je 30 Wiederholungen; ihre Verteilung wurde nicht ausgegeben, sie sind oben nicht mitgezählt. Die frühere Angabe „fünf Einzelläufe, 150 Versuchspaare“ war ungenau: Sie ließ den Lauf 6/24 aus und bezeichnete den Lauf 3/27 als Einzellauf (R29-32). Der Datenbankzustand nach jeder Wiederholung des Laufs 8/22 steht im [Reviewprotokoll #29](reviewprotokoll-29.md), Abschnitt 4.2. Die Läufe nach REQ-04.4 stehen in Abschnitt 3.5.

**Wirksamkeitsproben** (Scratchpad-Kopie, nicht im Repository; nur die Testdateien zu #29 ausgeführt): (M1) ohne Vorprüfung `ist_belegt` schlagen TC-01, TC-05, TC-07 (`bei-pruefung`) und TC-94 fehl; TC-93 besteht weiter, weil die UNIQUE-Regel allein Doppelbuchungen verhindert. (M2) Nutzer-ID aus dem Formular: TC-90 schlägt fehl. (M3) ohne Anmeldeprüfung: beide Fälle von TC-87 schlagen fehl. (M4) fest kodierter Bereich 1 bis 5 statt Datenabfrage: TC-04 (`ueber-letzter`) und TC-95 schlagen fehl. (M5) jeder Fehler beim Speichern als „belegt“ gemeldet: TC-07 (`beim-speichern`) und TC-96 schlagen fehl.

**Browserprüfung:** AT-04 wurde automatisiert in Headless Chrome 158 mit echten Mausereignissen ausgeführt (10/10 Schritte wie erwartet, NFR-02: 3 Klicks); die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** TC-93 und TC-94 nutzen den Flask-Testclient bzw. den Service im selben Prozess mit getrennten SQLite-Verbindungen; ein Mehrprozess-Webserver wurde nicht geprüft. Die Datumslinks begannen in diesem Stand beim Systemdatum, und vergangene Tage waren fachlich nicht geregelt (R29-04). Beides ist mit REQ-04.4 überholt, siehe Abschnitt 3.5.

### 3.5 Vergangene Buchungstage (REQ-04.4, Issue #29)

Testorakel: REQ-04.4, AK-04.5 bis AK-04.7 (Szenariodatum: heute ist in Europe/Berlin der 10.12.2026; Halle A, 18–19 Uhr), UC-04 Schritt 3 und Szenario 3a, Entwurf §2.1, §2.2, §3 und §7. Das Anwendungsdatum wird in jedem Test fest vorgegeben, nie über die Systemuhr: Unit-Tests übergeben dem BuchungService den Parameter `heute`, Integrationstests setzen `HEUTE` in `create_app`. Den Hinweistext „Vergangene Tage können nicht gebucht werden.“ prüfen die Tests wörtlich.

**Äquivalenzklassen und Grenzwerte:** Buchungsdatum vor heute (ungültig; Grenzwert gestern = 09.12.2026, dazu ein Jahr zurück); heute (gültig, Grenzwert 10.12.2026); nach heute (gültig, morgen = 11.12.2026). Für den Standard-Datumsgeber: Zeitpunkte kurz nach Mitternacht in Berlin, an denen das UTC-Datum noch der Vortag ist (Winter UTC+1, Sommer UTC+2), sowie 23:59 Uhr in Berlin. Die Uhrzeit eines Zeitfensters ist keine Klasse: Der Service vergleicht nur Kalenderdaten (`date`), sodass „heute, Uhrzeit vorbei“ wie „heute“ behandelt wird.

**Anpassung bestehender Tests (Regression):** Alle Buchungstests mit festen Daten (10.12.2026 und folgende Tage) geben das Anwendungsdatum jetzt fest vor, sonst würden sie nach dem 10.12.2026 an der neuen Regel scheitern. Unit-Tests TC-01 bis TC-08: Fixture und Hilfsfunktion mit `heute=_fester_tag`. Integrationstests: Fixture `app` mit `HEUTE`; TC-94 und TC-96 erzeugen eigene BuchungService-Instanzen und erhalten ebenfalls `heute=_fester_tag`; TC-98 nutzt statt des Monkeypatches von `_heute` (Funktion entfernt) die Konfiguration `HEUTE`. Testorakel und Erwartungen dieser Fälle sind unverändert. Die Tests von #26 bis #28 buchen nicht und prüfen keine Datumslinks; sie verwenden den Standard-Datumsgeber.

**Abschlusslauf am 07.12.2026** (Claude Code, Branch `req-04-buchung`, Arbeitsstand vor dem Commit auf Basis `a5e6306`, `.venv` mit Python 3.12.10, Flask 3.1.3, Flask-WTF 1.3.0, tzdata 2026.6): `ruff check --no-cache .` ohne Befunde (Exitcode 0); erweiterter Ruff-Lauf ohne Befunde (Exitcode 0, siehe [Reviewprotokoll #29](reviewprotokoll-29.md), Abschnitt 5); `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **171 passed in 50,58 s**, 0 fehlgeschlagen, Exitcode 0. Davon 159 Ausführungen der bisherigen Fälle (einschließlich der angepassten) und 12 Ausführungen der neuen Fälle.

**Zählweise:** 7 neue Testfunktionen mit 12 Ausführungen (4 Unit-Funktionen mit 8, 3 Integrationsfunktionen mit 4 Ausführungen). Gesamt: 93 Testfunktionen, 171 Ausführungen. Eine persönliche Ausführung durch den Projektverantwortlichen steht aus.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-99 | REQ-04.4, AK-04.5, UC-04 3a | Attrappen; Anwendungsdatum 10.12.2026; Halle A, Nr. 2 frei; Datum 09.12.2026 bzw. 10.12.2025 (2 Fälle) | `VergangenerTagError` (Unterklasse von `UngueltigeAuswahlError`); weder Halle noch Belegung abgefragt, kein Speicherversuch | 2/2 wie erwartet | bestanden |
| TC-100 | REQ-04.4, AK-04.6, AK-04.7 | Anwendungsdatum 10.12.2026; Datum 10.12. bzw. 11.12.2026 (2 Fälle) | `heute()` liefert 10.12.2026; genau eine Verfügbarkeitsprüfung und genau ein Speicherversuch; Rückgabe mit ID | 2/2 wie erwartet | bestanden |
| TC-101 | REQ-04.4, Entwurf §2.2 | Feste Uhr: 09.12.2026 23:30 UTC, 10.12.2026 22:59 UTC, 30.06.2026 22:30 UTC (3 Fälle); Service ohne `heute` erzeugt | Standardfunktion und `heute()` liefern das Berliner Datum: 10.12., 10.12., 01.07.2026 (nicht das UTC-Datum) | 3/3 wie erwartet | bestanden |
| TC-102 | REQ-04.4, Entwurf §2.2 | Unbekannter Zeitzonenname (wie fehlende Zeitzonendaten); `create_app` mit Testschlüssel | `RuntimeError` mit Hinweis auf `tzdata`; Datenbankdatei nicht angelegt | wie erwartet | bestanden |
| TC-103 | REQ-04.4, AK-04.5, UC-04 3a | Anwendungsdatum 10.12.2026; bestehende Buchung von Nutzer 2 am 09.12., Nr. 3; demo1 sendet (1) das auf der Ansicht vom 09.12. angebotene Formular für Nr. 2 unverändert, (2) einen direkten POST mit `datum=2026-12-09` | Beide: Hinweis „Vergangene Tage können nicht gebucht werden.“, weder Bestätigung noch allgemeiner Auswahlhinweis; Nr. 2 frei; Datenbank enthält unverändert nur die bestehende Buchung | wie erwartet | bestanden |
| TC-104 | REQ-04.4, AK-04.6, AK-04.7, UC-04 | Anwendungsdatum 10.12.2026; demo1 bucht Halle A, Nr. 2 am 10.12. bzw. 11.12.2026 (2 Fälle) | Bestätigung, kein Vergangenheitshinweis; Nr. 2 belegt; genau eine Buchung für Nutzer 1 an diesem Tag | 2/2 wie erwartet | bestanden |
| TC-105 | REQ-04.4, Entwurf §2.2 | Unbekannter Zeitzonenname; Aufruf von `anwendungszeitzone()` | `RuntimeError` mit Hinweis auf `tzdata`; ursprünglicher `ZoneInfoNotFoundError` als Ursache erhalten | wie erwartet | bestanden |

**Wirksamkeitsproben** (Mutationen jeweils kurz in der Arbeitskopie, Original danach aus einer Sicherung zurückgeschrieben; nur die Testdateien zu #29 ohne TC-93/TC-94 ausgeführt): (M6) Datumsprüfung entfernt: TC-99 und TC-103 schlagen fehl. (M7) `<=` statt `<`, also heute abgelehnt: TC-100, TC-104 und alle bestehenden Buchungsfälle am 10.12. schlagen fehl. (M8) Datumsprüfung erst nach der Hallenprüfung: TC-99 schlägt fehl (Halle abgefragt). (M9) Datum in UTC statt Europe/Berlin: TC-101 schlägt fehl. (M10) Datumslinks wieder aus `date.today()`: TC-98 schlägt fehl. (M11) allgemeiner Auswahlhinweis statt des Vergangenheitshinweises: TC-103 schlägt fehl. (M12) keine Zeitzonenprüfung beim Start: TC-102 schlägt fehl. Alle sieben Mutationen wurden erkannt.

**Gleichzeitigkeit und Laufzeit nach der Änderung.** **Aktueller Nachweis (Code von Commit `351bf8a`, REQ-04.4):** TC-93 und TC-94 liefen in sieben Läufen zu je 30 Wiederholungen, also je 210 Versuchspaare, alle wie erwartet: fünf Gesamtläufe ohne Ausgabe der Verteilung (170 passed vor der Ergänzung von TC-105, 171 passed im Abschlusslauf, 171 passed im Kontrolllauf vor dem Commit, 171 passed im Konsistenzlauf, 171 passed im abschließenden Qualitätslauf vor dem Konsistenz-Commit) und zwei Einzelläufe mit `pytest -s` (TC-93 Erfolge Nutzer A/B jeweils 6/24, TC-94 jeweils 30/30). Ein bestandener Lauf bedeutet, dass jede seiner 30 Wiederholungen genau eine Buchung und genau eine Ablehnung ergab. TC-85 (NFR-01) im Einzellauf: Median 2,88 ms, Maximum 3,07 ms. Der Konsistenzlauf vom 07.12.2026 (Code unverändert seit `351bf8a`): Ruff ohne Befunde, 171 passed in 49,68 s, 390/390 Zeilen, 44/44 Zweige, BuchungService allein aus Unit-Tests 8/8 Zweige. Abschließender Qualitätslauf vor dem Konsistenz-Commit am 07.12.2026: Ruff ohne Befunde (auch mit erweitertem Regelsatz), 171 passed in 52,06 s, 390/390 Zeilen, 44/44 Zweige, BuchungService allein aus Unit-Tests 8/8 Zweige (51 passed).

**Browserprüfung:** AT-04 wurde um AK-04.5 bis AK-04.7 erweitert und automatisiert in Headless Chrome 158 mit festem Anwendungsdatum 10.12.2026 ausgeführt (13/13 Schritte wie erwartet); die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** Fehlende Zeitzonendaten werden mit einem unbekannten Zeitzonennamen nachgestellt, nicht durch Deinstallation von `tzdata`. Den tatsächlichen Datumswechsel um Mitternacht prüft TC-101 mit einer festen Uhr, nicht in Echtzeit.

### 3.6 Eigene Buchungen anzeigen und stornieren (REQ-05, Issue #30)

Abschlusslauf am 07.12.2026 (Claude Code, Branch `req-05-buchungsverwaltung`, Arbeitsstand vor dem Commit auf Basis `370c897`): Ruff mit Projektkonfiguration und erweitertem Regelsatz ohne Befunde; `pytest -s --cov=hallenbuchung --cov-branch` → **206 passed in 94,34 s** (171 bisherige und 35 neue Testfälle). Unit-Tests mit Testattrappen in [test_buchungsverwaltung_service.py](../../tests/unit/test_buchungsverwaltung_service.py): Hallen- und Zeitfenster-Repository sowie der Datumsgeber lösen bei jedem Aufruf einen Fehler aus. Integrationstests in [test_buchungsverwaltung_routen.py](../../tests/integration/test_buchungsverwaltung_routen.py): Flask-Testclient, isolierte SQLite-Datenbank, aktiver CSRF-Schutz, Anwendungsdatum über `HEUTE` fest auf den 10.12.2026; der Datenbankzustand wird direkt per SQL gelesen.

Testorakel: REQ-05.1 bis REQ-05.3, AK-05.1 bis AK-05.3, UC-05 (Hauptszenario, 2a, 3a, 3b), UC-06 (Hauptszenario, 2a, 2b, 3a), Entwurf §2.1 und §4. Startdaten: Halle 1 „Demo-Halle Nord“ (Flensburg), Halle 3 „Demo-Halle West“ (Heide); Zeitfenster 2 ist 18 bis 19 Uhr.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-09 | REQ-05.2, AK-05.2, UC-05 | Attrappe mit Buchungen von A und B; A storniert eine eigene Buchung | Keine Ausnahme; genau ein Löschversuch mit Buchungs- und Nutzer-ID; Buchung nicht mehr unter den eigenen; Buchung von B unverändert | wie erwartet | bestanden |
| TC-10 | REQ-05.3, AK-05.3, UC-05 3a | A storniert die Buchung von B | `BuchungNichtVerfuegbarError`; Buchung von B besteht unverändert und ist für B sichtbar | wie erwartet | bestanden |
| TC-106 | REQ-05.1, AK-05.1, UC-06 3a | `eigene_buchungen` für Nutzer ohne, mit einer und mit drei Buchungen (3 Fälle, Grenzwerte der Anzahl) | Genau eine Abfrage mit der übergebenen Nutzer-ID; nur eigene Buchungen, nach Datum und Zeitfenster; leer ohne Buchung | 3/3 wie erwartet | bestanden |
| TC-107 | REQ-05.3, UC-05 3b | Nie vergebene ID; bereits stornierte eigene Buchung (2 Fälle) | `BuchungNichtVerfuegbarError` wie bei fremder Buchung; übrige Buchungen unverändert | 2/2 wie erwartet | bestanden |
| TC-108 | Entwurf §2.1, §4 | `sqlite3.OperationalError` beim Anzeigen bzw. Stornieren (2 Fälle) | Dieselbe Ausnahme erreicht den Aufrufer, kein `BuchungNichtVerfuegbarError`; keine Buchung entfernt | 2/2 wie erwartet | bestanden |
| TC-109 | REQ-05.2, Entwurf §4 | Eigene Buchung vom 09.12.2026 (vor dem Szenariodatum) stornieren | Erfolg ohne Frist; Datumsgeber, Hallen- und Zeitfenster-Repository werden nicht befragt (REQ-04.4 gilt nur für neue Buchungen) | wie erwartet | bestanden |
| TC-110 | REQ-05.1, AK-05.1, UC-06 | A bucht Nord 10.12. 18 bis 19 Uhr, B bucht West 11.12. 20 bis 21 Uhr; beide öffnen `/buchungen` | A sieht genau „Demo-Halle Nord (Flensburg) · 10.12.2026 · 18:00–19:00“; Halle, Datum, Zeit und ID von B fehlen; B sieht nur seine Buchung | wie erwartet | bestanden |
| TC-111 | REQ-05.1, AK-05.1 | A bucht drei Zeitfenster in ungeordneter Reihenfolge | Alle drei mit je einem Stornieren-Formular, nach Datum und Zeitfenster sortiert | wie erwartet | bestanden |
| TC-112 | REQ-05.1, UC-06 3a | Nur B hat eine Buchung; A öffnet `/buchungen` | 200; Hinweis „Sie haben derzeit keine Buchungen.“; keine Tabelle, kein Stornieren-Formular | wie erwartet | bestanden |
| TC-113 | REQ-05.3, UC-05 2a, UC-06 2a | Gast: GET `/buchungen` bzw. POST mit Gast-CSRF-Token zum Stornieren der Buchung von A (2 Fälle) | 303 zur Anmeldung mit Hinweis „Bitte zuerst anmelden, um Ihre Buchungen zu verwalten.“; keine Buchungsdaten; Datenbank unverändert | 2/2 wie erwartet | bestanden |
| TC-114 | REQ-05.2, AK-05.2, UC-05 | A storniert die eigene Buchung | 303 zu `/buchungen`; Bestätigung; Buchung fehlt in Übersicht und Datenbank; 18 bis 19 Uhr wieder „frei“; Buchung von B unverändert; Neuladen ohne erneute Meldung | wie erwartet | bestanden |
| TC-115 | REQ-05.2, AK-05.2, REQ-04.1 | Nach der Stornierung durch A bucht B dasselbe Zeitfenster | Bestätigung für B; genau eine Buchung an diesem Zeitfenster, sie gehört B | wie erwartet | bestanden |
| TC-116 | REQ-05.3, AK-05.3, UC-05 3a, UC-06 2b | A sendet direkt einen POST zum Stornieren der Buchung von B; zusätzlich mit Formularfeld `nutzer_id=2` (2 Fälle) | Neutraler Hinweis, keine Bestätigung; Datenbank unverändert; Zeitfenster von B „belegt“; keine Daten von B in der Antwort | 2/2 wie erwartet | bestanden |
| TC-117 | REQ-05.3, UC-05 3b | Nie vergebene ID 999; bereits stornierte eigene Buchung; ID 0; Grenzwert 2^63 - 1 (4 Fälle) | Derselbe neutrale Hinweis wie in TC-116; übrige Buchungen unverändert | 4/4 wie erwartet | bestanden |
| TC-118 | REQ-05.3, Entwurf §2.1 | Pfad-ID `abc`, `-1`, `1.5`, 2^63 (4 Fälle, je eine ungültige Klasse) | 404 ohne Serverfehler; Datenbank unverändert | 4/4 wie erwartet | bestanden |
| TC-119 | CSRF, Entwurf §2.1 | POST zum Stornieren der eigenen Buchung ohne bzw. mit falschem Token (2 Fälle) | 400; Buchung besteht weiter | 2/2 wie erwartet | bestanden |
| TC-120 | REQ-05.3, UC-06 2b | GET auf die Stornieren-Adresse der eigenen und der fremden Buchung | Je 405; keine Buchungsdaten; Datenbank unverändert | wie erwartet | bestanden |
| TC-121 | Entwurf §2.1, §4 | Repository mit `sqlite3.OperationalError` (interne Details im Text) beim Anzeigen bzw. Stornieren (2 Fälle) | 500 mit allgemeinem Hinweis; weder Bestätigung noch neutraler Hinweis; keine internen Details; Datenbank unverändert | 2/2 wie erwartet | bestanden |
| TC-122 | REQ-05.2, Entwurf §4 | Zwei Clients desselben Nutzers stornieren dieselbe Buchung gleichzeitig (`threading.Barrier`); 30 Wiederholungen auf je neuem Tag | Je Wiederholung genau eine Bestätigung und ein neutraler Hinweis, kein Serverfehler; Buchung gelöscht | 30/30 wie erwartet in jedem Lauf | bestanden |
| TC-123 | REQ-05.1, UC-06 Auslöser | Gast und angemeldeter Nutzer öffnen Start- und Zeitfensterseite | Link „Meine Buchungen“ nur für Angemeldete | wie erwartet | bestanden |
| TC-124 | NFR-06, QS-06, ADR-03 | Vier Zeitfenster à 90 Minuten (wie TC-95); A bucht Nummer 4 und storniert | Übersicht zeigt 20:30–22:00 aus den Daten; danach alle vier „frei“; ohne Code- oder Template-Änderung | wie erwartet | bestanden |

**Gleichzeitige Stornierungen (TC-122), Läufe auf dem Code dieses Stands:** Einzellauf der Integrationsdatei mit `-s` (Bestätigungen Client 1/2: 1/29), Gesamtlauf ohne Ausgabe der Verteilung (206 passed) und Abschlusslauf mit `-s` (0/30); zusammen 90 Versuchspaare, jedes mit genau einer erfolgreichen Stornierung. Die Verteilung zeigt nur, welche Anfrage zuerst die Schreibsperre erhielt.

**Wirksamkeitsproben** (Mutationen kurz in der Arbeitskopie, Original danach aus einer Sicherung zurückgeschrieben und byteweise verglichen): (M13) `storniere` meldet Erfolg trotz `False`: TC-10, TC-107, TC-116 und TC-117 schlagen fehl. (M14) Nutzer-ID aus dem Formular: TC-116. (M15) Löschen ohne Eigentümerprüfung: TC-114, TC-116, TC-117. (M16) Übersicht ohne Gastprüfung: TC-113. (M17) Pfad-ID ohne Obergrenze: TC-118. (M18) Übersicht mit fremder Nutzer-ID: TC-110 und weitere. (M19) Menüpunkt fehlt: TC-123. (M20) Prüfen und Löschen nicht atomar (mit künstlicher Wartezeit von 50 ms): TC-122. Alle acht Mutationen wurden erkannt (Reviewprotokoll #30, Abschnitt 3).

**Browserprüfung:** AT-05 lief automatisiert in Headless Chrome 158 mit getrennten Browser-Kontexten für Nutzer A und B (12/12 Schritte wie erwartet). AT-04 lief als Regression erneut (13/13, 3 Klicks). Die menschliche Ausführung ist offen ([akzeptanztests.md](akzeptanztests.md)).

**Grenzen:** TC-122 zeigt das Verhalten des atomaren `DELETE` unter Last, ist aber kein formaler Beweis. Ohne die künstliche Wartezeit aus M20 wäre das Zeitfenster einer nicht atomaren Variante sehr klein. TC-108 und TC-121 stellen technische Fehler mit Attrappen bzw. einem abgeleiteten Repository nach.

### 3.7 Abschlusskorrekturen zu #30: zu große IDs und Rückfrage (R30-03, R30-09)

Lauf am 07.12.2026 (Claude Code, Branch `req-05-buchungsverwaltung`, Arbeitsstand auf Basis von `b77feea`): Ruff mit Projektkonfiguration und erweitertem Regelsatz ohne Befunde; `pytest --cov=hallenbuchung --cov-branch` → **216 passed in 103,21 s** (206 bisherige und 10 neue Ausführungen). TC-125 und TC-126 stehen in [test_zeitfenster_routen.py](../../tests/integration/test_zeitfenster_routen.py), TC-127 und TC-128 in [test_buchung_routen.py](../../tests/integration/test_buchung_routen.py), TC-129 in [test_buchungsverwaltung_routen.py](../../tests/integration/test_buchungsverwaltung_routen.py).

Testorakel: Für R30-03 dient der größte INTEGER-Wert von SQLite (2^63 - 1) als unabhängiger Grenzwert; er steht als eigene Konstante im Test und wird nicht aus dem Code importiert. Erwartet wird eine kontrollierte Ablehnung ohne technische Details (Entwurf §3), wie bei ungültigen IDs der Stornieren-Route (TC-118). Für R30-09 gilt der vom Projektverantwortlichen vorgegebene Wortlaut. R30-03 ist ein vorbestehender Fehler aus #28/#29: Vor der Korrektur ergaben IDs ab 2^63 in diesen Routen HTTP 500.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-125 | UC-03 Vorbedingung, R30-03 | Gast: Zeitfensteransicht mit Halle-ID 2^63 ohne Datum, 2^63 mit Datum, 10^30 mit Datum (3 Fälle, je eine ungültige Klasse „zu groß“) | 404; keine Zeitfenster; kein „OverflowError“, „Traceback“ oder „sqlite“ in der Antwort | 3/3 wie erwartet | bestanden |
| TC-126 | UC-03 Vorbedingung, R30-03 | Halle-ID 2^63 - 1 (größter zulässiger Wert, keiner Halle zugeordnet) | Wie jede unbekannte Halle (TC-79): 404 mit „Diese Halle gibt es nicht.“, keine Zeitfenster | wie erwartet | bestanden |
| TC-127 | UC-04 Vorbedingung, R30-03 | Angemeldet, gültiges CSRF-Token: Buchen mit Halle-ID 2^63, Halle-ID 10^30 bzw. Zeitfenster-Nummer 2^63 (3 Fälle) | 404; keine technischen Details; keine Buchung in der Datenbank | 3/3 wie erwartet | bestanden |
| TC-128 | UC-04 Vorbedingung, R30-03 | Buchen mit Halle-ID 2^63 - 1 bzw. Zeitfenster-Nummer 2^63 - 1 (2 Fälle, Grenzwert) | Wie TC-91: Hinweis „Die gewählte Halle oder das Zeitfenster gibt es nicht.“; keine Bestätigung; keine Buchung | 2/2 wie erwartet | bestanden |
| TC-129 | REQ-05.2, UC-05, R30-09 | A hat zwei Buchungen, B eine; A öffnet `/buchungen` | Je eigener Buchung genau ein POST-Formular an `/buchungen/<id>/stornieren` mit CSRF-Feld, `data-rueckfrage` „Möchtest du diese Buchung wirklich stornieren?“ und `onsubmit` mit `confirm`; keine Formulare für fremde Buchungen; Datenbank unverändert | wie erwartet | bestanden |

Bestätigen und Abbrechen im echten Browser weist der automatisierte Lauf von AT-05 nach (Schritte 6a und 6b, [akzeptanztests.md](akzeptanztests.md)). Der Testclient führt kein JavaScript aus; TC-129 prüft deshalb nur, dass die Rückfrage ausgeliefert wird.

**Wirksamkeitsproben:** (M21) Pfadkonverter ohne Obergrenze, also der Stand vor R30-03: TC-125 und TC-127 schlagen in allen 6 Ausführungen fehl. (M22) Obergrenze um eins zu klein: TC-117, TC-126 und TC-128 schlagen fehl. (M23) `onsubmit` entfernt: TC-129. (M24) anderer Rückfragetext: TC-129. Alle vier wurden erkannt; die Originaldateien wurden danach zurückgeschrieben.

**Regression:** Alle 206 bisherigen Testfälle bestehen unverändert; AT-04 (13/13, 3 Klicks) und AT-05 (13/13) im Browser.

**Grenzen:** Zu große IDs ergeben die englische Standardseite „404 Not Found“ von Werkzeug (R30-13). Nachtrag 09.12.2026: Seit #75 erscheint stattdessen eine deutsche 404-Seite (TC-180). Ohne JavaScript entfällt die Rückfrage; der Server prüft unabhängig davon (R30-14).

### 3.8 Reale Hallenstandorte (nachträgliche Erweiterung, Issue #71)

**Lauf:**

- **Wer, wann, wo:** Claude Code, 07.12.2026, Branch `reale-hallendaten`, Arbeitsstand auf Basis von `f1a2892`.
- **Ruff:** Projektkonfiguration und erweiterter Regelsatz ohne Befunde.
- **pytest:** `pytest --cov=hallenbuchung --cov-branch` → **240 passed in 101,34 s**, davon 216 bisherige und 24 neue Ausführungen.
- **Zählweise:** 16 neue Testfunktionen mit 24 Ausführungen. TC-134 hat 6 parametrisierte Fälle, TC-139 hat 4.
- **Fundort:** [test_reale_hallen.py](../../tests/integration/test_reale_hallen.py). Die Integrationstests nutzen je eine eigene temporäre SQLite-Datenbank und bei Routen den Flask-Testclient mit aktivem CSRF-Schutz und festem Anwendungsdatum 10.12.2026.

**Testorakel:**

- Implementierungsauftrag zu #71: 30 zusätzliche Hallen, PLZ als fünfstellige Zeichenkette, keine Duplikate, bestehende Daten und Buchungen bleiben erhalten, Hinweistext.
- Die dokumentierte Verteilung und die festen IDs 4 bis 33 ([hallendaten-quellen.md](../requirements/hallendaten-quellen.md), Entwurf §5.1 und §5.2).
- REQ-02 bis REQ-05 mit AK-02.1, AK-02.2, AK-04.1 und AK-05.2.
- NFR-01: höchstens 1 s je Anzeige.
- **Unabhängigkeit vom geprüften Code:** Erwartete Hallen und Buchungen liest der Test direkt per SQL, nicht über die Repositorys. Einzelne Hallennamen stehen nicht im Test, damit eine spätere Quellenkorrektur keinen Test ändern muss. Die Zahl je Stadt ist dagegen fest vorgegeben.
- **Simulierte alte Datenbank:** Den Stand vor #71 bildet der Test nach, indem er reale Hallen, Index und die beiden Spalten entfernt (`ALTER TABLE … DROP COLUMN`). Zusätzlich wurde die echte Anwendung auf einer aus `main` erzeugten Datenbank gestartet ([akzeptanztests.md](akzeptanztests.md), AT-06).

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-130 | #71, Entwurf §5.2 | Neue Datenbank | Genau 30 Hallen mit PLZ, IDs 4 bis 33 lückenlos; Verteilung Flensburg 3, Heide 5, Husum 1, Kiel 6, Neumünster 8, Rendsburg 7; Demo-Hallen 1 bis 3 unverändert ohne Anschrift; insgesamt 33 | wie erwartet | bestanden |
| TC-131 | #71, Entwurf §5.1 | Neue Datenbank; zweite Halle mit Name und Stadt einer vorhandenen Halle unter neuer ID einfügen | IDs und (Name, Stadt) eindeutig; Einfügen mit `IntegrityError` abgewiesen | wie erwartet | bestanden |
| TC-132 | #71, REQ-02.1 | Neue Datenbank | Je realer Halle Name, Stadt, PLZ und Adresse nicht leer; Adresse mit Hausnummer (Ziffer); `SqliteHalleRepository.liste()` liefert dieselben Werte wie die direkte Abfrage | 30/30 wie erwartet | bestanden |
| TC-133 | #71 | Neue Datenbank | PLZ jeder realen Halle ist `str` mit genau fünf Ziffern der Leitzone 2; Demo-Hallen `None` | wie erwartet | bestanden |
| TC-134 | #71, Entwurf §5.1 | PLZ einer realen Halle ändern auf `"2476"`, `"247680"`, `"24a68"`, `" 2476"`, `"24768 "`, `""` (6 Fälle, je eine ungültige Klasse: zu kurz, zu lang, Nicht-Ziffer, Leerzeichen vorn, Leerzeichen hinten, leer) | `IntegrityError`; Hallen unverändert | 6/6 wie erwartet | bestanden |
| TC-135 | #71 | Neue Datenbank in nicht vorhandenem Ordner | Ordner und Datei angelegt; Spalten `id, name, stadt, plz, adresse`; eindeutiger Index `halle_name_stadt`; 33 Hallen | wie erwartet | bestanden |
| TC-136 | #71 | Datenbank im Stand vor #71 (nur Demo-Hallen, ohne `plz`/`adresse` und Index) mit einer Buchung; erneute Initialisierung | Spalten ergänzt, 30 reale Hallen hinzugefügt, Demo-Hallen und Buchung unverändert; PLZ-Regel (`'123'`) und Adressregel (`'  '`) auch in der aktualisierten Datenbank wirksam | wie erwartet | bestanden |
| TC-137 | #71, Entwurf §5.2 | Zwei weitere Initialisierungen | Hallen, Zahl der Zeitfenster und Nutzer unverändert; keine Duplikate | wie erwartet | bestanden |
| TC-138 | #71 | Je eine Buchung für eine Demo-Halle und eine reale Halle; erneute Initialisierung | Beide Buchungen mit allen Werten unverändert | wie erwartet | bestanden |
| TC-139 | REQ-02.2, AK-02.2, #71 | Gast; `GET /?stadt=` Husum, Kiel, Neumünster, Rendsburg (4 Fälle) | Stadt im Auswahlfeld vorhanden und gewählt; genau die Hallen der Stadt laut Datenbank (1, 6, 8, 7) mit PLZ, Adresse und Link | 4/4 wie erwartet | bestanden |
| TC-140 | REQ-02.1, AK-02.1, #71 | Gast; `GET /` | Alle 33 Hallen in der Reihenfolge der IDs mit Name, Stadt, PLZ, Adresse und Link; Demo-Hallen mit „–“ und „fiktive Demo-Halle ohne Anschrift“; alle sechs Städte wählbar | wie erwartet | bestanden |
| TC-141 | REQ-03.1, ADR-03, #71 | Gast; Zeitfensteransicht jeder realen Halle am 10.12.2026 | Je Halle die Zeitfenster 1 bis 5, alle „frei“ | 30/30 wie erwartet | bestanden |
| TC-142 | REQ-04.1, AK-04.1, #71 | demo1 angemeldet; Buchen von Zeitfenster 2 einer realen Halle mit gültigem CSRF-Token | Bestätigung „Das Zeitfenster wurde für Sie gebucht.“; genau eine Buchung (10.12.2026, Nutzer 1, Halle, Nr. 2); Nr. 2 „belegt“ | wie erwartet | bestanden |
| TC-143 | REQ-05.1, REQ-05.2, AK-05.2, #71 | Wie TC-142, dann „Meine Buchungen“ und Stornieren | Übersicht zeigt „Name (Stadt)“ der realen Halle; Meldung „Die Buchung wurde storniert. …“; keine Buchung; Nr. 2 wieder „frei“ | wie erwartet | bestanden |
| TC-144 | #71 | Startseite, Anmeldung, Zeitfensteransicht (Gast) und „Meine Buchungen“ (angemeldet) | Jede Seite 200 mit dem Hinweis „Diese Anwendung ist ein Studienprojekt. Die Hallenstandorte sind real, die Verfügbarkeiten und Buchungen werden ausschließlich simuliert.“ und „keine Kooperation mit den Hallenbetreibern“ | 4/4 wie erwartet | bestanden |
| TC-145 | NFR-01, QS-01, #71 | Ungefilterte Übersicht mit 33 Hallen; ein Aufwärmabruf, dann 20 Messungen mit `time.perf_counter` über den Flask-Testclient | Jede Messung ≤ 1 s; 33 Zeilen | Maximum 1,19 ms, Median 0,96 ms | bestanden |

**Begründete Anpassung bestehender Tests:**

- **Anlass:** Die realen Hallen ändern den Bestand der Startdaten, auf dem bisherige Tests aufbauten. Nach dem Einfügen schlugen 13 Ausführungen fehl: TC-62 bis TC-66, TC-29, TC-30 und TC-43.
- **TC-29, TC-30 und TC-62 bis TC-67:** Sie prüfen Anzeige und Filter mit einem kleinen, festen Bestand, zum Beispiel „Kiel ohne Halle“ in TC-60 und TC-65. Ihre Fixtures entfernen nach der Initialisierung die realen Hallen aus der isolierten Testdatenbank, sodass nur die drei Demo-Hallen bleiben. Die Testorakel sind unverändert. Die realen Hallen prüfen TC-130 bis TC-145.
- **TC-43:** Das Orakel für die Hallen ist nicht mehr die feste Liste der drei Demo-Hallen, sondern der vollständige Bestand vor der erneuten Initialisierung. Zusätzlich müssen die Demo-Hallen unverändert am Anfang stehen. Das Orakel ist damit strenger als vorher.
- **Kein Test wurde gelöscht oder abgeschwächt.**

**Wirksamkeitsproben:**

- Neun Mutationen wurden jeweils kurz in die Arbeitskopie eingespielt und danach aus einer Sicherung zurückgeschrieben. Geprüft wurden `test_reale_hallen.py`, `test_hallen_routen.py` und `test_sqlite_repository.py`:
  - (M25) Aufruf der Spaltenergänzung entfernt
  - (M26) vorhandene Spalten erneut hinzufügen
  - (M27) Repository liest PLZ und Adresse nicht
  - (M28) PLZ-Zelle in der Übersicht leer
  - (M29) Hinweistext geändert
  - (M30) Index nicht eindeutig
  - (M31) PLZ-Regel im Schema entfernt
  - (M32) Adressregel der Aktualisierung entfernt
  - (M33) andere ID für eine reale Halle
- **Ergebnis:** Alle neun Mutationen wurden erkannt. M33 überlebte im ersten Durchgang; daraufhin prüft TC-130 zusätzlich die festen IDs 4 bis 33 aus Entwurf §5.2.

**Regression:** Alle 216 bisherigen Ausführungen bestehen; AT-04 (13/13, 3 Klicks) und AT-05 (13/13) im Browser. NFR-05 wurde getrennt gemessen: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch` → 61 passed, 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**.

**Grenzen:**

- Ob die Hallendaten mit der Wirklichkeit übereinstimmen, kann ein automatisierter Test nicht prüfen. Belegt ist das nur durch das Quellenverzeichnis; die menschliche Stichprobe steht aus (AT-06, Schritt 9).
- Der Testclient führt kein JavaScript aus; die Rückfrage beim Stornieren weist AT-06 im Browser nach.

### 3.9 Postleitzahlsuche (nachträgliche Erweiterung, Issue #73)

**Lauf:**

- **Wer, wann, wo:** Claude Code, 07.12.2026, Branch `plz-suche`, Arbeitsstand auf Basis von `bf08a0e`.
- **Ruff:** Projektkonfiguration und erweiterter Regelsatz ohne Befunde.
- **pytest:** `pytest --cov=hallenbuchung --cov-branch` → **297 passed in 109,89 s**, davon 240 bisherige und 57 neue Ausführungen.
- **Zählweise:** 26 neue Testfunktionen mit 57 Ausführungen: 8 Unit-Funktionen mit 30 Ausführungen (TC-146 bis TC-153) und 18 Integrationsfunktionen mit 27 Ausführungen (TC-154 bis TC-171).
- **Fundort:** Unit-Tests mit Testattrappen der drei Repository-Schnittstellen in [test_plz_suche_service.py](../../tests/unit/test_plz_suche_service.py). Das Zeitfenster- und das Buchungs-Repository lösen bei jedem Aufruf einen Fehler aus, weil die Suche sie nicht braucht. Integrationstests mit je eigener temporärer SQLite-Datenbank, bei Routen mit Flask-Testclient, aktivem CSRF-Schutz und festem Anwendungsdatum 10.12.2026, in [test_plz_suche_routen.py](../../tests/integration/test_plz_suche_routen.py).

**Testorakel:**

- REQ-02.3 bis REQ-02.5 und AK-02.3 bis AK-02.7 ([04-1](../requirements/04-1-epics-user-stories.md)) mit den festen Wortlauten der beiden Hinweise.
- Arbeitsauftrag zu #73: genau fünf ASCII-Ziffern, Zeichenkette mit führenden Nullen, Randleerzeichen entfernen, leeres Feld ohne Filter, exakte Suche, UND-Verknüpfung, Status ohne Serverfehler.
- **Unabhängigkeit vom geprüften Code:** Die erwarteten Trefferlisten der Integrationstests liest der Test direkt per SQL. Feste Anzahlen stehen nur dort, wo sie an den Startdaten geprüft sind (33 Hallen; 25813 mit genau einer Halle). Eine Halle mit führender Null gibt es in den realen Daten nicht; TC-156 und TC-163 legen sie nur in der jeweiligen Testdatenbank synthetisch an. Reale Adressen werden nicht verändert.
- **Blackbox:** Äquivalenzklassen gültig (fünf Ziffern, mit führender Null, mit Randleerzeichen), leer (kein Filter) und ungültig. Bei den ungültigen Eingaben enthält jede Variante genau eine ungültige Klasse. Grenzwerte: 4 und 6 Ziffern, 00000 und 99999.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-146 | REQ-02.4, AK-02.3 | `pruefe_postleitzahl`: „25746“, „01067“, „00000“, „99999“, „ 25746 “, Tabulator/Zeilenende um „24768“ (6 Fälle) | Bereinigte Zeichenkette, führende Null erhalten | 6/6 wie erwartet | bestanden |
| TC-147 | REQ-02.4, AK-02.3 | `None`, „“, „   “, Tabulator mit Zeilenende (4 Fälle) | `None` (kein Filter), keine Ausnahme | 4/4 wie erwartet | bestanden |
| TC-148 | REQ-02.4, AK-02.4 | 4 Ziffern, 6 Ziffern, Buchstabe, Bindestrich, Leerzeichen innen, vollbreite Ziffern, arabisch-indische Ziffern, SQL-Text, SQL-Text nach gültiger PLZ, Vorzeichen (10 Fälle) | `UngueltigePostleitzahlError` | 10/10 wie erwartet | bestanden |
| TC-149 | REQ-02.3, AK-02.3 | Service mit Attrappe; PLZ mit zwei Hallen, eine Halle mit ähnlicher PLZ, Demo-Halle ohne PLZ | Genau die beiden Hallen in Repository-Reihenfolge; Repository mit (`None`, PLZ) abgefragt | wie erwartet | bestanden |
| TC-150 | REQ-02.3, AK-02.3, AK-02.5 | PLZ mit genau einer Halle; gültige PLZ ohne Halle | Eine Halle bzw. leere Liste | wie erwartet | bestanden |
| TC-151 | REQ-02.4, AK-02.4, ADR-01 | Ungültige PLZ, auch zusammen mit einer Stadt | Ausnahme; das Repository wird nicht abgefragt | wie erwartet | bestanden |
| TC-152 | REQ-02.3, AK-02.6 | Stadt und passende PLZ; Stadt und PLZ einer anderen Stadt; Stadt mit Randleerzeichen (3 Fälle) | Nur Hallen, die beides erfüllen; sonst leer | 3/3 wie erwartet | bestanden |
| TC-153 | REQ-02.1, REQ-02.2, AK-02.3 | Ohne Filter, leere Felder, nur Stadt, Stadt mit leerer PLZ (4 Fälle) | Verhalten wie vor #73, Demo-Hallen enthalten | 4/4 wie erwartet | bestanden |
| TC-154 | REQ-02.3, AK-02.3 | `SqliteHalleRepository.liste(plz="25746")`, echte Datenbank | Genau die Hallen mit dieser PLZ laut SQL, nach ID; keine Halle mit PLZ NULL | wie erwartet | bestanden |
| TC-155 | REQ-02.3, AK-02.6 | `liste("Kiel", "24118")`, `liste("Heide", "24768")` (2 Fälle) | Nur Hallen mit Stadt und PLZ laut SQL; im zweiten Fall leer | 2/2 wie erwartet | bestanden |
| TC-156 | REQ-02.4, AK-02.3 | Synthetische Halle mit PLZ „01067“ in der Testdatenbank | Treffer mit PLZ „01067“ als Text; „1067“ findet sie nicht | wie erwartet | bestanden |
| TC-157 | Entwurf §2.1 | `liste("x' OR '1'='1", "' OR 1=1 --")` | Keine Halle; Tabelle unverändert | wie erwartet | bestanden |
| TC-158 | REQ-02.3, AK-02.3, AK-02.7 | Gast; `GET /?plz=25746` | 200; genau die Hallen mit 25746 laut SQL (mehr als eine), keine Demo-Halle; Suchfeld mit „25746“; „Gefiltert nach Postleitzahl: 25746“; Link „Filter zurücksetzen“ | 5 Hallen wie laut SQL | bestanden |
| TC-159 | REQ-02.3, AK-02.3 | `GET /?plz=25813` | Genau eine Halle laut SQL | wie erwartet | bestanden |
| TC-160 | REQ-02.5, AK-02.5 | `GET /?plz=99999` | 200; keine Zeile; „Für Ihre Suche wurden keine Sporthallen gefunden.“; kein Hinweis auf ungültige Eingabe | wie erwartet | bestanden |
| TC-161 | REQ-02.4, AK-02.4 | „2574“, „257466“, „25a46“, „25 746“, „-2574“, SQL-Text, vollbreite Ziffern (7 Fälle) | 400 statt 500; „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“; keine Zeile; kein Treffer-Hinweis; kein Traceback; Eingabe im Suchfeld; `aria-invalid="true"` | 7/7 wie erwartet | bestanden |
| TC-162 | REQ-02.4, Entwurf §2.1 | `plz="><script>alert(1)</script>` | 400; Eingabe nur maskiert im Suchfeld, nie als Markup | wie erwartet | bestanden |
| TC-163 | REQ-02.4, AK-02.3 | Synthetische Halle „01067“; `GET /?plz=01067` | Genau diese Halle mit „01067“ | wie erwartet | bestanden |
| TC-164 | REQ-02.4, AK-02.3 | „ 25746 “, Tabulator/Zeilenende um „25746“ (2 Fälle) | Ergebnis wie ohne Leerzeichen; Suchfeld zeigt „25746“ | 2/2 wie erwartet | bestanden |
| TC-165 | REQ-02.4, AK-02.3 | Leeres Feld, nur Leerzeichen (2 Fälle) | 200; alle 33 Hallen mit Demo-Hallen; kein Hinweis, kein PLZ-Filter | 2/2 wie erwartet | bestanden |
| TC-166 | REQ-02.3, AK-02.6 | `GET /?stadt=Kiel&plz=24118` | Nur Hallen mit beidem laut SQL; beide aktiven Filter genannt | wie erwartet | bestanden |
| TC-167 | REQ-02.3, REQ-02.5, AK-02.6 | `GET /?stadt=Heide&plz=24768` | 200; keine Zeile; Hinweis aus AK-02.5 | wie erwartet | bestanden |
| TC-168 | REQ-02.2, AK-02.2 (Regression) | `GET /?stadt=Heide` | Hallen von Heide laut SQL einschließlich Demo-Halle 3; kein PLZ-Filter | wie erwartet | bestanden |
| TC-169 | REQ-02.3, AK-02.7 | Stadt Kiel und PLZ 24118, dann Link „Filter zurücksetzen“ | Alle 33 Hallen; leeres Suchfeld; kein aktiver Filter, kein Link | wie erwartet | bestanden |
| TC-170 | REQ-03 bis REQ-05 (Regression) | demo1; Suche 25746, erste gefundene Halle; Zeitfenster, Buchen Nr. 2, Stornieren | Fünf freie Zeitfenster; Bestätigung, Nr. 2 belegt; Stornierung bestätigt, Nr. 2 wieder frei | wie erwartet | bestanden |
| TC-171 | NFR-01, QS-01 | `GET /?stadt=Heide&plz=25746`; ein Aufwärmabruf, 20 Messungen mit `time.perf_counter` | Jede Messung ≤ 1 s; Treffer vorhanden | Maximum 1,44 ms, Median 1,12 ms | bestanden |

**Angepasste bestehende Tests (ohne Abschwächung):** Die Testattrappen von `HalleRepository` in [test_hallen_service.py](../../tests/unit/test_hallen_service.py), [test_buchung_service.py](../../tests/unit/test_buchung_service.py) und [test_buchungsverwaltung_service.py](../../tests/unit/test_buchungsverwaltung_service.py) haben die erweiterte Signatur `liste(stadt, plz)`. Die Attrappe in `test_hallen_service.py` filtert zusätzlich nach PLZ. Kein Testorakel wurde geändert, kein Test gelöscht.

**Wirksamkeitsproben:** 16 Mutationen wurden jeweils einzeln in die Arbeitskopie eingespielt und danach aus einer Sicherung zurückgeschrieben. Geprüft wurden `tests/unit`, `test_plz_suche_routen.py` und `test_hallen_routen.py`:

| Mutation | Änderung | Erkannt durch |
|---|---|---|
| M34 | `[0-9]{5}` → `\d{5}` | TC-148, TC-161 (Unicode-Ziffern) |
| M35 | `fullmatch` → `match` | TC-148, TC-161 |
| M36 | Kein `strip()` im Service | TC-146, TC-147, TC-149, TC-153 |
| M37 | `if not text` → `if text is None` | 46 Ausführungen, u. a. TC-147, TC-58 bis TC-67 |
| M38 | Service gibt die PLZ nicht an das Repository weiter | TC-149, TC-150, TC-152, TC-158 u. a. |
| M39 | `AND` → `OR` im Repository | TC-155, TC-166, TC-167 |
| M40 | `plz = ?` → Teilwortsuche mit `LIKE` | TC-156 |
| M41 | Status 200 statt 400 bei ungültiger PLZ | TC-161, TC-162 |
| M42 | Route übergibt bei ungültiger PLZ alle Hallen statt `[]` | **nicht erkannt:** keine beobachtbare Wirkung, siehe Nachuntersuchung unten (R73-05) |
| M43 | Route entfernt Randleerzeichen nicht für die Anzeige | TC-164, TC-165 |
| M44 | Link „Filter zurücksetzen“ nur bei Stadtfilter | TC-158 |
| M45 | Kein eigener Hinweis bei PLZ ohne Treffer | TC-160, TC-167 |
| M46 | Suchfeld ohne Wert | TC-158, TC-162, TC-164 |
| M47 | Suchfeld mit `\|safe` | TC-162 |
| M48 | Anderer Text des aktiven PLZ-Filters | TC-158, TC-166 |
| M49 | Ohne `aria-invalid` | TC-161 |

**Ergebnis:** 15 von 16 Mutationen erkannt; M42 wurde nicht erkannt.

**Nachuntersuchung M42 (Abschlusskorrekturen, 07.12.2026):**

- **Ursache:** Die Variable `hallen` wird nur in `start.html` gelesen, und zwar erst im Zweig `{% elif hallen %}` nach `{% if plz_fehler %}`. Andere Templates, Kontextprozessoren oder Hooks verwenden sie nicht (Textsuche in `src/`). Statuscode, Hinweis und HTML sind mit und ohne M42 gleich.
- **Gegenprobe M50:** Nur das Template geschwächt (`{% elif hallen %}` durch `{% endif %}{% if hallen %}` ersetzt), Route unverändert mit `hallen=[]`: ebenfalls nicht erkannt (127 passed). Ohne Hallen bleibt die Liste leer; es entsteht höchstens ein leerer Absatz `<p id="keine-hallen">`, weil im Fehlerfall kein Treffer-Hinweis übergeben wird.
- **M42 und M50 zusammen:** erkannt, TC-161 schlägt in allen 7 Fällen fehl (Hallenzeilen trotz ungültiger Eingabe).
- **Bewertung:** Route und Template sichern AK-02.4 doppelt ab; jede Sicherung allein genügt für das spezifizierte Verhalten. Ein Test, der M42 allein erkennt, müsste den Template-Kontext statt der Ausgabe prüfen und damit die Umsetzung statt der Anforderung. Ein solcher Test wurde bewusst nicht ergänzt. Die Mutationsquote der Wirksamkeitsproben bleibt 15 von 16; M42 und M50 sind einzeln nicht erkennbar, gemeinsam erkannt.

**Regression:** Alle 240 bisherigen Ausführungen bestehen. Im Browser: AT-04 (13/13, 3 Klicks), AT-05 (13/13) und AT-06 (8/8), dazu AT-07 (10/10) neu. NFR-05 wurde getrennt gemessen: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch` → 91 passed, 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**.

**Grenzen:**

- Der Testclient prüft das Verhalten auf einem Desktop-Browser nicht. Bildschirmtastatur und Darstellung auf einem echten Smartphone sind nicht geprüft; AT-07 beobachtet nur die Breite von 390 px in der Emulation.
- `str.strip()` entfernt auch Unicode-Leerzeichen wie das geschützte Leerzeichen am Rand. Eine solche Eingabe gilt nach dem Entfernen als gültig (R73-04).

### 3.10 Professionelles und responsives Webdesign (Issue #75)

**Lauf:**

- **Wer, wann, wo:** Claude Code am 09.12.2026 auf Branch `professionelles-webdesign`, Basis `60c3b44`, mit Windows 10 und Python 3.12.10.
- **Ruff:** Projektkonfiguration und erweiterter Regelsatz ohne Befunde.
- **pytest:** `pytest --cov=hallenbuchung --cov-branch` → **316 passed in 145,42 s**. Davon sind 297 bisherige und 19 neue Ausführungen.
- **Zählweise:** 14 neue Testfunktionen mit 19 Ausführungen: TC-176 mit 4 Fällen, TC-180 mit 3 Fällen, alle übrigen mit je einem.
- **Fundort:** Integrationstests in [test_webdesign.py](../../tests/integration/test_webdesign.py). Jeder Test hat eine eigene temporäre SQLite-Datenbank, Flask-Testclient, aktiven CSRF-Schutz und festes Anwendungsdatum 10.12.2026. Die Hilfsfunktion `_seiten` sammelt alle Seitenvarianten: Start, Filter, ungültige PLZ, Anmeldung, Zeitfenster als Gast und angemeldet, Meine Buchungen mit und ohne Buchung, 404.

**Testorakel:**

- Auftrag des Projektverantwortlichen zu #75 und das [Gestaltungskonzept](../design/gestaltungskonzept.md).
- Offene Befunde R30-12 (Du-Ansprache), R30-13 (deutsche 404-Seite) und R71-06 (schmale Bildschirme).
- Unveränderte Sicherheitsvorgaben aus CLAUDE.md (CSRF, Nutzer-ID nur aus der Session).
- Die erwarteten Hallenlisten und Kennzahlen liest der Test per SQL aus der Testdatenbank, nicht aus dem geprüften Code. TC-178 senkt die Zahl der realen Hallen per `DELETE` und erwartet die neue Zahl.
- Darstellung und Breiten prüft der Testclient nicht. Sie sind mit AT-08 und den Messungen im [Reviewprotokoll #75](reviewprotokoll-75.md), Abschnitt 4, nachgewiesen.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-172 | #75, Gestaltungskonzept §2 | `GET /` und `GET /static/css/hallenbuchung.css` | Alle Seiten binden das lokale Stylesheet und den Viewport-Meta-Tag ein; Stylesheet 200, `text/css`, mit den Farbvariablen aus dem Konzept und `prefers-reduced-motion` | wie erwartet | bestanden |
| TC-173 | #75 (keine Fremdressourcen) | alle Seitenvarianten; die drei SVG-Dateien | Kein `src`, `href` oder `action` mit externer Adresse (`http(s)://`, `//`) und kein `<script>`; SVG-Dateien 200, `image/svg+xml`, ohne Skript und ohne Fremdadresse | wie erwartet | bestanden |
| TC-174 | REQ-01, REQ-05, #75 | Gast bzw. demo1 auf `/` und `/buchungen` | Gast: „Sporthallen“, „Anmelden“; angemeldet: zusätzlich „Meine Buchungen“, „Abmelden“-Formular; `aria-current="page"` auf der aktuellen Seite | wie erwartet | bestanden |
| TC-175 | REQ-02.1, #71, #75 | `GET /` | Eine Karte je Halle (Anzahl per SQL); Name, Stadt, PLZ/Adresse; Abzeichen „Demo-Halle“ genau bei den Hallen ohne PLZ; Link „Zeitfenster anzeigen“ | wie erwartet | bestanden |
| TC-176 | REQ-02, REQ-02.3, #75 | ohne Filter; PLZ 25746; Stadt Husum; PLZ ohne Halle (4 Fälle) | Trefferzahl gleich der SQL-Anzahl, Singular bei 1 („1 Sporthalle gefunden“), Plural sonst | 4/4 wie erwartet | bestanden |
| TC-177 | REQ-02.4, AK-02.4 | `GET /?plz=25a46` | 400; Hinweis; **keine** Trefferzahl und keine Karten | wie erwartet | bestanden |
| TC-178 | #75, NFR-06 | Startdaten; danach reale Halle per `DELETE` entfernt | Kennzahlen (bei den Startdaten 30 reale Sporthallen, 6 Städte) gleich den SQL-Werten; nach dem Löschen der Halle mit der höchsten ID um eins kleiner | wie erwartet | bestanden |
| TC-179 | #71, #75 | alle Seitenvarianten einschließlich 404 und 400 | Studienprojekt-Hinweis genau zweimal (Leiste und Fußzeile); „Die Hallenstandorte sind real“ in der Fußzeile | wie erwartet | bestanden |
| TC-180 | R30-13 | `/gibt-es-nicht`, `/hallen/2^63/zeitfenster`, `/buchungen/abc` (3 Fälle) | 404; deutsche Seite „Seite nicht gefunden“ mit Hauptnavigation und Link zur Übersicht; keine englische Standardseite | 3/3 wie erwartet | bestanden |
| TC-181 | REQ-03, #26, #30 | unbekannte Halle; `GET /abmelden`; POST ohne CSRF-Token | Unverändert: eigene 404-Meldung der Zeitfensterroute; 405; 400 | wie erwartet | bestanden |
| TC-182 | REQ-03.2, REQ-04, #75 | Zeitfenster 2 belegt; Ansicht als Gast und als demo1 | Jeder Slot hat das Wort „Frei“/„Belegt“ und das passende Symbol; „Buchen“ nur bei freien Slots und nur angemeldet | wie erwartet | bestanden |
| TC-183 | R30-12 | alle Seitenvarianten, sichtbarer Text | Keine Sie-Formen (`Sie`, `Ihr`, `Ihre`, `Ihren`, `Ihrem`, `Ihnen` als ganze Wörter); alle Meldungen in der neuen Du-Fassung sichtbar | wie erwartet | bestanden |
| TC-184 | CLAUDE.md (CSRF, Session), NFR-03 | alle POST-Formulare aller Seitenvarianten | Jedes enthält `csrf_token`; keines enthält `nutzer_id` oder `passwort_hash` | wie erwartet | bestanden |
| TC-185 | #75, Gestaltungskonzept §8 | alle Seitenvarianten | `lang="de"`; genau eine `h1`; Sprunglink zu `#inhalt`; jedes `img` mit `alt`; jedes Inline-SVG `aria-hidden="true"`; jedes sichtbare Eingabefeld mit `<label>` | wie erwartet | bestanden |

**Angepasste Bestandstests:** Die Tabellen der Übersicht, der Zeitfenster und der Buchungen wurden durch Karten bzw. Listen ersetzt. Deshalb wurden in sechs Integrationstestdateien die regulären Ausdrücke geändert, die Zeilen aus dem HTML lesen (`HALLENZEILE`, `ZEITFENSTERZEILE`, `BUCHUNGSZEILE`, `TABELLENZEILE`).
- Sie lesen dieselben Werte wie vorher; die Orakel bleiben gleich streng.
- Erwartete Texte wurden nur dort angepasst, wo #75 den Wortlaut bewusst ändert:
  - Du-Form (u. a. TC-112: „Du hast derzeit keine Buchungen.“, TC-160/TC-161: PLZ-Hinweise);
  - Studienprojekt-Hinweis (TC-144);
  - Überschrift der Zeitfensterseite (TC-73).
- Die Tabellen in den Abschnitten 3.1 bis 3.9 geben den Wortlaut zum Zeitpunkt des jeweiligen Laufs wieder; sie wurden nicht rückwirkend geändert.
- Kein Test wurde entfernt.

**Wirksamkeitsproben:** M51 bis M64 (14 Eingriffe), alle erkannt; Einzelheiten im [Reviewprotokoll #75](reviewprotokoll-75.md), Abschnitt 3.

**Regression:** Alle 297 bisherigen Ausführungen bestehen. Im Browser liefen AT-01 (8/8), AT-04 (13/13, 3 Klicks), AT-05 (13/13), AT-06 (8/8) und AT-07 (10/10), dazu AT-08 (18/18) neu.
- AT-02 (1/8) und AT-03 (9/10) zeigen dieselben Abweichungen wie mit den Originalskripten auf `main` (`60c3b44`). Ihre Orakel erwarten den Datenstand vor #71/#73; das ist kein Fehler aus #75.
- NFR-05 wurde getrennt gemessen: 91 passed, 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**.

**Grenzen:**
- Der Testclient prüft HTML, nicht die Darstellung. Farben, Abstände und Umbrüche sind nur in den Browserläufen und Bildschirmfotos von Claude Code geprüft, nicht auf echten Geräten und nicht von einem Menschen.
- TC-185 prüft Grundlagen, keine vollständige Barrierefreiheit.

### 3.11 Entfernen der Demo-Hallen (Abschlusskorrektur zu Issue #75)

Testorakel:
- Abschlusskorrekturauftrag des Projektverantwortlichen vom 09.12.2026:
  - In den regulären Startdaten stehen nur noch die 30 realen Hallen.
  - Bestehende Buchungen gehen nicht verloren.
  - Fiktive Hallen können nicht neu gebucht werden.
  - Die Testkonten und der Hinweis zum Studienprojekt bleiben.
- REQ-02.1 bis REQ-02.5, REQ-04.1, REQ-05.1 und REQ-05.2.
- Entwurf §5.2: feste IDs 4 bis 33.

Die erwarteten Hallen liest jeder Test per SQL aus der Testdatenbank; nur die Zahlen 30 und 6 stammen aus den Startdaten (Entwurf §5.2, [hallendaten-quellen.md](../requirements/hallendaten-quellen.md)). Alle Tests stehen in `tests/integration/test_demo_hallen_entfernt.py` und verwenden eine echte, temporäre SQLite-Datenbank.

| ID | Bezug | Eingabe / Vorbedingung | Erwartetes Ergebnis (Orakel) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-186 | REQ-02.1, Entwurf §5.2 | Neue Datenbank | Genau 30 Hallen, IDs 4 bis 33, alle mit PLZ und Adresse; keine Halle mit dem Namen einer Demo-Halle | wie erwartet | bestanden |
| TC-187 | Auftrag, Entwurf §5.2 | Datenbank im Stand vor dem Entfernen (Demo-Hallen 1 bis 3 und 30 reale Hallen, keine Buchungen); erneute Initialisierung | Genau die drei Demo-Hallen entfernt; reale Hallen, Nutzer und Zeitfenster unverändert | wie erwartet | bestanden |
| TC-188 | REQ-05.1, REQ-05.2, Auftrag | Wie TC-187, aber demo1 hat eine Buchung für Demo-Halle Nord; erneute Initialisierung, dann Anmeldung, „Meine Buchungen“, Stornieren, erneute Initialisierung | Nord und die Buchung bleiben, Süd und West werden entfernt. „Meine Buchungen“ zeigt „Demo-Halle Nord (Flensburg)“, und das Stornieren gelingt. Danach wird Nord bei der nächsten Initialisierung entfernt | wie erwartet | bestanden |
| TC-189 | Entwurf §5.2 | Datenbank wie TC-188; dreimal initialisieren | 31 Hallen ohne Duplikate (IDs eindeutig); die Buchung ist unverändert | wie erwartet | bestanden |
| TC-190 | Auftrag (kein Datenverlust) | Neben den Demo-Hallen eine Halle mit anderem Namen, eine mit Anschrift bzw. eine mit anderer ID, aber gleichem Namen und gleicher Stadt (3 Fälle) | Nur die exakt passenden Demo-Hallen ohne Buchung werden entfernt; die abweichende Halle bleibt | 3/3 wie erwartet | bestanden |
| TC-191 | REQ-04.1, Auftrag | Reguläre Datenbank; angemeldet `GET /hallen/<id>/zeitfenster` und direktes POST zum Buchen mit gültigem CSRF-Token für die IDs 1, 2 und 3 (3 Fälle) | GET: 404 „Diese Halle gibt es nicht.“; POST: Hinweis auf eine ungültige Auswahl, keine Buchung in der Datenbank | 3/3 wie erwartet | bestanden |
| TC-192 | REQ-02.1 bis REQ-02.3, AK-02.7, NFR-06 | Reguläre Datenbank; Gast; `/`, `/?stadt=Flensburg`, `/?plz=25746`, danach Zurücksetzen | 30 Karten, kein Abzeichen und kein Text „Demo-Halle“; „30 Sporthallen gefunden“; Kennzahlen 30 und 6; Studienprojekt-Hinweis vorhanden; Stadtfilter und PLZ-Suche liefern genau die Hallen laut SQL; nach dem Zurücksetzen wieder alle 30 | wie erwartet | bestanden |
| TC-193 | REQ-01 bis REQ-05 | Reguläre Datenbank; demo1 und demo2 melden sich an; demo1 bucht Halle 4, sieht und storniert die Buchung | Beide Testkonten können sich anmelden. Die Buchung erscheint nur bei demo1, nicht bei demo2. Nach dem Stornieren ist das Zeitfenster frei. Der Hinweis zum Studienprojekt ist vorhanden | wie erwartet | bestanden |

**Zählweise:** 8 neue Testfunktionen mit 12 Ausführungen. Gesamt **328 Ausführungen** (bisher 316).

**Angepasste Bestandstests (Begründung):** Seit dem Entfernen fügt `schema.sql` die Demo-Hallen nicht mehr ein. Bestandstests, die Demo-Hallen als festen Testbestand voraussetzen, legen sie deshalb über den Testhelfer `tests/integration/demo_hallen.py` selbst in ihrer isolierten Datenbank an. Der Auftrag erlaubt Demo-Hallen in Testdatenbanken.

| Testfälle | Änderung | Grund |
|---|---|---|
| Fixtures in `test_buchung_routen.py`, `test_buchungsverwaltung_routen.py`, `test_zeitfenster_routen.py`, `test_sqlite_repository.py` und `test_hallen_routen.py` (die Testfälle dieser Dateien) | Demo-Hallen werden in der Testvorrichtung eingefügt | gleicher Testbestand wie bisher; die Orakel bleiben unverändert |
| TC-43 | Erwartet den Bestand vor der erneuten Initialisierung ohne die ungebuchten Demo-Hallen | Die erneute Initialisierung entfernt sie jetzt absichtlich |
| TC-130, TC-135, TC-145 | 30 statt 33 Hallen; TC-130 genau die IDs 4 bis 33 | neue Startdaten |
| TC-136, TC-138, TC-140 | Die Datenbank im Stand vor #71 bzw. der Testbestand enthält die Demo-Hallen über den Testhelfer. TC-136 erwartet, dass die gebuchte Demo-Halle Nord bleibt und die ungebuchten entfernt werden; TC-140 prüft die Kennzeichnung „fiktive Demo-Halle ohne Anschrift“ weiter | Altbestände sind weiterhin möglich (Abschnitt „Umgang mit bestehenden Datenbanken“ im Entwurf §5.2) |
| TC-165, TC-168, TC-169 (`ANZAHL_HALLEN = 30`) | TC-165 und TC-168 fügen die Demo-Hallen selbst ein; TC-169 erwartet 30 | neue Startdaten; TC-165 und TC-168 prüfen weiter den Fall „Halle ohne PLZ“ |
| TC-172 bis TC-185 (`test_webdesign.py`) | Reale Halle 4 statt Halle 1 | Halle 1 gibt es in den regulären Daten nicht mehr |

Kein Test wurde entfernt, übersprungen oder gelockert. Die Tabellen in den Abschnitten 3.1 bis 3.10 geben den Stand zum Zeitpunkt des jeweiligen Laufs wieder (etwa „33 Hallen“ in TC-135, TC-140, TC-145, TC-165 und TC-169). Sie wurden nicht rückwirkend geändert; maßgeblich für den aktuellen Stand sind die Testdateien und diese Tabelle.

**Wirksamkeitsproben:** M65 bis M71 (7 Eingriffe), alle erkannt. Einzelheiten stehen im [Reviewprotokoll #75](reviewprotokoll-75.md), Abschnitt 8.

**Regression und Akzeptanztests:**
- AT-01 bis AT-08 liefen automatisiert, jeweils mit eigener Datenbank: 8/8, 8/8, 10/10, 13/13, 13/13, 8/8, 10/10 und 18/18.
- Für AT-02 und AT-03 wurden die Orakel angepasst; die Begründung steht in [akzeptanztests.md](akzeptanztests.md), Abschnitt „Abschlussläufe“.
- Die menschliche Ausführung steht aus.

### 3.12 Altbuchungen ehemaliger Demo-Hallen und einheitlicher Hinweis (R75-09, R75-11)

Testorakel:
- Auftrag „Letzte Abschlusskorrekturen – Issue #75“ des Projektverantwortlichen vom 09.12.2026:
  - Die reguläre Übersicht zeigt nur die 30 realen Hallen.
  - Ehemalige Demo-Hallen sind nicht neu buchbar, auch nicht über direkte HTTP-Anfragen.
  - Bestehende Buchungen bleiben erhalten, sind sichtbar, eindeutig gekennzeichnet und stornierbar.
  - Nach der letzten Stornierung greift die Bereinigung beim nächsten Start.
  - Reale Hallen und Hallen-IDs bleiben unverändert.
  - Einheitlicher Hinweistext laut Auftrag.
- REQ-02.1 bis REQ-02.3, REQ-04.1, REQ-05.1 bis REQ-05.3; Entwurf §5.2.

Die Unit-Tests verwenden die Testattrappen der Repository-Schnittstellen. Die Integrationstests nutzen eine echte, temporäre SQLite-Datenbank und den Flask-Testclient mit aktivem CSRF-Schutz.

| ID | Bezug | Eingabe / Vorbedingung | Erwartetes Ergebnis (Orakel) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-194 | R75-09, REQ-04.1, NFR-05 | Unit: `buche` für jede der drei ehemaligen Demo-Hallen; die Attrappe liefert sie (3 Fälle) | `UngueltigeAuswahlError`; weder Belegungsprüfung noch Speicherversuch | 3/3 wie erwartet | bestanden |
| TC-195 | R75-09 (Grenzfälle) | Unit: Halle weicht in genau einem Merkmal von Demo-Halle Nord ab: mit PLZ, mit Adresse, anderer Name, andere ID, andere Stadt (5 Fälle) | Buchung gelingt wie in TC-01 | 5/5 wie erwartet | bestanden |
| TC-196 | R75-09, REQ-02.1, REQ-05.1 | Unit: Repository liefert zwei ehemalige Demo-Hallen und eine reale Halle | Übersicht und Stadtfilter nur mit der realen Halle, Filter unverändert weitergegeben; `halle_anzeigen` lehnt die Demo-Hallen ab; `halle_einer_buchung` liefert sie; `zeitfenster_anzeigen` liefert die Zeitfenster; unbekannte ID ungültig | wie erwartet | bestanden |
| TC-197 | R75-09 | Unit: Kennzeichnung `ist_ehemalige_demo_halle` für die drei Demo-Hallen und sechs Abweichungen (9 Fälle) | wahr genau bei den drei exakten Demo-Hallen ohne Anschrift | 9/9 wie erwartet | bestanden |
| TC-198 | R75-09, REQ-02.1 bis REQ-02.3 | Altbestand mit gebuchter Demo-Halle Nord; `/`, `/?plz=`, `/?stadt=&plz=`, `/?stadt=Flensburg` | Genau die realen Hallen laut SQL, ohne Nord und ohne „Demo-Halle“; „30 Sporthallen gefunden“; Kennzahlen 30 und 6; Flensburg mit 3 Treffern | wie erwartet | bestanden |
| TC-199 | R75-09, REQ-04.1 | Alle drei Demo-Hallen in der laufenden Anwendung; demo1 mit gültigem CSRF-Token: Zeitfensteransicht und direkter POST zum Buchen (3 Fälle) | 404 „Diese Halle gibt es nicht.“; Hinweis auf ungültige Auswahl; keine Buchung; Hallen unverändert | 3/3 wie erwartet | bestanden |
| TC-200 | R75-09, R75-11, REQ-05.1, REQ-05.3 | Altbestand; demo1 hat Buchungen in Nord und einer realen Halle | Beide Buchungen sichtbar; nur die Karte von Nord mit „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“; demo2 sieht keine; Datenbank unverändert | wie erwartet | bestanden |
| TC-201 | R75-09, REQ-05.2 | Wie TC-200; demo1 storniert die Buchung in Nord und versucht dann, Nord neu zu buchen; danach Neustart | Stornierung bestätigt, reale Buchung unverändert; neuer Versuch abgelehnt; kein Abzeichen mehr; nach dem Neustart ist Nord entfernt, die reale Buchung bleibt | wie erwartet | bestanden |
| TC-202 | R75-09, REQ-04.1 | Altbestand; zusätzlich „Testhalle Süd“ (ID 2, ohne Anschrift); demo1 bucht eine weitere reale Halle und die Testhalle | Beide Buchungen bestätigt und belegt; genau diese zwei Buchungen kommen hinzu | wie erwartet | bestanden |
| TC-203 | R75-11 | Altbestand; demo1; Übersicht, Stadtfilter, Anmeldung, Zeitfenster einer realen Halle, „Meine Buchungen“ mit Altbuchung, 404 für Nord und für eine unbekannte Adresse | Hinweistext laut Auftrag genau zweimal (Hinweisleiste und Fußbereich), ohne den Satz zu fiktiv gekennzeichneten Hallen | wie erwartet | bestanden |

Ergänzt wurde außerdem TC-188: Die Karte der Altbuchung muss jetzt das Abzeichen tragen.

**Zählweise:** 10 neue Testfunktionen mit 26 Ausführungen (18 Unit, 8 Integration). Gesamt **354 Ausführungen** (bisher 328).

**Angepasste Bestandstests (Begründung):** Bisher nutzten einige Tests die exakten Demo-Hallen als gewöhnliche, buchbare Testhallen. Seit R75-09 sind genau diese Hallen absichtlich unsichtbar und nicht buchbar. Damit die ursprünglichen Testziele erhalten bleiben, legen die Tests jetzt gleichartige „Testhallen“ an. Sie haben dieselben IDs und Städte, keine Anschrift und unterscheiden sich nur im Namen („Testhalle Nord/Süd/West“, `fuege_testhallen_ein` in `tests/integration/demo_hallen.py`). Die exakten Demo-Hallen nutzen weiterhin TC-136, TC-138, TC-186 bis TC-191 und TC-198 bis TC-203.

| Testfälle | Änderung | Grund |
|---|---|---|
| Fixtures von `test_buchung_routen.py`, `test_buchungsverwaltung_routen.py`, `test_zeitfenster_routen.py`, `test_hallen_routen.py` | Testhallen statt Demo-Hallen; erwartete Namen „Testhalle …“. Auch die Prüfungen auf das Fehlen fremder Daten (`"Testhalle" not in`) wurden mit umgestellt, damit sie nicht ins Leere laufen | Testziele unverändert; die Demo-Hallen sind jetzt absichtlich gesperrt |
| TC-140, TC-165, TC-168 | Testhallen ohne Anschrift statt Demo-Hallen | geprüft bleibt die Darstellung bzw. Suche bei Hallen ohne Postleitzahl |
| TC-144, TC-179 | Neuer Hinweistext laut Auftrag; zusätzlich: der frühere Satz zu fiktiven Hallen fehlt | R75-11; das Orakel wird damit strenger |
| TC-192, TC-193 | Neuer Hinweistext | R75-11 |

Kein Test wurde entfernt, übersprungen oder gelockert.
### 3.13 Unit-Tests abschließend geprüft und vervollständigt (Issue #34)

**Gegenstand:** Bestandsaufnahme und Vollständigkeitsprüfung aller Unit-Tests in `tests/unit/` am 09.12.2026 (Branch `unit-tests-34`). Unit-Tests prüfen Services, Prüffunktion und Modell isoliert mit Testattrappen der Repository-Schnittstellen, ohne Datenbank, Flask oder Browser. Einzelheiten, Verfahren und Befunde: [Reviewprotokoll #34](reviewprotokoll-34.md).

**Bestand:** 5 Dateien, **46 Testfunktionen mit 110 Ausführungen** (bisher 45 mit 109):

| Datei | Funktionen | Ausführungen | Testfälle |
|---|---|---|---|
| `test_anmeldung_service.py` | 7 | 13 | TC-45 bis TC-50, TC-204 |
| `test_buchung_service.py` | 14 | 31 | TC-01 bis TC-08, TC-99 bis TC-101, TC-105, TC-194, TC-195 |
| `test_buchungsverwaltung_service.py` | 6 | 10 | TC-09, TC-10, TC-106 bis TC-109 |
| `test_hallen_service.py` | 11 | 26 | TC-58 bis TC-61, TC-68 bis TC-72, TC-196, TC-197 |
| `test_plz_suche_service.py` | 8 | 30 | TC-146 bis TC-153 |

**Ergebnis der Prüfung:**
- Alle fachlichen Regeln der Anmeldung, Hallenübersicht, Postleitzahlsuche, Datumsprüfung, Zeitfenster, Buchung, Stornierung, Berechtigung auf Service-Ebene und der ehemaligen Demo-Hallen haben Unit-Tests mit Äquivalenzklassen, Grenzwerten, Positiv- und Negativfällen.
- Eine Mutationsprobe mit 26 Eingriffen nur gegen die Unit-Tests ergab eine fachliche Lücke: Ein Dummy-Hash mit billigerem Verfahren blieb unbemerkt. Sie ist mit TC-204 geschlossen (R34-01).
- Nicht getestet bleibt, dass bei leerer E-Mail das Repository nicht abgefragt wird. Das ist nach außen nicht beobachtbar und keine Anforderung (R34-02).
- Alle übrigen Tests bleiben unverändert; kein Test wurde entfernt, übersprungen oder gelockert.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-204 | REQ-01.2, AK-01.2, Entscheidung 4 zu #26 | Kontenhashes der Startdaten in `schema.sql`; Dummy-Hash des `AnmeldungService` | Alle Konten nutzen dieselben Hashparameter (Verfahren, Hashfunktion, Iterationen), und der Dummy-Hash beginnt mit genau diesen, damit die Prüfung ohne Konto so aufwendig ist wie mit Konto (Orakel: Startdaten, nicht der Service) | `pbkdf2:sha256:1000000` bei beiden Konten und beim Dummy-Hash | bestanden |

**Unit-Testlauf getrennt (Claude Code, 09.12.2026):** `pytest tests/unit --cov=hallenbuchung --cov-branch` → **110 passed**. `services/anmeldung_service.py` 25 / 25 Anweisungen und 6 / 6 Zweige, `services/buchung_service.py` 40 / 40 und 10 / 10, `services/hallen_service.py` 38 / 38 und 8 / 8, `models.py` 30 / 30, `fehler.py` 5 / 5, `repositories/schnittstellen.py` 27 / 27. Routen, App-Factory und SQLite-Repositorys sind Gegenstand der Integrationstests; über alle Module erreichen die Unit-Tests allein 293 / 485 Anweisungen. NFR-05 getrennt: 10 / 10 Zweige = 100 %. Jede Datei einzeln, umgekehrte Reihenfolge und drei Wiederholungen: jeweils grün.

### 3.14 Integrationstests abschließend geprüft und vervollständigt (Issue #35)

**Gegenstand:** Bestandsaufnahme und Vollständigkeitsprüfung aller Integrationstests in `tests/integration/` am 10.12.2026 (Branch `integrationstests-35`). Integrationstests arbeiten mit einer echten, isolierten SQLite-Datenbank unter `tmp_path` und dem Flask-Testclient mit aktivem CSRF-Schutz. Einzelheiten, Verfahren, Mutationsprobe und Befunde: [Reviewprotokoll #35](reviewprotokoll-35.md).

**Bestand:** 10 Dateien, **154 Testfunktionen mit 251 Ausführungen** (bisher 149 mit 245; einschließlich TC-209 aus den Abschlusskorrekturen). Geändert sind nur `test_sqlite_repository.py` (27 Funktionen, 59 Ausführungen; bisher 24 und 55) und `test_anmeldung_routen.py` (9 und 12; bisher 7 und 10).

**Ergebnis der Prüfung:**
- Datenbank, Repositorys, Anmeldung und Sicherheit, Berechtigung, Hallenübersicht, Zeitfenster, Buchen, Stornieren, ehemalige Demo-Hallen sowie Web- und Fehlerbehandlung haben Integrationstests.
- Eine bewusst begrenzte Mutationsprobe (I01 bis I21 gegen alle Integrationstests, I37 bis I39 gezielt gegen `test_sqlite_repository.py`) ergab vier Lücken in den Tests: Zurückrollen bei Fehlern (I37), UNIQUE `email` und CHECK `nummer > 0` (I38, I39), SameSite des Session-Cookies (I12) und Altdaten der Gast-Session bei der Anmeldung (I17). Sie sind mit TC-205 bis TC-208 geschlossen (R35-01 bis R35-04). I12 und I17 wurden danach nicht erneut als Mutation ausgeführt.
- Die Reihenfolge der Zeitfenster bei nicht chronologischen Nummern (I08, R35-05) ist mit TC-209 abgesichert (Abschlusskorrektur). Die Begrenzung der Mutationsprobe (I22 bis I36, R35-06) hat der Projektverantwortliche akzeptiert.
- Alle übrigen Tests bleiben unverändert; kein Test wurde entfernt, übersprungen oder gelockert.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-205 | Entwurf §3, ADR-02 (atomare Schreibvorgänge) | Initialisierte Testdatenbank; im Kontext `verbindung` wird eine Buchung eingefügt, danach eine `sqlite3.OperationalError` ausgelöst | Die Ausnahme wird weitergegeben; die Buchung ist nicht gespeichert, das Zeitfenster ist frei | Ausnahme weitergegeben; keine Buchung; Zeitfenster frei | bestanden |
| TC-206 | Entwurf §5.1 (`schema.sql`) | Direktes Einfügen (a) eines Kontos mit vorhandener E-Mail `demo1@example.test`, (b) eines Zeitfensters mit Nummer 0 (Grenzwert) | `sqlite3.IntegrityError`; Konto und Zeitfenster unverändert | jeweils `IntegrityError`; Daten unverändert | bestanden (2 Ausführungen) |
| TC-207 | Entscheidung zu #26, Checkliste J2, AT-01 | Gültige Anmeldung demo1 über den Testclient | Genau ein `Set-Cookie` für `session` mit `HttpOnly` und `SameSite=Lax` | wie erwartet | bestanden |
| TC-208 | Entwurf §2.1, Checkliste J2 | Gast-Session mit einem Eintrag `gasteintrag`, danach gültige Anmeldung | Gasteintrag fehlt; `nutzer_id` ist 1 | wie erwartet | bestanden |
| TC-209 | Schnittstelle `ZeitfensterRepository.liste` („in zeitlicher Reihenfolge“), NFR-06, R35-05 | Isolierte Testdatenbank; Zeitfenster 1 (20:00–21:00), 3 (18:00–19:00), 2 (17:00–18:00) in dieser Reihenfolge eingefügt | `liste` liefert die Zeitfenster nach Beginn sortiert: Nummern 2, 3, 1 | 2, 3, 1 | bestanden |

**Integrationstestlauf getrennt (Claude Code, 10.12.2026):** `pytest tests/integration --cov=hallenbuchung --cov-branch` → **250 passed**; 485 / 485 Anweisungen und 65 / 66 Zweige. Der fehlende Zweig (leere E-Mail in `services/anmeldung_service.py`) ist durch den Unit-Test TC-47 abgedeckt (R35-07). NFR-bezogener Teillauf (TC-36, TC-44, TC-53, TC-84, TC-85, TC-93, TC-94, TC-95, TC-122, TC-124, TC-145, TC-171): 14 passed in 28,19 s. Unabhängigkeit und Wiederholbarkeit wurden nicht gesondert ausgeführt (Anweisung: jede Prüfung einmal). Diese Werte stammen aus dem Lauf vor TC-209.

### 3.15 Deutsche Fehlerseite bei abgelehnter CSRF-Prüfung (R26-05, Issue #44)

**Gegenstand:** Behebung von R26-05 am 14.12.2026 (Branch `qualitaetskontrolle-44`). `CSRFProtect` lehnt POST-Anfragen ohne oder mit ungültigem Token weiterhin mit Status 400 ab, bevor eine Route läuft. Neu ist nur die Darstellung: Der Fehlerhandler `anfrage_abgelehnt` in `routes.py` zeigt die deutsche Seite `anfrage_abgelehnt.html` statt der englischen Standardseite „400 Bad Request“. CSRF-Konfiguration, andere 400-Antworten und die 404-Seite sind unverändert. Einzelheiten: [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 3.

**Testdatei und Verfahren:** `tests/integration/test_csrf_fehlerseite.py`, 4 Testfunktionen mit 10 Ausführungen.
- Isolierte SQLite-Datenbank unter `tmp_path`, Flask-Testclient mit **aktivem** CSRF-Schutz (`WTF_CSRF_ENABLED` wird nicht abgeschaltet). Gültige Tokens werden aus den ausgelieferten Formularen gelesen.
- Blackbox: Äquivalenzklassen des Tokens (fehlt, ungültig, gültig) für jede zustandsändernde POST-Route (Anmelden, Abmelden, Buchen, Stornieren); je negativem Test eine ungültige Klasse.
- Regression: Die fachliche 400-Antwort der PLZ-Prüfung bleibt eine eigene Seite.

| ID | Bezug | Vorbedingung / Eingabe | Erwartetes Ergebnis (Quelle) | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|---|
| TC-210 | R26-05, Checkliste J1, REQ-01, REQ-04, REQ-05 | POST ohne Token auf `/anmelden` (Gast) sowie auf Abmelden, Buchen und Stornieren (angemeldet als demo1; beim Stornieren mit vorhandener eigener Buchung) | Status 400; deutsche Seite „Anfrage abgelehnt“ mit Erklärung und Link zur Hallenübersicht; keine englischen oder technischen Texte („Bad Request“, „CSRF“, Werkzeug, Traceback); keine Zustandsänderung (Gast bleibt Gast, Anmeldung bleibt bestehen, Buchungen unverändert); angemeldete Nutzer sehen weiter ihren Anmeldestatus (R26-05, Auftrag zu #44) | wie erwartet | bestanden (4 Ausführungen) |
| TC-211 | R26-05, Checkliste J1, REQ-01, REQ-04, REQ-05 | wie TC-210, aber mit einem nicht signierten, ungültigen Token | wie TC-210 | wie erwartet | bestanden (4 Ausführungen) |
| TC-212 | R26-05, REQ-01, REQ-04, REQ-05 (Regression) | Ablauf mit gültigen Tokens: anmelden, buchen, stornieren, abmelden | Antworten wie bisher (302 bzw. 303); die Buchung entsteht und wird wieder entfernt; am Ende ist die Session leer; die Fehlerseite erscheint nie | wie erwartet | bestanden |
| TC-213 | REQ-02.4, AK-02.4, R26-05 (Abgrenzung) | `/?plz=2574` (vier Ziffern) als Gast | Status 400 mit dem Hinweis aus AK-02.4 auf der Hallenübersicht, nicht die CSRF-Fehlerseite | wie erwartet | bestanden |

**Wirksamkeitsprobe (14.12.2026):** Ohne den Aufruf `lade_angemeldeten_nutzer()` im Handler scheitert TC-210 für Abmelden, Buchen und Stornieren (3 von 4 Ausführungen). Die Tests erkennen also, wenn angemeldete Nutzer auf der Fehlerseite fälschlich als Gast erscheinen. Der Code wurde danach wiederhergestellt.

**Bestehende Tests:** TC-54, TC-88, TC-119 und TC-181 prüfen weiter den Status 400 ohne bzw. mit ungültigem Token. Sie sind unverändert und bestanden.

**Läufe (Claude Code, 14.12.2026):** neue Tests allein 10 passed; vollständiger Lauf und Überdeckung in Abschnitt 4.

## 4. Überdeckung

| Maß | Abschlusslauf 05.12.2026 | Abschlusslauf 06.12.2026 | Bezug |
|---|---|---|---|
| Anweisungs-/Zeilenüberdeckung | 145 von 145 = 100 % | 145 von 145 = 100 % | Paket `hallenbuchung` (Modelle, Fehler und Repositorys) |
| Reine Zweigüberdeckung | 6 von 6 = 100 % | 6 von 6 = 100 % | alle `if`-Zweige; bedingte Ausdrücke (`x if … else None`) zählt coverage.py nicht als Zweige, deshalb prüfen TC-31/TC-33 beide Ausgänge gezielt |
| Kombiniert (coverage.py-Anzeige) | (145 + 6) / (145 + 6) = 100 % | (145 + 6) / (145 + 6) = 100 % | – |

**Abschlusslauf #26 am 06.12.2026** (77 Testfälle, Paket `hallenbuchung` einschließlich App-Factory, Routen und AnmeldungService):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 26 / 26 | 4 / 4 |
| `routes.py` | 38 / 38 | 8 / 8 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 73 / 73 | 0 / 0 |
| **Gesamt** | **240 / 240 = 100 %** | **24 / 24 = 100 %** |

Im Kontrolllauf nach Review 2 hat `routes.py` durch die Konstante aus R26-11 39 Anweisungen; Gesamt 241 / 241 Zeilen und 24 / 24 Zweige, weiterhin 100 %.

**Abschlusslauf #27 am 06.12.2026** (93 Testfälle, zusätzlich HallenService und Hallenübersicht):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 29 / 29 | 4 / 4 |
| `routes.py` | 51 / 51 | 8 / 8 |
| `services/hallen_service.py` | 8 / 8 | 0 / 0 (bedingte Ausdrücke zählt coverage.py nicht; beide Ausgänge mit TC-58 bis TC-61 geprüft) |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 73 / 73 | 0 / 0 |
| **Gesamt** | **264 / 264 = 100 %** | **24 / 24 = 100 %** |

**Abschlusslauf #28 am 07.12.2026** (122 Testfälle, zusätzlich Zeitfensteranzeige):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 29 / 29 | 4 / 4 |
| `routes.py` | 82 / 82 | 14 / 14 |
| `services/hallen_service.py` | 22 / 22 | 2 / 2 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 73 / 73 | 0 / 0 |
| **Gesamt** | **309 / 309 = 100 %** | **32 / 32 = 100 %** |

**Abschlusslauf #29 am 07.12.2026** (159 Testfälle, zusätzlich BuchungService und Buchen):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 33 / 33 | 4 / 4 |
| `routes.py` | 122 / 122 | 18 / 18 |
| `services/buchung_service.py` | 18 / 18 | 6 / 6 |
| `services/hallen_service.py` | 22 / 22 | 2 / 2 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 73 / 73 | 0 / 0 |
| **Gesamt** | **371 / 371 = 100 %** | **42 / 42 = 100 %** |

**NFR-05 (QS-05) – Zweigüberdeckung des BuchungService, getrennt ausgewertet.** Zusätzlich zum Gesamtlauf wurde `buchung_service.py` allein mit den Unit-Tests TC-01 bis TC-08 gemessen (`pytest tests/unit/test_buchung_service.py --cov=hallenbuchung.services.buchung_service --cov-branch`, 15 passed), damit der Wert nicht aus Integrationstests stammt:

| Kennzahl | Wert |
|---|---|
| Mögliche Zweige | 6 (je zwei Ausgänge der drei Entscheidungen: Halle vorhanden, Zeitfenster vorhanden, bereits belegt) |
| Ausgeführte Zweige | 6 |
| Zweigüberdeckung | 6 / 6 = **100 %** (Ziel mindestens 80 %) |
| Nicht ausgeführte Zweige | keine |
| Anweisungen | 18 / 18 |

NFR-05 ist damit **erfüllt**. Der Gesamtlauf weist für `buchung_service.py` dieselben 6 / 6 Zweige aus.

**Abschlusslauf REQ-04.4 am 07.12.2026** (171 Testfälle, zusätzlich Datumsregel und Datumsgeber):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 34 / 34 | 4 / 4 |
| `routes.py` | 123 / 123 | 18 / 18 |
| `services/buchung_service.py` | 34 / 34 | 8 / 8 |
| `services/hallen_service.py` | 22 / 22 | 2 / 2 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 74 / 74 | 0 / 0 |
| **Gesamt** | **390 / 390 = 100 %** | **44 / 44 = 100 %** |

**NFR-05 nach REQ-04.4, getrennt ausgewertet:** `pytest tests/unit/test_buchung_service.py --cov=hallenbuchung.services.buchung_service --cov-branch` (23 passed, nur Unit-Tests TC-01 bis TC-08, TC-99 bis TC-101 und TC-105):

| Kennzahl | Wert |
|---|---|
| Mögliche Zweige | 8 (je zwei Ausgänge der vier Entscheidungen: Datum vor heute, Halle vorhanden, Zeitfenster vorhanden, bereits belegt) |
| Ausgeführte Zweige | 8 |
| Zweigüberdeckung | 8 / 8 = **100 %** (Ziel mindestens 80 %) |
| Nicht ausgeführte Zweige | keine |
| Anweisungen | 34 / 34 (einschließlich des Fehlerpfads fehlender Zeitzonendaten, TC-105) |

NFR-05 bleibt **erfüllt**. Bewertet wird die Zweigüberdeckung des BuchungService allein aus Unit-Tests, nicht die Gesamtüberdeckung des Pakets.

**Abschlusslauf REQ-05 am 07.12.2026** (206 Testfälle, zusätzlich Übersicht und Stornieren):

| Modul | Zeilen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 34 / 34 | 4 / 4 |
| `routes.py` | 153 / 153 | 24 / 24 |
| `services/buchung_service.py` | 39 / 39 | 10 / 10 |
| `services/hallen_service.py` | 22 / 22 | 2 / 2 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 78 / 78 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `datenbank.py`, `schnittstellen.py`) | 74 / 74 | 0 / 0 |
| **Gesamt** | **425 / 425 = 100 %** | **52 / 52 = 100 %** |

**NFR-05 nach REQ-05, getrennt ausgewertet:** `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch` (61 passed, nur Unit-Tests mit Testattrappen, darunter TC-01 bis TC-10, TC-99 bis TC-101, TC-105 bis TC-109):

| Kennzahl | Wert |
|---|---|
| Mögliche Zweige | 10 (je zwei Ausgänge der fünf Entscheidungen: Datum vor heute, Halle vorhanden, Zeitfenster vorhanden, bereits belegt, eigene Buchung gelöscht) |
| Ausgeführte Zweige | 10 |
| Zweigüberdeckung | 10 / 10 = **100 %** (Ziel mindestens 80 %) |
| Nicht ausgeführte Zweige | keine |
| Anweisungen | 39 / 39 |

NFR-05 bleibt **erfüllt**.

**Lauf nach den Abschlusskorrekturen zu #30 am 07.12.2026** (216 Testfälle): `routes.py` 155 / 155 Zeilen und 24 / 24 Zweige; alle übrigen Module unverändert wie oben; **Gesamt 427 / 427 = 100 %** der Anweisungen und **52 / 52 = 100 %** der Zweige. NFR-05 erneut getrennt gemessen (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`, 61 passed): 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf zu #71 am 07.12.2026** (240 Testfälle): `repositories/datenbank.py` 28 / 28 Zeilen und 6 / 6 Zweige (neu: Spaltenergänzung), `repositories/sqlite_repository.py` 79 / 79 und 6 / 6, `models.py` 26 / 26; alle übrigen Module unverändert wie oben; **Gesamt 439 / 439 = 100 %** der Anweisungen und **58 / 58 = 100 %** der Zweige. NFR-05 getrennt gemessen (61 passed): **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf zu #73 am 07.12.2026** (297 Testfälle): `services/hallen_service.py` 32 / 32 Zeilen und 6 / 6 Zweige (neu: Postleitzahlprüfung), `repositories/sqlite_repository.py` 86 / 86 und 8 / 8 (neu: zusammengesetzter Filter), `routes.py` 163 / 163 und 24 / 24, `fehler.py` 5 / 5, `repositories/schnittstellen.py` 27 / 27; alle übrigen Module unverändert wie oben; **Gesamt 465 / 465 = 100 %** der Anweisungen und **64 / 64 = 100 %** der Zweige. NFR-05 getrennt gemessen (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`, 91 passed): 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**. Templates misst `coverage` nicht; ihre Zweige prüfen TC-158 bis TC-169 und die Mutationen M44 bis M49.

**Lauf zu #75 am 09.12.2026** (316 Testfälle): `routes.py` 168 / 168 Zeilen und 24 / 24 Zweige (neu: Kennzahl `_anzahl_reale_hallen`, 404-Handler `nicht_gefunden`); alle übrigen Module unverändert wie oben; **Gesamt 470 / 470 = 100 %** der Anweisungen und **64 / 64 = 100 %** der Zweige. NFR-05 getrennt gemessen (91 passed): 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf nach dem Entfernen der Demo-Hallen (#75) am 09.12.2026** (328 Testfälle): `repositories/datenbank.py` 32 / 32 Zeilen und 6 / 6 Zweige (neu: `_entferne_demo_hallen`); alle übrigen Module unverändert wie oben; **Gesamt 474 / 474 = 100 %** der Anweisungen und **64 / 64 = 100 %** der Zweige. NFR-05 getrennt gemessen (91 passed): 39 / 39 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf nach R75-09/R75-11 (#75) am 09.12.2026** (354 Testfälle): `models.py` 30 / 30 Zeilen (neu: `ist_ehemalige_demo_halle`), `services/hallen_service.py` 38 / 38 und 8 / 8 Zweige (neu: Ausschluss, `halle_einer_buchung`), `services/buchung_service.py` 40 / 40 und 10 / 10; alle übrigen Module unverändert wie oben; **Gesamt 485 / 485 = 100 %** der Anweisungen und **66 / 66 = 100 %** der Zweige. NFR-05 getrennt gemessen (109 passed): 40 / 40 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**. Die neue Bedingung in `buche` ist ein zusammengesetzter Ausdruck im selben Zweig; beide Teilbedingungen prüfen TC-02 und TC-194 gezielt.

**Lauf zu #34 am 09.12.2026** (355 Testfälle, Anwendungscode unverändert): **Gesamt 485 / 485 = 100 %** der Anweisungen und **66 / 66 = 100 %** der Zweige. Unit-Tests getrennt: 110 passed, Werte je Modul in Abschnitt 3.13. NFR-05 getrennt gemessen (110 passed): 40 / 40 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf zu #35 am 10.12.2026** (360 Testfälle, Anwendungscode unverändert): **Gesamt 485 / 485 = 100 %** der Anweisungen und **66 / 66 = 100 %** der Zweige. Integrationstests getrennt: 250 passed, 485 / 485 und 65 / 66 (Abschnitt 3.14). NFR-05 getrennt gemessen (110 passed): 40 / 40 Anweisungen, **10 / 10 Zweige = 100 %**; NFR-05 bleibt **erfüllt**.

**Lauf nach den Abschlusskorrekturen zu #35 am 10.12.2026** (361 Testfälle, neu TC-209, Anwendungscode unverändert): **Gesamt 485 / 485 = 100 %** der Anweisungen und **66 / 66 = 100 %** der Zweige; `services/buchung_service.py` 40 / 40 und 10 / 10 Zweige; NFR-05 bleibt **erfüllt**.

**Abschließende Messung zu #37 am 10.12.2026** (Commit `1698681`, Anwendungscode unverändert; Einzelheiten, Befehle, Werkzeugversionen und Bewertung im [Reviewprotokoll #37](reviewprotokoll-37.md)):

| Modul | Anweisungen | Zweige |
|---|---|---|
| `__init__.py` (create_app) | 34 / 34 | 4 / 4 |
| `routes.py` | 168 / 168 | 24 / 24 |
| `services/buchung_service.py` | 40 / 40 | 10 / 10 |
| `services/hallen_service.py` | 38 / 38 | 8 / 8 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `repositories/sqlite_repository.py` | 86 / 86 | 8 / 8 |
| `repositories/datenbank.py` | 32 / 32 | 6 / 6 |
| übrige Module (`fehler.py`, `models.py`, `schnittstellen.py`) | 62 / 62 | 0 / 0 |
| **Gesamt** | **485 / 485 = 100 %** | **66 / 66 = 100 %** |

- 361 Tests ausgeführt und bestanden (110 Unit, 251 Integration), 0 fehlgeschlagen.
- Keine Coverage-Ausschlüsse und keine eigene Messkonfiguration.
- NFR-05 getrennt gemessen, nur mit den Unit-Tests (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`): 110 passed, 40 / 40 Anweisungen, **10 / 10 Zweige = 100 %** (Soll mindestens 80 %). NFR-05 ist **erfüllt**.
- Alle Werte entsprechen den Referenzwerten aus #35.

**Lauf nach R26-05 (#44) am 14.12.2026** (371 Testfälle, neu TC-210 bis TC-213; geändert: `routes.py` und eine neue Vorlage; Branch `qualitaetskontrolle-44`, vor dem Commit): `routes.py` 173 / 173 Anweisungen und 24 / 24 Zweige (bisher 168 / 168 und 24 / 24); alle übrigen Module wie bei #37; **Gesamt 490 / 490 = 100 %** der Anweisungen und **66 / 66 = 100 %** der Zweige. 371 passed (110 Unit, 261 Integration), 0 fehlgeschlagen. Vergleichslauf auf demselben Branch unmittelbar vor der Änderung: 361 passed, 485 / 485 und 66 / 66. NFR-05 getrennt gemessen (nur Unit-Tests, ausgewertet mit `pruefe_nfr05.py`): 110 passed, **10 / 10 Zweige = 100 %**, **erfüllt**. Die Messung zu #37 oben bleibt der historische Referenzstand.

Die Überdeckung der Läufe vom 05.12. und 06.12. (vor #26) betrifft das damalige Paket `hallenbuchung` (Modelle, Fehler und Repositorys); der Lauf zu #26 zusätzlich App-Factory, Routen und AnmeldungService. Der BuchungService ist erst im Lauf zu #29 enthalten, `eigene_buchungen` und `storniere` erst im Lauf zu #30.

## 5. Wirksamkeitsprobe

Am 04.12.2026 liefen die neuen Tests in einer Scratchpad-Kopie gegen das alte `schema.sql` (Commit 75d448c): 8 Fehlschläge (6× TC-27 ungültige Kalenderdaten, 2× TC-36 nicht verifizierbare Hashes), 43 bestanden. Die Tests erkennen damit die behobenen Mängel.

S-30 (aus dem ChatGPT-Review): Am 05.12.2026 nachgestellt. Mit der Datumsregel ohne Untergrenze wird `0000-01-01` gespeichert, und `date.fromisoformat` meldet beim Lesen „year 0 is out of range“. Mit der korrigierten Regel weist TC-27 diesen Wert ab.

**Entscheidung S-25:** Für den MVP gibt es keinen Datenbank-Trigger gegen sich überschneidende Zeitfenster; TC-34 prüft die festen Startdaten. Direkt in die Datenbank geschriebene, abweichende Zeitfenster (z. B. für NFR-06) sind vorab eigens auf Überschneidungen zu prüfen.

**Mutationsprobe der Unit-Tests (#34, 09.12.2026):** 26 Eingriffe in fachliche Regeln, jeweils nur gegen `tests/unit`. Ohne TC-204 blieben 2 unerkannt (U01, U06); mit TC-204 werden 25 von 26 erkannt. U01 ist begründet hingenommen ([Reviewprotokoll #34](reviewprotokoll-34.md), Abschnitt 4).

**Mutationsprobe der Integrationstests (#35, 10.12.2026), bewusst begrenzt:** I01 bis I21 gegen alle Integrationstests: 18 erkannt, 3 nicht erkannt (I08, I12, I17). I22 bis I36 auf Anweisung des Projektverantwortlichen abgebrochen bzw. nicht ausgeführt. Höchstens drei zusätzliche, gezielte Eingriffe I37 bis I39 nur gegen `test_sqlite_repository.py`: vor TC-205/TC-206 alle unerkannt, danach alle erkannt. I12 und I17 sind mit TC-207 und TC-208 direkt abgesichert, wurden aber nicht erneut als Mutation ausgeführt ([Reviewprotokoll #35](reviewprotokoll-35.md), Abschnitt 4).

## 6. Offene Nachweise

**Hinweis (10.12.2026, #38, R38-03):** Die folgenden Punkte sind fortlaufend je Issue entstanden; ältere Punkte geben ihren damaligen Stand wieder (z. B. „menschliche Ausführung offen“). Den aktuellen Gesamtstand aller Nachweise und offenen Punkte enthält der [Testbericht](testbericht.md), das Vorgehen das [Testkonzept](testkonzept.md).

- Deutsche CSRF-Fehlerseite (R26-05, #44): automatisiert mit TC-210 bis TC-213 nachgewiesen (14.12.2026). Offen sind die menschliche Prüfung des Codes und eine Sichtprüfung der Seite im Browser; ein automatisierter Browserlauf wurde dafür nicht ausgeführt. **Nachtrag 14.12.2026:** Die Browserprüfung (Schritte A bis F) wurde vom Projektverantwortlichen privat durchgeführt und am 14.12.2026 nachträglich als bestanden bestätigt ([Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 3.9). Offen bleibt die menschliche Prüfung des Codes.
- Akzeptanztests (#36): automatisierte Browserläufe AT-01 bis AT-08 (88/88) und Altbestand (5/5) am 10.12.2026 ohne Abweichung ([akzeptanztests.md](akzeptanztests.md), [Reviewprotokoll #36](reviewprotokoll-36.md)). Menschliche Ausführung nach der [Anleitung](anleitung-menschliche-akzeptanztests.md) am 10.12.2026 durch den Projektverantwortlichen: alle browserbezogenen Schritte bestanden, keine Abweichung; teils mit Bildschirmfotos belegt, teils nachträglich persönlich bestätigt. Technische Sonderprüfungen, echte Geräte, Screenreader und ein menschliches Quellcode-Review sind nicht menschlich geprüft (Reviewprotokoll #36, Abschnitt 1a). Die automatisierten Ergebnisse sind unverändert.
- Integrationstests (#35): Bestand, Vollständigkeit und Qualität am 10.12.2026 durch ein KI-Review und Werkzeugläufe geprüft; TC-205 bis TC-208 ergänzt. Abschlusskorrektur: TC-209 (R35-05); R35-06 und R35-07 vom Projektverantwortlichen akzeptiert. Der Abgleich mit der ursprünglichen Aufgabenstellung („Zusammenspiel von Datenbank, Repositories und Web-Anwendung testen. Gleichzeitige Buchungen prüfen.“) ist erledigt ([Reviewprotokoll #35](reviewprotokoll-35.md), Abschnitt 6a; R35-08). Offen sind die menschliche Prüfung, die persönliche Ausführung und die Prüfung des Testkonzepts mit #38 (R34-07).
- Unit-Tests (#34): Bestand, Vollständigkeit und Qualität am 09.12.2026 durch ein KI-Review und Werkzeugläufe geprüft; TC-204 ergänzt. Der Abgleich mit der ursprünglichen Aufgabenstellung („Automatisierte Tests für die Kernlogik einschließlich Äquivalenzklassen und Grenzwerten erstellen.“) ist erledigt ([Reviewprotokoll #34](reviewprotokoll-34.md), Abschnitt 6a). Offen sind die menschliche Prüfung der Unit-Tests, die persönliche Ausführung und die abschließende Prüfung des Testkonzepts mit #38.
- Eigene Buchungen (REQ-05): automatisiert mit TC-09, TC-10 und TC-106 bis TC-129 und einem automatisierten Browserlauf von AT-05 einschließlich Rückfrage nachgewiesen (07.12.2026). Offen ist die menschliche Ausführung von AT-05.
- Zu große Pfad-IDs (R30-03, vorbestehend aus #28/#29): mit TC-125 bis TC-128 nachgewiesen (07.12.2026).
- Buchen (REQ-04): automatisiert mit TC-01 bis TC-08, TC-22 und TC-86 bis TC-98 und einem automatisierten Browserlauf von AT-04 nachgewiesen (07.12.2026); REQ-04.4 mit AK-04.5 bis AK-04.7 automatisiert mit TC-99 bis TC-105 und den AT-04-Schritten 4, 11, 12 und 13 nachgewiesen (07.12.2026). Offen ist die menschliche Ausführung von AT-04 einschließlich der eigenen Klickzählung.
- Anmeldung (REQ-01): automatisiert mit TC-45 bis TC-57 und einem automatisierten Browserlauf von AT-01 nachgewiesen (06.12.2026); offen sind die menschliche Ausführung von AT-01 ([akzeptanztests.md](akzeptanztests.md)); der Teil von AK-01.1, der die Buchungsfunktionen betrifft, ist mit #29 automatisiert nachgewiesen (TC-22, TC-87).
- Hallenübersicht (REQ-02): automatisiert mit TC-58 bis TC-67 und einem automatisierten Browserlauf von AT-02 nachgewiesen (06.12.2026); offen ist die menschliche Ausführung von AT-02.
- Zeitfenster (REQ-03): automatisiert mit TC-68 bis TC-85 und einem automatisierten Browserlauf von AT-03 nachgewiesen (07.12.2026); offen ist die menschliche Ausführung von AT-03.
- NFR-01: mit TC-85 (Testclient) und einer informativen Browsermessung unter den dokumentierten Bedingungen erfüllt (07.12.2026); NFR-06: auf Repository-Ebene (TC-44), in der Anzeige (TC-84) und beim Buchen (TC-03, TC-04, TC-95) nachgewiesen.
- Reale Hallenstandorte (#71): automatisiert mit TC-130 bis TC-145 und einem automatisierten Browserlauf von AT-06 (8/8) nachgewiesen (07.12.2026). Offen sind die menschliche Ausführung von AT-06 und die Stichprobe der Quellen (Schritt 9).
- Postleitzahlsuche (#73): automatisiert mit TC-146 bis TC-171 und einem automatisierten Browserlauf von AT-07 (10/10) nachgewiesen (07.12.2026). Offen sind die menschliche Ausführung von AT-07 und die Prüfung auf einem echten Smartphone.
- Webdesign (#75): automatisiert mit TC-172 bis TC-185 und einem automatisierten Browserlauf von AT-08 (18/18) nachgewiesen (09.12.2026); R30-12, R30-13 und R71-06 erledigt. Offen sind die menschliche Ausführung von AT-08, die Sichtprüfung auf echtem Smartphone und Tablet und eine Prüfung mit Screenreader; eine vollständige Barrierefreiheitsprüfung wurde nicht durchgeführt.
- Entfernen der Demo-Hallen (#75, Abschlusskorrektur): automatisiert mit TC-186 bis TC-193 und den automatisierten Abschlussläufen AT-01 bis AT-08 nachgewiesen (09.12.2026). Offen sind die menschliche Ausführung der Akzeptanztests sowie die Entscheidungen zu R75-09 (gebuchte Alt-Demo-Hallen) und R75-11 (Fußhinweis).
- Altbuchungen ehemaliger Demo-Hallen und einheitlicher Hinweis (#75, letzte Abschlusskorrekturen): Die Entscheidungen zu R75-09 und R75-11 sind getroffen und umgesetzt. Automatisiert nachgewiesen mit TC-194 bis TC-203, den Abschlussläufen AT-01 bis AT-08 und einem Browserlauf mit Altbestand (09.12.2026). Offen sind die menschliche Prüfung dieser Regel, ein eigener Lauf mit einer Datenbank, die noch eine gebuchte Demo-Halle enthält, und die menschliche Ausführung der Akzeptanztests.
- NFR-02: im automatisierten Browserlauf AT-04 mit 3 Klicks nachgewiesen (#29); die sieben Datumslinks hat der Projektverantwortliche am 07.12.2026 freigegeben (R29-02); menschliche Zählung offen. NFR-04: TC-93/TC-94 ohne Doppelbuchung; historisch je 180 protokollierte Versuchspaare in sechs Läufen (Abschnitt 3.4), auf dem Code von `351bf8a` je 210 Versuchspaare in sieben Läufen (Abschnitt 3.5). NFR-05: 100 % Zweigüberdeckung im BuchungService, auch nach REQ-04.4 (8 / 8) und REQ-05 (10 / 10, Abschnitt 4). NFR-06 zusätzlich in der Buchungsübersicht nachgewiesen (TC-124).

---

**KI-Nutzung:** Testentwurf, Implementierung von TC-23 bis TC-44 und diese Dokumentation erstellt mit Claude Code (Opus) am 04./05.12.2026 nach Freigabe durch den Projektverantwortlichen; Ergänzungen zu TC-27, TC-28 und TC-35 nach einem zusätzlichen ChatGPT-Review; Abschlusslauf vom 06.12.2026 durch Claude Code ergänzt. TC-45 bis TC-57 (#26) am 06.12.2026 mit Claude Code (Opus) nach dem freigegebenen Implementierungsplan entworfen, implementiert und dokumentiert. TC-58 bis TC-67 (#27) am 06.12.2026 mit Claude Code (Opus) nach dem Arbeitsauftrag des Projektverantwortlichen entworfen, implementiert und dokumentiert. TC-68 bis TC-85 (#28) am 07.12.2026 ebenso mit Claude Code (Opus). TC-01 bis TC-08, TC-22 und TC-86 bis TC-98 (#29) am 07.12.2026 ebenso mit Claude Code (Opus). TC-99 bis TC-105 und die Anpassung der bestehenden Buchungstests an das feste Anwendungsdatum (REQ-04.4, #29) am 07.12.2026 ebenso mit Claude Code (Opus) nach dem Arbeitsauftrag des Projektverantwortlichen. TC-09, TC-10 und TC-106 bis TC-124 (REQ-05, #30) am 07.12.2026 ebenso mit Claude Code (Opus) nach dem Arbeitsauftrag des Projektverantwortlichen. TC-125 bis TC-129 (Abschlusskorrekturen #30) am 07.12.2026 ebenso nach dem Auftrag „Abschlusskorrekturen – Issue #30“. TC-130 bis TC-145 und die begründete Anpassung von TC-29, TC-30, TC-43 und TC-62 bis TC-67 (#71) am 07.12.2026 ebenso nach dem Implementierungsauftrag zu #71. TC-146 bis TC-171, die Anpassung der Testattrappen an `liste(stadt, plz)` und die Mutationen M34 bis M49 (#73) am 07.12.2026 ebenso nach dem Implementierungsauftrag zu #73. TC-205 bis TC-209 und die Mutationsprobe I01 bis I21 und I37 bis I39 (#35) am 10.12.2026 ebenso nach dem Arbeitsauftrag zu #35. TC-210 bis TC-213 (R26-05, #44) am 14.12.2026 ebenso nach dem Arbeitsauftrag „R26-05 – Deutsche CSRF-Fehlerseite implementieren“, mit Claude Code (Opus 5.5). Die Ergebnisse stammen aus tatsächlichen Testläufen. Die menschliche Prüfung des Quellcodes steht aus.
