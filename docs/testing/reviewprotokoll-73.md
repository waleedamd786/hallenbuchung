# Reviewprotokoll – Postleitzahlsuche (Issue #73)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus) hat am 07.12.2026 den vollständigen Diff in zwei Durchgängen anhand der [Review-Checkliste](review-checkliste.md) (Abschnitte A–J) gelesen. Der erste Durchgang lief während der Implementierung über Code und Tests, der zweite vor dem Commit über Code, Tests und Dokumentation. Die Befunde haben die IDs R73-01 bis R73-10.
> - **Automatisierte Browserläufe:** AT-07 (10/10) sowie die Regression mit AT-04 (13/13), AT-05 (13/13) und AT-06 (8/8) liefen in Headless Chrome 158 über das DevTools-Protokoll ([akzeptanztests.md](akzeptanztests.md)). Das ist keine menschliche Prüfung.
> - **Start der echten Anwendung:** Claude Code startete `flask --app hallenbuchung run` auf Port 5001 und führte drei Suchen im Browser aus (Abschnitt 4.3).
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), pytest mit Zweigüberdeckung, getrennte NFR-05-Messung und 16 Wirksamkeitsproben (M34 bis M49), alle ausgeführt durch Claude Code.
> - **Noch ausstehend:** menschliche Quellcodeprüfung, persönliche Testausführung, menschliche Ausführung von AT-07 einschließlich der Prüfung auf einem echten Smartphone. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `plz-suche` (Basis `bf08a0e`, Merge von PR #72) vor dem Commit |
| Dateien (Code) | geändert: `fehler.py` (`UngueltigePostleitzahlError`), `repositories/schnittstellen.py` und `repositories/sqlite_repository.py` (`liste(stadt, plz)`), `services/hallen_service.py` (`pruefe_postleitzahl`, `hallen_anzeigen(stadt, plz)`), `routes.py` (`start`), `templates/start.html` (Suchfeld, Hinweise) |
| Dateien (Tests) | neu: `tests/unit/test_plz_suche_service.py` (TC-146 bis TC-153), `tests/integration/test_plz_suche_routen.py` (TC-154 bis TC-171); angepasst nur in der Signatur der Testattrappen: `test_hallen_service.py`, `test_buchung_service.py`, `test_buchungsverwaltung_service.py` |
| Grundlage | Implementierungsauftrag des Projektverantwortlichen zu #73 (nachträgliche, freigegebene Erweiterung); REQ-02.3 bis REQ-02.5 und AK-02.3 bis AK-02.7 (neu); UC-09 (neu); NFR-01 bis NFR-06; Entwurf §2, §2.1; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md) |
| Unverändert | Datenmodell, `schema.sql`, Hallendaten, Buchungen, `__init__.py`, BuchungService, AnmeldungService, Abhängigkeiten, Linter-Konfiguration |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md) bis [#30](reviewprotokoll-30.md), [#71](reviewprotokoll-71.md). Deren offene menschliche Prüfungen bleiben offen |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| während der Implementierung | Projektkonfiguration | 1× I001 (Leerzeilen nach den Importen in `hallen_service.py`), behoben |
| während der Implementierung | `--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, max-doc-length 72 | 3× W505 (Docstrings über 72 Zeichen in Tests), 5× RUF001 (Unicode-Ziffern im Unit-Test), 1× SIM300 (Integrationstest); alle behoben (R73-02). Dieselbe Ursache wie RUF001 im Integrationstest wurde schon vor dem Ruff-Lauf per Textsuche bemerkt und behoben |
| Abschlusslauf 07.12.2026 | Projektkonfiguration und erweitert, über `src` und `tests` | je **0 Meldungen** („All checks passed!“) |
| `start.html` | Zeilenlänge per Skript | keine Zeile über 79 Zeichen |

Ein grüner Linter ersetzt kein Review; die inhaltliche Prüfung steht in den Abschnitten 2 und 5.

## 2. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Maßnahme | Status |
|---|---|---|---|---|---|
| R73-01 | Niedrig | `test_plz_suche_service.py` | Drei Docstrings nannten AK-/REQ-IDs aus einem früheren Nummerierungsentwurf (z. B. TC-152 „REQ-02.5, AK-02.7“ für die UND-Verknüpfung) | An die endgültige Zuordnung in 04-1 angepasst (TC-147 und TC-153: AK-02.3; TC-152: REQ-02.3, AK-02.6). Alle übrigen Verweise in Code, Tests und Dokumentation im zweiten Durchgang gegen 04-1 geprüft | behoben |
| R73-02 | Niedrig | neue Tests | RUF001 durch Unicode-Ziffern im Quelltext, W505, SIM300 (Abschnitt 1) | Unicode-Ziffern als `\u`-Escape, damit der Quelltext eindeutig bleibt; Docstrings gekürzt; `issubset` statt Vergleich mit Konstante links | behoben |
| R73-03 | Hinweis | `sqlite_repository.py` | Die SQL-Anweisung wird per f-String zusammengesetzt | Sie besteht nur aus festen Textbausteinen (`HALLE_SPALTEN`, `"stadt = ?"`, `"plz = ?"`, `" AND "`); alle Werte sind gebundene Parameter. Begründung im Blockkommentar. Nachweis: TC-157 (SQL-Text als Wert, Tabelle unverändert), M39, M40 | akzeptiert |
| R73-04 | Hinweis | `hallen_service.py` | `str.strip()` entfernt auch Unicode-Leerzeichen am Rand, etwa ein geschütztes Leerzeichen | Der Auftrag verlangt das Entfernen führender und nachfolgender Leerzeichen; Unicode-Leerzeichen sind fachlich gleichwertig. Die fünf Zeichen selbst müssen weiterhin ASCII-Ziffern sein | akzeptiert |
| R73-05 | Hinweis | `routes.py`, `start.html` | Mutation M42 überlebt: Übergibt die Route bei ungültiger PLZ alle Hallen statt `[]`, ändert sich nichts, weil das Template `plz_fehler` vor der Liste prüft | Nachuntersuchung (Abschnitt 2a): `hallen` hat keine weitere Verwendung; die Gegenprobe M50 (nur Template geschwächt) überlebt ebenfalls, M42 und M50 zusammen erkennt TC-161. Doppelte Absicherung von AK-02.4; einzeln ohne beobachtbare Wirkung. Kein zusätzlicher Test, weil er nur den Template-Kontext prüfen könnte | **dokumentierte Einschränkung** |
| R73-06 | Hinweis | `routes.py` | Ohne Filter fragt die Route das Repository jetzt zweimal ab (Auswahlliste und Ergebnis); vorher wurde die Gesamtliste wiederverwendet | Ein einziger Ablauf für alle Fälle ist einfacher zu prüfen. Messung: Übersicht ungefiltert Median 1,38 ms, Maximum 2,43 ms (TC-145); NFR-01 erfüllt | akzeptiert |
| R73-07 | Hinweis | `routes.py`, `hallen_service.py` | Randleerzeichen werden zweimal entfernt: in der Route für die Anzeige im Suchfeld, im Service für die Prüfung | Bewusst: Die fachliche Regel liegt im Service und gilt auch für andere Aufrufer; die Route braucht den bereinigten Wert nur zur Anzeige. Kommentar in der Route. M36 und M43 zeigen, dass beide Stellen getestet sind | akzeptiert |
| R73-08 | Niedrig | `04-2-use-cases.md` | Das Use-Case-Diagramm `use-cases.drawio.svg` zeigt UC-09 nicht | Mit den Abschlusskorrekturen aktualisiert (Abschnitt 2a). Die erste Bewertung „keine bearbeitbare Quelle“ war falsch: Das SVG enthielt das draw.io-Modell bereits im Attribut `content` | **behoben** (Abschlusskorrekturen) |
| R73-09 | Hinweis | `start.html` | Das Suchfeld hat kein `pattern` und kein `maxlength` | Bewusst: Die Prüfung liegt im Server, und jede ungültige Eingabe erhält denselben deutschen Hinweis statt einer Browsermeldung. `inputmode="numeric"` öffnet auf Smartphones den Ziffernblock, ohne Eingaben zu sperren. Begründung im Template-Kopf | akzeptiert |
| R73-10 | Hinweis | Arbeitskopie | Vier Quelldateien haben in der Arbeitskopie LF statt CRLF, weil eine Datumskorrektur per `sed` die Zeilenenden umgestellt hat | Das Repository speichert LF (`git ls-files --eol`: `i/lf`); `git diff --check` ohne Befund, der Diff enthält nur inhaltliche Änderungen. Kein Einfluss auf den Commit | kein Handlungsbedarf |

**Weitere Prüfungen ohne Befund:**

- **Erster Durchgang, Code:** Prüfung vor dem Repository-Zugriff (TC-151, M37), exakte Suche ohne Teilwort (TC-150, TC-156, M40), UND-Verknüpfung (M39), ASCII-Ziffern statt `\d` (M34), `fullmatch` statt `match` (M35), Status 400 statt 500 (TC-161, M41), Ausgabe der Eingabe nur über Autoescaping (TC-162, M47).
- **Zweiter Durchgang, Dokumentation:** Die Erweiterung ist in 04-1, 04-2, Entwurf und Traceability als nachträgliche, vom Projektverantwortlichen freigegebene Verbesserung beschrieben. Sie wird weder den Interviews noch einer Vorgabe der Lehrveranstaltung zugeschrieben. REQ-02.1, REQ-02.2, AK-02.1 und AK-02.2 sind unverändert. Der alte Hinweis für eine leere Stadtliste bleibt, damit AT-02 und TC-65 unverändert gelten.
- **Nicht umgesetzt wie beauftragt:** Umkreissuche, GPS, Karten, externe Dienste, bundesweite Suche, weitere Hallen, Gestaltung.

## 2a. Abschlusskorrekturen und Entscheidungen des Projektverantwortlichen (07.12.2026)

Der Projektverantwortliche hat nach dem Abschlussbericht folgende Entscheidungen mitgeteilt. Claude Code hat sie umgesetzt bzw. hier dokumentiert; es handelt sich nicht um eine menschliche Prüfung von Code, Tests oder Diagramm.

| Befund | Entscheidung | Umsetzung / Folge |
|---|---|---|
| R73-03 (SQL aus festen Textbausteinen) | akzeptiert unter der dokumentierten Voraussetzung: nur feste Bausteine, alle Werte gebunden | keine Änderung |
| R73-04 (ungewöhnliche Randleerzeichen) | akzeptiert | keine Änderung |
| R73-06 (doppelte Abfrage ohne Filter) | akzeptiert, sofern NFR-01 erfüllt bleibt | keine Codeänderung; NFR-01 zuletzt mit TC-145 und TC-171 erfüllt (Abschnitt 4.2) |
| R73-07 (doppeltes Entfernen der Randleerzeichen) | akzeptiert | keine Änderung |
| R71-06 / Smartphone-Darstellung | bleibt für das separate Webdesign-Issue vorgemerkt | keine Gestaltung in #73 |
| R73-08 (Use-Case-Diagramm) | Aktualisierung freigegeben | siehe unten |
| R73-05 (Mutation M42) | Untersuchung beauftragt | siehe unten |

**R73-08 – Use-Case-Diagramm:**

- **Suche nach einer Quelle:** Im Repository und in der Git-Historie gibt es keine eigene `.drawio`-Datei zum Use-Case-Diagramm (nur `ziele.drawio`). Das SVG `use-cases.drawio.svg` (seit Commit `50b3cbe`) enthält jedoch im Attribut `content` das vollständige, unkomprimierte draw.io-Modell. Die Zeichnung selbst ist kein draw.io-Export, sondern aus einfachen SVG-Elementen im Stil dieses Modells aufgebaut.
- **Vorgehen:** Ein Hilfsskript außerhalb des Repositorys hat das eingebettete Modell gelesen und UC-09 ergänzt; daraus wurden die neue Quelldatei und das SVG im bisherigen Stil erzeugt. Das Modell ist wieder im SVG eingebettet und mit `use-cases.drawio` identisch (per Skript verglichen).
- **Fachlicher Inhalt, nur aus 04-2 übernommen:** UC-09 „Nach Postleitzahl suchen“; Assoziation Besucher — UC-09 (Akteurtabelle: Besucher seit #73 auch UC-09); «extend» UC-09 → UC-02 mit der Bedingung [Postleitzahl eingegeben] am Erweiterungspunkt „Hallenliste eingrenzen“ (Beziehungstabelle). Weitere Beziehungen wurden nicht ergänzt; UC-09 hat weder «include» noch eine Beziehung zu UC-08, weil 04-2 keine nennt.
- **Erhalten:** alle 30 bisherigen Modellelemente mit unveränderten IDs, Quellen und Zielen. Geändert sind nur die Statuszeile, die Lage (UC-01, UC-04 bis UC-07, Gast, Nutzer und Fußzeile 90 Pixel tiefer, Systemgrenze entsprechend höher) sowie Weg und Beschriftung der UC-08-Kante (20 Pixel weiter links), damit sich die beiden «extend»-Kanten nicht kreuzen.
- **UML-Notation:** Anwendungsfall als Ellipse in der Systemgrenze, Assoziation als durchgezogene Linie ohne Pfeil, «extend» gestrichelt mit offener Pfeilspitze zum erweiterten Anwendungsfall und Bedingung in eckigen Klammern, wie bei UC-08.
- **Prüfung:** Das SVG wurde in Headless Chrome gerendert und als Bild geprüft: keine Überlappungen, keine Kreuzungen, alle Beschriftungen lesbar. Ob draw.io selbst die Datei fehlerfrei öffnet, ist nicht geprüft; draw.io ist auf dem Prüfrechner nicht installiert.
- **Pfade:** `docs/requirements/use-cases.drawio` (Quelle), `docs/requirements/use-cases.drawio.svg` (eingebunden in 04-2).

**R73-05 – Mutation M42:** Die Nachuntersuchung steht in [testfaelle.md](testfaelle.md), Abschnitt 3.9. Ergebnis: Die Mutation ist allein nicht beobachtbar, ebenso die Gegenprobe M50 am Template; beide zusammen erkennt TC-161. Ein zusätzlicher Test wurde nicht ergänzt. Es wird nicht behauptet, dass alle Mutationen erkannt wurden.

**Prüfungen der Abschlusskorrekturen:** Code und Tests blieben unverändert. Ausgeführt wurden die Mutationsläufe M42, M50 und M42+M50 gegen `tests/unit`, `test_plz_suche_routen.py` und `test_hallen_routen.py`, das Rendern und die Bildprüfung des Diagramms, der Modellvergleich und die vollständige Diff-Prüfung. Ruff, der vollständige pytest-Lauf und die Browserläufe wurden nicht wiederholt, weil sich Code und Tests nicht geändert haben; es gelten die Läufe aus den Abschnitten 1, 3 und 4.

## 3. Dynamische Prüfung

**Abschlusslauf 07.12.2026:** `pytest --cov=hallenbuchung --cov-branch --cov-report=term-missing` → **297 passed in 109,89 s**, Exitcode 0. Davon sind 240 bisherige und 57 neue Ausführungen (26 Testfunktionen).

| Modul | Zeilen | Zweige |
|---|---|---|
| `services/hallen_service.py` | 32 / 32 | 6 / 6 |
| `repositories/sqlite_repository.py` | 86 / 86 | 8 / 8 |
| `routes.py` | 163 / 163 | 24 / 24 |
| `fehler.py`, `repositories/schnittstellen.py` | 5 / 5, 27 / 27 | – |
| übrige Module | unverändert 100 % | unverändert 100 % |
| **Gesamt** | **465 / 465 = 100 %** | **64 / 64 = 100 %** |

**Wirksamkeitsproben M34 bis M49:** 15 von 16 erkannt, M42 äquivalent (R73-05). Einzelheiten stehen in [testfaelle.md](testfaelle.md), Abschnitt 3.9. Die Originaldateien wurden nach jeder Probe aus einer Sicherung zurückgeschrieben; `git status` war danach unverändert.

**Hinweis zum Regressionslauf:** Im ersten Regressionsdurchgang von AT-05 und AT-06 teilten sich die drei Skripte wegen eines Fehlers in der Shell-Ersetzung meines Aufrufs einen Arbeitsordner und damit eine Datenbank. AT-05 brach deshalb ab, AT-06 zeigte Abweichungen durch fremde Buchungen. Nach dem Löschen dieses Ordners liefen alle drei mit getrennten, neuen Datenbanken wie erwartet. Ursache war der Prüfaufbau, nicht die Anwendung.

## 4. Qualitätsnachweise

### 4.1 Anforderungen des Auftrags

| Auftragspunkt | Nachweis |
|---|---|
| Genau fünf ASCII-Ziffern; PLZ als Zeichenkette mit führenden Nullen | TC-146, TC-148, TC-156, TC-161, TC-163 |
| Randleerzeichen entfernen; leeres Feld ohne Filter | TC-146, TC-147, TC-164, TC-165 |
| Exakte Suche, keine Teilwort- oder Umkreissuche | TC-150, TC-154, TC-156 |
| Demo-Hallen ohne PLZ nur bei inaktivem PLZ-Filter | TC-149, TC-153, TC-154, TC-158, TC-165 |
| Kombination keine / nur Stadt / nur PLZ / beide (UND) | TC-152, TC-153, TC-155, TC-166 bis TC-168, AT-07 Schritte 1, 2, 5, 6 |
| Hinweise mit festem Wortlaut; serverseitig; kein HTTP 500 | TC-160, TC-161, TC-167, AT-07 Schritte 3, 4, 6 |
| Zurücksetzen hebt beide Filter auf | TC-169, AT-07 Schritt 7 |
| Beschriftung, Platzhalter, aktive Filter, Wert bleibt, Smartphone-Attribute | TC-158, TC-161, AT-07 Schritte 1, 2, 4 |
| Schichten, kein SQL in Routen, parametrisiert, keine Migration | Abschnitt 5 (D2, F1, G1), TC-157 |
| Zeitfenster, Buchen, Stornieren nach der Suche | TC-170, AT-07 Schritte 8 bis 10 |

### 4.2 NFR-01 bis NFR-06

| NFR | Ergebnis |
|---|---|
| NFR-01 (≤ 1 s) | TC-171 misst die kombinierte Suche (Heide + 25746): 20 Messungen, Median 1,12 ms, Maximum 1,44 ms. TC-145 (Übersicht, 33 Hallen) im selben Lauf: Median 1,38 ms, Maximum 2,43 ms. Testclient, Windows 10, Python 3.12.10 |
| NFR-02 (≤ 3 Klicks) | Nicht verschlechtert: Die Suche ist optional; AT-04 weiterhin 3 Klicks |
| NFR-03 (nur Hashes) | unverändert; keine neuen Konten |
| NFR-04 (Doppelbuchung) | UNIQUE-Regel und Buchungsablauf unverändert; TC-93/TC-94 im Gesamtlauf bestanden |
| NFR-05 (≥ 80 % Zweige BuchungService) | getrennt gemessen: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch` → 91 passed, **10 / 10 = 100 %** |
| NFR-06 (andere Zeitfenster ohne Codeänderung) | TC-44, TC-84, TC-95, TC-124 bestanden; die Erweiterung ändert keine Zeitfensterlogik |

### 4.3 Start der echten Anwendung

- **Start:** `flask --app hallenbuchung run --port 5001` mit zufälligem `HALLENBUCHUNG_SECRET_KEY` und einer neuen Datenbank im Scratchpad. Port 5000 blieb unberührt; ein dort eventuell laufender Server des Nutzers wurde nicht beendet.
- **Ablauf:** Im Headless-Chrome wurden über das Formular drei Suchen ausgeführt: „25746“ → Status 200, 5 Hallen; „99999“ → Status 200, „Für Ihre Suche wurden keine Sporthallen gefunden.“; „25a46“ → Status 400, „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“. Gesamt 3/3 wie erwartet; der Server wurde danach beendet.
- **Belege:** Screenshots liegen im Scratchpad, nicht im Repository.

## 5. Bewertung der Prüfpunkte A–J

| Punkt | Bewertung | Begründung / Nachweis | Prüfart | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | erfüllt | `pruefe_postleitzahl` hat eine Aufgabe mit zwei frühen Rückgaben; `liste` baut nur den Filter und liest | KI | ausstehend |
| A2 | erfüllt | Keine tiefe Verschachtelung; Route mit einem `try`-Block | KI | ausstehend |
| A3 | erfüllt | `POSTLEITZAHL_MUSTER`, `PARAMETER_PLZ`, `MELDUNG_UNGUELTIGE_PLZ`, `MELDUNG_KEINE_TREFFER` mit Begründung; Tests mit benannten PLZ-Konstanten | KI, Werkzeug | ausstehend |
| B1 | erfüllt | Neue Testmodule mit vollständigem Kopf; bestehende Köpfe nur um „Überarbeitet … #73“ ergänzt, Urheberschaft und Daten erhalten | KI | ausstehend |
| B2 | erfüllt | Docstrings für neue Funktion, Ausnahme, erweiterte Methoden (mit `Raises`), alle Tests und Hilfsfunktionen | KI, Werkzeug | ausstehend |
| B3 | erfüllt | Vorbedingung „bereits geprüfte PLZ“ an der Schnittstelle; Repository wird bei ungültiger PLZ nicht abgefragt (Docstring) | KI | ausstehend |
| B4 | erfüllt | Blockkommentare begründen `[0-9]` statt `\d`, die festen SQL-Bausteine, das Strip in der Route und das Fehlen von `pattern` | KI | ausstehend |
| B5 | erfüllt | Keine überflüssigen Inline-Kommentare | KI | ausstehend |
| B6 | erfüllt | Docstrings von `liste`, `hallen_anzeigen` und `start` an das neue Verhalten angepasst; veraltete AK-Verweise korrigiert (R73-01) | KI | ausstehend |
| C1 | erfüllt | E501/W505 0 Meldungen; Template-Zeilen ≤ 79 | Werkzeug | ausstehend |
| C2 | erfüllt | Ruff `N` 0 Meldungen | Werkzeug | ausstehend |
| C3 | erfüllt | Deutsche Bezeichner (`plz`, `pruefe_postleitzahl`, `UngueltigePostleitzahlError`) konsistent zu `Halle.plz` und Glossar | KI | ausstehend |
| C4 | erfüllt | Typangaben `str \| None`, `tuple[str, int]`; Ruff `ANN` 0 Meldungen | Werkzeug | ausstehend |
| D1 | erfüllt | Ein Abfrageweg statt zweier Zweige im Repository; doppeltes Strip begründet (R73-07) | KI | ausstehend |
| D2 | erfüllt | Prüfung im Service, Filter im Repository, Darstellung in Route und Template (ADR-01) | KI | ausstehend |
| D3 | erfüllt | Signaturen kompatibel erweitert (Standardwert `None`); bestehende Aufrufe unverändert | KI, Werkzeug | ausstehend |
| E1 | erfüllt | Eigene fachliche Ausnahme `UngueltigePostleitzahlError`; nicht von `UngueltigeAuswahlError` abgeleitet, damit Buchungsrouten sie nicht versehentlich abfangen | KI | ausstehend |
| E2 | erfüllt | Route fängt nur `UngueltigePostleitzahlError`; `sqlite3.Error` erreicht weiter die allgemeine Fehlerbehandlung | KI | ausstehend |
| E3 | erfüllt | Nur das vorhandene `verbindung()` | KI | ausstehend |
| E4 | erfüllt | Hinweise ohne interne Details; kein Traceback (TC-161) | KI, Werkzeug | ausstehend |
| F1 | erfüllt | Alle Werte gebunden; dynamisch nur feste Bausteine (R73-03); kein SQL außerhalb von `repositories/` | KI, Werkzeug | ausstehend |
| F2 | nicht betroffen | Keine Schreibzugriffe; Fremdschlüssel unverändert | KI | ausstehend |
| F3 | nicht betroffen | UNIQUE-Regeln unverändert | KI | ausstehend |
| F4 | erfüllt | Schema unverändert; die PLZ-Regel der Datenbank (TC-134) und die der Eingabe (TC-148) stimmen überein | KI, Werkzeug | ausstehend |
| F5 | erfüllt | Keine neuen Konten oder Zugangsdaten | KI | ausstehend |
| F6 | nicht betroffen | Eigentümerprüfung unverändert (TC-170 storniert die eigene Buchung) | KI, Werkzeug | ausstehend |
| G1 | erfüllt | Route → Service → abstraktes Repository → SQLite; keine neue Abhängigkeit | KI | ausstehend |
| G2 | erfüllt | Klassendiagramm in Entwurf §2 um `plz` ergänzt; §2.1 und Umsetzungsabschnitt zu #73 | KI | ausstehend |
| G3 | nicht betroffen | Zeitfenster unverändert aus den Startdaten | KI | ausstehend |
| G4 | erfüllt | Erweiterung in 04-1, 04-2, Entwurf und Traceability als nachträgliche, freigegebene Verbesserung; bestehende IDs unverändert | KI | ausstehend |
| H1 | erfüllt | „All checks passed!“ | Werkzeug | ausstehend |
| H2 | erfüllt | Keine `noqa`, keine deaktivierten Regeln | Werkzeug, KI | ausstehend |
| H3 | erfüllt | Erweiterter Lauf ausgewertet (Abschnitt 1) | Werkzeug, KI | ausstehend |
| I1 | erfüllt | TC-146 bis TC-171 mit Bezug und Orakel aus REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7 und dem Auftrag; erwartete Treffer per SQL | KI | ausstehend |
| I2 | erfüllt | 297/297; Zeilen und Zweige je Modul; NFR-05 getrennt | Werkzeug | ausstehend |
| I3 | erfüllt | Anforderungen, Use Cases, Entwurf, Traceability, Testfälle, Akzeptanztests, README-Dateien, CHANGELOG und KI-Nutzung aktualisiert | KI | ausstehend |
| J1 | erfüllt | Suche per GET ohne Zustandsänderung, daher kein CSRF-Token nötig; Buchen und Stornieren nach der Suche mit Token (TC-170) | KI, Werkzeug | ausstehend |
| J2 | nicht betroffen | Session unverändert | KI | ausstehend |
| J3 | erfüllt | Keine Geheimnisse, keine Datenbanken im Repository; Schlüssel in AT-07 zufällig | KI | ausstehend |
| J4 | nicht betroffen | Anmeldung unverändert | KI | ausstehend |
| J5 | erfüllt | Eingabe nur über Autoescaping zurückgegeben (TC-162, M47) | KI, Werkzeug | ausstehend |
| J6 | erfüllt | „Filter zurücksetzen“ verweist fest auf `url_for('web.start')`; keine neuen Weiterleitungen | KI | ausstehend |

## 6. Offene Punkte

1. Menschliche Quellcodeprüfung durch den Projektverantwortlichen; Spalte „Menschliche Prüfung“ ausfüllen.
2. Persönliche Ausführung von Ruff und pytest auf diesem Stand.
3. Menschliche Ausführung von AT-07 im Browser, einschließlich Schritt 11 auf einem echten Smartphone ([akzeptanztests.md](akzeptanztests.md)).
4. ~~R73-08: Use-Case-Diagramm um UC-09 ergänzen~~ – erledigt mit den Abschlusskorrekturen (Abschnitt 2a). Offen ist nur die Kontrolle, dass draw.io `use-cases.drawio` fehlerfrei öffnet.
5. Darstellung auf schmalen Bildschirmen weiterhin im vorgemerkten Issue zu professionellem und responsivem Webdesign (R71-06); nicht Teil von #73.
6. GitHub-Actions-Lauf nach dem Push.
7. Ein bereits laufender lokaler Server zeigt die Suche erst nach einem Neustart.
8. Offene menschliche Prüfungen aus #25 bis #30 und #71 bleiben unverändert offen.

---

**KI-Nutzung:** Review in zwei Durchgängen, Werkzeugläufe, Browserläufe und dieses Protokoll mit Claude Code (Opus) am 07.12.2026 nach dem Implementierungsauftrag zu #73. Keine menschliche Prüfung behauptet. Details: [KI-Nutzung](../ki-nutzung.md).
