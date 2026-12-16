# Reviewprotokoll #40 – Traceability-Matrix vervollständigen

**Gegenstand:** [Traceability-Matrix](../traceability.md), neuer Abschnitt 7 mit Anhang A sowie Korrekturen in den Abschnitten 2 und 3.
**Branch:** `traceability-40`, erstellt von `main` = `origin/main` = `665bc04` (Merge von #39, Tag `v0.9`).
**Art:** KI-gestützte Dokumentenprüfung durch Claude Code (Opus) am 13.12.2026, ergänzt durch kleine, temporäre Prüfskripte. Die Skripte liegen nicht im Repository und sind in Abschnitt 3 beschrieben. Eine menschliche Prüfung oder formale Inspektion hat nicht stattgefunden; die Spalte „Menschliche Prüfung“ steht auf „ausstehend“.

## 1. Ausgangslage

| Punkt | Ergebnis |
|---|---|
| Arbeitsverzeichnis vor Beginn | sauber |
| #38 | gemergt (`d4a2583`) |
| #39 | PR gemergt (`665bc04`). Das Tag `v0.9` liegt leichtgewichtig auf `665bc04` (nach `git fetch --tags` geprüft). Ob das GitHub-Release veröffentlicht ist, kann Claude Code nicht einsehen (privates Repository); laut Auftrag ist es veröffentlicht. Issue #39 wurde nicht angefasst |
| `main` | lokal per `git pull --ff-only` auf `origin/main` = `665bc04` gebracht |
| Issue-Text #40 | **nicht abrufbar:** API 404, kein `gh`. Grundlage sind die im Auftrag zitierte Originalbeschreibung und der Arbeitsauftrag (R40-01) |
| Anwendungscode | unverändert, nicht angefasst; keine Tests ausgeführt |

## 2. Geprüfte Quellen

- **Anforderungen:**
  - [04-1](../requirements/04-1-epics-user-stories.md): REQ-01.1 bis REQ-05.3, AK, MoSCoW, Querverweise;
  - [04-2](../requirements/04-2-use-cases.md), Abschnitt 3;
  - [05-nfr](../requirements/05-nfr.md);
  - [03-ziele](../requirements/03-ziele.md), Zielübersicht.
- **Architektur:**
  - [architektur.md](../architecture/architektur.md), Abschnitte 4 und 6;
  - [Qualitätsszenarien](../architecture/qualitaetsszenarien.md);
  - ADR-01 bis ADR-03.
- **Entwurf:** [entwurf.md](../design/entwurf.md), Abschnitte 2 bis 7.
- **Code:** alle Python-Dateien unter `src/hallenbuchung/` (per AST ausgelesen), `schema.sql`, Templates, `static/`.
- **Tests:**
  - alle Testdateien in `tests/unit/` und `tests/integration/` (per AST ausgelesen);
  - `tests/akzeptanz/` (Dateiliste);
  - `tests/qualitaet/pruefe_nfr05.py`;
  - `.github/workflows/ci.yml`.
- **QS-Dokumente:**
  - [testfaelle.md](testfaelle.md);
  - [akzeptanztests.md](akzeptanztests.md) (Status der menschlichen Ausführung);
  - [testbericht.md](testbericht.md), Abschnitte 6 und 9;
  - [testkonzept.md](testkonzept.md);
  - Reviewprotokolle #34 bis #39.
- **Bestehende Matrix:** [traceability.md](../traceability.md), alle Abschnitte.

Nicht erneut geprüft wurden abgeschlossene Implementierungsarbeiten. Es fanden keine Neuanalyse, keine Testläufe und keine Browserläufe statt.

## 3. Vorgehen

1. Die bestehende Matrix wurde gegen die Quellen gelesen: Was fehlt, was ist veraltet, was ist nur teilweise zugeordnet?
2. **Automatisiert** mit temporären Python-Skripten:
   - **(a) Testfall-IDs:** Alle `TC-…`-Zeilen aus `testfaelle.md` wurden ausgelesen, ebenso die ID in der ersten Docstring-Zeile jeder Testfunktion. Beide Mengen wurden verglichen; je Anforderung, AK und NFR wurden die IDs aus der Bezugsspalte gruppiert.
   - **(b) Code-Bezeichner:** Alle Klassen, Methoden, Funktionen und Konstanten wurden per AST ausgelesen. Jeder in Backticks genannte Bezeichner aus Abschnitt 7.5 der Matrix wurde damit geprüft.
   - **(c) Vollständigkeit:** Jede TC-ID muss in Abschnitt 7.7, 7.8 oder 7.9 vorkommen. Jede genannte TC-ID muss existieren.
   - **(d) Links und Tabellen:** relative Links, Überschriftenanker und Spaltenzahl der Tabellen.
3. **KI-gestützt:** Zuordnung von Architektur und Entwurf, Statusbewertung und Formulierung. Die Zuordnung der AK zu Tests und menschlichem Status wurde aus dem [Testbericht](testbericht.md), Abschnitt 6.2, übernommen, nicht neu bewertet.

## 4. Vollständigkeit der Anforderungen

| Prüfpunkt | Ergebnis |
|---|---|
| REQ-01 bis REQ-05 mit 16 Teilanforderungen | vollständig in Abschnitt 7.3, 7.5 und 7.7 |
| 21 AK (AK-01.1 bis AK-05.3) | vollständig in Abschnitt 7.6 |
| NFR-01 bis NFR-06 | vollständig in Abschnitt 7.3, 7.4, 7.5 und 7.8 |
| REQ-06 bis REQ-08 (Won't) | Status erhalten, ohne Code und Tests |
| Should / Could | laut 04-1 keine festgelegt; vermerkt |
| Weitere Anforderungen | keine weiteren IDs in den Quelldokumenten. Ergänzungen ohne ID (Abmelden, #71, #73-Hinweise, #75) sind den betroffenen Anforderungen zugeordnet |

## 5. Architekturzuordnung

Jede Must-Anforderung und jede NFR hat eine Komponente nach architektur.md Abschnitt 4, die zuständigen ADRs und die Qualitätsmaßnahme aus Abschnitt 6 (Matrix 7.4).

Lücke bei der ersten Prüfung: Die Komponententabelle der Architektur nannte UC-01 bis UC-08, nicht aber UC-09 (Postleitzahlsuche, #73). Sie ist mit dem Nachtrag in Abschnitt 13 behoben (R40-04).

## 6. Entwurfszuordnung

Jede Must-Anforderung und jede NFR ist mit konkreten Abschnitten von entwurf.md verknüpft:
- Klassendiagramm §2;
- Fachobjekte §2.1;
- Module und Datumsgeber §2.2;
- Sequenzdiagramm UC-04 §3;
- Aktivitätsdiagramm UC-05 §4;
- Datenmodell §5, §5.1 und §5.2;
- Entwurfsprinzipien §6;
- Qualitätsnachweise und UI §7.

Alle Anker sind skriptgeprüft.

## 7. Implementierungszuordnung

Abschnitt 7.5 nennt je Teilanforderung und NFR die Routen, Templates, Service-Methoden, Repository-Methoden, Datenregeln und Ausnahmen. Skriptprüfung (b): 122 verschiedene Bezeichner wurden geprüft, und alle existieren im Code. Die einzige Ausnahme ist `SECRET_KEY`; das ist ein Konfigurationsschlüssel, keine Python-Variable.

Code ohne einzelne Anforderung ist mit begründetem Querschnittszweck aufgeführt, etwa Konfiguration, Fehlerseiten, R30-03 und Gestaltung. **Komponenten ohne Zweck: keine.**

## 8. Testfallzuordnung

| Prüfpunkt | Ergebnis (automatisiert geprüft) |
|---|---|
| TC-IDs in `testfaelle.md` | 200, nämlich TC-01 bis TC-10 und TC-20 bis TC-209. TC-43 steht zweimal in der Datei (Ursprungseintrag und Nachtrag zu #75), ist aber nur eine ID |
| Testfunktionen mit TC-ID | 200, davon 46 Unit und 154 Integration. Jede ID gehört zu genau einer Funktion |
| IDs nur in der Dokumentation / nur im Code | keine / keine |
| Testfunktionen ohne ID | keine |
| Urteile in `testfaelle.md` | alle „bestanden“ (einmal mit Zusatz „2 Ausführungen“) |
| TC-IDs mit REQ-, AK- oder NFR-Bezug | 136 |
| TC-IDs mit anderem begründetem Prüfziel | 64, alle in Matrix 7.9 einem Prüfziel und einer Anforderung bzw. dem Querschnitt zugeordnet |
| Jede TC-ID in Matrix 7.7 bis 7.9 enthalten | ja |
| Genannte TC-IDs, die nicht existieren | keine |

Die Akzeptanztests AT-01 bis AT-08 und der Altbestand sind je AK mit Schrittnummern zugeordnet (7.6). Automatisierte und menschliche Prüfung sind in getrennten Spalten geführt.

Die Testergebnisse sind mit Bezugsstand übernommen (7.2) und nicht zusammengerechnet.

## 9. Bidirektionale Prüfung

| Frage | Ergebnis |
|---|---|
| Hat jede funktionale Anforderung einen Architekturbezug? | ja (7.4) |
| Hat jede einen Entwurfsbezug? | ja (7.4) |
| Ist jeder die Implementierung zugeordnet? | ja, je Teilanforderung (7.5) |
| Gibt es passende Testfälle? | ja, je Teilanforderung (7.7) und je AK (7.6) |
| Sind Testergebnisse dokumentiert? | ja, mit Bezugsstand (7.2) |
| Gibt es Testfälle ohne Anforderungsbezug? | keine; 64 sind über ein Prüfziel zugeordnet (7.9). Die sechs Webdesign-Tests prüfen eine Projektentscheidung (R40-05) |
| Gibt es Anforderungen ohne Testnachweis? | nur REQ-06 bis REQ-08, bewusst (Won't) |
| Gibt es Code ohne Anforderungsbezug? | kein Code ohne Zweck; Querschnitt begründet (7.5) |

## 10. Befunde

| ID | Befund | Bewertung | Status |
|---|---|---|---|
| R40-01 | Der Originaltext von Issue #40 und seine Kommentare sind nicht abrufbar | Abgleich nur gegen die zitierte Beschreibung und den Auftrag | offen; Bestätigung durch den Projektverantwortlichen |
| R40-02 | In Abschnitt 2 und 3 der Matrix stand mehrfach „menschliche Ausführung offen“ bzw. „menschlich offen“ und „menschliche Zählung offen“, obwohl #36 die menschliche Ausführung dokumentiert | veraltet | **behoben:** Status nach #36 korrigiert, mit Verweis auf die Einschränkungen in 7.6 |
| R40-03 | REQ-01 stand auf „teilweise“ mit „AK-01.1 nur für den Anmeldestatus“, NFR-06 auf „teilweise“, und Abschnitt 3 nannte Code- und Testverweise „teilweise eingetragen“ | veraltet seit #29, #30 und #38 | **behoben** |
| R40-04 | Die Komponententabelle in `architektur.md`, Abschnitt 4, nannte UC-01 bis UC-08, nicht UC-09 (#73) | unvollständiger Anforderungsbezug; die Architektur selbst deckt die Suche ab | **behoben** am 13.12.2026 auf Auftrag des Projektverantwortlichen: UC-09 mit Änderungsvermerk ergänzt, ohne Architekturänderung (Abschnitt 13) |
| R40-05 | Die Webdesign-Testfälle (TC-172, TC-173, TC-179, TC-180, TC-183, TC-185) prüfen eine Projektentscheidung (#75), keine Anforderungs-ID | korrekt so dokumentiert, keine künstliche Zuordnung | akzeptiert (Hinweis) |
| R40-06 | Die MoSCoW-Prioritäten sind in 04-1 als „zu validieren“ markiert; Should und Could sind nicht festgelegt | Validierung ist eine fachliche Entscheidung | **erledigt**: vom Projektverantwortlichen am 13.12.2026 validiert (Entscheidungen D1 bis D6), dokumentiert in Abschnitt 15 |
| R40-07 | Es gab keine Zuordnung von Testfall-ID zu Testfunktion | Professor kann den Code-Nachweis nicht direkt finden | **behoben:** Anhang A, automatisch erzeugt |
| R40-08 | Es gab keine Zuordnung je AK mit getrenntem automatisiertem und menschlichem Status in der Matrix | nur im Testbericht | **behoben:** Abschnitt 7.6 |
| R40-10 | `entwurf.md` nannte im Bezug „UC-01 bis UC-08“ (Zeilen 8, 18 und 242), nicht UC-09. Gefunden beim Nachtrag zu R40-04 | Der Inhalt ist korrekt: Klassendiagramm und Schnittstellen enthalten `liste(stadt, plz)` seit #73. Nur die Bezugsangabe war unvollständig | **behoben** am 13.12.2026 auf Auftrag des Projektverantwortlichen (Abschnitt 14) |
| R40-11 | Tabelle „Übersicht der Querverweise“ in 04-1, Abschnitt 5: Kopfzeile mit 6, Trennzeile mit 7 Spalten (vorbestehend) | Markdown-Darstellung kann fehlerhaft sein; der Inhalt ist korrekt | **behoben** am 14.12.2026 nach Freigabe: Trennzeile auf 6 Spalten (Abschnitt 16) |
| R40-12 | Zwei Tabellen außerhalb von #40 enthalten `\|safe` (ohne Backslash) in einer Code-Spanne ohne Escape: `reviewprotokoll-75.md` Zeile 159 und `testfaelle.md` Zeile 444. In GitHub-Markdown teilt der senkrechte Strich die Zelle auch innerhalb von Backticks | Darstellung: eine überzählige Zelle, Text dahinter verschoben; Inhalt korrekt. Vorbestehend aus #73/#75, nicht Gegenstand von #40 | offen; Korrektur (`\|safe`) nur nach Freigabe, z. B. in #44. **Nachtrag 14.12.2026: behoben in #44** (`c5437e7`, [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 1; siehe Abschnitt 17) |
| R40-09 | NFR-01-Nachweis TC-145 nennt „33 Hallen“ (Stand #71) | historisch korrekt, Stand angegeben | akzeptiert, unverändert erhalten |

**Nachtrag 16.12.2026 (#45) zu R40-01:** Originaltext von Issue #40 über die öffentliche GitHub-API gelesen (Claude Code, 16.12.2026): „Anforderungen bis zur Architektur, zum Entwurf, zum Code und zu den Testfällen nachvollziehbar verknüpfen“. Er stimmt mit der im Auftrag zitierten Beschreibung überein (P-23). Issue #40 hat keine Kommentare; PR #83 hat weder Kommentare noch Reviews. Zusätzliche Anforderungen bestehen damit nicht. Prüfpunkt A9 der Checkliste ist damit durch KI nachgeprüft; die Spalte „Menschliche Prüfung“ bleibt unverändert. Status R40-01: **behoben**. Die Tabelle oben bleibt unverändert.

## 11. Verbleibende Einschränkungen

- Die Statusangaben „menschlich bestätigt“ stützen sich auf die Dokumentation zu #36. Claude Code hat die menschliche Ausführung nicht beobachtet.
- Die Zuordnung von Architektur und Entwurf sowie die Gruppierung der 64 Testfälle nach Prüfziel sind KI-gestützte Bewertungen, keine automatische Ableitung.
- Testergebnisse sind historisch (7.2). Für #40 wurden keine Tests ausgeführt, weil der Code seit `46d2ec4` unverändert ist.
- CI-Läufe sind für Claude Code nicht einsehbar (R38-01).
- Offen bleiben: menschliches Quellcode-Review, menschliche Sonderprüfungen, Darstellung R26-05 (#44), R40-01, R40-12.

## 12. Erfüllung der abgeleiteten Arbeitskriterien

| Nr. | Kriterium (aus Beschreibung und Auftrag abgeleitet) | Nachweis | KI-Review | Menschliche Prüfung |
|---|---|---|---|---|
| A1 | Anforderungen bis zur Architektur verknüpft | Matrix 7.4 | erfüllt | ausstehend |
| A2 | bis zum Entwurf verknüpft | Matrix 7.4 | erfüllt | ausstehend |
| A3 | bis zum Code (Datei, Klasse, Methode) verknüpft | Matrix 7.5, Skriptprüfung | erfüllt | ausstehend |
| A4 | bis zu Testfällen und Akzeptanztests verknüpft | Matrix 7.6 bis 7.8, Anhang A | erfüllt | ausstehend |
| A5 | Testergebnisse mit Bezugsstand, ohne Zusammenrechnung | Matrix 7.2 | erfüllt | ausstehend |
| A6 | einheitliche Statusbegriffe; automatisiert und menschlich getrennt | Matrix 7.1, 7.6 | erfüllt | ausstehend |
| A7 | bidirektionale Prüfung mit dokumentierten Lücken | Matrix 7.9, Abschnitt 9 und 10 | erfüllt | ausstehend |
| A8 | keine erfundenen Zuordnungen, korrekte Inhalte erhalten | Abschnitte 3 und 10 | erfüllt | ausstehend |
| A9 | Originaltext des Issues abgeglichen | – | **nicht möglich** (R40-01) | ausstehend |

## 13. Nachtrag 13.12.2026: R40-04 behoben

**Auftrag:** Folgeauftrag des Projektverantwortlichen: „UC-09 in der Architektur dokumentieren“. Gearbeitet wurde auf demselben Branch, ausgehend von `a7c86b6` (= `origin/traceability-40`, Arbeitsverzeichnis sauber).

**Änderung:**
- [architektur.md](../architecture/architektur.md), Abschnitt 4:
  - Anforderungsbezug „UC-01 bis UC-08“ → „UC-01 bis UC-09“, sowohl in der Einleitung als auch in der Zeile „Web-Oberfläche“;
  - Zeile „Hallen“: Aufgabe „nach Stadt oder Postleitzahl filtern“, Use Cases um UC-09 ergänzt;
  - Änderungsvermerk unter der Tabelle.
- Keine neue Komponente, Schnittstelle oder Schicht. Das Komponentendiagramm, die anderen Use Cases und die Zeilen „Anmeldung“, „Buchung“ und „Datenzugriff“ bleiben unverändert; „Datenzugriff“ führt wie bisher keine Use Cases.
- [traceability.md](../traceability.md), Abschnitt 7.4: Der Hinweis „Lücke“ ist durch die Zuordnung ersetzt, und die Zeile REQ-02 nennt UC-02, UC-08 und UC-09.

**Nachweis der vorhandenen Implementierung** (Code gelesen, nicht geändert):

| Komponente | Schicht | Nachweis |
|---|---|---|
| Web-Oberfläche | Routen und Templates | `start` in `routes.py` (Zeile 323) mit `PARAMETER_PLZ = "plz"` (Zeile 145); Suchfeld `name="plz"` in `templates/start.html` (Zeile 60) |
| Hallen | Services | `pruefe_postleitzahl` (Zeile 52) und `HallenService.hallen_anzeigen(stadt, plz)` (Zeile 103) in `services/hallen_service.py` |
| Datenzugriff | Repository-Schnittstelle und SQLite | `HalleRepository.liste(stadt, plz)` in `repositories/schnittstellen.py` (Zeile 61); `SqliteHalleRepository.liste` in `repositories/sqlite_repository.py` (Zeile 139) |

Die Abhängigkeitsrichtung Routen → Services → Schnittstellen → SQLite-Repositorys (ADR-01) bleibt gewahrt. Tests: TC-146 bis TC-153 (Unit) und TC-154 bis TC-171 (Integration), siehe Traceability 7.7.

**Prüfungen:** Linkprüfung und Tabellenspalten der geänderten Dateien sowie `git diff --check`, beide ohne Befund. Bezeichner und Zeilen sind per Lesen und `grep` im Code belegt. Keine Tests ausgeführt, kein Anwendungscode geändert. R40-06 (MoSCoW) bleibt ausdrücklich offen. Neu gefunden und nicht bearbeitet: R40-10 (`entwurf.md`).

## 14. Nachtrag 13.12.2026: R40-10 behoben

**Auftrag:** Folgeauftrag des Projektverantwortlichen „R40-10 beheben“. Gearbeitet wurde auf demselben Branch, ausgehend von `396aea8` (= `origin/traceability-40`, Arbeitsverzeichnis sauber).

**Prüfung des Bedeutungsumfangs:** Alle drei Stellen sind gleichartige Bezugsangaben für das ganze Dokument bzw. den Abschnitt, also keine Teilmenge der Use Cases. UC-09 ist in jedem der drei Bezugsbereiche inhaltlich enthalten:

| Stelle in [entwurf.md](../design/entwurf.md) | Bezug | UC-09 inhaltlich enthalten |
|---|---|---|
| Abschnitt 1, Grundlagen (bisher Zeile 8) | Use Cases des gesamten Entwurfs | ja: §2.1 „Postleitzahlsuche“, §8 „REQ-02 / UC-02, UC-08, UC-09“, Abschnitt zu #73 |
| Abschnitt 2, Klassendiagramm (bisher Zeile 18) | Klassen und Schnittstellen | ja: `Halle.plz`, `HallenService.hallen_anzeigen(stadt, plz)`, `HalleRepository.liste(stadt, plz)` im Diagramm |
| Abschnitt 5, ER-Diagramm (bisher Zeile 242) | Datenmodell | ja: Attribut `plz` der Entität `halle` und Spalte `plz` im relationalen Schema |

**Änderung:** Die drei Angaben lauten jetzt „UC-01 bis UC-09“. Am Ende von Abschnitt 1 steht ein Änderungsvermerk mit Begründung. Entwurfsinhalte, Diagramme, Datenmodell und Schnittstellen sind unverändert. Architektur und Entwurf nennen damit übereinstimmend UC-01 bis UC-09.

**Traceability:** Die Entwurfsverweise in `traceability.md` (7.4 und Abschnitt 2) zeigen auf Abschnitte und Anker, die unverändert bestehen. Eine Änderung war nicht nötig.

**Prüfungen:**
- In `docs/` steht nirgends mehr „UC-01 bis UC-08“ als aktuelle Angabe; die einzigen Treffer sind Zitate des früheren Stands in diesem Protokoll und im Änderungsvermerk von `entwurf.md`.
- Linkprüfung mit Ankern und Tabellenspalten der geänderten Dateien: ohne Befund.
- `git diff --check` und `git diff --cached --check`: ohne Befund.

Keine Tests ausgeführt, kein Anwendungscode geändert. R40-06 (MoSCoW) bleibt offen.

## 15. Nachtrag 13.12.2026: R40-06 (MoSCoW) validiert

**Grundlage:** Entscheidungen D1 bis D6 des Projektverantwortlichen vom 13.12.2026 nach der KI-gestützten Analyse; gearbeitet wurde auf `traceability-40`, ausgehend von `d4bdfb3`. Die Prioritäten sind **Entscheidungen des Projektverantwortlichen**, kein KI-Ergebnis. Claude Code hat die Originalquellen vor der Umsetzung erneut gelesen (04-1, 05-nfr, 04-2, 01-einleitung, 03-ziele, Interviewauswertung) und die NFR-Prioritäten gegen die Anforderungstexte geprüft. Die Projektaufgabe P1 hat Claude Code nicht eingesehen; die Angabe zu P1, S. 2, stammt vom Projektverantwortlichen.

| Entscheidung | Inhalt | Umsetzung |
|---|---|---|
| D1 | REQ-02.3 bis REQ-02.5 Could | 04-1 §4 (eigene Zeile), 04-2 (UC-09 und Übersicht), 01-einleitung, Traceability 4 und 7.3 |
| D2 | REQ-04.4 bleibt Must, mit ausdrücklicher Begründung | 04-1 §4 (eigene Zeile) |
| D3 | K-02 und K-03 bleiben Could-Kandidaten ohne REQ-ID | 04-1 §4 (Verweis), Traceability 7.3; Interviewauswertung unverändert, weil sie diesen Stand schon enthält |
| D4 | NFR-01, NFR-03, NFR-04, NFR-05 Must; NFR-02, NFR-06 Should, mit Begründung | 05-nfr §5 (Tabelle, Korrektur der bisherigen Aussage), Traceability 3 und 7.3 |
| D5 | Keine neuen IDs; Abmelden → REQ-01, reale Hallen → REQ-02, Webdesign = Gestaltungsentscheidung | 04-1 §4; Traceability 7.3 entsprach dem bereits |
| D6 | P1, S. 2: Priorisierung und Begründung je Anforderung, MoSCoW als Beispiel | 04-1 §4, 05-nfr §5, Traceability 7.3 |

**Prüfung der NFR-Prioritäten gegen die Anforderungstexte (vor der Umsetzung):**
- Kein Widerspruch gefunden.
- NFR-01, NFR-03 und NFR-04 betreffen Kernfunktion, Sicherheit und Integrität (REQ-03, REQ-01, REQ-04.2).
- NFR-05 ist der Qualitätsnachweis aus dem Projektplan und in CI abgesichert.
- NFR-02 (Z-2.1, abgeleitetes Qualitätsziel) und NFR-06 (keine freigegebene Änderungsanforderung) sind für die Funktionsfähigkeit verzichtbar.
- Hinweis: NFR-02, NFR-06 und REQ-02.3 bis REQ-02.5 sind mit „muss“ formuliert. Die Texte bleiben unverändert; die neue Vererbungsregel in 04-1 und der Hinweis in 05-nfr trennen Priorität und Verbindlichkeit des Verhaltens.

**Vererbungsregel:** präzisiert in 04-1 §4. Unteranforderungen übernehmen Priorität und Begründung, außer bei eigener Zeile, die bei nachträglicher Ergänzung oder Abweichung nötig ist.

**Weitere angepasste Dokumente:**
- [Testbericht](testbericht.md): Überschrift 6.1, Nachtrag, Befundzeile in Abschnitt 10.
- [Testkonzept](testkonzept.md): Nachtrag in der Abgrenzung.
- Die Reviewprotokolle #36 bis #39 bleiben als historische Stände unverändert. Ihre Aussagen „MoSCoW folgt mit #40“ und „ohne MoSCoW-Priorität“ beschreiben den damaligen Stand.

**Nicht geändert:** IDs, Anforderungstexte, Akzeptanzkriterien, Code und Tests. Die Akzeptanztests zu AK-02.3 bis AK-02.7 bleiben gültig. Issue #36 prüfte „Akzeptanzkriterien aller Must-Anforderungen“; seine Nachweise gehen jetzt über die Must-Anforderungen hinaus.

**Prüfungen:**
- Linkprüfung mit Ankern und Tabellenspalten der geänderten Dateien.
- Suche nach verbliebenen Aussagen „zu validieren“ bzw. „keine gesonderte MoSCoW“ in den aktuellen Dokumenten.
- `git diff --check`.

Ergebnisse:
- Links und Anker in den zehn geänderten Dateien: alle gültig.
- „zu validieren“ und „keine gesonderte MoSCoW“ erscheinen nur noch als zitierter früherer Stand in den Änderungsvermerken bzw. in der erledigten Befundzeile des Testberichts. Die Treffer in 04-2 zu „zu validieren“ betreffen UI-Details der Use Cases, keine Prioritäten.
- `git diff --check` ohne Befund.
- **Neuer Befund R40-11:** Die Tabelle in 04-1, Abschnitt 5 (Querverweise), hat 6 Spalten im Kopf, aber 7 in der Trennzeile. Das bestand schon vor dieser Änderung (Stand `d4bdfb3`). Nicht behoben, weil es außerhalb des Auftrags liegt.

## 16. Nachtrag 14.12.2026: R40-11 behoben, Formatprüfung

**Auftrag:** Freigabe des Projektverantwortlichen „R40-11 beheben“, auf `traceability-40`, ausgehend von `1478bd2`.

**Änderung:** In [04-1](../requirements/04-1-epics-user-stories.md), Abschnitt 5, hat die Trennzeile der Tabelle „Übersicht der Querverweise“ jetzt 6 statt 7 Spalten, passend zum Kopf. Inhalte und Formulierungen sind unverändert.

**Prüfungen:**
- Alle Zeilen der korrigierten Tabelle haben 6 Spalten.
- Prüfskript über alle versionierten Markdown-Dateien (`git ls-files '*.md'`): relative Links und Anker gültig.
- Spaltenzahl je Tabelle: einheitlich, außer R40-12, das außerhalb von #40 liegt.
- `git diff --check` ohne Befund.

**Weitere offene Befunde aus #40:**
- R40-01: Issue-Text nicht abrufbar.
- R40-12: neu, vorbestehend, außerhalb von #40.
- R40-05 und R40-09 sind akzeptierte Hinweise.
- Alle übrigen Befunde R40-02 bis R40-11 sind behoben bzw. erledigt.

## 17. Nachtrag 14.12.2026 (#44): R40-12 behoben

R40-12 ist unter Issue #44 auf dem Branch `qualitaetskontrolle-44` behoben (Commit `c5437e7`): Die beiden senkrechten Striche sind als `\|` maskiert. Einzelheiten und Prüfungen stehen im [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 1. Die Abschnitte 11 und 16 oben geben den Stand vor der Korrektur wieder und bleiben unverändert.

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 13.12.2026 für #40. Keine Tests, Browserläufe oder Mutationstests ausgeführt; keine Änderung am Anwendungscode. Abschnitt 17 und der Verweis in der Zeile R40-12 am 14.12.2026 von Claude Code (Opus 5.5) für #44 ergänzt. Eine menschliche Prüfung steht aus. Nachtrag vom 16.12.2026 (#45) mit Claude Code (Opus 5.5): Abgleich mit dem über die öffentliche GitHub-API gelesenen Issue-Text.
