# Testfälle – HallenBuchung

**Stand:** Testfälle TC-20 bis TC-44 vom 05.12.2026 (Branch `datenbank-repositories`, Issues #25, #35); Testfälle TC-45 bis TC-57 vom 06.12.2026 (Branch `req-01-anmeldung`, Issue #26). Diese Datei beschreibt die automatisierten Testfälle mit ID, Anforderungsbezug, Vorbedingung/Eingabe, erwartetem Ergebnis (Testorakel), tatsächlichem Ergebnis und Urteil.

## 1. Vorgehen

- **Testorakel:** Erwartete Ergebnisse stammen aus den Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)), dem [Detailentwurf](../design/entwurf.md) §2, §4 und §5 sowie ADR-02/ADR-03, nicht aus dem beobachteten Verhalten des Codes.
- **Blackbox:** Äquivalenzklassen und Grenzwerte, pro negativem Testfall genau eine ungültige Klasse (parametrisierte Fälle).
- **Whitebox:** Zweigüberdeckung mit `pytest --cov=hallenbuchung --cov-branch`; gezielter Test des zuvor ungedeckten Fehlerzweigs (TC-25).
- **Umgebung:** Windows 10, Python 3.12.10 in `.venv`, pytest 9.2.0, pytest-cov 7.1.0, SQLite 3.49.1. Jeder Test verwendet eine eigene temporäre Datenbank (`tmp_path`).
- **Teststufe:** TC-20 bis TC-44 sind Integrationstests der Datenzugriffsschicht mit echter SQLite-Datenbank ([test_sqlite_repository.py](../../tests/integration/test_sqlite_repository.py)). Seit #26: TC-45 bis TC-50 sind Unit-Tests des AnmeldungService mit einer Testattrappe des `NutzerRepository` ([test_anmeldung_service.py](../../tests/unit/test_anmeldung_service.py)); TC-51 bis TC-57 sind Integrationstests über den Flask-Testclient mit isolierter SQLite-Datenbank und aktivem CSRF-Schutz ([test_anmeldung_routen.py](../../tests/integration/test_anmeldung_routen.py)). Der manuelle Akzeptanztest AT-01 steht in [akzeptanztests.md](akzeptanztests.md).

## 2. ID-Vergabe

| Bereich | IDs | Status |
|---|---|---|
| Unit-Tests BuchungService (REQ-04, Äquivalenzklassen/Grenzwerte) | TC-01 bis TC-08 | geplant, offen (Gesamtplan) |
| Eigene Buchung stornieren (Service) | TC-09 | geplant, offen (Gesamtplan) |
| Fremde Buchung ablehnen (Service) | TC-10 | geplant, offen (Gesamtplan) |
| Repository speichert in SQLite | TC-20 | ausgeführt (Gesamtplan) |
| UNIQUE-Regel verhindert Doppelbuchungen | TC-21 | ausgeführt (Gesamtplan) |
| Buchungsseite über Flask-Testclient | TC-22 | geplant, offen (Gesamtplan) |
| Ergänzende Repository-Integrationstests | TC-23 bis TC-44 | neu am 04.12.2026, fortlaufend vergeben |
| Anmeldung REQ-01: Unit-Tests AnmeldungService | TC-45 bis TC-50 | neu am 06.12.2026 (#26), ausgeführt |
| Anmeldung REQ-01: Integrationstests Flask-Testclient | TC-51 bis TC-57 | neu am 06.12.2026 (#26), ausgeführt |

TC-11 bis TC-19 werden nicht verwendet, um Überschneidungen mit dem Gesamtplan auszuschließen.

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

Die Überdeckung der Läufe vom 05.12. und 06.12. (vor #26) betrifft das damalige Paket `hallenbuchung` (Modelle, Fehler und Repositorys); der Lauf zu #26 zusätzlich App-Factory, Routen und AnmeldungService. Der BuchungService ist in keinem Lauf enthalten. **NFR-05** (mindestens 80 % Zweigüberdeckung im BuchungService) ist deshalb noch **nicht messbar**.

## 5. Wirksamkeitsprobe

Am 04.12.2026 liefen die neuen Tests in einer Scratchpad-Kopie gegen das alte `schema.sql` (Commit 75d448c): 8 Fehlschläge (6× TC-27 ungültige Kalenderdaten, 2× TC-36 nicht verifizierbare Hashes), 43 bestanden. Die Tests erkennen damit die behobenen Mängel.

S-30 (aus dem ChatGPT-Review): Am 05.12.2026 nachgestellt. Mit der Datumsregel ohne Untergrenze wird `0000-01-01` gespeichert, und `date.fromisoformat` meldet beim Lesen „year 0 is out of range“. Mit der korrigierten Regel weist TC-27 diesen Wert ab.

**Entscheidung S-25:** Für den MVP gibt es keinen Datenbank-Trigger gegen sich überschneidende Zeitfenster; TC-34 prüft die festen Startdaten. Direkt in die Datenbank geschriebene, abweichende Zeitfenster (z. B. für NFR-06) sind vorab eigens auf Überschneidungen zu prüfen.

## 6. Offene Nachweise

- TC-01 bis TC-10 (Service-Unit-Tests mit Testattrappen) und NFR-05.
- TC-22 (Flask-Testclient) und AK-04.4 auf Service-/Request-Ebene.
- Anmeldung (REQ-01): automatisiert mit TC-45 bis TC-57 und einem automatisierten Browserlauf von AT-01 nachgewiesen (06.12.2026); offen sind die menschliche Ausführung von AT-01 ([akzeptanztests.md](akzeptanztests.md)) und der Teil von AK-01.1, der die Buchungsfunktionen betrifft (#29).
- NFR-01 (Zeitverhalten) und NFR-02 (Klickzahl) erst mit der Oberfläche.

---

**KI-Nutzung:** Testentwurf, Implementierung von TC-23 bis TC-44 und diese Dokumentation erstellt mit Claude Code (Opus) am 04./05.12.2026 nach Freigabe durch den Projektverantwortlichen; Ergänzungen zu TC-27, TC-28 und TC-35 nach einem zusätzlichen ChatGPT-Review; Abschlusslauf vom 06.12.2026 durch Claude Code ergänzt. TC-45 bis TC-57 (#26) am 06.12.2026 mit Claude Code (Opus) nach dem freigegebenen Implementierungsplan entworfen, implementiert und dokumentiert. Die Ergebnisse stammen aus tatsächlichen Testläufen. Die menschliche Prüfung des Quellcodes steht aus.
