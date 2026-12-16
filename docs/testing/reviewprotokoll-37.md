# Reviewprotokoll – Testabdeckung messen und dokumentieren (Issue #37)

> **Prüfarten, klar getrennt:**
> - **Werkzeugläufe (automatisiert):** Claude Code (Opus) hat am 10.12.2026 einen vollständigen pytest-Lauf mit Anweisungs- und Zweigüberdeckung, eine getrennte NFR-05-Messung nur mit den Unit-Tests und Ruff mit der Projektkonfiguration ausgeführt.
> - **KI-unterstütztes Review:** Claude Code hat die Messkonfiguration, den Messumfang und die Ausschlüsse geprüft, die Ergebnisse bewertet und die Werte mit den Referenzwerten verglichen.
> - **Abschlusskorrekturen (10.12.2026, Abschnitt 9):**
>   - Folienabgleich nach Angaben des Projektverantwortlichen: ChatGPT hat die Originalfolien eingesehen, Claude Code nicht.
>   - Automatische NFR-05-Prüfung in GitHub Actions; das Prüfskript ist gezielt mit gültigen, unzureichenden und fehlenden Messdaten geprüft.
> - **Menschliche Prüfung:** Ausstehend. Die Spalte „Menschliche Prüfung“ in Abschnitt 7 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Testabdeckung des Anwendungspakets `hallenbuchung` (`src/hallenbuchung/`) auf Branch `testabdeckung-37` |
| Geprüfter Commit | `1698681` (Merge von #36 in `main`); zum Zeitpunkt der Messung ohne Änderungen auf dem Branch |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #37 vom 10.12.2026 |
| Issue-Text | Nicht abrufbar: Das Repository ist privat, `gh` ist nicht installiert, die GitHub-API liefert 404. Grundlage ist der Arbeitsauftrag (R37-01) |
| Grundlage | NFR-05 ([05-nfr.md](../requirements/05-nfr.md)), QS-05 ([Qualitätsszenarien](../architecture/qualitaetsszenarien.md#qs-05--testbarkeit)), ADR-01, `CLAUDE.md` (Whitebox: Zweigüberdeckung ermitteln; NFR-05 nicht durch die Gesamtüberdeckung nachweisen), Reviewprotokolle #34 und #35 |
| Neu | dieses Protokoll; mit den Abschlusskorrekturen das Prüfskript [`tests/qualitaet/pruefe_nfr05.py`](../../tests/qualitaet/pruefe_nfr05.py) (R37-03) |
| Geändert | [testfaelle.md](testfaelle.md) (Abschnitt 4), [Traceability](../traceability.md), [Testing-README](README.md), [CHANGELOG](../../CHANGELOG.md), [KI-Nutzung](../ki-nutzung.md); mit den Abschlusskorrekturen `.github/workflows/ci.yml` (zusätzlicher Schritt) und [tests/README.md](../../tests/README.md) |
| Unverändert | gesamter Anwendungscode, alle Tests, `pyproject.toml`, Abhängigkeiten; in `ci.yml` alle bestehenden Schritte unverändert (die Messung in Abschnitt 1–2 fand vor der Ergänzung statt) |
| Abgrenzung | Kein Testbericht (#38), keine Bearbeitung von R34-07 (#38), keine MoSCoW-Validierung (#40), kein Release (#39). Auf Anweisung: keine Mutationstests, keine neuen Tests, keine Wiederholung der Browser-Akzeptanztests |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Messumgebung und Befehle

| Angabe | Inhalt |
|---|---|
| Datum | 10.12.2026 |
| Betriebssystem | Windows 10 Home 10.0.19045 |
| Werkzeuge | Python 3.12.10 (Projekt-`.venv`), pytest 9.2.0, pytest-cov 7.1.0, Coverage.py 7.18.0 (C-Erweiterung), Ruff 0.17.6. Die Versionen entsprechen den festen Versionen in `requirements-dev.txt` |
| Messkonfiguration | Keine eigene Coverage-Konfiguration: keine `.coveragerc` und kein Abschnitt `[tool.coverage]` in `pyproject.toml`; pytest mit `pythonpath = ["src"]` und `testpaths = ["tests"]`. Gemessen wird mit denselben Optionen wie in GitHub Actions (`--cov=hallenbuchung --cov-branch`) |
| Isolation | Datenbanken der Integrationstests liegen in temporären Verzeichnissen (`tmp_path`). Die Coverage-Datendateien wurden über `COVERAGE_FILE` außerhalb des Repositorys abgelegt; der Lauf ohne pytest-Cache (`-p no:cacheprovider`) |

Ausgeführte Befehle (PowerShell, im Projektordner):

```powershell
.\.venv\Scripts\python.exe -m pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing
.\.venv\Scripts\python.exe -m pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch --cov-report=term-missing
.\.venv\Scripts\python.exe -m ruff check .
```

Zusätzlich wurde je Lauf ein JSON-Bericht (`--cov-report=json:…`) außerhalb des Repositorys erzeugt, um ausgeschlossene Zeilen auszulesen. Die Zahl der Integrationstests wurde nur gezählt, nicht erneut ausgeführt (`pytest --collect-only -q tests/integration`).

## 2. Ergebnisse

**Testausführung:** 361 Tests ausgeführt, **361 bestanden**, 0 fehlgeschlagen, 0 übersprungen; Laufzeit 163 s. Davon 110 Unit-Tests (`tests/unit/`, im NFR-05-Lauf ausgeführt) und 251 Integrationstests (`tests/integration/`, gezählt).

**Überdeckung je Modul (Gesamtlauf, alle 361 Tests):**

| Modul | Anweisungen | Zweige | Nicht überdeckt |
|---|---|---|---|
| `__init__.py` (App-Factory) | 34 / 34 | 4 / 4 | – |
| `fehler.py` | 5 / 5 | 0 / 0 | – |
| `models.py` | 30 / 30 | 0 / 0 | – |
| `repositories/datenbank.py` | 32 / 32 | 6 / 6 | – |
| `repositories/schnittstellen.py` | 27 / 27 | 0 / 0 | – |
| `repositories/sqlite_repository.py` | 86 / 86 | 8 / 8 | – |
| `routes.py` | 168 / 168 | 24 / 24 | – |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 | – |
| `services/buchung_service.py` | 40 / 40 | 10 / 10 | – |
| `services/hallen_service.py` | 38 / 38 | 8 / 8 | – |
| **Gesamt** | **485 / 485 = 100 %** | **66 / 66 = 100 %** | keine Zeile, kein Zweig, keine Teilverzweigung |

| Maß | Ergebnis |
|---|---|
| Anweisungsüberdeckung (Statement Coverage) | 485 / 485 = **100 %** |
| Zweigüberdeckung (Branch Coverage) | 66 / 66 = **100 %**; 0 teilweise überdeckte Verzweigungen |
| Gesamtüberdeckung des Anwendungscodes (kombinierte Anzeige von Coverage.py) | (485 + 66) / (485 + 66) = **100 %** |
| NFR-05: `buchung_service.py` nur durch Unit-Tests | 110 Unit-Tests bestanden; 40 / 40 Anweisungen, **10 / 10 Zweige = 100 %** |
| Ruff (Projektkonfiguration) | „All checks passed!“ – 0 Meldungen |

**Vergleich von Soll und Ist:**

| Kennzahl | Soll | Referenz (#35/#36) | Ist (#37) | Urteil |
|---|---|---|---|---|
| Tests bestanden | alle | 361 / 361 | 361 / 361 | erfüllt |
| Zweigüberdeckung `BuchungService`, nur Unit-Tests (NFR-05, QS-05) | ≥ 80 % | 10 / 10 = 100 % | 10 / 10 = 100 % | **erfüllt** |
| Anweisungsüberdeckung gesamt | kein Sollwert in den Anforderungen | 485 / 485 = 100 % | 485 / 485 = 100 % | unverändert |
| Zweigüberdeckung gesamt | kein Sollwert in den Anforderungen | 66 / 66 = 100 % | 66 / 66 = 100 % | unverändert |
| Ruff, Projektkonfiguration | 0 Meldungen | 0 | 0 | erfüllt |
| Automatisierte Browserprüfschritte | – | 93 / 93 (#36) | nicht erneut ausgeführt (Auftrag) | Referenzwert |

Alle Messwerte entsprechen den Referenzwerten. Der Anwendungscode ist seit #35 unverändert. #36 hat nur Dokumentation und die Browser-Skripte unter `tests/akzeptanz/` geändert, die pytest nicht sammelt.

## 3. Messumfang, Abgrenzung und Ausschlüsse

- **Gemessen:** alle zehn Python-Module des Pakets `hallenbuchung` unter `src/`. Für ein importiertes Paket meldet Coverage.py auch Module, die kein Test lädt; es fehlt also kein Modul.
- **Nicht gemessen, mit Begründung:**
  - Testcode (`tests/`): Er ist Prüfmittel und kein Prüfgegenstand.
  - Browser-Skripte unter `tests/akzeptanz/`: Werkzeuge für die Akzeptanzläufe aus #36, die pytest nicht sammelt.
  - Jinja-Templates und `schema.sql`: Sie sind kein Python, deshalb kann Coverage.py sie nicht erfassen. Fachlich prüfen die Integrationstests sie mit Flask-Testclient und echter SQLite-Datenbank (z. B. Startdaten TC-130 ff., UNIQUE-Regel TC-21, Oberflächentexte) sowie die Akzeptanztests.
- **Ausschlüsse:** keine. Es gibt keine `# pragma: no cover`-Kommentare (Suche in `src/` und `tests/`; der einzige Treffer für „pragma“ ist die SQLite-Funktion `pragma_index_list` in einem Test). Es gibt keine `omit`- oder `exclude_lines`-Einstellungen, und der JSON-Bericht weist 0 ausgeschlossene Zeilen aus.
- **Keine künstliche Erhöhung:** Messkonfiguration, Tests und Anwendungscode wurden nicht verändert.

## 4. Bewertung

**Anweisungs- und Zweigüberdeckung:**
- **Anweisungsüberdeckung** zählt, welche ausführbaren Anweisungen mindestens einmal ausgeführt wurden.
- **Zweigüberdeckung** zählt, ob jeder Ausgang jeder Verzweigung mindestens einmal genommen wurde, also bei `if`, `while` und `for` jeweils der wahre und der falsche Ausgang, auch ein fehlender `else`-Teil.
- Ein Beispiel zeigt den Unterschied: `if text: text = text.strip()` gefolgt von `return text` erreicht schon mit einem einzigen Test für einen nicht leeren Text 100 % Anweisungsüberdeckung, aber nur 50 % Zweigüberdeckung, weil der Fall „leerer Text“ nie geprüft wird.
- Die Zweigüberdeckung ist deshalb das stärkere Kriterium: 100 % Zweige schließt 100 % Anweisungen ein, umgekehrt nicht. NFR-05 fordert die Zweigüberdeckung.

**Aussagekraft der erreichten Werte:**
- Jede Anweisung und jeder von Coverage.py erfasste Verzweigungsausgang des Anwendungscodes wurde in mindestens einem bestandenen Test ausgeführt. Kein Codeteil ist also völlig ungetestet.
- Die Tests prüfen nicht nur die Ausführung, sondern Ergebnisse mit Testorakeln aus den Anforderungen, Akzeptanzkriterien und Entscheidungen ([testfaelle.md](testfaelle.md)).
- Dass diese Orakel Fehler tatsächlich erkennen, haben die Mutationsproben aus #34 (U01 bis U26) und #35 (I01 bis I21, I37 bis I39) stichprobenartig gezeigt ([Reviewprotokoll #34](reviewprotokoll-34.md), [Reviewprotokoll #35](reviewprotokoll-35.md)). Für #37 wurden sie auf Anweisung nicht wiederholt.
- Die 100 % im Gesamtlauf entstehen aus Unit- und Integrationstests zusammen. Die Unit-Tests allein erreichen 293 / 485 Anweisungen. Routen, App-Factory und SQLite-Repositorys sind bewusst Gegenstand der Integrationstests (R34-06, Referenzwert aus #34, hier nicht erneut gemessen).

**Grenzen der Messung:**
1. **Ausführen ist nicht prüfen:** Überdeckt ist auch Code, der nur nebenbei läuft. Ob ein Ergebnis richtig ist, entscheidet allein die Zusicherung im Test.
2. **Fehlende Funktionen:** Fehlende Funktionen und falsch verstandene Anforderungen sind unsichtbar, denn Coverage misst nur vorhandenen Code.
3. **Nicht gemessene Bedingungs- und Pfadarten:**
   - Coverage.py erfasst keine Bedingungs- oder Mehrfachbedingungsüberdeckung (Teilbedingungen von `and`/`or`) und keine Pfadüberdeckung (Kombinationen von Zweigen).
   - Bedingte Ausdrücke (`x if c else y`) und Comprehensions zählt Coverage.py nicht als Zweige. Deshalb prüfen z. B. TC-31/TC-33 beide Ausgänge gezielt (Abschnitt 4 in [testfaelle.md](testfaelle.md)).
4. **Nicht erfasste Artefakte:** Templates, SQL-Texte und `schema.sql` (Abschnitt 3).
5. **Nebenläufigkeit, Zeit und Leistung:** Nebenläufigkeit (NFR-04), Antwortzeiten (NFR-01), Bedienbarkeit (NFR-02) und Datums- bzw. Zeitzonenfälle hängen von Daten und Abläufen ab. Sie sind über eigene Tests nachgewiesen (TC-93/TC-94, TC-85/TC-145/TC-171, AT-04/AT-08, TC-99 ff.), nicht über die Überdeckung.

**Warum 100 % keine Fehlerfreiheit garantiert:**
- Testen kann das Vorhandensein von Fehlern zeigen, aber nicht ihre Abwesenheit.
- 100 % Überdeckung heißt nur, dass kein Codeteil ohne Ausführung geblieben ist. Fehler in nicht geprüften Wertkombinationen, in Anforderungen, in Templates oder in der Umgebung bleiben möglich.
- Eine Aussage über Fehlerfreiheit wird daher nicht getroffen.

**NFR-05:**
- **Erfüllt.** Die Unit-Tests allein, mit Testattrappen der Repository-Schnittstellen und ohne Datenbank und Browser (Umgebung laut QS-05), überdecken 10 / 10 Zweige = 100 % von `buchung_service.py`. Gefordert sind mindestens 80 %.
- Der Nachweis stützt sich auf die getrennte Messung, nicht auf die Gesamtüberdeckung, wie QS-05 („Ein globaler Überdeckungswert allein genügt nicht.“) es verlangt.
- Die Gesamtmessung weist für das Modul dieselben 10 / 10 Zweige aus.

**Bezug zu den Vorlesungsunterlagen:**
- *Stand der Erstfassung; der Folienabgleich ist in Abschnitt 9.1 nachgetragen.*
- Die Folien zu Kapitel 6 (Qualitätssicherung) liegen weder im Repository noch lokal vor. `CLAUDE.md` vermerkt, dass genaue Folienvorgaben zu Kapitel 6.1/6.2 beim späteren Abgleich zu ergänzen sind.
- Die Bewertung folgt deshalb `CLAUDE.md` (Whitebox: Zweigüberdeckung ermitteln; NFR-05 nicht aus der Gesamtüberdeckung ableiten; keine Sollwerte aus dem Ist-Verhalten), QS-05 und den allgemein üblichen Definitionen der Überdeckungsmaße.
- Der Abgleich mit den Folien ist in Abschnitt 9.1 nachgetragen (R37-02).

## 5. Nachweis der Kriterien zu Issue #37

Der Issue-Text war nicht abrufbar (R37-01). Die Kriterien stammen aus dem Arbeitsauftrag vom 10.12.2026.

| Nr. | Kriterium (laut Arbeitsauftrag) | Nachweis | Urteil (KI) |
|---|---|---|---|
| K1 | Abschließende, reproduzierbare Messung mit der vorhandenen Projektkonfiguration | Abschnitt 1: Befehle, Versionen, Commit; Optionen wie in GitHub Actions | erfüllt |
| K2 | Anweisungs- und Zweigüberdeckung getrennt ausgewiesen | Abschnitt 2 | erfüllt |
| K3 | Gesamtüberdeckung des Anwendungscodes und Überdeckung je Modul | Abschnitt 2 | erfüllt |
| K4 | NFR-05 allein aus Unit-Tests, nicht aus der Gesamtüberdeckung | Abschnitt 2 und 4: 10 / 10 Zweige | erfüllt |
| K5 | Zahl der ausgeführten, bestandenen und fehlgeschlagenen Tests | Abschnitt 2: 361 / 361 / 0 | erfüllt |
| K6 | Abgrenzung des Messumfangs und Prüfung der Ausschlüsse | Abschnitt 3: keine Ausschlüsse | erfüllt |
| K7 | Keine künstliche Erhöhung der Überdeckung | Abschnitt 3; keine Änderung an Konfiguration, Tests oder Code | erfüllt |
| K8 | Bewertung: Unterschied der Maße, Aussagekraft, Grenzen, keine Fehlerfreiheit | Abschnitt 4 und 9.1 (Folienabgleich) | erfüllt |
| K9 | Ruff mit Projektkonfiguration | Abschnitt 2: 0 Meldungen | erfüllt |
| K10 | Dokumentation mit Datum, Commit, Umgebung, Befehlen, Soll/Ist, Traceability und KI-Nutzung | dieses Protokoll, [testfaelle.md](testfaelle.md) Abschnitt 4, [Traceability](../traceability.md), [KI-Nutzung](../ki-nutzung.md) | erfüllt |
| K11 | Automatisierte und menschliche Prüfungen getrennt | Kopf dieses Protokolls, Abschnitt 7 | erfüllt; menschliche Prüfung ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Maßnahme | Status |
|---|---|---|---|---|---|
| R37-01 | Hinweis | Issue #37 | Der Originaltext von Issue #37 einschließlich der Akzeptanzkriterien war nicht abrufbar | Kriterien aus dem Arbeitsauftrag abgeleitet (Abschnitt 5). Wie bei #35 und #36 bitte den Originaltext bestätigen; danach Abgleich nachtragen | offen |
| R37-02 | Hinweis | Bewertung | Die Folien zu Kapitel 6 liegen nicht vor | Abgleich nachgetragen (Abschnitt 9.1). Die Originalfolien hat ChatGPT eingesehen, nicht Claude Code; der Projektverantwortliche hat das Ergebnis übermittelt. Die Bewertung entspricht grundsätzlich der Vorlesung | erledigt (10.12.2026) |
| R37-03 | Hinweis | `.github/workflows/ci.yml` | Der CI-Lauf misst die Überdeckung, prüft aber keinen Schwellenwert. Ein Rückgang unter 80 % im BuchungService würde GitHub Actions nicht scheitern lassen | Auf Entscheidung des Projektverantwortlichen umgesetzt: eigener CI-Schritt mit Unit-Test-Messung und Prüfskript, das allein die Zweigüberdeckung des BuchungService bewertet (Abschnitt 9.2) | behoben (10.12.2026) |
| R37-04 | Hinweis | Messumfang | Templates, `schema.sql` und SQL-Texte erfasst Coverage.py nicht | Durch Integrations- und Akzeptanztests fachlich geprüft (Abschnitt 3); laut Entscheidung des Projektverantwortlichen für den Testbericht (#38) vorgemerkt, hier nicht weiter bearbeitet | vorgemerkt für #38 |

**Nachtrag 16.12.2026 (#45) zu R37-01:** Originaltext von Issue #37 über die öffentliche GitHub-API gelesen (Claude Code, 16.12.2026): „Zeilen- und Zweigüberdeckung mit pytest-cov messen und dokumentieren“. Issue #37 und PR #80 haben keine Kommentare oder Reviews. Die Kriterien K1 bis K10 (Abschnitt 5) decken den Text ab. Dokumentiert ist die Anweisungsüberdeckung, wie Coverage.py sie misst (ausführbare Anweisungen je Zeile); sie entspricht der geforderten Zeilenüberdeckung. Status R37-01: **behoben**. Die Tabelle oben bleibt unverändert.

Keine Abweichung von den Referenzwerten, kein Fehler im Anwendungscode, keine Änderung an Code oder Tests.

## 7. Checkliste (KI-Review) mit Spalte für die menschliche Prüfung

| Punkt | Ergebnis KI-Review (Claude Code) | Nachweis | Menschliche Prüfung |
|---|---|---|---|
| Messkonfiguration | Wie in GitHub Actions; keine eigene Coverage-Konfiguration; keine Ausschlüsse | `pyproject.toml`, `ci.yml`, JSON-Bericht | ausstehend |
| Messumfang | Alle zehn Module von `hallenbuchung`; Testcode und Nicht-Python-Dateien begründet ausgenommen | Abschnitt 3 | ausstehend |
| NFR-05 | Getrennte Messung nur mit Unit-Tests; 10 / 10 Zweige | Abschnitt 2 | ausstehend |
| Keine Sollwerte aus dem Ist | Soll aus NFR-05 und QS-05; für die Gesamtüberdeckung bewusst kein Sollwert erfunden | Abschnitt 2 | ausstehend |
| Nachvollziehbarkeit | Datum, Commit, Versionen, Befehle dokumentiert | Abschnitt 1 | ausstehend |
| Keine Fehlerfreiheitsbehauptung | Grenzen benannt | Abschnitt 4 | ausstehend |
| NFR-05 in CI (Abschlusskorrektur) | Nur Unit-Tests, nur Zweige des BuchungService, Mindestwert 80 %, ungültige Daten scheitern; 16 Prüffälle wie erwartet | Abschnitt 9.2 | ausstehend |
| Persönliche Wiederholung der Messung | – | Befehle in Abschnitt 1 | ausstehend |

## 8. Offene Punkte

1. Originaltext von Issue #37 bestätigen (R37-01).
2. ~~Abgleich der Bewertung mit den Folien zu Kapitel 6 (R37-02).~~ Erledigt am 10.12.2026 (Abschnitt 9.1).
3. ~~Entscheidung zu einem Schwellenwert in GitHub Actions (R37-03).~~ Umgesetzt am 10.12.2026 (Abschnitt 9.2); Ergebnis des ersten CI-Laufs nach dem Push prüfen.
4. Menschliche Prüfung dieses Protokolls und persönliche Wiederholung der Messung (Abschnitt 7).
5. R34-07 (Vollständigkeit des Testkonzepts) bleibt bis #38 vorgemerkt; der Testbericht (#38) übernimmt die Werte dieses Protokolls und stellt die Grenzen der Testabdeckung dar (R37-04).
6. Die noch zu validierende MoSCoW-Priorisierung wird mit Issue #40 abschließend überprüft.
7. GitHub Actions nach dem Push prüfen.


## 9. Abschlusskorrekturen (10.12.2026)

### 9.1 Abgleich mit den Vorlesungsunterlagen (R37-02)

**Quelle:** Kai Petersen, Hochschule Flensburg, *Qualitätssicherung II – Blackbox- und Whitebox-Test*, 11.11.2026, Datei `06-2-blackbox-whitebox.pdf`.

**Transparenz:** Claude Code hat die Originaldatei nicht gelesen. Die Folien hat ChatGPT eingesehen; der Projektverantwortliche hat den folgenden Abgleich am 10.12.2026 übermittelt. Claude Code hat die Folieninhalte nur dieser Übermittlung entnommen und mit Abschnitt 4 verglichen.

| Folien (laut Abgleich) | Inhalt | Entsprechung in diesem Protokoll |
|---|---|---|
| 35–36 | Anweisungsüberdeckung C0 und ihre begrenzte Fehlererkennung | Abschnitt 4: Anweisungsüberdeckung; Beispiel, in dem 100 % Anweisungen einen Zweig ungeprüft lassen |
| 37–38 | Zweigüberdeckung C1; Grenzen bei Schleifen, Zweigkombinationen und zusammengesetzten Bedingungen | Abschnitt 4: Zweigüberdeckung als stärkeres Kriterium; Grenzen 3 (keine Pfade, keine Teilbedingungen) |
| 40–49 | Bedingungsüberdeckung, MC/DC und Pfadüberdeckung | Abschnitt 4, Grenze 3: Coverage.py misst diese Maße nicht; für das Projekt nicht gemessen und nicht gefordert |
| 50 | Hierarchie der Überdeckungsmaße; C1 als praktisches Mindestkriterium | NFR-05 und QS-05 fordern C1 im BuchungService; erreicht sind 100 % C1 dort und im gesamten Anwendungscode |
| 51 | Blackbox-, Whitebox- und explorative Tests ergänzen sich | Abschnitt 4, Aussagekraft: Testorakel aus Anforderungen (Blackbox, Äquivalenzklassen und Grenzwerte in [testfaelle.md](testfaelle.md)), Überdeckung (Whitebox) und menschliche Browserprüfungen aus #36 |

**Ergebnis:** Laut Abgleich entspricht die Bewertung in Abschnitt 4 grundsätzlich den Aussagen der Vorlesung. Die Messung betrifft C0 und C1. Mit 100 % C1 ist das Mindestkriterium aus Folie 50 erfüllt. Die stärkeren Maße aus den Folien 40–49 wurden nicht gemessen; das bleibt eine benannte Grenze und keine Lücke einer Anforderung.

### 9.2 Automatische NFR-05-Prüfung in GitHub Actions (R37-03)

**Umsetzung:**
- Der neue Schritt „NFR-05 – Zweigüberdeckung BuchungService (Unit-Tests)“ in `.github/workflows/ci.yml` folgt auf die unveränderte Gesamtmessung und läuft unter derselben Bedingung.
- Er führt nur `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch --cov-report=json:nfr05-coverage.json` aus, mit eigener Datendatei `.coverage.nfr05`. Danach folgt `python tests/qualitaet/pruefe_nfr05.py nfr05-coverage.json`.
- Das Skript [`pruefe_nfr05.py`](../../tests/qualitaet/pruefe_nfr05.py) nutzt nur die Standardbibliothek und hat Modulkopf und Google-Docstrings.
  - Es liest `covered_branches` und `num_branches` von `buchung_service.py`, berechnet daraus selbst die Zweigüberdeckung und vergleicht sie mit 80 %.
  - Es gibt Soll, Ist und Urteil aus. Rückgabecode 0 gibt es nur bei erfüllter Anforderung.
  - Fehlende Datei, ungültiges JSON, ein Bericht ohne Zweigmessung, ein fehlendes oder doppeltes Modul, unplausible oder fehlende Zahlen und 0 Zweige ergeben Rückgabecode 1.
  - Scheitern die Unit-Tests selbst, bricht der Schritt schon bei pytest ab.
- pytest sammelt das Skript nicht; es bleibt bei 361 Tests (`--collect-only`).

**Warum nicht nur `--cov-fail-under=80`:** Dieser Parameter prüft den kombinierten Wert aus Anweisungen und Zweigen. Ein Beispiel: Bei 40 / 40 Anweisungen und 7 / 10 Zweigen ergäbe sich (40 + 7) / (40 + 10) = 94 %. Der Schritt bestünde, obwohl die Zweigüberdeckung nur 70 % beträgt (Rechnung, kein Lauf).

**Gezielte Prüfung der Mechanik (Claude Code, 10.12.2026):**
- Eine echte Messung mit den Unit-Tests: 110 passed. Ein zweiter echter Lauf ohne `--cov-branch` lieferte den Bericht für den Fall „ohne Zweigmessung“.
- Alle übrigen Fälle sind Kopien des echten Berichts mit gezielt veränderten Werten oder bewusst defekte Dateien im temporären Arbeitsordner.
- Das Skript wurde nach den Ruff-Korrekturen (Umbenennung der Ausnahme, Zeilenumbrüche) mit allen Fällen erneut ausgeführt, mit denselben Ergebnissen.

| Fall | Messdaten | Erwartet | Tatsächlich |
|---|---|---|---|
| gültig | echte Messung: 10 / 10 | Rückgabecode 0, „ERFÜLLT“ | 0, „Ist: 10/10 Zweige = 100.0 %“, ERFÜLLT |
| Grenzwert | 8 / 10 = 80 % | 0, ERFÜLLT | 0, ERFÜLLT |
| unzureichend | 7 / 10 = 70 % | 1, NICHT ERFÜLLT | 1, NICHT ERFÜLLT |
| unzureichend knapp | 79 / 100 = 79 % | 1, NICHT ERFÜLLT | 1, NICHT ERFÜLLT |
| fehlend | Datei nicht vorhanden | 1 | 1, „keine gültigen Messdaten“ |
| ungültig | kein JSON; JSON-Liste statt Objekt | 1 | je 1 |
| ohne Zweigmessung | echter Lauf ohne `--cov-branch` | 1 | 1 |
| Modul fehlt bzw. doppelt | Eintrag entfernt bzw. verdoppelt | 1 | je 1 |
| unplausibel | 11 / 10; Zahl als Text; Wahrheitswert; `summary` fehlt | 1 | je 1 |
| keine Zweige | 0 / 0 | 1 | 1 |
| ohne Argument | – | 1 | 1 |

**Grenzen:**
- Das Skript bewertet einen vorhandenen Bericht. Dass dieser nur aus Unit-Tests stammt, stellt der Befehl im CI-Schritt sicher (`tests/unit`), nicht das Skript.
- Der neue CI-Schritt selbst läuft erst nach dem Push in GitHub Actions; sein Ergebnis ist dort zu prüfen.

**Werkzeugläufe:**
- Ruff mit Projektkonfiguration: 0 Meldungen.
- Der erweiterte Regelsatz (`E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL`, Google-Konvention) für `tests/qualitaet/` meldete zunächst `N818` und `PLR2004`; nach der Behebung 0 Meldungen.
- Die YAML-Datei wurde nicht maschinell geprüft, weil kein YAML-Parser in der `.venv` installiert ist. Die Prüfung erfolgt beim CI-Lauf.
- Keine vollständige lokale Testwiederholung (Auftrag).

---

**KI-Nutzung:** Messung, Auswertung und dieses Protokoll erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #37. Alle Werte stammen aus den tatsächlichen Läufen in Abschnitt 1 und 9.2. Abschlusskorrekturen (Prüfskript, CI-Schritt, Nachtrag) ebenfalls mit Claude Code am 10.12.2026. Den Folienabgleich in 9.1 hat ChatGPT anhand der Originalfolien erstellt; Claude Code hat die Folien nicht gelesen. Eine menschliche Prüfung hat nicht stattgefunden. Nachtrag vom 16.12.2026 (#45) mit Claude Code (Opus 5.5): Abgleich mit dem über die öffentliche GitHub-API gelesenen Issue-Text.
