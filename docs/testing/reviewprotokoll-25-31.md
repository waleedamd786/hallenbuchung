# Reviewprotokoll – Datenbank und Repositorys (Issues #25, #31, #35)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review 1:** Claude Code (Opus), 04./05.12.2026: Erstbericht, Überarbeitung.
> - **KI-unterstütztes Review 2:** ChatGPT, zusätzliche Prüfung der 21 geänderten und neuen Dateien anhand eines vollständigen Quellcodeexports (vom Projektverantwortlichen am 05.12.2026 gemeldet); Befunde S-30, D-11 und weitere unten.
> - **Werkzeugläufe:** Ruff und pytest, ausgeführt durch Claude Code; Ergebnisse in Abschnitt 1 und 3.
> - **Skriptgestützte Analysen:** Token- und Längenanalysen (Python-Modul `tokenize`, Zeilenlängen) durch Claude Code am 05.12.2026; das Skript liegt nicht im Repository, Methode und Ergebnisse stehen in Abschnitt 4 (B5, C1).
> - **Persönliche Testausführung** durch den Projektverantwortlichen: 51 von 51 Testfällen bestanden, 100 % Überdeckung der bisherigen Datenzugriffsschicht, 15,60 s. Das war der Stand vor den Korrekturen aus Review 2.
> - **Persönliche Testausführung des Endstands** durch den Projektverantwortlichen am 06.12.2026 (Python 3.12.10): Ruff „All checks passed!“; pytest 55 passed in 12,42 s. Überdeckungswerte wurden dabei nicht dokumentiert.
> - **Menschliche Quellcodeprüfung / formale Inspektion:** **ausstehend**. Die Spalte „Menschliche Prüfung“ in Abschnitt 4 füllt der Projektverantwortliche selbst aus; KI-, Werkzeug- und Skriptergebnisse gelten nicht als menschliche Prüfung.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Commit 75d448c „Datenbank und Repositorys implementieren (#25, #31)“ und die Überarbeitung im Arbeitsverzeichnis, Branch `datenbank-repositories` |
| Dateien | `src/hallenbuchung/fehler.py`, `models.py`, `schema.sql`, `repositories/datenbank.py`, `repositories/schnittstellen.py`, `repositories/sqlite_repository.py`, `tests/integration/test_sqlite_repository.py` sowie Konfiguration und Dokumentation |
| Grundlage | [Review-Checkliste](review-checkliste.md) (leere Vorlage), [Coding-Standard](../coding-standard.md), CLAUDE.md, [Detailentwurf](../design/entwurf.md), ADR-01–03, Professorenfeedback 04.12.2026 |
| Ablauf | 04.12. Erstbericht (Claude Code) → Freigabe mit Vorgaben → Überarbeitung 04./05.12. → ChatGPT-Review und persönliche Testausführung → Korrekturen und Abschlussprüfung 05.12. (Claude Code) → Dokumentationskorrekturen und erneuter Abschlusslauf 06.12. (Claude Code) |
| Menschliche Quellcodeprüfung | **ausstehend** |

Schweregrade: **Hoch** = gefährdet Anforderung/Nachweis · **Mittel** = Verstoß gegen CLAUDE.md/Coding-Standard bzw. relevante Lücke · **Niedrig** = Lesbarkeit/Wartbarkeit · **Hinweis** = keine Änderung nötig. Die Zeilenangaben der Befunde S-01 bis D-10 beziehen sich auf Commit 75d448c.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| vorher (75d448c) | Ruff-Standard, keine Projektkonfiguration | 0 Meldungen |
| vorher (75d448c) | erweitert, nur informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79` | **23 Meldungen: 16× E501, 4× D107, 3× PLR2004** |
| nachher (05.12.2026, Abschlusslauf) | Projektkonfiguration `pyproject.toml`: line-length 79, zusätzlich E501 und W505 (max-doc-length 72) | **0 Meldungen** („All checks passed!“) |
| nachher (05.12.2026, Abschlusslauf) | erweitert wie oben, zusätzlich Google-Konvention und max-doc-length 72 | **0 Meldungen** |
| nachher (06.12.2026, Abschlusslauf) | Projektkonfiguration `pyproject.toml` wie oben (`ruff check --no-cache .`); der erweiterte Lauf wurde nicht wiederholt | **0 Meldungen** („All checks passed!“), Exitcode 0 |

**Korrektur des Erstberichts:** Dort stand „23 Meldungen: 19× E501, 4× D107, 3× PLR2004“. Die Einzelzahlen ergaben 26 und widersprachen der Summe. Eine erneute Analyse des Commits 75d448c ergab **16** E501-Meldungen (15 in `sqlite_repository.py`, 1 im Test); die Summe 23 war korrekt.

Während der Überarbeitung meldete Ruff im neuen Testcode SIM117, RUF007, RUF002 und PLR2004; alle wurden behoben.

## 2. Befunde und Umsetzung

### 2.1 Kommentare und Quellcodedokumentation

| ID | Grad | Befund (Kurzform) | Durchgeführte Korrektur | Status |
|---|---|---|---|---|
| S-01 | Mittel | Modulkommentare ohne Autor, Erstellungsdatum, ausführliche Verantwortung | Einheitlicher Modulkopf in allen Python-Modulen, im Test und in `schema.sql`: Zweck, `Autor: waleedamd786`, `Erstellt: 03.12.2026 (Commit 75d448c)`, `Überarbeitet:`, Bezug, KI-Unterstützung | behoben |
| S-02 | Mittel | Schnittstellen-Docstrings ohne Args/Returns/Raises | Google-Docstrings für alle abstrakten Methoden | behoben |
| S-03 | Mittel | `speichere` ohne `Raises` | `Raises:` mit `ValueError`, `ZeitfensterBelegtError`, `sqlite3.IntegrityError` | behoben |
| S-04 | Niedrig | Transaktionssemantik von `verbindung` unklar | Docstring mit Commit/Rollback/Schließen, `Yields`, `Raises`; Blockkommentar zu `with conn` und `finally` | behoben |
| S-05 | Niedrig | `__init__` ohne Docstring (D107) | Docstrings für alle vier Konstruktoren | behoben |
| S-06 | Niedrig | Hilfsfunktionen ohne Docstring | Einzeilige Docstrings und ein Blockkommentar zur ISO-Umwandlung | behoben |
| S-07 | Niedrig | Bedeutung von `id=None` undokumentiert | `Attributes:`-Abschnitte für alle Datenklassen | behoben |
| S-08 | Mittel | Coding-Standard unvollständig | [coding-standard.md](../coding-standard.md) neu gefasst | behoben |
| S-09 | Mittel | Warum UNIQUE trotz `ist_belegt` nicht begründet | Blockkommentar in `speichere`; Kommentar an der UNIQUE-Regel | behoben |
| S-10 | Niedrig | Warum nur UNIQUE übersetzt wird | Blockkommentar im `except`-Zweig | behoben |
| S-11 | Niedrig | Textsortierung `ORDER BY beginn` | Kommentar mit Verweis auf das Schemaformat | behoben |
| S-12 | Niedrig | Schema ohne Kommentare | Kommentare zu Idempotenz, BEGIN/COMMIT, Formaten, UNIQUE, Startdaten, Hash-Erzeugung | behoben |
| S-13 | Niedrig | Magische Zahl `timeout=5.0` | Konstante `SPERR_WARTEZEIT_SEKUNDEN` mit Begründung; `SCHEMA_DATEI` | behoben |
| S-14 | Niedrig | 16 Zeilen > 79 Zeichen | Umgebrochen; Ruff prüft E501 (79) und W505 (72) | behoben |
| S-15 | Hinweis | Hash-Zeilen im Schema > 79 | Begründete Ausnahme im Schemakommentar | dokumentiert |

### 2.2 Technik, Fehlerbehandlung, Integrität

| ID | Grad | Befund (Kurzform) | Durchgeführte Korrektur | Status |
|---|---|---|---|---|
| S-16 | Mittel | Keine reproduzierbaren Abhängigkeiten | `requirements.txt`, `requirements-dev.txt`, `pyproject.toml`; CI installiert `requirements-dev.txt`; README-Anleitung | behoben |
| S-17 | Niedrig | Kein `__init__.py` | `__init__.py` mit `create_app()` in #26 umgesetzt (Entwurf §2.2); Nachweis in [reviewprotokoll-26.md](reviewprotokoll-26.md) | behoben (#26) |
| S-18 | Hinweis | Namen und Typen konsistent | – | konform |
| S-19 | Hinweis | Identische Konstruktoren | Bewusst keine Basisklasse (Entwurfstreue, Vorgabe des Projektverantwortlichen) | keine Änderung |
| S-20 | Niedrig | `**dict(row)` koppelt implizit | Explizite Hilfsfunktionen `_nutzer`, `_halle` | behoben |
| S-21 | Hinweis | Keine Basisausnahme | Erst bei #29/#30 bewerten | offen (#29/#30); **Nachtrag 10.12.2026 (#38): akzeptierte Designentscheidung**, siehe Abschnitt 6 |
| S-22 | **Hoch** | Demo-Hashes nicht verifizierbar | Bestätigt (keine dokumentierten Passwörter, 26 Kandidaten ohne Treffer). Neue Werkzeug-Hashes für fiktive Passwörter, README, TC-36/TC-37 | behoben |
| S-23 | Niedrig | Keine Wiederholung bei Sperre | Bewusste Entscheidung, im Kommentar an `SPERR_WARTEZEIT_SEKUNDEN` begründet | dokumentiert |
| S-24 | Niedrig | Ungültige Kalendertage speicherbar | `CHECK (… AND date(datum) IS datum)`; TC-27/TC-28 | behoben |
| S-25 | Mittel | Überschneidungsfreiheit der Zeitfenster nicht abgesichert | **Entscheidung des Projektverantwortlichen (05.12.2026):** Für den MVP wird kein Datenbank-Trigger eingeführt. Die festen Startdaten prüft TC-34. **Verbleibende Einschränkung:** Werden Zeitfenster außerhalb von `schema.sql` direkt in die Datenbank geschrieben (z. B. alternative Startdaten für NFR-06), erzwingt die Datenbank die Überschneidungsfreiheit nicht; solche Daten müssen vor dem Einsatz eigens geprüft werden. | entschieden, dokumentiert |
| S-26 | Hinweis | Transaktionen, FK, Parameter korrekt | – | konform |
| S-27 | Niedrig | `.gitignore` ohne SQLite-Muster | `*.db`, `*.db-journal`, `*.db-wal`, `*.db-shm`, `*.sqlite`, `*.sqlite3` | behoben |
| S-28 | Hinweis | Architektur konform | Erneut geprüft: keine Signatur-, Klassen- oder Schichtenänderung | konform |
| S-29 | Mittel | Traceability, KI-Protokoll, CHANGELOG fehlten | Aktualisiert; Teilumsetzungen gekennzeichnet | behoben |
| **S-30** | Mittel | *(ChatGPT-Review)* `schema.sql`, Datumsregel: `0000-01-01` wird gespeichert, weil SQLite das Jahr 0000 kennt; `date.fromisoformat` löst beim Lesen `ValueError` aus. Am 05.12.2026 auch von Claude Code reproduziert („year 0 is out of range“) | Zusatzbedingung `datum >= '0001-01-01'` mit Begründungskommentar; TC-27 um `0000-01-01` ergänzt, TC-28 um die gültigen Grenzen `0001-01-01` und `9999-12-31` | behoben |
| **S-31** | Niedrig | *(Abschlussreview Claude Code, 05.12.2026)* Die **Beschreibungen** der Zeilenlängenprüfung in `coding-standard.md` §2, im Kommentar von `pyproject.toml` und in Checkliste C1 waren missverständlich: Sie erweckten den Eindruck, Ruff prüfe alle Kommentare auf 72 Zeichen. Die Ruff-Konfiguration selbst war nicht fehlerhaft. Tatsächliche Reichweite (per Probe über stdin bestätigt): **E501** prüft Python-Zeilen einschließlich Inline-Kommentaren auf höchstens 79 Zeichen; **W505** prüft Docstrings und eigenständige Kommentarzeilen auf höchstens 72 Zeichen; Inline-Kommentare erfasst W505 nicht; SQL-Kommentare prüft Ruff nicht | Die drei Beschreibungen auf diese Abgrenzung präzisiert. Inline-Kommentartext und SQL-Kommentare werden manuell bzw. skriptgestützt geprüft (C1). Ruff-Konfiguration unverändert | behoben |

Auf eine Schemamigration wurde verzichtet: Bestehende lokale Datenbanken erhalten wegen `CREATE TABLE IF NOT EXISTS` und `ON CONFLICT DO NOTHING` weder die neuen Regeln noch die neuen Hashes und sind neu anzulegen (siehe README).

### 2.3 Dynamische QS

| ID | Grad | Befund (Kurzform) | Durchgeführte Korrektur | Status |
|---|---|---|---|---|
| D-01 | Mittel | TC-20 nicht dokumentiert, Testplan fehlt | IDs des Gesamtplans bestätigt; [testfaelle.md](testfaelle.md) mit ID-Vergabe | behoben |
| D-02 | Mittel | Tests ohne ID/Bezug | Alle Tests mit ID (TC-20, 21, 23–44) und REQ/AK/NFR-Bezug | behoben |
| D-03 | Niedrig | Zweig `ValueError` ungedeckt | TC-25 | behoben |
| D-04 | Mittel | `finde` ohne Positivfälle | TC-31, TC-33 | behoben |
| D-05 | Mittel | Uhrzeiten nicht geprüft | TC-32 | behoben |
| D-06 | Mittel | Fehlende Äquivalenzklassen/Grenzwerte | TC-24, TC-26, TC-27/28, TC-30, TC-35, TC-39, TC-42 | behoben; Groß-/Kleinschreibung beim Stadtfilter mangels Spezifikation nicht getestet |
| D-07 | Niedrig | Sammeltest | Aufgeteilt in TC-29 bis TC-38 | behoben |
| D-08 | Hinweis | AK-04.4 nur auf Repository-Ebene | TC-23 nennt die Ebene ausdrücklich | offen (#29); **Nachtrag 10.12.2026 (#38): erledigt durch TC-93 und TC-94 (#29)**, siehe Abschnitt 6 |
| D-09 | Mittel | NFR-06 und Hash-Prüfung fehlten | TC-44, TC-36/TC-37 | behoben |
| D-10 | Hinweis | Magische Zahlen in Tests | Benannte Orakel-Konstanten | behoben |
| **D-11** | Niedrig | *(ChatGPT-Review)* TC-35 „stunde-24“ (`24:00`/`24:30`) enthielt zwei ungültige Uhrzeiten; auch „ohne-fuehrende-null“ (`7:00`/`8:00`) verletzte mehrere Regeln | TC-35 neu geschnitten. Jeder der 6 Fälle verletzt genau eine Eigenschaft: Reihenfolge (Dauer null, Ende vor Beginn), Format (Trennzeichen im Beginn, einstellige Minute im Ende), Wertebereich (Minute 60 im Beginn, Stunde 24 im Ende). Per Skript gegen die Teilregeln des Schemas nachgeprüft | behoben |

## 3. Ergebnisse der dynamischen QS

| Messung | Vorher (75d448c) | Persönliche Ausführung (vor Review 2) | Abschlusslauf Claude Code (05.12.2026) | Abschlusslauf Claude Code (06.12.2026) |
|---|---|---|---|---|
| Testfälle ausgeführt / bestanden | 7 / 7 | 51 / 51 | **55 / 55** (24 Testfunktionen) | **55 / 55** (24 Testfunktionen), 0 fehlgeschlagen |
| Anweisungs-/Zeilenüberdeckung | 139 / 140 = 99,3 % | 100 % | 145 / 145 = 100 % | 145 / 145 = 100 % |
| Reine Zweigüberdeckung | 5 / 6 = 83,3 % | 100 % | 6 / 6 = 100 % | 6 / 6 = 100 % |
| Kombiniert (coverage.py) | 144 / 146 = 98,6 % (Anzeige 99 %) | 100 % | 151 / 151 = 100 % | 151 / 151 = 100 % |
| Laufzeit | 2,36 s | 15,60 s | siehe [testfaelle.md](testfaelle.md) | 13,85 s |

Wirksamkeitsproben: Die Tests vom 04.12. schlugen gegen das alte Schema in 8 Fällen fehl (TC-27 ×6, TC-36 ×2). Für S-30 wurde gezeigt, dass die Regel ohne Untergrenze `0000-01-01` speichert und das Lesen fehlschlägt. NFR-05 ist erst mit dem BuchungService messbar.

**Geltungsbereich:** Die Überdeckungswerte aller Spalten betreffen nur die bisherige Datenzugriffsschicht (Paket `hallenbuchung`: Modelle, Fehler, Repositorys). NFR-05 (mindestens 80 % Zweigüberdeckung im BuchungService) ist noch nicht messbar. Befehle und Umgebung des Laufs vom 06.12.2026 stehen in [testfaelle.md](testfaelle.md), Abschnitt 3.

**Persönliche Ausführung des Endstands (06.12.2026):** Der Projektverantwortliche hat Ruff („All checks passed!“) und pytest (55 passed in 12,42 s, Python 3.12.10) selbst ausgeführt. Überdeckungswerte wurden bei diesem Lauf nicht dokumentiert; die Werte in der Tabelle stammen aus den Läufen von Claude Code.

## 4. Bewertung der 36 Prüfpunkte

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code; mit „+GPT“, wenn das ChatGPT-Review den Punkt mitgeprüft hat) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf vom 05.12.2026; Ruff mit Projektkonfiguration und pytest am 06.12.2026 mit gleichem Ergebnis wiederholt · **Skript** = dokumentierte Token- und Längenanalyse durch Claude Code (05.12.2026; Methode in der jeweiligen Zeile) · **PT** = durch die persönliche Testausführung (51/51) mitbelegt.

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung). Solange dort „ausstehend“ steht, ist der Punkt nur KI-, werkzeug- bzw. skriptgestützt bewertet.

| Punkt | Urteil | Nachweis / Begründung | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | Jede Funktion erfüllt eine Aufgabe. Längster Rumpf: `speichere` mit 35 Zeilen, davon 6 Kommentarzeilen und ein mehrzeiliger Parameterblock; alle anderen ≤ 13 Zeilen | KI | ausstehend |
| A2 | erfüllt | Höchstens eine Verzweigung je Methode, keine tiefe Verschachtelung | KI | ausstehend |
| A3 | erfüllt | `SPERR_WARTEZEIT_SEKUNDEN`, `SCHEMA_DATEI`; Orakel-Konstanten in Tests; PLR2004 im erweiterten Lauf 0 | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulköpfe in 6 Python-Dateien und `schema.sql` | KI+GPT | ausstehend |
| B2 | erfüllt | Google-Docstrings; Ruff `D` (Google-Konvention) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `Raises` bei `verbindung`, `initialisiere_datenbank`, `speichere`; Vorbedingung `id=None` dokumentiert | KI+GPT | ausstehend |
| B4 | erfüllt | Blockkommentare zu UNIQUE/Race Condition, Transaktion, Datumsregel inkl. S-30, Idempotenz | KI+GPT | ausstehend |
| B5 | erfüllt | Token-Analyse (05.12.2026, `tokenize` über alle `.py`-Dateien in `src/` und `tests/`): 0 Inline-Kommentare. Nicht offensichtliche Stellen (Textsortierung, Fremdschlüssel-PRAGMA) sind als eigenständige Blockkommentare erklärt | KI, Skript | ausstehend (u. a. Mehrwert der Kommentare) |
| B6 | erfüllt | Kommentare nach S-30 und TC-35 nachgezogen | KI | ausstehend |
| C1 | erfüllt mit begründeter Ausnahme | **Python:** Ruff E501 (Zeilen einschließlich Inline-Kommentaren ≤ 79) und W505 (Docstrings, eigenständige Kommentare ≤ 72): 0 Meldungen; Inline-Kommentare erfasst W505 nicht, laut Token-Analyse gibt es keine (B5). **SQL-Kommentare** (Längenanalyse 05.12.2026): 40 Kommentarzeilen in `schema.sql`, längste 69 Zeichen; die 72-Zeichen-Vorgabe ist erfüllt. **Datenzeilen (keine Kommentare):** Die beiden Passwort-Hash-Zeilen in `schema.sql` (137 und 136 Zeichen) überschreiten die 79-Zeichen-Regel für Code; begründete Ausnahme laut Coding-Standard §2 (unteilbare Werte). Siehe S-15, S-31 | Werkzeug, Skript, KI | ausstehend |
| C2 | erfüllt | Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Fachbezeichner aus Entwurf (`speichere`, `loesche_eigene` …), keine unklaren Abkürzungen | KI | ausstehend |
| C4 | erfüllt | Ruff `ANN` 0 Meldungen | Werkzeug | ausstehend |
| D1 | erfüllt mit Begründung | Einzige Wiederholung: Konstruktoren (S-19), bewusst belassen | KI | ausstehend |
| D2 | erfüllt | Siehe A1; Verantwortungen entsprechen dem Klassendiagramm | KI | ausstehend |
| D3 | erfüllt | `**dict(row)` durch explizite Zuordnung ersetzt (S-20) | KI | ausstehend |
| E1 | erfüllt | UNIQUE → `ZeitfensterBelegtError` (TC-21), andere Integritätsfehler bleiben technisch (TC-26) | KI, Werkzeug, PT | ausstehend |
| E2 | erfüllt | `raise … from exc`, unveränderter Weiterwurf mit `raise` | KI | ausstehend |
| E3 | erfüllt | `finally: conn.close()`, `with conn` mit Rollback; TC-26 zeigt: kein Datensatz nach Fehler | KI, Werkzeug, PT | ausstehend |
| E4 | erfüllt | Rückgabe erst nach Commit; Fehlerfälle liefern kein Buchungsobjekt (TC-25, TC-26) | KI, Werkzeug, PT | ausstehend |
| F1 | erfüllt | Alle Parameter gebunden; 0 SQL-Anweisungen außerhalb von `repositories/` (Suche) | KI | ausstehend |
| F2 | erfüllt | `PRAGMA foreign_keys = ON` in `verbindung`; TC-26 | KI, Werkzeug, PT | ausstehend |
| F3 | erfüllt | UNIQUE im Schema; TC-21, TC-23 (gleichzeitige Verbindungen) | Werkzeug, PT | ausstehend |
| F4 | erfüllt | Nach S-30: Kalendertag, Format, Untergrenze Jahr 0001; Uhrzeiten HH:MM, Beginn < Ende; TC-27, TC-28, TC-35. Überschneidungsfreiheit nur per Test (S-25) | KI+GPT, Werkzeug | ausstehend |
| F5 | erfüllt | Werkzeug-Hashes, fiktive Passwörter; TC-36/TC-37 | KI+GPT, Werkzeug, PT | ausstehend |
| F6 | erfüllt | `DELETE … WHERE id = ? AND nutzer_id = ?`; TC-41 | KI, Werkzeug, PT | ausstehend |
| G1 | erfüllt für vorhandene Schichten | Repository-Schnittstellen und SQLite-Implementierung getrennt; Routen und Services existieren noch nicht | KI | ausstehend |
| G2 | erfüllt | Klassen, Signaturen und Tabellen entsprechen Klassen- und ER-Diagramm | KI+GPT | ausstehend |
| G3 | erfüllt | Zeitfenster nur aus Tabelle; TC-32, TC-44 (NFR-06) | KI, Werkzeug, PT | ausstehend |
| G4 | erfüllt | S-19, S-25 (Entscheidung), S-17 dokumentiert; keine Entwurfsabweichung | KI | ausstehend |
| H1 | erfüllt | `ruff check .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | 0 `noqa`; nur zusätzliche Regeln aktiviert, keine deaktiviert | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf 0 Meldungen; ausgewertet in Abschnitt 1 | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-20, TC-21, TC-23–TC-44 mit Bezug und Orakel aus der Spezifikation | KI+GPT | ausstehend |
| I2 | erfüllt | 55/55; Zeilen- und Zweigüberdeckung getrennt (Abschnitt 3) | Werkzeug, PT (51/51) | ausstehend |
| I3 | erfüllt | Traceability (teilweise), KI-Nutzung, CHANGELOG, README aktualisiert | KI | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: 36 von 36 Punkten erfüllt, davon C1 und D1 mit begründeter Ausnahme und G1 nur für die vorhandenen Schichten. Menschlich geprüft: 0 von 36 (ausstehend).

## 5. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen und Ausfüllen der Spalte „Menschliche Prüfung“ (36 Punkte); formale Inspektion, falls vorgesehen. Die persönliche Ausführung des Endstands ist am 06.12.2026 erfolgt (55/55, siehe Abschnitt 3).
2. ~~S-17 `__init__.py` / `create_app()` mit #26.~~ Mit #26 behoben, siehe [reviewprotokoll-26.md](reviewprotokoll-26.md).
3. ~~S-21 Basisausnahme bei #29/#30 bewerten.~~ Nachträglich am 10.12.2026 (#38) bewertet: akzeptierte Designentscheidung (Abschnitt 6).
4. ~~D-08 / AK-04.4, TC-01–10, TC-22, NFR-01/02/05 mit Services und Routen.~~ Erledigt mit #29/#30 (TC-01 bis TC-10, TC-22, TC-93, TC-94; NFR-01, NFR-02 und NFR-05 im [Testbericht](testbericht.md), Abschnitt 6.3); Nachtrag in Abschnitt 6.
5. GitHub-Actions-Lauf nach dem Push; lokal ist nur die Konfiguration geprüft.

## 6. Nachtrag 10.12.2026 (Issue #38): Bewertung von D-08 und S-21

Die Statusangaben oben bleiben als historischer Stand erhalten. Die Bewertung stammt von Claude Code (Opus) im Auftrag des Projektverantwortlichen zu #38; eine menschliche Prüfung steht aus.

**D-08 – erledigt.**
- Ursprünglich wies TC-23 die Gleichzeitigkeit (AK-04.4) nur auf Repository-Ebene nach, also zwei Threads mit eigenen Verbindungen direkt am Repository. Offen war der Nachweis über Service und Route.
- Beide Ebenen sind seit #29 geprüft ([testfaelle.md](testfaelle.md), Abschnitt 3.4):
  - **TC-94 (Service-Ebene):** zwei `BuchungService`-Instanzen mit echten SQLite-Repositorys. Eine Barrier nach der Vorprüfung sorgt dafür, dass beide „frei“ sehen. In 30 Wiederholungen gab es je genau einen Erfolg, genau einen `ZeitfensterBelegtError` und genau einen Datensatz.
  - **TC-93 (Route und Gesamtsystem):** zwei Flask-Testclients (demo1, demo2) senden gleichzeitig `POST` an die Buchungsroute. In 30 Wiederholungen gab es je genau eine Bestätigung, genau einen Hinweis „belegt“, keinen Serverfehler und genau einen Datensatz.
- Damit ist AK-04.4 auf allen drei Ebenen (Repository, Service, Route) automatisiert nachgewiesen. Im Browser ist die Gleichzeitigkeit nicht verlässlich nachstellbar (R36-04); das betrifft nicht den Gegenstand von D-08.

**S-21 – akzeptierte Designentscheidung.**
- Geprüft wurde, ob eine gemeinsame Basisausnahme verbindlich vorgeschrieben ist:
  - **Coding-Standard:** keine Vorgabe zu Ausnahmehierarchien.
  - **Architektur und ADR-01 bis ADR-03:** keine Vorgabe.
  - **Detailentwurf §2.1:** nennt nur die einzelnen fachlichen Ausnahmen (`ZeitfensterBelegtError`, `UngueltigeAuswahlError`, `VergangenerTagError` als deren Unterklasse); `UngueltigePostleitzahlError` und `BuchungNichtVerfuegbarError` kamen mit #73 bzw. #30 hinzu.
  - **Anforderungen:** keine Vorgabe.
- **Kein fachlicher Nachteil:**
  - Die Routen fangen jede Ausnahme gezielt und übersetzen sie in einen eigenen Hinweis oder Statuscode. Ein gemeinsames Abfangen ist nicht vorgesehen, weil jede Ausnahme eine andere Meldung braucht.
  - Technische Fehler (`sqlite3.Error`) bleiben bewusst getrennt und führen zur allgemeinen Fehlerseite.
  - Die einzige fachlich sinnvolle Hierarchie (`VergangenerTagError` als Unterklasse von `UngueltigeAuswahlError`) besteht bereits.
- Eine Basisausnahme wäre ein Refactoring ohne fachlichen Grund. Ein Vorbild ist der vergleichbare Befund S-19 (bewusst keine Basisklasse). Der Befund ist **akzeptiert**.

---

**KI-Nutzung:** Review, Korrekturen und Protokoll mit Claude Code (Opus), 04./05.12.2026, Ergänzungen und Abschlusslauf 06.12.2026; zusätzliches Review durch ChatGPT. Alle Messwerte stammen aus tatsächlichen Läufen.
