# Reviewprotokoll – Hallenübersicht und Stadtfilter REQ-02 (Issue #27)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus), 06.12.2026, während und nach der Implementierung anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J (R27-01 bis R27-09).
> - **Automatisierter Browserlauf AT-02:** Claude Code mit Headless Chrome 158 über das DevTools-Protokoll, 8/8 Schritte wie erwartet ([akzeptanztests.md](akzeptanztests.md)); keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter, informativer Lauf) sowie pytest mit Zweigüberdeckung, ausgeführt durch Claude Code (Abschnitte 1 und 3).
> - **Skriptgestützte Analysen:** Token-Analyse auf Inline-Kommentare, Zeilenlängen der Templates, zwei Wirksamkeitsproben mit absichtlich fehlerhaftem Code in einer Kopie außerhalb des Repositorys (Claude Code, 06.12.2026; die Skripte liegen nicht im Repository).
> - **Menschliche Quellcodeprüfung, persönliche Testausführung und menschliche Ausführung von AT-02:** **ausstehend**. Die Spalte „Menschliche Prüfung“ in Abschnitt 4 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `req-02-hallenuebersicht` (Basis `620e354`), noch nicht committet |
| Dateien (Code) | neu `src/hallenbuchung/services/hallen_service.py`; geändert `__init__.py`, `routes.py`, `templates/start.html`; Endpunktnamen in `templates/base.html` und `anmelden.html` |
| Dateien (Tests) | `tests/unit/test_hallen_service.py` (TC-58 bis TC-61), `tests/integration/test_hallen_routen.py` (TC-62 bis TC-67) |
| Grundlage | Arbeitsauftrag des Projektverantwortlichen zu #27; REQ-02.1/02.2, US-02, UC-02, UC-08, AK-02.1/02.2; Entwurf §2, §2.2; ADR-01; CLAUDE.md; [Coding-Standard](../coding-standard.md); Vorlesung Kapitel 5 (Kommentare, Verständlichkeit) |
| Wiederverwendet | `Halle`, `HalleRepository.liste`, `SqliteHalleRepository` unverändert (TC-29 bis TC-31 bestehen unverändert); kein neues Repository, kein neues SQL |
| Abgrenzung | Reviews zu #25/#31/#35 und #26 stehen in [reviewprotokoll-25-31.md](reviewprotokoll-25-31.md) und [reviewprotokoll-26.md](reviewprotokoll-26.md). Befunde dieses Protokolls haben die eigenen IDs R27-xx. |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf nach Implementierung | Projektkonfiguration (`pyproject.toml`: E501 79, W505 72) | 0 Meldungen |
| erster erweiterter Lauf | informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | 2 Meldungen RUF002 (R27-02) |
| Abschlusslauf 06.12.2026 | Projektkonfiguration, `ruff check --no-cache .` | **0 Meldungen** („All checks passed!“), Exitcode 0 |
| Abschlusslauf 06.12.2026 | erweitert wie oben, `src` und `tests` | **0 Meldungen** |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 4.

## 2. Befunde

| ID | Grad | Datei | Befund und Auswirkung | Korrektur / Entscheidung | Nachweis | Status |
|---|---|---|---|---|---|---|
| R27-01 | Niedrig | `routes.py`, `base.html`, `anmelden.html` | Der Blueprint hieß seit #26 `"anmeldung"`. Mit der Hallenübersicht hätte die Startseite den irreführenden Endpunkt `anmeldung.start` gehabt (Checkliste C3, D2) | Blueprint in `"web"` umbenannt; sieben `url_for`-Aufrufe angepasst. Pfade und Verhalten unverändert | TC-51 bis TC-57 bestehen unverändert; Modulkopf „Überarbeitet“ | behoben; Entscheidung vom Projektverantwortlichen am 06.12.2026 freigegeben |
| R27-02 | Niedrig | `__init__.py:12`, `routes.py:12` | Gedankenstrich (–) in den neuen „Überarbeitet“-Zeilen der Modul-Docstrings (RUF002, mehrdeutiges Zeichen) | Durch Doppelpunkt ersetzt | erweiterter Ruff-Lauf 0 Meldungen | behoben |
| R27-03 | Niedrig | `templates/start.html:26` | Zeile mit 93 Zeichen (Lesbarkeitsziel 79, Checkliste C1; Ruff prüft Templates nicht) | Attribut `href` umbrochen | Längenanalyse: höchstens 79 Zeichen | behoben |
| R27-04 | Hinweis | `services/hallen_service.py` | Entwurf §2 sieht für den HallenService drei Repositorys vor. Für REQ-02 wird nur `HalleRepository` benötigt; unbenutzte Abhängigkeiten im Konstruktor wären toter Code | Konstruktor vorerst nur mit `halle_repository`. `ZeitfensterRepository`, `BuchungRepository`, `zeitfenster_anzeigen` und `ist_belegt` folgen mit #28. Signatur von `hallen_anzeigen` wie im Entwurf. Im Entwurf als Umsetzungsschritt vermerkt | [entwurf.md](../design/entwurf.md), Abschnitt „Umsetzungsschritt für REQ-02“ | dokumentiert; Entscheidung vom Projektverantwortlichen am 06.12.2026 freigegeben |
| R27-05 | Hinweis | `services/hallen_service.py` | Eine leere Auswahl („Alle Städte“) kommt als `stadt=""` an. Als Filter weitergegeben ergäbe sie eine leere Liste statt der Gesamtübersicht | Leere bzw. nur aus Leerzeichen bestehende Angaben gelten als „kein Filter“; Randleerzeichen werden entfernt; Blockkommentar begründet das | TC-61, TC-66; Wirksamkeitsprobe 1 (Abschnitt 3) | behoben |
| R27-06 | Hinweis | `routes.py` (`start`) | Die Auswahlliste der Städte entsteht aus allen Hallen. Bei aktivem Filter ruft die Route den Service deshalb zweimal auf (zwei kleine Leseanfragen) | Bewusst: keine Stadt fest im Template, kein neues SQL und keine neue Service-Methode außerhalb des Entwurfs. Bei drei Hallen ohne messbare Auswirkung; NFR-01 betrifft die Zeitfensteranzeige (#28) | Blockkommentar in `start` | dokumentiert |
| R27-07 | Hinweis | `templates/start.html` | Eine Stadt ohne Halle (z. B. `/?stadt=Kiel` per URL) steht nicht in der Auswahlliste; das Auswahlfeld zeigt dann „Alle Städte“ | Der aktive Filter wird zusätzlich als Text „Gefiltert nach Stadt: …“ genannt; Hinweis auf das leere Ergebnis und Link „Filter zurücksetzen“ (UC-02/UC-08, Alternativszenario 3a) | TC-65; AT-02 Schritt 8 | dokumentiert |
| R27-08 | Hinweis | `services/hallen_service.py` | Der Stadtname wird exakt verglichen (Vertrag von `HalleRepository.liste`, TC-30); `flensburg` liefert daher keine Halle | Keine Änderung: Die Auswahl liefert exakte Namen; eine Normalisierung der Schreibweise ist nicht gefordert | TC-30 (unverändert) | dokumentiert |
| R27-09 | Hinweis | `hallen_service.py`, `routes.py` | coverage.py zählt bedingte Ausdrücke (`x if … else …`) nicht als Zweige; `hallen_service.py` zeigt daher 0 / 0 Zweige | Beide Ausgänge werden gezielt getestet: `stadt is None` (TC-58) bzw. Text (TC-59 bis TC-61); Route mit und ohne Filter (TC-62 bis TC-66) | Abschnitt 3 | dokumentiert |

## 3. Dynamische Prüfung (Abschlusslauf 06.12.2026)

| Kennzahl | Ergebnis |
|---|---|
| Befehle | `python -m ruff check --no-cache .`, danach `python -m pytest -p no:cacheprovider --cov=hallenbuchung --cov-branch --cov-report=term-missing` (`.venv`, Python 3.12.10, Windows 10) |
| Ruff | „All checks passed!“, Exitcode 0 |
| Testfälle | **93 passed in 21,68 s**, 0 fehlgeschlagen, Exitcode 0; 47 Testfunktionen. Davon 77 unveränderte Ausführungen (TC-20, TC-21, TC-23 bis TC-57) und 16 neue (TC-58 bis TC-67) |
| Zeilenüberdeckung | 264 / 264 = 100 % (`hallen_service.py` 8/8, `routes.py` 51/51, `__init__.py` 29/29, `sqlite_repository.py` 78/78) |
| Zweigüberdeckung | 24 / 24 = 100 % (`routes.py` 8/8, `__init__.py` 4/4, `sqlite_repository.py` 6/6, `anmeldung_service.py` 6/6; `hallen_service.py` 0/0, siehe R27-09) |
| Wirksamkeitsprobe 1 | Kopie im Scratchpad, `hallen_anzeigen` gibt eine leere Angabe ungeprüft weiter (`liste(stadtfilter)`): 10 von 16 neuen Ausführungen schlagen fehl |
| Wirksamkeitsprobe 2 | Kopie im Scratchpad, Route ignoriert den Filter (`hallen = alle_hallen`): TC-64 (2), TC-65 und TC-67 schlagen fehl |

**Automatisierter Browserlauf AT-02** (06.12.2026, Headless Chrome 158.0.8127.108, DevTools-Protokoll): 8 von 8 Schritten wie erwartet. Einzelheiten: [akzeptanztests.md](akzeptanztests.md).

NFR-05 betrifft den BuchungService und ist mit diesem Lauf **nicht** nachgewiesen; der BuchungService existiert noch nicht. Einzelheiten zu den Testfällen: [testfaelle.md](testfaelle.md), Abschnitt 3.2.

## 4. Bewertung der Prüfpunkte A–J

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf · **Skript** = skriptgestützte Analyse (siehe Kopf).

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung).

| Punkt | Urteil | Nachweis / Begründung (neue und geänderte Dateien von #27) | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | `hallen_anzeigen` mit zwei Anweisungen; `start` liest Parameter, fragt den Service und rendert; Hilfsfunktion `_staedte` | KI | ausstehend |
| A2 | erfüllt | Keine Verschachtelung; ein bedingter Ausdruck je Funktion | KI | ausstehend |
| A3 | erfüllt | Konstanten `HALLEN_SERVICE`, `PARAMETER_STADT`; Tests mit `HTTPStatus` und benannten Erwartungswerten | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulkopf mit Name, Zweck, Autor, Datum, Bezug, KI-Unterstützung in allen neuen Python-Dateien; Jinja-Kopfkommentar in `start.html`; bestehende Köpfe nur um „Überarbeitet“ ergänzt | KI | ausstehend |
| B2 | erfüllt | Google-Docstrings für Klasse, `__init__`, `hallen_anzeigen`, Route und Hilfsfunktionen; erweiterter Ruff-Lauf (`D`) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `Args`/`Returns` bei `hallen_anzeigen` und `start`; leere Liste als Ergebnis genannt; keine Ausnahmen | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: leere Angabe ≠ Filter (R27-05), Auswahlliste aus allen Hallen (R27-06), GET für den Filter | KI | ausstehend |
| B5 | erfüllt | Token-Analyse: 0 Inline-Kommentare in den neuen und geänderten Python-Dateien | Skript | ausstehend |
| B6 | erfüllt | Veraltete Aussagen nachgezogen: Kopf von `start.html` („vorläufig“), Modulkopf `routes.py`, README „Hallenübersicht noch nicht umgesetzt“ | KI | ausstehend |
| C1 | erfüllt | Ruff E501/W505 0 Meldungen; Templates höchstens 79 Zeichen je Zeile (R27-03) | Werkzeug, Skript | ausstehend |
| C2 | erfüllt | Namenskonventionen; Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Fachbezeichner wie im Entwurf (`HallenService`, `hallen_anzeigen`, `stadt`); Blueprint `web` (R27-01) | KI | ausstehend |
| C4 | erfüllt | Typangaben an allen öffentlichen Schnittstellen; Ruff `ANN` 0 Meldungen | KI, Werkzeug | ausstehend |
| D1 | erfüllt | Filter nur im Repository; keine doppelte Filterlogik in Service oder Route | KI | ausstehend |
| D2 | erfüllt | Route (HTTP, Darstellung), Service (Filterregel), Repository (Daten) | KI | ausstehend |
| D3 | nicht betroffen | Kein neuer Datenzugriff | KI | ausstehend |
| E1–E4 | nicht betroffen | Keine neuen Fehlerfälle: ein leeres Ergebnis ist kein Fehler (UC-08 3a); technische Datenbankfehler unverändert | KI | ausstehend |
| F1 | erfüllt | Kein SQL in Service und Route; Filterwert wird nur als gebundener Parameter im vorhandenen Repository verwendet | KI | ausstehend |
| F2–F6 | nicht betroffen | Schema, Fremdschlüssel, UNIQUE, Hashes und Eigentümerprüfung unverändert; 77 bestehende Ausführungen bestanden | Werkzeug | ausstehend |
| G1 | erfüllt | Route → HallenService → abstraktes `HalleRepository` → SQLite; konkrete Klasse nur in `create_app` | KI | ausstehend |
| G2 | erfüllt mit Umsetzungsschritt | `hallen_anzeigen(stadt)` wie im Klassendiagramm; Konstruktor vorerst nur mit `HalleRepository` (R27-04) | KI | ausstehend |
| G3 | nicht betroffen | Keine Zeitfensterlogik in #27 | KI | ausstehend |
| G4 | erfüllt | R27-04 und R27-05 im Entwurf und hier dokumentiert | KI | ausstehend |
| H1 | erfüllt | `ruff check .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-58 bis TC-67 mit Bezug und Orakel aus REQ-02, AK-02.1/02.2, UC-02/UC-08 und den Startdaten | KI | ausstehend |
| I2 | erfüllt | 93/93; Zeilen- und Zweigüberdeckung je Modul ausgewiesen (Abschnitt 3) | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztest, README, CHANGELOG, KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Der Filter ist ein GET-Formular ohne Zustandsänderung und braucht kein CSRF-Token; Abmelden-Formular unverändert mit Token (TC-54, TC-55) | KI, Werkzeug | ausstehend |
| J2 | nicht betroffen | Session-Behandlung unverändert; TC-63 nutzt die vorhandene Nutzer-ID-Session | KI, Werkzeug | ausstehend |
| J3 | erfüllt | Keine neuen Geheimnisse; Testschlüssel nur in der Testdatei | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Filterwert wird nur maskiert ausgegeben (Autoescaping); TC-67 mit `<script>`-Eingabe | KI, Werkzeug | ausstehend |
| J6 | erfüllt | Keine neue Weiterleitung; der Zurücksetzen-Link ist fest `url_for('web.start')` | KI | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: Alle betroffenen Punkte erfüllt, G2 mit dokumentiertem Umsetzungsschritt (R27-04); D3, E1–E4, F2–F6, G3, J2 und J4 sind von #27 nicht betroffen. Menschlich geprüft: ausstehend.

## 5. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-02 im Browser ([akzeptanztests.md](akzeptanztests.md)); der automatisierte Browserlauf (8/8) ersetzt sie nicht.
4. ~~Abstimmung zu R27-04 und R27-01~~ – erledigt: Beide Entscheidungen hat der Projektverantwortliche am 06.12.2026 freigegeben. Die Freigabe betrifft die Entscheidungen, nicht die Quellcodeprüfung (Punkt 1 bleibt offen).
5. GitHub-Actions-Lauf nach dem Push.
6. NFR-01 (Zeitverhalten der Zeitfensteranzeige) mit #28; NFR-05 mit dem BuchungService (#29).

---

**KI-Nutzung:** Review, Werkzeugläufe, Wirksamkeitsproben, automatisierter Browserlauf und Protokoll mit Claude Code (Opus) am 06.12.2026. Alle Messwerte stammen aus tatsächlichen Läufen; eine menschliche Prüfung wird nicht behauptet. Freigabevermerk zu R27-01/R27-04 am 06.12.2026 nach Bestätigung durch den Projektverantwortlichen ergänzt.
