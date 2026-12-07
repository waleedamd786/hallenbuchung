# Reviewprotokoll – Zeitfenster buchen REQ-04 (Issue #29)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus), 07.12.2026, während und nach der Implementierung anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J (R29-01 bis R29-16), danach zweiter Durchgang über den korrigierten Stand.
> - **Automatisierter Browserlauf AT-04:** Claude Code mit Headless Chrome 158 über das DevTools-Protokoll mit echten Mausereignissen, 10/10 Schritte wie erwartet, NFR-02 mit 3 Klicks ([akzeptanztests.md](akzeptanztests.md)); keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter, informativer Lauf), pytest mit Zweigüberdeckung, getrennte Messung der Zweigüberdeckung des BuchungService und wiederholte Gleichzeitigkeitsläufe, ausgeführt durch Claude Code (Abschnitte 1, 3 und 4).
> - **Skriptgestützte Analysen:** Zeilenlängen der Templates, fünf Wirksamkeitsproben mit absichtlich fehlerhaftem Code in einer Kopie außerhalb des Repositorys (Claude Code, 07.12.2026; die Skripte liegen nicht im Repository).
> - **Ergänzung REQ-04.4 (vergangene Buchungstage), 07.12.2026:** KI-unterstütztes Review in zwei Durchgängen (R29-17 bis R29-31; Konsistenzprüfung R29-32), Werkzeugläufe, sieben weitere Wirksamkeitsproben (M6 bis M12) und ein erneuter automatisierter Browserlauf AT-04 mit festem Anwendungsdatum (13/13). Einzelheiten in Abschnitt 7.
> - **Freigaben des Projektverantwortlichen (07.12.2026):** R29-02 (sieben Datumslinks) und R28-04 (`halle_anzeigen`). Das sind Entscheidungen, keine Quellcodeprüfung.
> - **Menschliche Quellcodeprüfung, persönliche Testausführung und menschliche Ausführung von AT-04:** **ausstehend**, auch für die Ergänzung REQ-04.4. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `req-04-buchung` (Basis `50f9e7d`, Merge von PR #68) vor dem Commit |
| Dateien (Code) | neu `services/buchung_service.py`, `templates/fehler.html`; geändert `routes.py`, `__init__.py`, `templates/base.html`, `templates/zeitfenster.html` |
| Dateien (Tests) | neu `tests/unit/test_buchung_service.py` (TC-01 bis TC-08), `tests/integration/test_buchung_routen.py` (TC-22, TC-86 bis TC-98); bestehende Tests unverändert |
| Grundlage | Arbeitsauftrag des Projektverantwortlichen zu #29; REQ-04.1 bis REQ-04.3, US-04, UC-04, UC-07, AK-04.1 bis AK-04.4; NFR-02/QS-02, NFR-04/QS-04, NFR-05/QS-05, NFR-06/QS-06; Entwurf §2, §2.1, §3, §7; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md); Vorlesung Kapitel 5 |
| Wiederverwendet | `Buchung`, `HalleRepository.finde`, `ZeitfensterRepository.finde`, `BuchungRepository.ist_belegt` und `speichere` (UNIQUE-Konflikt → `ZeitfensterBelegtError`) und ihre SQLite-Implementierungen unverändert; `UngueltigeAuswahlError`, `ZeitfensterBelegtError` aus `fehler.py`; `_datum_aus_text` aus #28; CSRF-Schutz aus #26; kein neues SQL, kein Schemawechsel, keine neue Abhängigkeit |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md), [#27](reviewprotokoll-27.md), [#28](reviewprotokoll-28.md). Befunde dieses Protokolls haben die IDs R29-xx. `eigene_buchungen` und `storniere` (REQ-05) sind nicht Teil von #29 und folgen mit #30 |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| erster Lauf nach den Tests | Projektkonfiguration (`pyproject.toml`: E501 79, W505 72) | 4 Meldungen: 3× W505, 1× F541 (R29-13) |
| erster erweiterter Lauf | informativ: `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | zusätzlich 1× PLR2004 (R29-13) |
| Abschlusslauf 07.12.2026 | Projektkonfiguration, `ruff check --no-cache .` | **0 Meldungen** („All checks passed!“), Exitcode 0 |
| Abschlusslauf 07.12.2026 | erweitert wie oben, `src` und `tests` | **0 Meldungen** |
| Templates | Zeilenlänge per Skript (`awk 'length > 79'`) | keine Zeile über 79 Zeichen |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in Abschnitt 5.

## 2. Befunde

| ID | Grad | Datei | Befund und Auswirkung | Korrektur / Entscheidung | Nachweis | Status |
|---|---|---|---|---|---|---|
| R29-01 | Hinweis | Arbeitsauftrag, `testfaelle.md` | Der Arbeitsauftrag sieht neue ergänzende Testfälle „ab TC-45“ vor; TC-45 bis TC-85 sind seit #26 bis #28 vergeben. Eine Vergabe ab TC-45 hätte IDs doppelt belegt | Ergänzende Fälle zu #29 beginnen bei **TC-86** (TC-86 bis TC-98). TC-01 bis TC-08 und TC-22 wie im Gesamtplan; TC-09/TC-10 bleiben für #30 reserviert | ID-Tabelle in [testfaelle.md](testfaelle.md) | dokumentiert; Widerspruch gemeldet |
| R29-02 | Mittel | `routes.py`, `zeitfenster.html` | NFR-02: Mit dem Stand aus #28 brauchte eine Buchung nach der Anmeldung 5 Klicks (Hallenlink, Datumsfeld öffnen, Tag wählen, „Anzeigen“, „Buchen“). NFR-02 wäre verfehlt worden; die Datumsauswahl darf laut Entwurf §7 nicht herausgerechnet werden | Direkte Datumsauswahl wie in Entwurf §7 vorgesehen: sieben GET-Links ab heute (`SCHNELLAUSWAHL_TAGE = 7`, Blockkommentar begründet den Wert); das Datumsfeld bleibt für andere Tage. Buchen-Button direkt am freien Zeitfenster, keine Bestätigungsseite | AT-04: 3 Mausklicks; TC-98 | behoben; **freigegeben** vom Projektverantwortlichen am 07.12.2026: sieben Datumslinks (heute und die nächsten sechs Tage) bleiben; weitere Tage über das Datumsfeld; die Links sind keine Buchungsbeschränkung |
| R29-03 | Hinweis | `routes.py` (`_heute`) | Die Schnellauswahl hängt vom Systemdatum ab; Tests wären sonst tagesabhängig. Ein vorbelegtes Datum widerspräche R28-12 und TC-81 | Kein Standarddatum; `_heute()` kapselt `date.today()` und wird in TC-98 per `monkeypatch` ersetzt | TC-81 unverändert bestanden; TC-98 | dokumentiert; mit REQ-04.4 überholt: `_heute()` entfernt, Datumslinks aus dem Datumsgeber, TC-98 über `HEUTE` (R29-20) |
| R29-04 | Hinweis | `buchung_service.py`, `routes.py` | Weder REQ-04 noch UC-04 noch der Entwurf regeln, ob vergangene Tage buchbar sind. Über das Datumsfeld (oder eine manipulierte Anfrage) ist ein vergangener Tag buchbar. Geprüft wird das Datum nur auf ein gültiges Kalenderdatum in kanonischer Form | Keine Regel erfunden (CLAUDE.md: keine zusätzlichen Fristen). Die Schnellauswahl beginnt bei heute | TC-91 (Datumsformat) | **entschieden** durch den Projektverantwortlichen am 07.12.2026 (REQ-04.4: vergangene Kalendertage in Europe/Berlin nicht buchbar, heute und Zukunft buchbar); umgesetzt, siehe R29-17 und Abschnitt 7 |
| R29-05 | Hinweis | `routes.py` (`buchen`) | Ungültige Eingaben beim Buchen (Datum, Halle, Zeitfenster) könnten mit 400/404 beantwortet werden; Erfolg und Konflikt verwenden Post/Redirect/Get | Einheitlich 303 zurück zur Zeitfensteransicht mit verständlichem Hinweis; bei unbekannter Halle zeigt die Zielseite zusätzlich 404 „Diese Halle gibt es nicht.“. So wiederholt ein Neuladen nie einen POST | TC-91, AT-04 Schritt 6 | dokumentiert |
| R29-06 | Mittel | `routes.py`, neu `fehler.html` | Ohne eigene Behandlung zeigte ein technischer Datenbankfehler Flasks englische Standardseite „Internal Server Error“: keine internen Details, aber nicht der „allgemeine Fehlerhinweis“ aus Entwurf §3. Der erste Entwurf des neuen Hinweistexts behauptete zudem „Es wurde nichts gebucht“, was bei einem Fehler nach dem Speichern nicht sicher zutrifft | `app_errorhandler(500)` rendert `fehler.html` mit neutralem deutschen Hinweis ohne Details und ohne Aussage über den Buchungsstand; die Ausnahme protokolliert Flask selbst. `sqlite3` wird in Routen nicht importiert | TC-96; Wirksamkeitsprobe M5 | behoben |
| R29-07 | Hinweis | Entwurf §3, `datenbank.py` (unverändert) | Entwurf §3 nennt „ggf. eine gezielte Wiederholung bei vorübergehender Sperre“. `verbindung()` wartet bis zu 5 s auf eine Sperre; danach entsteht ein technischer Fehler (500, R29-06) | Keine Wiederholung eingebaut: in 300 Gleichzeitigkeitsversuchen (Abschnitt 4) trat keine Sperrzeitüberschreitung auf; eine Wiederholung wäre ungeprüfte Zusatzlogik. Bei Mehrbenutzerbetrieb neu bewerten | TC-93, TC-94 | dokumentiert |
| R29-08 | Hinweis | `test_buchung_routen.py` | Beim gleichzeitigen HTTP-Test (TC-93) kann bereits die Vorprüfung den zweiten Versuch abweisen; ob der UNIQUE-Pfad tatsächlich greift, bleibt dort offen | Zusätzlich TC-94: Barriere **nach** der Vorprüfung, beide sehen „frei“, die UNIQUE-Regel entscheidet. Probe M1 zeigt: Ohne Vorprüfung besteht TC-93 weiter, die Datenbankregel allein verhindert also Doppelbuchungen | TC-93, TC-94; Probe M1 | dokumentiert |
| R29-09 | Hinweis | `routes.py`, `base.html` | Flash-Meldungen liegen bis zur nächsten Anzeige in der signierten Session (`_flashes`) neben `nutzer_id` | Keine Identitätsangabe, nur Meldungstext; nach der Anzeige entfernt. J2 (einzige Identitätsangabe `nutzer_id`) bleibt erfüllt | TC-22 (Meldung nach Neuladen weg) | dokumentiert |
| R29-10 | Hinweis | `routes.py` | Ein Gast wird zur Anmeldung geleitet; danach führt die Anmeldung zur Hallenübersicht, nicht zurück zum gewählten Zeitfenster | Bewusst kein `next`-Parameter (offene Weiterleitung, Entscheidung zu #26). NFR-02 zählt ab der Hallenübersicht nach der Anmeldung und ist davon nicht betroffen | TC-87; AT-04 Schritt 10 | dokumentiert |
| R29-11 | Hinweis | `__init__.py` | Arbeitsauftrag: keine unnötig doppelten Repository-Instanzen | HallenService und BuchungService teilen sich je eine Instanz von Halle-, Zeitfenster- und Buchungs-Repository; die Instanzen halten nur den Datenbankpfad und öffnen je Aufruf eine eigene Verbindung (Blockkommentar) | Code; 159/159 bestanden | dokumentiert |
| R29-12 | Hinweis | `test_buchung_routen.py` (TC-95) | NFR-06 beim Buchen: Eine erneute Initialisierung fügt Zeitfenster 5 wieder ein (R28-09) | TC-95 ändert die Zeitfenster der Testdatenbank erst nach `create_app`, wie TC-44 und TC-84; Startdaten in `schema.sql` unverändert | TC-95 | dokumentiert |
| R29-13 | Niedrig | `test_buchung_routen.py` | 3× W505 (Docstrings 73–75 Zeichen), F541 (f-String ohne Platzhalter in einer zu umständlichen Prüfung), PLR2004 (Zahl 5 in einem Vergleich) | Docstrings gekürzt; Prüfung der Formularinhalte in TC-97 über einen eigenen regulären Ausdruck je Formular neu geschrieben; Vergleich mit der erwarteten Nummernliste `[1, 2, 3, 4, 5]` statt einer Anzahl | Ruff 0 Meldungen in beiden Läufen | behoben |
| R29-14 | Hinweis | `routes.py` | Die Bestätigung „Das Zeitfenster wurde für Sie gebucht.“ nennt Halle und Uhrzeit nicht | Die Bestätigung erscheint auf der Ansicht der gebuchten Halle und des Tages; das Zeitfenster steht dort als „belegt“ (AK-04.1: „eine Bestätigung erscheint und das Zeitfenster ist belegt“). Keine zusätzliche Abfrage nur für den Meldungstext | TC-22; AT-04 Schritt 4 | dokumentiert |
| R29-15 | Hinweis | `create_app` (Flask-WTF-Standard, unverändert) | Ein CSRF-Token gilt standardmäßig 1 Stunde. Wer eine Zeitfensterseite länger offen lässt und dann bucht, erhält 400 mit englischer Standardseite; es entsteht keine Buchung | Unverändert wie bei der Anmeldung (#26); keine Konfigurationsänderung ohne Auftrag. Nach Neuladen ist Buchen wieder möglich | TC-88 (fehlendes Token) | dokumentiert |
| R29-16 | Niedrig | `zeitfenster.html`, `routes.py` | Im zweiten Durchgang gefunden: Der Kopfkommentar von `zeitfenster.html` nannte die Seite noch „rein lesend“, obwohl sie nun Buchungsformulare enthält; der Modul-Docstring von `routes.py` nannte nur AnmeldungService und HallenService; die Zeile „Keine Zeitfenster hinterlegt.“ überspannte zwei Spalten, die Tabelle hat für Angemeldete aber drei | Kommentar präzisiert (nur die Datumsauswahl ist rein lesend), Docstring um Buchen und BuchungService ergänzt, `colspan` abhängig von der Spaltenzahl | Ruff 0 Meldungen; 159/159; AT-04 erneut 10/10 | behoben |
| R29-17 | Hinweis | `buchung_service.py`, `routes.py`, `fehler.py`, `__init__.py` | Umsetzung der Entscheidung zu R29-04 (REQ-04.4). Die Regel muss auch direkte HTTP-Anfragen erfassen; eine Prüfung nur in der Oberfläche oder der Route genügte nicht | Prüfung `datum < self.heute()` als erste Anweisung in `buche`, vor allen Repository-Zugriffen; `VergangenerTagError` (Unterklasse von `UngueltigeAuswahlError`); Route zeigt exakt „Vergangene Tage können nicht gebucht werden.“ | TC-99, TC-103, TC-104; M6, M8; AT-04 Schritte 11 und 12 | umgesetzt |
| R29-18 | Hoch | Laufzeitumgebung (`.venv`, Windows) | `ZoneInfo("Europe/Berlin")` schlug in der lokalen `.venv` mit `ZoneInfoNotFoundError` fehl: Python bringt unter Windows keine Zeitzonendatenbank mit. Ohne Gegenmaßnahme wäre die Datumsregel lokal nicht lauffähig gewesen | `tzdata==2026.6` in `requirements.txt` (freigegeben); `create_app` prüft die Zeitzone vor jedem Seiteneffekt und bricht mit verständlicher `RuntimeError` ab | TC-102, TC-105; M12; lokal `datetime.now(ZoneInfo("Europe/Berlin"))` nach der Installation erfolgreich | behoben |
| R29-19 | Mittel | `test_buchung_service.py`, `test_buchung_routen.py` | Die Buchungstests buchen feste Tage ab dem 10.12.2026. Mit REQ-04.4 und der Systemuhr wären sie ab dem 11.12.2026 gescheitert (zeitabhängige Tests) | Fester Datumsgeber in allen Buchungstests: Unit-Fixture und Hilfsfunktion `heute=_fester_tag`, Integrations-Fixture `HEUTE`, TC-94 und TC-96 mit eigenem `heute`; Erwartungen unverändert | 171/171 bei Systemdatum 07.12.2026 und Anwendungsdatum 10.12.2026; M7 zeigt, dass die Fälle das Anwendungsdatum tatsächlich verwenden | behoben |
| R29-20 | Mittel | `routes.py` (`_schnellauswahl`) | Die Datumslinks nutzten `date.today()` (Zeitzone des Servers). Läuft der Server in UTC, zeigte der erste Link kurz nach Mitternacht in Berlin den Vortag; die Buchungsregel lehnte ihn dann als vergangen ab | Links aus `BuchungService.heute()`; `_heute()` entfernt, keine zweite Datumsquelle | TC-98; M10; AT-04 Schritt 2 (Links 10.12. bis 16.12. bei Systemdatum 07.12.) | behoben |
| R29-21 | Hinweis | `routes.py` (`buchen`) | `VergangenerTagError` ist eine `UngueltigeAuswahlError`; stünde ihr `except` danach, erschiene der allgemeine Auswahlhinweis | Eigene `except`-Klausel vor der Oberklasse, mit begründendem Kommentar; keine breiteren `except`-Blöcke, technische Fehler unverändert durchgereicht | TC-103 (prüft auch das Fehlen des allgemeinen Hinweises); M11; TC-96 | behoben |
| R29-22 | Niedrig | `test_buchung_service.py`, `test_buchung_routen.py`, `testfaelle.md` | Nach der Umnummerierung der UC-04-Szenarien verwiesen TC-05 und TC-86 noch auf „3a“ (jetzt 4a, belegt) und TC-06 und TC-93 auf „4a“ (jetzt 5a, gleichzeitig) | Docstrings, Testorakel und Tabellenzeilen auf 4a/5a korrigiert; Modul-Docstrings nennen 3a, 4a, 5a | Suche nach „UC-04 3a“/„4a“ in `tests/` und `docs/testing/` | behoben |
| R29-23 | Niedrig | `test_buchung_service.py` | Der Fehlerpfad bei fehlenden Zeitzonendaten in `buchung_service.py` war nur durch den Integrationstest TC-102 gedeckt; die getrennte NFR-05-Messung allein aus Unit-Tests zeigte 32/34 Anweisungen | TC-105 als Unit-Test ergänzt | Unit-Messung 34/34 Anweisungen, 8/8 Zweige | behoben |
| R29-24 | Hinweis | `zeitfenster.html` (unverändert) | Für vergangene Tage zeigt die Ansicht Angemeldeten weiterhin „Buchen“-Schaltflächen, die abgelehnt werden | Bewusst akzeptiert: AK-04.5 verlangt einen Buchungsversuch über die Oberfläche mit Hinweis; Ausblenden wäre nur Komfort und keine Absicherung und ist nicht beauftragt | TC-103, AT-04 Schritt 11 | akzeptiert |
| R29-25 | Hinweis | `routes.py` (`_schnellauswahl`) | Die Zeitfensteransicht bezieht ihr Datum vom BuchungService, nicht vom HallenService | Akzeptiert nach Entwurf §2.2: eine einzige Datumsquelle, keine zusätzliche Klasse; die Abhängigkeit läuft weiterhin Route → Service | Entwurf §2.2 | akzeptiert |
| R29-26 | Hinweis | `__init__.py` | Der Konfigurationswert `HEUTE` wird nicht auf Aufrufbarkeit geprüft; ein falscher Wert fiele erst beim ersten Datumsbezug auf | Akzeptiert: `HEUTE` ist nur für Tests vorgesehen und hat einen gesetzten Standard; eine Prüfung wäre zusätzliche Komplexität ohne fachlichen Nutzen | – | akzeptiert |
| R29-27 | Hinweis | Tests zu #26 bis #28 | Diese Tests verwenden den Standard-Datumsgeber und damit die echte Uhr | Akzeptiert: Sie buchen nicht und prüfen weder Datumslinks noch die Datumsregel; ihre Erwartungen hängen nicht vom Tag ab | 171/171 | akzeptiert |
| R29-28 | Hinweis | `akzeptanztests.md` (AT-04, menschliche Ausführung) | Beim Start mit `flask run` wie im README lässt sich `HEUTE` nicht setzen; das feste Szenariodatum 10.12.2026 ist nur im automatisierten Lauf vorgebbar | Menschliche Schritte 11 bis 13 beziehen sich auf gestern, heute und morgen nach dem tatsächlichen Datum in Europe/Berlin; im Testdokument erläutert | – | akzeptiert |
| R29-29 | Niedrig | `testfaelle.md` §6 | Zweiter Durchgang: §6 nannte für TC-93/TC-94 „je 120 Versuchspaare“, §3.4 und Abschnitt 4.2 dieses Protokolls aber 5 × 30 = 150 | Auf 150 korrigiert und um den Lauf nach REQ-04.4 ergänzt; die Zahl 150 selbst war ungenau und ist mit R29-32 überholt | Abschnitt 4.2 | behoben, überholt durch R29-32 |
| R29-30 | Niedrig | `reviewprotokoll-29.md` | Zweiter Durchgang: Eine Leerzeile vor R29-16 trennte diese Zeile von der Befundtabelle; in der Markdown-Darstellung erschien R29-16 nicht als Tabellenzeile | Leerzeile entfernt | Ansicht der Tabelle | behoben |
| R29-31 | Hinweis | AT-04-Skript (Scratchpad, nicht im Repository) | Erster Browserlauf mit REQ-04.4 brach in Schritt 12 mit HTTP 400 ab: Das Skript las das CSRF-Token vor der Anmeldung, die Anmeldung leert aber die Session | Skript korrigiert (Token nach der Anmeldung lesen); Anwendung unverändert; vollständiger Lauf wiederholt | AT-04 13/13 | behoben (Testwerkzeug) |
| R29-32 | Mittel | `testfaelle.md` §3.4 und §6, dieses Protokoll Abschnitt 4.2 | Konsistenzprüfung am 07.12.2026 anhand des Sitzungsprotokolls: Die NFR-04-Angabe „fünf Einzelläufe, 150 Versuchspaare“ war ungenau. Tatsächlich gab es historisch sechs protokollierte Läufe (der Lauf 6/24 fehlte; 3/27 war ein Lauf der gesamten Integrationsdatei), und die Angabe „30/30“ zum Stand nach REQ-04.4 nannte nur einen Einzellauf | Historische und aktuelle Nachweise getrennt; Läufe einzeln und kumuliert aufgeführt; keine nicht durchgeführten Wiederholungen angegeben. Das Urteil zu NFR-04 ändert sich nicht | Abschnitt 4.2, `testfaelle.md` §3.4, §3.5, §6 | behoben |

**Zweiter Durchgang:** Nach den Korrekturen R29-01 bis R29-15 wurden der Diff, die Befunde und die Checkliste erneut gelesen; dabei entstand R29-16. Danach wurden Ruff, die gesamte Testsuite und AT-04 erneut ausgeführt; die Ergebnisse in den Abschnitten 1, 3 und 4 stammen aus diesen Läufen. Weitere Befunde ergaben sich nicht.

## 3. Dynamische Prüfung (Abschlusslauf 07.12.2026)

| Kennzahl | Ergebnis |
|---|---|
| Befehle | `python -m ruff check --no-cache .`, danach `python -m pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` (PowerShell, `.venv`, Python 3.12.10, Windows 10; Befehle wie in CLAUDE.md und im Arbeitsauftrag) |
| Ruff | „All checks passed!“, Exitcode 0 |
| Testfälle | **159 passed in 81,06 s**, 0 fehlgeschlagen, Exitcode 0; 86 Testfunktionen. Davon 122 bestehende Ausführungen (TC-20, TC-21, TC-23 bis TC-85) und 37 neue (TC-01 bis TC-08, TC-22, TC-86 bis TC-98). Frühere Läufe vor R29-16: 159 passed in 160,77 s bzw. 51,06 s (Laufzeit schwankt mit der Umgebung) |
| Statement Coverage | 371 / 371 = 100 % (`buchung_service.py` 18/18, `routes.py` 122/122, `__init__.py` 33/33, `hallen_service.py` 22/22, `anmeldung_service.py` 25/25, `sqlite_repository.py` 78/78); keine nicht abgedeckten Zeilen |
| Branch Coverage gesamt | 42 / 42 = 100 % (`buchung_service.py` 6/6, `routes.py` 18/18, `__init__.py` 4/4, `sqlite_repository.py` 6/6, `anmeldung_service.py` 6/6, `hallen_service.py` 2/2) |
| Branch Coverage BuchungService | 6 / 6 = 100 %, allein aus den Unit-Tests TC-01 bis TC-08 (Abschnitt 4, NFR-05) |
| Wirksamkeitsprobe M1 | Vorprüfung `ist_belegt` entfernt: TC-01, TC-05, TC-07 (`bei-pruefung`), TC-94 schlagen fehl; TC-93 besteht (UNIQUE allein genügt) |
| Wirksamkeitsprobe M2 | Nutzer-ID aus dem Formular statt aus der Session: TC-90 schlägt fehl |
| Wirksamkeitsprobe M3 | Anmeldeprüfung der Route entfernt: TC-87 (beide Fälle) schlägt fehl |
| Wirksamkeitsprobe M4 | Fest kodierter Bereich 1 bis 5 statt Datenabfrage: TC-04 (`ueber-letzter`) und TC-95 schlagen fehl |
| Wirksamkeitsprobe M5 | Jeder Speicherfehler als „belegt“ gemeldet: TC-07 (`beim-speichern`) und TC-96 schlagen fehl |

Einzelheiten zu den Testfällen: [testfaelle.md](testfaelle.md), Abschnitt 3.4.

## 4. Qualitätsnachweise NFR-02, NFR-04, NFR-05, NFR-06

Umgebung aller Messungen: AMD Ryzen 5 5600X (6 Kerne, 12 logische Prozessoren), 31,9 GB RAM; Windows 10 Home 10.0.19045, Python 3.12.10, Flask 3.1.3, Flask-WTF 1.3.0, SQLite 3.49.1, Chrome 158.0.8127.108 (headless); Testdatenbanken im Temp-Verzeichnis auf Laufwerk C:.

### 4.1 NFR-02 (QS-02) – höchstens 3 Klicks nach der Anmeldung

| Angabe | Inhalt |
|---|---|
| Startpunkt | Hallenübersicht, die nach erfolgreicher Anmeldung automatisch erscheint (Entwurf §7: „Nach Anmeldung Hallenübersicht öffnen lassen“) |
| Zählweise | Jeder Mausklick bis zur sichtbaren Bestätigung, einschließlich Datumsauswahl; nicht gezählt: Anmeldung, Scrollen. Keine Bestätigungsseite |
| Messung | Automatisierter Browserlauf AT-04 mit echten Mausereignissen (`Input.dispatchMouseEvent`) |
| Klickpfad | Klick 1: „Zeitfenster anzeigen“ bei Demo-Halle Nord → Klick 2: Datumslink „07.12.“ → Klick 3: „Buchen“ bei 18:00–19:00 → Bestätigung und Status „belegt“ |
| Ergebnis | **3 Klicks**; NFR-02 im automatisierten Browserlauf **erfüllt** |
| Grenzen | Tage außerhalb der sieben Datumslinks brauchen den Weg über das Datumsfeld und damit mehr Interaktionen (R29-02). Die menschliche Zählung im sichtbaren Browser steht aus (AT-04) |

### 4.2 NFR-04 (QS-04) – Gleichzeitige Buchungen

| Angabe | Inhalt |
|---|---|
| Aufbau TC-93 | Anwendung über `create_app` mit isolierter Datenbank; zwei Flask-Testclients mit eigenen, über das Formular angemeldeten Sessions (demo1, demo2) und gültigen CSRF-Tokens; je ein Thread (`ThreadPoolExecutor`) |
| Aufbau TC-94 | Zwei `BuchungService`-Instanzen mit eigenen echten SQLite-Repositorys; je ein Thread; das Buchungs-Repository wartet nach der Vorprüfung an der Barriere |
| Synchronisation | `threading.Barrier(2, timeout=10)`: TC-93 gibt beide POST-Anfragen gleichzeitig frei; TC-94 lässt beide Vorprüfungen vor dem ersten INSERT abschließen. Kein `sleep` |
| Verbindungen | Jeder Repository-Aufruf öffnet eine eigene SQLite-Verbindung (`verbindung()`), also getrennte Verbindungen je Anfrage |
| Wiederholungen | Je Testlauf 30 Wiederholungen auf je einem neuen Tag. Zahl der Läufe: siehe „Läufe und Ergebnisse“ unten; historische und aktuelle Nachweise sind getrennt |
| Prüfung je Wiederholung | Genau eine Bestätigung bzw. ein Erfolg, genau eine Ablehnung („belegt“ bzw. `ZeitfensterBelegtError`), kein Serverfehler, genau ein Datensatz am Tag, der dem erfolgreichen Nutzer gehört; am Ende genau 30 Datensätze |
| Ergebnis | Alle Wiederholungen aller Läufe wie erwartet; TC-94 in jedem Lauf mit beiden Vorprüfungen „frei“ und genau einem Erfolg |

**Läufe und Ergebnisse (konsolidiert, R29-32):**

| Stand | Lauf | TC-93 Erfolge Nutzer A/B | TC-94 | Versuchspaare je Test |
|---|---|---|---|---|
| historisch, vor `a5e6306` | Lauf der Integrationsdatei mit `-s` | 3/27 | 30/30 | 30 |
| historisch, vor `a5e6306` | drei Einzelläufe mit `-s`, Vorfassung von TC-93 ohne Zustandsausgabe | 9/21, 5/25, 10/20 | je 30/30 | 90 |
| historisch, vor `a5e6306` | zwei Einzelläufe mit `-s`, Fassung von `a5e6306` | 6/24, 8/22 | je 30/30 | 60 |
| **historisch, Summe** | sechs protokollierte Läufe | – | – | **180** |
| aktuell, Code von `351bf8a` | fünf Gesamtläufe (170, 171, 171, 171, 171 passed) ohne Ausgabe der Verteilung | nicht ausgegeben, je 30/30 bestanden | je 30/30 | 150 |
| aktuell, Code von `351bf8a` | zwei Einzelläufe mit `-s` | 6/24, 6/24 | je 30/30 | 60 |
| **aktuell, Summe** | sieben Läufe | – | – | **210** |

Historisch zusätzlich: Gesamtläufe zu `a5e6306` (unter anderem der Abschlusslauf mit 159 passed) mit je 30 Wiederholungen ohne protokollierte Verteilung; sie sind in der historischen Summe nicht enthalten. Die frühere Angabe „5 × 30 = 150“ war ungenau (R29-32).

Datenbankzustand nach jeder Wiederholung im historischen Einzellauf 8/22 (Fassung von `a5e6306`; Ausgabe mit `pytest -s`; „Datensätze am Tag“ zählt Halle 1, Zeitfenster 2 am jeweiligen Tag, „insgesamt“ alle Buchungen der Testdatenbank):

| Wdh. | Tag | TC-93 Erfolg | TC-93 Datensätze Tag / gesamt | TC-94 Erfolg | TC-94 Datensätze Tag / gesamt |
|---|---|---|---|---|---|
| 1 | 10.12.2026 | Nutzer 1 | 1 / 1 | Nutzer 1 | 1 / 1 |
| 2 | 11.12.2026 | Nutzer 2 | 1 / 2 | Nutzer 2 | 1 / 2 |
| 3 | 12.12.2026 | Nutzer 1 | 1 / 3 | Nutzer 2 | 1 / 3 |
| 4 | 13.12.2026 | Nutzer 2 | 1 / 4 | Nutzer 2 | 1 / 4 |
| 5 | 14.12.2026 | Nutzer 2 | 1 / 5 | Nutzer 2 | 1 / 5 |
| 6 | 15.12.2026 | Nutzer 2 | 1 / 6 | Nutzer 2 | 1 / 6 |
| 7 | 16.12.2026 | Nutzer 2 | 1 / 7 | Nutzer 2 | 1 / 7 |
| 8 | 17.12.2026 | Nutzer 1 | 1 / 8 | Nutzer 2 | 1 / 8 |
| 9 | 18.12.2026 | Nutzer 1 | 1 / 9 | Nutzer 1 | 1 / 9 |
| 10 | 19.12.2026 | Nutzer 2 | 1 / 10 | Nutzer 1 | 1 / 10 |
| 11 | 20.12.2026 | Nutzer 2 | 1 / 11 | Nutzer 2 | 1 / 11 |
| 12 | 21.12.2026 | Nutzer 2 | 1 / 12 | Nutzer 2 | 1 / 12 |
| 13 | 22.12.2026 | Nutzer 2 | 1 / 13 | Nutzer 2 | 1 / 13 |
| 14 | 23.12.2026 | Nutzer 2 | 1 / 14 | Nutzer 2 | 1 / 14 |
| 15 | 24.12.2026 | Nutzer 2 | 1 / 15 | Nutzer 2 | 1 / 15 |
| 16 | 25.12.2026 | Nutzer 2 | 1 / 16 | Nutzer 2 | 1 / 16 |
| 17 | 26.12.2026 | Nutzer 2 | 1 / 17 | Nutzer 2 | 1 / 17 |
| 18 | 27.12.2026 | Nutzer 2 | 1 / 18 | Nutzer 2 | 1 / 18 |
| 19 | 28.12.2026 | Nutzer 2 | 1 / 19 | Nutzer 2 | 1 / 19 |
| 20 | 29.12.2026 | Nutzer 1 | 1 / 20 | Nutzer 2 | 1 / 20 |
| 21 | 30.12.2026 | Nutzer 2 | 1 / 21 | Nutzer 2 | 1 / 21 |
| 22 | 31.12.2026 | Nutzer 1 | 1 / 22 | Nutzer 2 | 1 / 22 |
| 23 | 01.01.2027 | Nutzer 2 | 1 / 23 | Nutzer 1 | 1 / 23 |
| 24 | 02.01.2027 | Nutzer 2 | 1 / 24 | Nutzer 2 | 1 / 24 |
| 25 | 03.01.2027 | Nutzer 1 | 1 / 25 | Nutzer 2 | 1 / 25 |
| 26 | 04.01.2027 | Nutzer 2 | 1 / 26 | Nutzer 2 | 1 / 26 |
| 27 | 05.01.2027 | Nutzer 2 | 1 / 27 | Nutzer 2 | 1 / 27 |
| 28 | 06.01.2027 | Nutzer 2 | 1 / 28 | Nutzer 1 | 1 / 28 |
| 29 | 07.01.2027 | Nutzer 1 | 1 / 29 | Nutzer 2 | 1 / 29 |
| 30 | 08.01.2027 | Nutzer 2 | 1 / 30 | Nutzer 2 | 1 / 30 |

**Urteil:** NFR-04 ist **erfüllt**: In keinem der Versuche entstand eine zweite Buchung, und jeder abgewiesene Versuch erhielt den verständlichen Hinweis. Grenzen: Testclient bzw. Service im selben Prozess; ein Mehrprozess-Webserver wurde nicht geprüft.

### 4.3 NFR-05 (QS-05) – Zweigüberdeckung BuchungService

| Kennzahl | Wert |
|---|---|
| Messung | `pytest tests/unit/test_buchung_service.py --cov=hallenbuchung.services.buchung_service --cov-branch --cov-report=term-missing` (nur Unit-Tests mit Testattrappen, 15 passed) |
| Mögliche Zweige | 6 (Halle vorhanden ja/nein, Zeitfenster vorhanden ja/nein, bereits belegt ja/nein) |
| Ausgeführte Zweige | 6 |
| Zweigüberdeckung | **100 %** (Ziel mindestens 80 %) |
| Nicht ausgeführte Zweige | keine |

NFR-05 ist **erfüllt**. Der Gesamtlauf weist für `buchung_service.py` ebenfalls 18/18 Anweisungen und 6/6 Zweige aus.

### 4.4 NFR-06 (QS-06) – Buchen mit anderer Zeitfenstereinteilung

| Ebene | Nachweis |
|---|---|
| Service | TC-03/TC-04: Attrappe mit vier Zeitfenstern à 90 Minuten; Nummer 1 und 4 buchbar, Nummer 5 (im MVP gültig) und 0 abgelehnt. Gültig ist, was hinterlegt ist |
| Route und Datenbank | TC-95: Testdatenbank mit vier Zeitfenstern à 90 Minuten (16–22 Uhr, wie TC-44/TC-84); Nummer 4 (20:30–22:00) gebucht und als belegt angezeigt, Nummer 5 mit Hinweis abgelehnt |
| Code | Keine Klasse, Methode, Route oder Vorlage geändert; kein fest kodierter Bereich 1 bis 5 (Probe M4) |

NFR-06 ist für Anzeige (TC-84) und Buchen (TC-95) **nachgewiesen**. R28-09 ist berücksichtigt (R29-12).

## 5. Bewertung der Prüfpunkte A–J

Legende Prüfart: **KI** = KI-unterstütztes Review (Claude Code) · **Werkzeug** = Ruff bzw. pytest im Abschlusslauf · **Skript** = skriptgestützte Analyse (siehe Kopf).

Spalte **Menschliche Prüfung**: vom Projektverantwortlichen nach eigener Quellcodeprüfung auszufüllen (Datum, Urteil, ggf. Anmerkung).

| Punkt | Urteil | Nachweis / Begründung (neue und geänderte Dateien von #29) | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | `buche` mit drei Prüfungen und einem Speicheraufruf; Route `buchen` mit zwei frühen Rückgaben und einem `try`; Weiterleitung in `_zur_zeitfensterseite` gebündelt | KI | ausstehend |
| A2 | erfüllt | Höchstens eine Verschachtelungsebene; je Fehlerfall eine frühe Rückgabe bzw. ein eigener `except`-Zweig | KI | ausstehend |
| A3 | erfüllt | Konstanten `BUCHUNG_SERVICE`, `SCHNELLAUSWAHL_TAGE` (mit Begründung), `KATEGORIE_*`, `MELDUNG_*`; HTTP-Status über `HTTPStatus`; Tests mit `WIEDERHOLUNGEN`, `FENSTER_18_19`, `ERSTE_NUMMER`/`LETZTE_NUMMER` | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulköpfe mit Zweck, Autor, Datum, Bezug, KI-Unterstützung; bestehende Köpfe nur um „Überarbeitet“ ergänzt; Jinja-Kopfkommentare in `fehler.html`, `zeitfenster.html`, `base.html` | KI | ausstehend |
| B2 | erfüllt | Google-Docstrings für Klasse, Konstruktor, `buche`, Route, Fehlerbehandlung und Hilfsfunktionen; erweiterter Ruff-Lauf (`D`) 0 Meldungen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | `buche`: Vorbedingung (Nutzer-ID aus der Session), `Raises` für beide fachlichen Fehler und `sqlite3.Error`; Route: Nebenwirkung und Weiterleitungsziele im `Returns` | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen: warum die Vorprüfung nicht genügt und die UNIQUE-Regel entscheidet; datengetriebene Gültigkeit der Nummer (ADR-03); Wert der Schnellauswahl (NFR-02); geteilte Repository-Instanzen; Status 303 (PRG) | KI | ausstehend |
| B5 | erfüllt | Ein Inline-Kommentar (UC-04 2a in der Route) verweist auf das Szenario; sonst keine | KI | ausstehend |
| B6 | erfüllt | Modulköpfe von `routes.py`, `__init__.py`, `base.html`, `zeitfenster.html` an den neuen Umfang angepasst; zwei veraltete Stellen im zweiten Durchgang korrigiert (R29-16) | KI | ausstehend |
| C1 | erfüllt | Ruff E501/W505 0 Meldungen (R29-13); Templates höchstens 79 Zeichen je Zeile | Werkzeug, Skript | ausstehend |
| C2 | erfüllt | Namenskonventionen; Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Fachbezeichner wie im Entwurf (`BuchungService`, `buche`, `_repository`, Route `buchen()` wie im Sequenzdiagramm) | KI | ausstehend |
| C4 | erfüllt | Typangaben an allen öffentlichen Schnittstellen; Ruff `ANN` 0 Meldungen | KI, Werkzeug | ausstehend |
| D1 | erfüllt | Datumsprüfung aus #28 wiederverwendet; Konfliktregel nur im Service und in der Datenbank; ein Weiterleitungshelfer | KI | ausstehend |
| D2 | erfüllt | Route: Anmeldung, Eingabeumwandlung, Meldungen, Weiterleitung; Service: fachliche Prüfung und Speicherauftrag; Repository: Daten | KI | ausstehend |
| D3 | erfüllt | Keine implizite Kopplung: Service arbeitet mit `Buchung`-Objekten und Schnittstellenmethoden; die Vorlage erhält nur `fenster`, `belegt`, `datum`; geteilte, zustandslose Repository-Instanzen (R29-11) | KI | ausstehend |
| E1 | erfüllt | Fachliche Fehler (`UngueltigeAuswahlError`, `ZeitfensterBelegtError`) als Hinweis; technische Fehler getrennt als allgemeiner Hinweis (R29-06, TC-07, TC-96) | KI, Werkzeug | ausstehend |
| E2 | erfüllt | Nur die zwei fachlichen Ausnahmen werden in der Route gezielt abgefangen und als Hinweis gezeigt; der Service fängt nichts ab; technische Fehler erreichen unverändert die Fehlerbehandlung und werden von Flask protokolliert (TC-07) | KI | ausstehend |
| E3 | erfüllt | Datenzugriff nur über das vorhandene `verbindung()` mit Commit/Rollback und `close()` | KI | ausstehend |
| E4 | erfüllt | Ungültige Eingaben und Konflikte ohne Buchung und ohne Bestätigung (TC-86, TC-91); kein Erfolg bei technischem Fehler (TC-96) | KI, Werkzeug | ausstehend |
| F1 | erfüllt | Kein SQL in Service und Route; Halle und Nummer als `int` aus dem Pfad, Datum als geprüftes `date`; Parameterbindung im vorhandenen Repository | KI | ausstehend |
| F2 | nicht betroffen | Verbindungsaufbau mit `PRAGMA foreign_keys = ON` unverändert | KI | ausstehend |
| F3 | erfüllt | UNIQUE-Regel und atomares `speichere` unverändert genutzt; Konflikt als fachlicher Fehler (TC-06, TC-94) | KI, Werkzeug | ausstehend |
| F4 | nicht betroffen | CHECK-Regeln unverändert; die Route lässt zusätzlich nur kanonische Kalenderdaten zu (TC-91) | KI | ausstehend |
| F5 | erfüllt | Hashes unverändert; Tests und AT-04 nutzen nur die fiktiven Demo-Konten | KI | ausstehend |
| F6 | nicht betroffen | Keine Änderung oder Löschung bestehender Buchungen (Stornieren folgt mit #30). Gebucht wird nur für die Nutzer-ID aus `g.nutzer`; ein Formularfeld `nutzer_id` ist wirkungslos (TC-90, AT-04 Schritt 8); abgelehnte Versuche lassen bestehende Buchungen unverändert (TC-86, TC-92, TC-93) | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Route → BuchungService → abstrakte Repositorys → SQLite; konkrete Klassen nur in `create_app` | KI | ausstehend |
| G2 | erfüllt | Attribute, Konstruktor und `buche` wie im Klassendiagramm; Ablauf wie im Sequenzdiagramm §3 (finde, finde, ist_belegt, speichere; drei Ausgänge). `eigene_buchungen` und `storniere` folgen mit #30 | KI | ausstehend |
| G3 | erfüllt | Gültigkeit der Nummer nur aus den Daten; TC-04/TC-95 mit vier Zeitfenstern; Probe M4 | KI, Werkzeug | ausstehend |
| G4 | erfüllt | R29-02 bis R29-16 hier und im Entwurf dokumentiert | KI | ausstehend |
| H1 | erfüllt | `ruff check --no-cache .` → „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-01 bis TC-08, TC-22, TC-86 bis TC-98 mit Bezug und Orakel aus REQ-04, AK-04.1 bis AK-04.4, UC-04, UC-07, NFR-02/04/05/06 und dem Entwurf | KI | ausstehend |
| I2 | erfüllt | 159/159; Zeilen- und Zweigüberdeckung je Modul; BuchungService getrennt (Abschnitte 3 und 4) | Werkzeug | ausstehend |
| I3 | erfüllt | Traceability, Testfälle, Akzeptanztest, Entwurf, README-Dateien, CHANGELOG, KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Buchen nur per POST mit CSRF-Token (TC-88: 400 ohne Token); GET → 405 (TC-89, AT-04 Schritt 9) | KI, Werkzeug | ausstehend |
| J2 | erfüllt | Nutzer-ID nur aus der geprüften Session; ungültige Session wie Gast (TC-87); Flash-Meldungen keine Identitätsangabe (R29-09) | KI, Werkzeug | ausstehend |
| J3 | erfüllt | Keine neuen Geheimnisse; Testschlüssel nur in Testdateien; nur fiktive Demo-Konten | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Autoescaping aktiv; keine internen Fehlerdetails (TC-96); Meldungen aus festen Konstanten | KI, Werkzeug | ausstehend |
| J6 | erfüllt | Weiterleitungsziele nur über `url_for` mit Werten aus dem Pfad bzw. dem geprüften Datum; kein `next` (R29-10) | KI | ausstehend |

Ergebnis der KI-, werkzeug- und skriptgestützten Bewertung: Alle betroffenen Punkte erfüllt; F2, F4, F6 und J4 sind von #29 nicht betroffen (F6 mit ergänzendem Nachweis zur Nutzer-ID). Menschlich geprüft: ausstehend.

## 6. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-04 im Browser einschließlich eigener Klickzählung ([akzeptanztests.md](akzeptanztests.md)); der automatisierte Browserlauf (10/10, 3 Klicks) ersetzt sie nicht.
4. ~~Abstimmung zu R29-02~~: am 07.12.2026 vom Projektverantwortlichen freigegeben. R29-04 (vergangene Tage) ist durch REQ-04.4 entschieden und umgesetzt.
5. Menschliche Prüfung der Ergänzung REQ-04.4 (Abschnitt 7) einschließlich der Schritte 11 bis 13 von AT-04.
6. ~~Offen aus #28: Abstimmung zu R28-04~~: `HallenService.halle_anzeigen` am 07.12.2026 vom Projektverantwortlichen freigegeben (siehe [Reviewprotokoll #28](reviewprotokoll-28.md)).

Die Freigaben zu R29-02 und R28-04 sind Architektur- bzw. UI-Entscheidungen des Projektverantwortlichen; sie sind keine menschliche Quellcodeprüfung. Punkte 1, 2, 3 und 5 bleiben offen.
7. GitHub-Actions-Lauf nach dem Push.
8. ~~REQ-05 mit TC-09/TC-10 folgt mit #30.~~ Mit #30 umgesetzt, siehe [Reviewprotokoll #30](reviewprotokoll-30.md).

## 7. Ergänzung REQ-04.4 – vergangene Buchungstage (07.12.2026)

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `req-04-buchung` (Basis `a5e6306`) vor dem Commit |
| Dateien (Code) | geändert `services/buchung_service.py` (Datumsgeber, Zeitzone, Datumsprüfung, `heute()`), `fehler.py` (`VergangenerTagError`), `routes.py` (Hinweis, Datumslinks, `_heute()` entfernt), `__init__.py` (Zeitzonenprüfung beim Start, `HEUTE`), `requirements.txt` (`tzdata==2026.6`); Templates unverändert |
| Dateien (Tests) | `tests/unit/test_buchung_service.py`: TC-99 bis TC-101, TC-105, fester Datumsgeber; `tests/integration/test_buchung_routen.py`: TC-102 bis TC-104, `HEUTE` im Fixture, TC-94/TC-96/TC-98 angepasst |
| Grundlage | Entscheidung des Projektverantwortlichen vom 07.12.2026; REQ-04.4, AK-04.5 bis AK-04.7, UC-04 Schritt 3 und 3a; Entwurf §1, §2, §2.1, §2.2, §3, §7; ADR-01 bis ADR-03; freigegebene Erweiterungen (Parameter `heute`, Methode `heute()`, `VergangenerTagError`, Konfiguration `HEUTE`, `tzdata`) |
| Durchgänge | 1. Durchgang während der Implementierung (R29-17 bis R29-28); 2. Durchgang über den gesamten Diff von Code, Tests und Dokumentation nach dem Abschlusslauf (R29-29, R29-30); R29-31 beim Browserlauf. Nach den Korrekturen wurden die betroffenen Stellen erneut gelesen; Code wurde im zweiten Durchgang nicht geändert |

### 7.1 Werkzeugläufe

| Prüfung | Ergebnis |
|---|---|
| Ruff, Projektkonfiguration (`ruff check --no-cache .`) | „All checks passed!“, Exitcode 0 |
| Ruff, erweitert (`--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72; `src` und `tests`) | „All checks passed!“, Exitcode 0 |
| pytest mit Zweigüberdeckung | **171 passed in 50,58 s**, 0 fehlgeschlagen, Exitcode 0; 93 Testfunktionen |
| Statement Coverage | 390 / 390 = 100 % (`buchung_service.py` 34/34, `routes.py` 123/123, `__init__.py` 34/34) |
| Branch Coverage gesamt | 44 / 44 = 100 % (`buchung_service.py` 8/8, `routes.py` 18/18, `__init__.py` 4/4) |
| Branch Coverage BuchungService, nur Unit-Tests (NFR-05) | 8 / 8 = 100 %, 34/34 Anweisungen, 23 passed |
| Wirksamkeitsproben M6 bis M12 | alle sieben erkannt ([testfaelle.md](testfaelle.md), Abschnitt 3.5) |
| Browserlauf AT-04 | 13/13 wie erwartet, Anwendungsdatum 10.12.2026, 3 Klicks ([akzeptanztests.md](akzeptanztests.md)) |

### 7.2 Nachweis AK-04.5 bis AK-04.7

| Kriterium | Szenario (Europe/Berlin, heute = 10.12.2026) | Automatisierter Nachweis | Ergebnis |
|---|---|---|---|
| AK-04.5 | Buchung am 09.12.2026 über die Oberfläche und als direkte Anfrage | TC-99 (Service, keine Repository-Abfrage), TC-103 (beide Wege, Hinweis wörtlich, Datenbank unverändert), AT-04 Schritte 11 und 12 | erfüllt |
| AK-04.6 | Buchung am 10.12.2026 | TC-100, TC-104 (`heute-ak-04-6`), AT-04 Schritte 4 und 5 | erfüllt |
| AK-04.7 | Buchung am 11.12.2026 | TC-100, TC-104 (`morgen-ak-04-7`), AT-04 Schritt 13 | erfüllt |

### 7.3 NFR nach der Änderung

| NFR | Prüfung nach REQ-04.4 | Urteil |
|---|---|---|
| NFR-01 | TC-85 im Einzellauf: Median 2,88 ms, Maximum 3,07 ms (20 Messungen, 1.000 Buchungen); die Zeitfensteransicht ruft zusätzlich nur den Datumsgeber auf | weiterhin erfüllt |
| NFR-02 | AT-04: weiterhin 3 Klicks (Hallenlink, Datumslink, „Buchen“); die Datumslinks beginnen beim Anwendungsdatum | weiterhin erfüllt |
| NFR-04 | Auf dem Code von `351bf8a` sieben Läufe zu je 30 Wiederholungen, je 210 Versuchspaare für TC-93 und TC-94, alle wie erwartet (Abschnitt 4.2); die Datumsprüfung liegt vor der Vorprüfung und ändert UNIQUE-Regel und `speichere` nicht | weiterhin erfüllt |
| NFR-05 | 8 / 8 Zweige im BuchungService allein aus Unit-Tests | weiterhin erfüllt |
| NFR-06 | TC-03, TC-04, TC-84, TC-95 bestanden; die Datumsregel hängt nicht von den Zeitfenstern ab | weiterhin erfüllt |

### 7.4 Prüfpunkte A–J für die Ergänzung

| Punkt | Urteil | Nachweis / Begründung | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1/A2 | erfüllt | Eine zusätzliche frühe Prüfung in `buche`; zwei kurze Modulfunktionen; keine zusätzliche Verschachtelung | KI | ausstehend |
| A3 | erfüllt | Konstanten `ANWENDUNGSZEITZONE`, `MELDUNG_VERGANGENER_TAG`; Testdaten `HEUTE`, `GESTERN`, `MORGEN` | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Modulköpfe um „Überarbeitet“ mit Bezug ergänzt; Urheberschaft und Daten erhalten | KI | ausstehend |
| B2/B3 | erfüllt | Google-Docstrings für `anwendungszeitzone`, `heute_in_anwendungszeitzone`, `heute()`, Parameter `heute`; `Raises` für `VergangenerTagError` und `RuntimeError`; Ruff `D` 0 Meldungen | KI, Werkzeug | ausstehend |
| B4/B5 | erfüllt | Blockkommentare begründen den Ort der Regel (Service, vor allen Repository-Zugriffen), die Reihenfolge der `except`-Klauseln, die Startprüfung der Zeitzone und den Verzicht auf einen festen UTC-Versatz | KI | ausstehend |
| B6 | erfüllt | Veraltete Szenarioverweise korrigiert (R29-22); Docstring von `routes.buchen` um die Zuständigkeit des Service ergänzt | KI | ausstehend |
| C1–C4 | erfüllt | Ruff E501/W505/N/ANN 0 Meldungen; Fachbezeichner wie im Entwurf (`Datumsgeber`, `heute`, `VergangenerTagError`, `HEUTE`) | Werkzeug, KI | ausstehend |
| D1–D3 | erfüllt | Eine Datumsquelle für Regel und Links (R29-20); keine doppelte Definition; keine versteckten Seiteneffekte (der Datumsgeber liest nur die Uhr) | KI | ausstehend |
| E1/E2 | erfüllt | Fachlicher Fehler gezielt behandelt (R29-21); keine breiten `except`; technische Fehler unverändert (TC-07, TC-96) | KI, Werkzeug | ausstehend |
| E4/F6 | erfüllt | Kein Speichern bei vergangenem Tag; bestehende Buchungen unverändert (TC-99, TC-103, AT-04 Schritte 11 und 12) | KI, Werkzeug | ausstehend |
| G1/G2 | erfüllt | Schichten nach ADR-01 unverändert; Umsetzung wie Klassendiagramm und Sequenzdiagramm in Entwurf §2/§3 | KI | ausstehend |
| H1–H3 | erfüllt | Ruff-Läufe Abschnitt 7.1; keine `noqa`, keine deaktivierten Regeln | Werkzeug | ausstehend |
| I1–I3 | erfüllt | TC-99 bis TC-105 mit Orakel aus REQ-04.4/AK-04.5 bis AK-04.7; 171/171; Dokumentation und Traceability aktualisiert | KI, Werkzeug | ausstehend |
| J1/J2/J6 | erfüllt | Weiterhin nur POST mit CSRF (TC-88, TC-103 direkt mit gültigem Token); Nutzer-ID nur aus der Session; Weiterleitung nur über `url_for` | KI, Werkzeug | ausstehend |
| J3 | erfüllt | Neue Abhängigkeit `tzdata` ohne Geheimnisse; keine Zugangsdaten außer den fiktiven Demo-Konten | KI | ausstehend |

Ergebnis der KI- und werkzeuggestützten Bewertung der Ergänzung: alle betroffenen Punkte erfüllt. Menschlich geprüft: ausstehend.

---

**KI-Nutzung:** Review, Werkzeugläufe, Wirksamkeitsproben, Gleichzeitigkeitsläufe, automatisierter Browserlauf und Protokoll mit Claude Code (Opus) am 07.12.2026; ebenso die Ergänzung zu REQ-04.4 (Abschnitt 7). Alle Messwerte stammen aus tatsächlichen Läufen; eine menschliche Prüfung wird nicht behauptet.
