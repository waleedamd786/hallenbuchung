# Reviewprotokoll – Zeitfenster und Belegungsstatus REQ-03 (Issue #28)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus), 07.12.2026, während und nach der Implementierung anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J (R28-01 bis R28-13).
> - **Automatisierter Browserlauf AT-03:** Claude Code mit Headless Chrome 158 über das DevTools-Protokoll, 10/10 Schritte wie erwartet ([akzeptanztests.md](akzeptanztests.md)); keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter, informativer Lauf), pytest mit Zweigüberdeckung und die Zeitmessung TC-85 (NFR-01), ausgeführt durch Claude Code (Abschnitte 1, 3 und 4).
> - **Skriptgestützte Analysen:** Zeilenlängen der Templates, drei Wirksamkeitsproben mit absichtlich fehlerhaftem Code in einer Kopie außerhalb des Repositorys, Probe zur erneuten Initialisierung (R28-09), Browser-Zeitmessung (Claude Code, 07.12.2026; die Skripte liegen nicht im Repository).
> - **Menschliche Quellcodeprüfung, persönliche Testausführung und menschliche Ausführung von AT-03:** **ausstehend**. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `req-03-zeitfenster` (Basis `8c28c23`, Merge von PR #67) vor dem Commit |
| Dateien (Code) | geändert `services/hallen_service.py`, `routes.py`, `__init__.py`, `templates/start.html`; neu `templates/zeitfenster.html` |
| Dateien (Tests) | neu `tests/integration/test_zeitfenster_routen.py` (TC-73 bis TC-85); erweitert `tests/unit/test_hallen_service.py` (TC-68 bis TC-72, Fixtures für den neuen Konstruktor); angepasst `tests/integration/test_hallen_routen.py` (Muster der Tabellenzeile, R28-10) |
| Grundlage | Arbeitsauftrag des Projektverantwortlichen zu #28; REQ-03.1/03.2, US-03, UC-03, AK-03.1/03.2; NFR-01/QS-01, NFR-06/QS-06; Entwurf §2, §2.1, §7; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md); Vorlesung Kapitel 5 |
| Wiederverwendet | `Zeitfenster`, `ZeitfensterRepository.liste`, `BuchungRepository.ist_belegt`, `HalleRepository.finde` und ihre SQLite-Implementierungen unverändert; `UngueltigeAuswahlError` aus `fehler.py`; kein neues SQL, kein Schemawechsel, keine neue Abhängigkeit |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md), [#27](reviewprotokoll-27.md). Befunde dieses Protokolls haben die IDs R28-xx. Buchen (REQ-04) ist nicht Teil von #28. |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf nach Implementierung | Projektkonfiguration (`pyproject.toml`: E501 79, W505 72) | 3 Meldungen: 2× W505, 1× E501 (R28-01) |
| erster erweiterter Lauf | informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | zusätzlich 9× RUF001/RUF002 (R28-02), PLR0913/PLR0917 (R28-03) |
| Abschlusslauf 07.12.2026 | Projektkonfiguration, `ruff check --no-cache .` | **0 Meldungen** („All checks passed!“), Exitcode 0 |
| Abschlusslauf 07.12.2026 | erweitert wie oben, `src` und `tests` | **0 Meldungen** |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 5.

## 2. Befunde

| ID | Grad | Datei | Befund und Auswirkung | Korrektur / Entscheidung | Nachweis | Status |
|---|---|---|---|---|---|---|
| R28-01 | Niedrig | `tests/unit/test_hallen_service.py:9, :23` | Modul-Docstring nach der Ergänzung mit 83 bzw. 75 Zeichen (E501, W505) | Neu umbrochen | Ruff 0 Meldungen | behoben |
| R28-02 | Niedrig | `tests/integration/test_zeitfenster_routen.py` | Halbgeviertstrich (–) als Literal in Erwartungswerten und Docstrings (RUF001/RUF002, im Quelltext mit Minus verwechselbar) | Konstante `BIS = "–"` mit Begründung; Docstrings sprachlich („18 bis 19 Uhr“) | erweiterter Ruff-Lauf 0 Meldungen | behoben |
| R28-03 | Niedrig | `tests/unit/test_hallen_service.py` (TC-70) | Testfunktion mit sechs Parametern (PLR0913/PLR0917) | Halle, Tag und Nummer zu einem Tupel `anfrage` zusammengefasst; Fälle und Orakel unverändert | erweiterter Ruff-Lauf 0 Meldungen; 4/4 Fälle | behoben |
| R28-04 | Hinweis | `services/hallen_service.py` | Die Ansicht braucht Name und Stadt der gewählten Halle; das Klassendiagramm sah dafür keine Service-Methode vor. Ohne sie müsste die Route die Halle selbst suchen oder das Repository direkt nutzen (ADR-01) | Öffentliche Methode `halle_anzeigen(halle_id) -> Halle` ergänzt; sie löst bei unbekannter Halle `UngueltigeAuswahlError` aus und wird von `zeitfenster_anzeigen` mitgenutzt. Klassendiagramm in Entwurf §2 nachgezogen | TC-69, TC-71, TC-79 | dokumentiert; **freigegeben** vom Projektverantwortlichen am 07.12.2026: `halle_anzeigen(halle_id)` ist akzeptiert und erhält die Trennung von Route, Service und Repository nach ADR-01 |
| R28-05 | Hinweis | `services/hallen_service.py` | `zeitfenster_anzeigen(halle_id, datum)` verwendet `datum` nicht: Die Zeitfenster gelten laut Startdaten für jeden Tag gleich | Signatur wie im Klassendiagramm beibehalten; der Docstring erklärt die Rolle des Datums | Docstring | dokumentiert |
| R28-06 | Hinweis | `services/hallen_service.py` | `ist_belegt` prüft Halle und Nummer nicht selbst | Vorbedingung im Docstring: Werte stammen aus `zeitfenster_anzeigen`. Eine erneute Prüfung kostete zwei zusätzliche Abfragen je Zeitfenster ohne fachlichen Gewinn | TC-70, TC-82 | dokumentiert |
| R28-07 | Mittel | `routes.py` (`_datum_aus_text`) | `date.fromisoformat` akzeptiert seit Python 3.11 auch `20261210` oder Wochendaten. Solche Angaben wären stillschweigend angenommen worden | Nur die kanonische Form JJJJ-MM-TT wird zugelassen (Rückvergleich mit `isoformat`); Blockkommentar begründet das | TC-80 (`ohne_trennzeichen`); Wirksamkeitsprobe 3 | behoben |
| R28-08 | Hinweis | `routes.py`, `hallen_service.py` | Je Anzeige öffnet die Anwendung 2 + N SQLite-Verbindungen (Halle, Zeitfensterliste, N Belegungsprüfungen). `ist_belegt` nutzt den Index der UNIQUE-Regel (halle_id, datum, zeitfenster_nummer) | Keine Optimierung nötig: Median 2,78 ms (Testclient) bzw. 9,7 ms (Browser) bei 1.000 Buchungen, Grenzwert 1 s (Abschnitt 4). Kein neuer Index, kein Sammel-SQL, Schnittstellen unverändert | TC-85; Browsermessung | dokumentiert |
| R28-09 | Hinweis | `schema.sql`, `datenbank.py` (unverändert, #25) | `initialisiere_datenbank` ergänzt fehlende Startzeitfenster (`ON CONFLICT(nummer) DO NOTHING`). Wird eine Datenbank mit vier geänderten Zeitfenstern erneut gestartet, kommt Zeitfenster 5 (21–22 Uhr) aus den Startdaten wieder hinzu (Probe am 07.12.2026 bestätigt) | Für NFR-06 werden neue Einteilungen über neue Startdaten in `schema.sql` eingeführt, nicht durch Ändern einer bestehenden Datenbank; TC-44 und TC-84 ändern die Testdatenbank erst nach der Initialisierung. Keine Änderung, weil außerhalb von #28; bei einer echten Umstellung zu beachten (vgl. Entscheidung S-25) | Probe im Scratchpad | dokumentiert |
| R28-10 | Hinweis | `tests/unit/test_hallen_service.py`, `tests/integration/test_hallen_routen.py` | Bestehende Tests aus #27 mussten an den Konstruktor mit drei Repositorys und an die dritte Spalte der Hallentabelle angepasst werden | Nur Fixture, Attrappe (`finde` jetzt funktionsfähig) und Regex-Muster angepasst; Testfälle, Eingaben und Orakel von TC-58 bis TC-67 unverändert | 122/122 bestanden | dokumentiert |
| R28-11 | Hinweis | Nachweis NFR-01 | 05-nfr.md fordert höchstens 1 s „unter dokumentierten Bedingungen“; die Bedingung „1.000 gespeicherte Buchungen“ stammt aus dem Arbeitsauftrag zu #28. Entwurf §7 sieht eine Messung im Browser vor | Beides gemessen: Testclient (TC-85, automatisiert) und Browser (AT-03-Lauf, informativ). Grenzwert nicht verändert | Abschnitt 4 | dokumentiert |
| R28-12 | Hinweis | `routes.py`, `zeitfenster.html` | Ohne Datum zeigt die Ansicht nur die Datumsauswahl; ein vorbelegtes Datum (z. B. heute) wäre eine nicht geforderte Annahme | Kein Standarddatum. Für die Klickzählung von NFR-02 (#29) zu berücksichtigen | TC-81 | dokumentiert |
| R28-13 | Hinweis | `tests/integration/test_zeitfenster_routen.py` (TC-85) | Zeitmessungen in einer Testsuite können auf langsamen Rechnern schwanken | Abstand zum Grenzwert etwa Faktor 300; die Messung prüft nur die Obergrenze aus NFR-01 und zählt den ersten Abruf nicht | Abschnitt 4 | dokumentiert |

## 3. Dynamische Prüfung (Abschlusslauf 07.12.2026)

| Kennzahl | Ergebnis |
|---|---|
| Befehle | `python -m ruff check .`, danach `python -m pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` (PowerShell, `.venv`, Python 3.12.10, Windows 10; Befehle wie in CLAUDE.md und im Arbeitsauftrag) |
| Ruff | „All checks passed!“, Exitcode 0 |
| Testfälle | **122 passed in 26,32 s**, 0 fehlgeschlagen, Exitcode 0; 65 Testfunktionen. Davon 93 bestehende Ausführungen (TC-20, TC-21, TC-23 bis TC-67) und 29 neue (TC-68 bis TC-85) |
| Statement Coverage | 309 / 309 = 100 % (`hallen_service.py` 22/22, `routes.py` 82/82, `__init__.py` 29/29, `sqlite_repository.py` 78/78); keine nicht abgedeckten Zeilen |
| Branch Coverage | 32 / 32 = 100 % (`hallen_service.py` 2/2, `routes.py` 14/14, `__init__.py` 4/4, `sqlite_repository.py` 6/6, `anmeldung_service.py` 6/6) |
| Wirksamkeitsprobe 1 | Kopie im Scratchpad; Route fragt immer Zeitfenster 1 statt der jeweiligen Nummer ab: 4 von 20 Ausführungen in `test_zeitfenster_routen.py` schlagen fehl |
| Wirksamkeitsprobe 2 | Route fragt die Belegung immer für Halle 1 ab: TC-77 (`andere_halle`) schlägt fehl |
| Wirksamkeitsprobe 3 | Ohne Rückvergleich auf die kanonische Datumsform: TC-80 (`ohne_trennzeichen`) schlägt fehl |

NFR-05 betrifft den BuchungService und ist mit diesem Lauf **nicht** nachgewiesen; der BuchungService folgt mit #29. Einzelheiten zu den Testfällen: [testfaelle.md](testfaelle.md), Abschnitt 3.3.

## 4. Qualitätsnachweis NFR-01 (QS-01)

| Angabe | Inhalt |
|---|---|
| Anforderung | NFR-01: Die freien Zeitfenster einer Halle werden innerhalb von höchstens 1 Sekunde angezeigt; QS-01: vom Auslösen der Verfügbarkeitsabfrage bis zur sichtbaren Anzeige |
| Messbedingung | Isolierte SQLite-Testdatenbank mit genau 1.000 gespeicherten Buchungen (Bedingung aus dem Arbeitsauftrag zu #28): 2 in der gemessenen Auswahl (Halle 1, 10.12.2026, Zeitfenster 2 und 4), 998 auf drei Hallen, fünf Zeitfenster und Folgetage verteilt; Anzahl per `COUNT(*)` geprüft |
| Gemessene Anfrage | `GET /hallen/1/zeitfenster?datum=2026-12-10` |
| Hardware | AMD Ryzen 5 5600X (6 Kerne, 12 logische Prozessoren), 31,9 GB RAM; Testdatenbank im Temp-Verzeichnis auf Laufwerk C: |
| Software | Windows 10 Home 10.0.19045, Python 3.12.10, Flask 3.1.3, SQLite 3.49.1, Chrome 158.0.8127.108 (headless) |

**Messung A – automatisiert, Flask-Testclient (TC-85):** vollständige Anfrage einschließlich Routing, Service, Repositorys, SQLite und Template-Rendering, gemessen mit `time.perf_counter()`. Ein Aufwärmabruf, danach 20 Messungen (Lauf vom 07.12.2026 mit `pytest -s`):

2,99 · 2,81 · 2,71 · 2,81 · 2,69 · 2,76 · 2,68 · 2,79 · 2,68 · 2,79 · 2,78 · 2,79 · 2,72 · 2,79 · 2,71 · 2,94 · 2,70 · 2,79 · 2,71 · 2,79 ms → **Median 2,78 ms, Maximum 2,99 ms**. Kontrolllauf nach dem Abschlusslauf (gleicher Code): Median 2,71 ms, Maximum 3,01 ms.

**Messung B – Browser, informativ (Lauf zu AT-03):** Flask-Entwicklungsserver, Headless Chrome, zehn Neuladevorgänge; Navigation Timing vom Start der Navigation bis `loadEventEnd`:

10,3 · 9,3 · 9,6 · 9,5 · 9,7 · 9,7 · 9,1 · 9,7 · 9,7 · 9,7 ms → **Median 9,7 ms, Maximum 10,3 ms**.

**Urteil:** NFR-01 ist unter den dokumentierten Bedingungen **erfüllt** (Maximum höchstens 3,01 ms bzw. 10,3 ms gegenüber höchstens 1.000 ms). Es war keine Optimierung nötig (R28-08). Die Messung gilt für die lokale Demonstrationsumgebung; Netzwerklaufzeiten eines entfernten Servers sind nicht enthalten.

## 5. Bewertung der Prüfpunkte A–J

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf · **Skript** = skriptgestützte Analyse (siehe Kopf).

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung).

| Punkt | Urteil | Nachweis / Begründung (neue und geänderte Dateien von #28) | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | Service-Methoden mit ein bis zwei Anweisungen; Route `zeitfenster` mit drei frühen Rückgaben, Rendern über `_zeitfensterseite`; Datumsprüfung in `_datum_aus_text` | KI | ausstehend |
| A2 | erfüllt | Keine Verschachtelung über eine Ebene; je Fehlerfall eine frühe Rückgabe | KI | ausstehend |
| A3 | erfüllt | Konstanten `PARAMETER_DATUM`, `MELDUNG_UNBEKANNTE_HALLE`, `MELDUNG_UNGUELTIGES_DATUM`; HTTP-Status über `HTTPStatus`; Tests mit `NFR01_GRENZE_SEKUNDEN`, `NFR01_ANZAHL_BUCHUNGEN`, `BIS` | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulköpfe mit Zweck, Autor, Datum, Bezug, KI-Unterstützung; bestehende Köpfe nur um „Überarbeitet“ ergänzt; Jinja-Kopfkommentar in `zeitfenster.html` | KI | ausstehend |
| B2 | erfüllt | Google-Docstrings für Konstruktor, `halle_anzeigen`, `zeitfenster_anzeigen`, `ist_belegt`, Route und Hilfsfunktionen; erweiterter Ruff-Lauf (`D`) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `Raises: UngueltigeAuswahlError` bei `halle_anzeigen` und `zeitfenster_anzeigen`; Vorbedingung bei `ist_belegt`; HTTP-Status der Route im `Returns` | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: kanonische Datumsform (R28-07), Kombination von Zeitfenstern und Status in der Route (Entwurf §2.1), Testvorbereitung direkt in der Testdatenbank | KI | ausstehend |
| B5 | erfüllt | Keine Inline-Kommentare in den geänderten Python-Dateien | KI | ausstehend |
| B6 | erfüllt | Modulköpfe und Docstrings an den neuen Umfang angepasst (`hallen_service.py`, `routes.py`, Testattrappe `finde`) | KI | ausstehend |
| C1 | erfüllt | Ruff E501/W505 0 Meldungen (R28-01); Templates höchstens 79 Zeichen je Zeile | Werkzeug, Skript | ausstehend |
| C2 | erfüllt | Namenskonventionen; Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Fachbezeichner wie im Entwurf (`zeitfenster_anzeigen`, `ist_belegt`), neue Methode analog `halle_anzeigen` | KI | ausstehend |
| C4 | erfüllt | Typangaben an allen öffentlichen Schnittstellen; Ruff `ANN` 0 Meldungen | KI, Werkzeug | ausstehend |
| D1 | erfüllt | Hallenprüfung nur in `halle_anzeigen`, von `zeitfenster_anzeigen` wiederverwendet; ein Rendern für alle Fälle | KI | ausstehend |
| D2 | erfüllt | Route: HTTP-Eingaben, Status, Darstellung; Service: Auswahlprüfung und Delegation; Repository: Daten | KI | ausstehend |
| D3 | nicht betroffen | Kein neuer Datenzugriff | KI | ausstehend |
| E1 | erfüllt | Unbekannte Halle als fachlicher Fehler `UngueltigeAuswahlError` → 404 mit Hinweis; technische Datenbankfehler unverändert | KI, Werkzeug | ausstehend |
| E2 | erfüllt | Nur `UngueltigeAuswahlError` und `ValueError` (Datumsumwandlung) werden gezielt abgefangen | KI | ausstehend |
| E3 | erfüllt | Datenzugriff nur über das vorhandene `verbindung()` mit `finally: close()` | KI | ausstehend |
| E4 | erfüllt | Ungültige Eingaben ergeben 400 bzw. 404 ohne Zeitfenster, keine Scheinanzeige (TC-79, TC-80) | KI, Werkzeug | ausstehend |
| F1 | erfüllt | Kein SQL in Service und Route; Halle als `int` aus dem Pfad, Datum als geprüftes `date`; Parameterbindung im vorhandenen Repository | KI | ausstehend |
| F2–F6 | nicht betroffen | Schema, Fremdschlüssel, UNIQUE, Hashes und Eigentümerprüfung unverändert; Anzeige rein lesend (TC-82, AT-03 Schritt 10) | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Route → HallenService → abstrakte Repositorys → SQLite; konkrete Klassen nur in `create_app` | KI | ausstehend |
| G2 | erfüllt mit Erweiterung | Konstruktor und Methoden wie im Klassendiagramm; zusätzlich `halle_anzeigen` (R28-04), im Diagramm nachgezogen | KI | ausstehend |
| G3 | erfüllt | Keine Uhrzeit und keine Anzahl in Service, Route oder Template; TC-84 zeigt vier Zeitfenster à 90 Minuten ohne Codeänderung; TC-72 leere Tabelle | KI, Werkzeug | ausstehend |
| G4 | erfüllt | R28-04, R28-05, R28-06 im Entwurf bzw. hier dokumentiert | KI | ausstehend |
| H1 | erfüllt | `ruff check .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-68 bis TC-85 mit Bezug und Orakel aus REQ-03, AK-03.1/03.2, UC-03, NFR-01, NFR-06 und den Startdaten | KI | ausstehend |
| I2 | erfüllt | 122/122; Zeilen- und Zweigüberdeckung je Modul (Abschnitt 3) | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztest, Entwurf, README, CHANGELOG, KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Die Ansicht ist ein GET-Formular ohne Zustandsänderung, daher ohne CSRF-Token; POST auf die Ansicht → 405 (TC-82) | KI, Werkzeug | ausstehend |
| J2 | nicht betroffen | Session-Behandlung unverändert; TC-78 nutzt die vorhandene Nutzer-ID-Session | KI | ausstehend |
| J3 | erfüllt | Keine neuen Geheimnisse; Testschlüssel nur in Testdateien | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Autoescaping aktiv; ungültige Datumseingabe wird nicht ausgegeben (TC-80 `html`); keine internen Fehlerdetails | KI, Werkzeug | ausstehend |
| J6 | erfüllt | Keine Weiterleitung; feste Links über `url_for` | KI | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: Alle betroffenen Punkte erfüllt, G2 mit dokumentierter Erweiterung (R28-04); D3, F2–F6, J2 und J4 sind von #28 nicht betroffen. Menschlich geprüft: ausstehend.

## 6. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-03 im Browser ([akzeptanztests.md](akzeptanztests.md)); der automatisierte Browserlauf (10/10) ersetzt sie nicht.
4. ~~Abstimmung zu R28-04 (Service-Methode `halle_anzeigen` als Entwurfserweiterung)~~: am 07.12.2026 vom Projektverantwortlichen freigegeben. Die Freigabe ist eine Architekturentscheidung, keine menschliche Quellcodeprüfung; Punkt 1 bleibt offen.
5. GitHub-Actions-Lauf nach dem Push.
6. NFR-02 (Klickzahl, R28-12) und NFR-05 (BuchungService) mit #29; R28-09 bei einer echten Umstellung der Zeitfenster beachten.

---

**KI-Nutzung:** Review, Werkzeugläufe, Zeitmessungen, Wirksamkeitsproben, automatisierter Browserlauf und Protokoll mit Claude Code (Opus) am 07.12.2026. Alle Messwerte stammen aus tatsächlichen Läufen; eine menschliche Prüfung wird nicht behauptet.
