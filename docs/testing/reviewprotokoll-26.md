# Reviewprotokoll – Anmeldung REQ-01 (Issue #26)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review 1:** Claude Code (Opus), 06.12.2026, während und nach der Implementierung anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J (R26-01 bis R26-10).
> - **KI-unterstütztes Review 2:** Claude Code (Opus), 06.12.2026, erneute unabhängige Prüfung des Commits `b12437b` anhand derselben Checkliste (R26-11 bis R26-14).
> - **Automatisierter Browserlauf AT-01:** Claude Code mit Headless Chrome 158 über das DevTools-Protokoll, 8/8 Schritte wie erwartet ([akzeptanztests.md](akzeptanztests.md)); keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter, informativer Lauf) sowie pytest mit Zweigüberdeckung, ausgeführt durch Claude Code (Abschnitte 1 und 3).
> - **Skriptgestützte Analysen:** Token-Analyse auf Inline-Kommentare, Zeilenlängen der Templates, Laufzeitmessung der Anmeldung, Start über die Flask-CLI (Claude Code, 06.12.2026; die Skripte liegen nicht im Repository).
> - **Menschliche Quellcodeprüfung, persönliche Testausführung und menschliche Ausführung von AT-01:** **ausstehend**. Die Spalte „Menschliche Prüfung“ in Abschnitt 4 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Review 1: Arbeitsstand auf Branch `req-01-anmeldung` (Basis `06b0a52`), daraus Commit `b12437b`. Review 2: Commit `b12437b`; die Korrekturen R26-11 und R26-12 sind mit Commit `7852340` committet |
| Dateien (Code) | `src/hallenbuchung/__init__.py`, `routes.py`, `services/anmeldung_service.py`, `templates/base.html`, `anmelden.html`, `start.html`; Erweiterung in `repositories/schnittstellen.py` und `repositories/sqlite_repository.py`; `requirements.txt` |
| Dateien (Tests) | `tests/unit/test_anmeldung_service.py` (TC-45 bis TC-50), `tests/integration/test_anmeldung_routen.py` (TC-51 bis TC-57) |
| Grundlage | Freigegebener Implementierungsplan Fassung 2; REQ-01, UC-01, AK-01.1/01.2, NFR-03/QS-03; Entwurf §2, §2.1, §2.2; ADR-01; CLAUDE.md; [Coding-Standard](../coding-standard.md); Vorlesung Kapitel 5 (Kommentare, Verständlichkeit) |
| Abgrenzung | Das Review zu #25/#31/#35 steht in [reviewprotokoll-25-31.md](reviewprotokoll-25-31.md); dort ist nur der Status von S-17 auf „behoben (#26)“ gesetzt. Befunde dieses Protokolls haben die eigenen IDs R26-xx. |

Schweregrade wie im Reviewprotokoll #25/#31: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf nach Implementierung | Projektkonfiguration (`pyproject.toml`: E501 79, W505 72) | 2 Meldungen W505 (R26-02) |
| erster erweiterter Lauf | informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | 5 Meldungen PLR2004 (R26-01) |
| Abschlusslauf 06.12.2026 | Projektkonfiguration, `ruff check --no-cache .` | **0 Meldungen** („All checks passed!“), Exitcode 0 |
| Abschlusslauf 06.12.2026 | erweitert wie oben, `src` und `tests` | **0 Meldungen** |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 4.

## 2. Befunde

| ID | Grad | Befund | Korrektur / Entscheidung | Status |
|---|---|---|---|---|
| R26-01 | Niedrig | `tests/integration/test_anmeldung_routen.py`: HTTP-Statuscodes 200/302/400/405 als magische Zahlen (PLR2004, Checkliste A3) | Durch `http.HTTPStatus` (Standardbibliothek) ersetzt | behoben |
| R26-02 | Niedrig | Zwei Docstrings mit 73 bzw. 74 Zeichen (W505): `routes.py` (`start`), Testattrappe `finde_nach_email` | Gekürzt | behoben |
| R26-03 | Niedrig | Testhilfen `_anmelden` und `_session` ohne vollständige Rückgabetypen (Checkliste C4) | `TestResponse` bzw. `dict[str, Any]` ergänzt | behoben |
| R26-04 | Hinweis | Dummy-Hashprüfung gleicht die Antwortzeiten nur an, sie garantiert keine Gleichheit. Informative Messung (Median aus 5, `AnmeldungService` mit echter SQLite-Datenbank): falsches Passwort 0,399 s, unbekannte E-Mail 0,392 s, leere E-Mail 0,378 s, korrekt 0,378 s. Die einmalige Erzeugung des Dummy-Hashes beim ersten Bedarf dauerte 0,395 s und macht nur die erste Anfrage mit unbekannter E-Mail nach einem Neustart langsamer | Bewusst so umgesetzt (Plan §3); kein automatisierter Zeittest, da unzuverlässig. TC-47 weist die Ausführung der Dummy-Prüfung nach | dokumentiert |
| R26-05 | Hinweis | Flask-WTF lässt CSRF-Token standardmäßig nach 3600 s ablaufen. Ein länger offenes Formular führt zur englischsprachigen Standardseite „400 Bad Request“ | Nicht im freigegebenen Umfang; Vorschlag für später: eigene, verständliche Fehlerseite für `CSRFError` | offen (Vorschlag); **Nachtrag 10.12.2026 (#38): keine Sicherheitslücke, nur Darstellung; Entscheidung für #44 vorgemerkt**, siehe Nachtrag am Ende |
| R26-06 | Hinweis | Die Flask-Session ist ein signiertes Cookie im Browser. Abmelden leert die Session dieses Browsers; eine zuvor kopierte Cookie-Kopie bliebe bis zu einem Schlüsselwechsel gültig | Für die lokale Demonstrationsumgebung des MVP angemessen; keine serverseitige Session eingeführt (keine neue Abhängigkeit) | dokumentiert |
| R26-07 | Hinweis | Standardpfad der Datenbank ist `app.instance_path`, also `src/instance/hallenbuchung.db` (Flask legt den Instanzordner neben das Paket). Der Plan nannte vereinfacht `instance/hallenbuchung.db` | Ordner ist durch das Muster `instance/` in `.gitignore` ausgeschlossen; im README dokumentiert; über `HALLENBUCHUNG_DATENBANK` änderbar | dokumentiert |
| R26-08 | Hinweis | Ohne SECRET_KEY bricht `flask run` mit Traceback ab; die letzte Zeile enthält die verständliche Meldung (Flask-CLI-Probe) | Entspricht Entscheidung 5 (kontrollierter Abbruch); AT-01 Schritt 8 prüft die Meldung | dokumentiert |
| R26-09 | Hinweis | Das Paket `hallenbuchung` importiert seit `__init__.py` Flask; auch die Repository-Tests laden Flask mit | Ohne Auswirkung; die 55 bestehenden Testfälle bestehen unverändert | konform |
| R26-10 | Hinweis | Entwurfserweiterung `NutzerRepository.finde` und `AnmeldungService.angemeldeter_nutzer` | Vom Projektverantwortlichen freigegeben; in [entwurf.md](../design/entwurf.md) §2 (Klassendiagramm) und im Abschnitt „Erweiterung für REQ-01“ dokumentiert | dokumentiert |
| R26-11 | Niedrig | Der Schlüssel `"anmeldung_service"` stand doppelt: als Konstante `ANMELDUNG_SERVICE` in `__init__.py` und als Literal in `routes.py` (`_anmeldung_service`). Eine Umbenennung an nur einer Stelle hätte erst zur Laufzeit einen `KeyError` ausgelöst (Checkliste A3, D1) | Konstante nach `routes.py` verschoben, dort verwendet und in `__init__.py` importiert; Blockkommentar begründet den Ort (Vermeidung eines zirkulären Imports). Nachweis: Ruff 0 Meldungen, 77 passed | behoben (Commit `7852340`) |
| R26-12 | Hinweis | `__init__.py`: erster Teil der Fehlermeldung als f-String ohne Platzhalter | `f`-Präfix entfernt; Meldungstext unverändert (TC-57, AT-01 Schritt 8) | behoben (Commit `7852340`) |
| R26-13 | Hinweis | Die E-Mail-Normalisierung setzt voraus, dass gespeicherte Adressen kleingeschrieben sind; `schema.sql` erzwingt das nicht | Für den MVP ausreichend: Es gibt nur die zwei kleingeschriebenen Demo-Konten und keine Registrierung. Keine Schemaänderung (außerhalb von #26) | dokumentiert |
| R26-14 | Niedrig | Protokollkopf beschrieb den Prüfgegenstand nach dem Commit noch als „nicht committet“ | Kopf und Prüfarten aktualisiert | behoben |

## 3. Dynamische Prüfung (Abschlusslauf 06.12.2026)

| Kennzahl | Ergebnis |
|---|---|
| Befehl | `python -m pytest -p no:cacheprovider --cov=hallenbuchung --cov-branch --cov-report=term-missing` (`.venv`, Python 3.12.10, Windows) |
| Testfälle | **77 passed in 19,42 s**, 0 fehlgeschlagen; 37 Testfunktionen. Davon 55 unveränderte Ausführungen (TC-20, TC-21, TC-23 bis TC-44) und 22 neue (TC-45 bis TC-57) |
| Zeilenüberdeckung | 240 / 240 = 100 % (u. a. `__init__.py` 26/26, `routes.py` 38/38, `anmeldung_service.py` 25/25) |
| Zweigüberdeckung | 24 / 24 = 100 % (`__init__.py` 4/4, `routes.py` 8/8, `anmeldung_service.py` 6/6, `sqlite_repository.py` 6/6) |
| Flask-CLI-Probe | `flask --app hallenbuchung routes` mit gesetztem Schlüssel und Datenbank im Scratchpad: vier Routen (`/`, `GET`/`POST /anmelden`, `POST /abmelden`), Exitcode 0. Ohne Schlüssel: `RuntimeError`, kein Datenbankverzeichnis angelegt |

**Kombinierter Kontrolllauf nach Review 2** (06.12.2026, Befehle wie in CLAUDE.md: `ruff check .`, danach `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing`): Ruff „All checks passed!“; **77 passed in 17,11 s**, Exitcode 0; Zeilen 241 / 241 = 100 % (`routes.py` jetzt 39 Anweisungen wegen R26-11), Zweige 24 / 24 = 100 %; keine nicht abgedeckten Zeilen. Der erweiterte Ruff-Lauf ergab ebenfalls 0 Meldungen.

**Automatisierter Browserlauf AT-01** (06.12.2026, Headless Chrome 158.0.8127.108, DevTools-Protokoll): 8 von 8 Schritten wie erwartet; Session-Cookie mit `HttpOnly` und `SameSite=Lax`. Einzelheiten: [akzeptanztests.md](akzeptanztests.md).

NFR-05 betrifft den BuchungService und ist weiterhin nicht messbar. Einzelheiten zu den Testfällen: [testfaelle.md](testfaelle.md), Abschnitt 3.1.

## 4. Bewertung der Prüfpunkte A–J

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf · **Skript** = skriptgestützte Analyse (siehe Kopf).

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung).

| Punkt | Urteil | Nachweis / Begründung (neue und geänderte Dateien von #26) | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | Kurze Funktionen mit einer Aufgabe; längster Rumpf `create_app` (Konfiguration, Prüfung, Zusammenbau, Reihenfolge begründet) | KI | ausstehend |
| A2 | erfüllt | Höchstens zwei aufeinanderfolgende `if` je Funktion, keine Verschachtelung über eine Ebene | KI | ausstehend |
| A3 | erfüllt | Konstanten `HASH_VERFAHREN`, `UMGEBUNG_SECRET_KEY`, `UMGEBUNG_DATENBANK`, `SESSION_NUTZER_ID`, `MELDUNG_UNGUELTIG`; Tests mit `HTTPStatus` (R26-01) | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulköpfe mit Name, Zweck, Autor, Datum, Bezug, KI-Unterstützung in allen neuen Python-Dateien; Jinja-Kopfkommentare in den Templates; bestehende Köpfe nur um „Überarbeitet“ ergänzt | KI | ausstehend |
| B2 | erfüllt | Google-Docstrings für Klassen, `__init__`, öffentliche Funktionen, Routen und die abstrakte Methode `finde`; erweiterter Ruff-Lauf (`D`) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `Raises` bei `create_app` (`RuntimeError`, `sqlite3.Error`); Nebenwirkungen „leert die Session“ bei `anmelden`/`abmelden` genannt | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: Dummy-Hashprüfung, Normalisierung nur der E-Mail, Reihenfolge SECRET_KEY vor Datenbank, `session.clear()` vor dem Setzen der ID, kein `next` | KI | ausstehend |
| B5 | erfüllt | Token-Analyse: 0 Inline-Kommentare in den sieben neuen bzw. geänderten Python-Dateien | Skript | ausstehend |
| B6 | erfüllt | Veraltete Aussagen nachgezogen (README „Anmeldung noch nicht implementiert“, S-17, offene Nachweise in testfaelle.md) | KI | ausstehend |
| C1 | erfüllt | Ruff E501/W505 0 Meldungen; Templates höchstens 76 Zeichen je Zeile (Längenanalyse) | Werkzeug, Skript | ausstehend |
| C2 | erfüllt | Namenskonventionen; Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Deutsche Fachbezeichner wie im Entwurf (`AnmeldungService`, `anmelden`, `angemeldeter_nutzer`, `finde`) | KI | ausstehend |
| C4 | erfüllt | Typangaben an allen öffentlichen Schnittstellen; Ruff `ANN` 0 Meldungen (R26-03) | KI, Werkzeug | ausstehend |
| D1 | erfüllt | Keine vermeidbaren Wiederholungen mehr nach R26-11; SQL von `finde` folgt dem Muster von `finde_nach_email` | KI | ausstehend |
| D2 | erfüllt | Klare Verantwortungen: Route (HTTP, Session), Service (Prüfung), Repository (Daten) | KI | ausstehend |
| D3 | erfüllt | Explizite Zeilenzuordnung über vorhandenen Konverter `_nutzer` | KI | ausstehend |
| E1 | erfüllt | Ablehnung ist kein Fehlerfall (`None`); keine neue Fehlerklasse; technische Datenbankfehler unverändert | KI | ausstehend |
| E2 | erfüllt | Keine Ausnahme wird verschluckt | KI | ausstehend |
| E3 | erfüllt | Datenzugriff nur über das vorhandene `verbindung()` mit `finally: close()` | KI | ausstehend |
| E4 | erfüllt | Anmeldung erst nach erfolgreichem Hashvergleich; TC-46, TC-53 | KI, Werkzeug | ausstehend |
| F1 | erfüllt | `finde` mit gebundenem Parameter; kein SQL außerhalb von `repositories/` | KI | ausstehend |
| F2–F4, F6 | nicht betroffen | Schema, Fremdschlüssel, UNIQUE und Eigentümerprüfung unverändert; 55 bestehende Testfälle bestanden | Werkzeug | ausstehend |
| F5 | erfüllt | Nur Hashvergleich mit `check_password_hash`; Klartextpasswort wird nie gespeichert; TC-45 bis TC-49 | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Routen → AnmeldungService → abstraktes `NutzerRepository` → SQLite; konkrete Klassen nur in `create_app` | KI | ausstehend |
| G2 | erfüllt mit Erweiterung | Entspricht Entwurf §2 einschließlich der freigegebenen Erweiterung (R26-10) | KI | ausstehend |
| G3 | nicht betroffen | Keine Zeitfensterlogik in #26 | KI | ausstehend |
| G4 | erfüllt | Erweiterung, Abmelden als Ergänzung und Datenbankpfad (R26-07) dokumentiert | KI | ausstehend |
| H1 | erfüllt | `ruff check .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-45 bis TC-57 mit Bezug und Orakel aus AK-01.1/01.2, UC-01, Entwurf §2.1 und den Entscheidungen zu #26 | KI | ausstehend |
| I2 | erfüllt | 77/77; Zeilen- und Zweigüberdeckung je Modul ausgewiesen (Abschnitt 3) | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztest, README, CHANGELOG, KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | `CSRFProtect` zentral; Token in Anmelde- und Abmeldeformular; TC-54 (ohne Token 400) | KI, Werkzeug | ausstehend |
| J2 | erfüllt | Nur `nutzer_id` als Identitätsangabe; `session.clear()` bei Anmeldung, Abmeldung und unbekannter ID; TC-52, TC-55, TC-56. Das `csrf_token` von Flask-WTF liegt technisch bedingt zusätzlich in der Session. Im Browserlauf: Cookie `HttpOnly`, `SameSite=Lax` | KI, Werkzeug, Browserlauf | ausstehend |
| J3 | erfüllt | SECRET_KEY nur aus `HALLENBUCHUNG_SECRET_KEY`, Prüfung vor der Datenbankinitialisierung, kein Ersatzwert; TC-57. Testschlüssel nur in der Testdatei | KI, Werkzeug | ausstehend |
| J4 | erfüllt mit Hinweis | Eine neutrale Meldung (TC-53); Dummy-Hashprüfung (TC-47); Grenzen in R26-04 | KI, Werkzeug, Skript | ausstehend |
| J5 | erfüllt | Templates erhalten nur `g.nutzer.email`; Autoescaping aktiv; TC-52/TC-53 prüfen, dass kein Hash ausgegeben wird | KI, Werkzeug | ausstehend |
| J6 | erfüllt | Feste Weiterleitung auf `/`; `next` wird nicht ausgewertet (TC-52) | KI, Werkzeug | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: Alle betroffenen Punkte erfüllt, G2 mit freigegebener Erweiterung, J4 mit Hinweis (R26-04); F2–F4, F6 und G3 sind von #26 nicht betroffen. Menschlich geprüft: ausstehend.

## 5. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-01 im Browser ([akzeptanztests.md](akzeptanztests.md)); der automatisierte Browserlauf (8/8) ersetzt sie nicht.
4. R26-05: verständliche Fehlerseite bei abgelaufenem CSRF-Token (Vorschlag, nicht beauftragt). Bewertet am 10.12.2026 (#38): Darstellungsfrage, Entscheidung mit #44. **Behoben am 14.12.2026 (#44):** deutsche Fehlerseite mit Status 400, siehe [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 3. Die menschliche Browserprüfung (Schritte A bis F) wurde vom Projektverantwortlichen privat durchgeführt und am 14.12.2026 nachträglich als bestanden bestätigt (ebenda, Abschnitt 3.9); das menschliche Quellcode-Review steht aus.
5. GitHub-Actions-Lauf nach dem Push (Installation von Flask-WTF und WTForms aus `requirements.txt`).
6. AK-01.1 „Buchungsfunktionen aufrufen“ mit #29.


## Nachtrag 10.12.2026 (Issue #38): Bewertung von R26-05

Die Bewertung stammt von Claude Code (Opus) im Auftrag des Projektverantwortlichen; eine menschliche Prüfung steht aus. Es wurden keine Tests ausgeführt und kein Code geändert.

**Funktionale Sicherheit: kein Befund.**
- `CSRFProtect` prüft zentral jede `POST`-Anfrage (`create_app`): Anmelden, Abmelden, Buchen, Stornieren.
- Ein fehlendes oder ungültiges Token lehnt Flask-WTF mit Status 400 ab, bevor die Route läuft. Es ändert sich kein Zustand; TC-54 weist das für fehlende Token nach.
- Ein abgelaufenes Token ist ein ungültiges Token und wird ebenso abgelehnt. Im Repository ist keine abweichende Gültigkeitsdauer konfiguriert (keine `WTF_CSRF_*`-Einstellung), es gilt also der Flask-WTF-Standard. Den Ablauf selbst prüft kein eigener Test; das Verhalten beruht auf Flask-WTF.
- Eine Sicherheitslücke besteht nicht: Der Ablauf erschwert Angriffe zusätzlich, statt sie zu erleichtern.

**Benutzerfreundliche Fehlerdarstellung: verbesserungsfähig.**
- Die Anwendung hat eigene Fehlerseiten nur für 404 und 500 (`routes.py`). Bei einem abgelehnten Token erscheint deshalb die englischsprachige Standardseite „400 Bad Request“ ohne Navigation und ohne Hinweis, die Seite neu zu laden.
- Das betrifft nur Nutzer, die ein Formular länger als die Gültigkeitsdauer offen lassen.
- Abhilfe wäre eine eigene, deutsche Fehlerseite für `CSRFError`.

**Status:** offen als Darstellungsfrage; die abschließende Entscheidung ist für #44 vorgemerkt.

---

**KI-Nutzung:** Reviews 1 und 2, Werkzeugläufe, automatisierter Browserlauf und Protokoll mit Claude Code (Opus) am 06.12.2026. Alle Messwerte stammen aus tatsächlichen Läufen; eine menschliche Prüfung wird nicht behauptet.
