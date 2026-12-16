# Reviewprotokoll #44 – Abschließende Qualitätskontrolle

**Stand:** 15.12.2026. Das Protokoll wird im Verlauf von #44 fortgeschrieben. Abschnitt 1 enthält die Korrektur zu R40-12, Abschnitt 2 die vorbereitende Qualitätskontrolle (Phase 1). Abschnitt 3 enthält die Umsetzung von R26-05, Abschnitt 4 die abschließende Prüfung (Phase 2, 15.12.2026).
**Branch:** `qualitaetskontrolle-44`, erstellt von `main` = `origin/main` = `665bc04`; am 14.12.2026 mit `main` (`2dde683`) zusammengeführt (Abschnitt 2.1), am 15.12.2026 erneut mit `main` (`b47f228`) zum Merge-Commit `ab7bb7a` (Abschnitt 4.1).
**Art:** KI-unterstützte Dokumentationskorrektur und Qualitätskontrolle durch Claude Code (Opus 5.5). Eine menschliche Prüfung dieses Protokolls hatte bis zum 15.12.2026 nicht stattgefunden. Menschlich bestätigt sind nur die in 3.9 und 4.4 ausdrücklich genannten Einzelprüfungen sowie, laut Nachtrag vom 16.12.2026, die Prüfungen aus 4.7, darunter die Prüfung dieses Protokolls (4.7, Nr. 4).

## 1. R40-12: Unmaskierte senkrechte Striche in Tabellen

**Herkunft:** Gefunden am 14.12.2026 bei der Formatprüfung zu #40, Befund R40-12, dokumentiert im Reviewprotokoll #40 auf dem Branch `traceability-40`, der noch nicht gemergt ist. Der Projektverantwortliche hat die Korrektur Issue #44 zugeordnet.

**Befund:** Zwei Tabellenzellen enthielten `` `|safe` `` in einer Code-Spanne. In GitHub-Markdown trennt ein senkrechter Strich die Tabellenzelle auch innerhalb von Backticks. Dadurch entstand je eine überzählige Zelle, und der folgende Text verschob sich in eine Spalte ohne Kopf. Der Fehler stammt aus #75 bzw. #73.

**Korrektur:** In beiden Fällen ist der Strich jetzt als `\|` maskiert. Sonst wurde nichts geändert.

| Datei | Zeile | Vorher | Nachher |
|---|---|---|---|
| [reviewprotokoll-75.md](reviewprotokoll-75.md) | 159 | Strich vor `safe` unmaskiert | Strich mit Backslash maskiert |
| [testfaelle.md](testfaelle.md) | 444 | Strich vor `safe` unmaskiert | Strich mit Backslash maskiert |

In GitHub-Tabellen erscheint `\|` innerhalb einer Code-Spanne als `|`. Der sichtbare Inhalt bleibt also „`|safe`“.

**Prüfungen:**
- Prüfskript (temporär, nicht im Repository): Alle Zeilen der betroffenen Tabellen haben jetzt dieselbe Spaltenzahl. Die Tabelle in `reviewprotokoll-75.md` hat 2 Spalten, die in `testfaelle.md` 3. Maskierte Striche zählen dabei nicht als Spaltentrenner.
- Links und Anker der geänderten Dateien: gültig.
- `git diff --check`: ohne Befund.
- Diff: nur die beiden Zeilen geändert.
- Die Darstellung auf github.com hat Claude Code nicht gesehen. Die Bewertung stützt sich auf die GitHub-Markdown-Regeln.

**Status:** R40-12 ist **behoben** (#44).

**Nach dem Merge von #40** steht R40-12 im Reviewprotokoll #40 noch als „offen“. Dort sollte ein Verweis auf diesen Abschnitt ergänzt werden. Das war auf diesem Branch nicht möglich, weil das Protokoll hier noch nicht existiert.

**Nachtrag 14.12.2026:** Nach der Integration von `main` ist der Verweis im [Reviewprotokoll #40](reviewprotokoll-40.md) ergänzt (Zeile R40-12 und Abschnitt 17).

## 2. Phase 1: Vorbereitende Qualitätskontrolle (14.12.2026)

**Auftrag:** „Issue #44 – Abschließende Qualitätskontrolle (Phase 1)“ des Projektverantwortlichen vom 14.12.2026.

**Originaltext von #44 (im Auftrag zitiert):** „Alle Pflichtartefakte, Tests, Querverweise und Repository-Zugriffsrechte überprüfen.“

**Art:** KI-unterstützte, lesende Qualitätskontrolle durch Claude Code (Opus 5.5).

- Keine menschliche Prüfung, kein abschließendes Freigabeurteil.
- Keine Testläufe außer Ruff; keine Mutationstests.
- Keine Änderung an Code und Tests.
- #42 (Reflexion) und #43 (README, CHANGELOG) sind nicht bearbeitet.

### 2.1 Branch und Integration von `main`

| Prüfpunkt | Ergebnis |
|---|---|
| Working Tree vor Beginn | sauber |
| `origin/main` | `2dde683`, Merge von PR #84 (#41) |
| #40 und #41 in `main` | ja: `e765f67` (#40) und `a0e937f` (#41) sind Vorfahren von `2dde683` |
| Branch `qualitaetskontrolle-44` | vorhanden, lokal = `origin/qualitaetskontrolle-44` = `c5437e7` |
| Integration | Merge-Commit `9db7945` (Eltern `c5437e7` und `2dde683`), kein Rebase, kein Force-Push |
| Konflikte | `CHANGELOG.md`, `docs/ki-nutzung.md`, `docs/testing/README.md` |
| Auflösung | Inhalte beider Seiten erhalten.<ul><li>CHANGELOG: Einträge zu #40/#41 unter „Geändert“; unter „Behoben“ erst der Eintrag zu #41, dann R40-12.</li><li>ki-nutzung: Abschnitt #44 nach #40 und #41, als `###`-Überschrift passend zur Gliederung aus #41.</li><li>Testing-README: Zeilen für Reviewprotokoll #40 und #44.</li></ul> |
| Kontrolle | `git diff 2dde683` nach dem Merge betrifft nur die sechs Dateien aus `c5437e7`. Aus #40/#41 ging nichts verloren |

### 2.2 Professorenvorgaben: Checkliste

**Quelle der Vorgaben:**

- Die Liste stammt aus dem Auftrag des Projektverantwortlichen. Grundlage ist die Projektaufgabe `Software_Projekt_Aufgabe_WS_2026_27.pdf`, S. 2–6, die ChatGPT eingesehen hat.
- **Claude Code hat die Projektaufgabe nicht gelesen.** Die Zuordnung zu einzelnen Seiten ist deshalb hier nicht angegeben.
- Die Spalte „Status“ bewertet nur, ob ein Artefakt mit Nachweis vorhanden ist. Sie ist kein inhaltliches Bewertungsurteil im Sinne der Lehrveranstaltung.

**Statuswerte:**

- **erfüllt**
- **teilweise erfüllt**
- **offen**
- **nicht erforderlich**
- **menschlich zu prüfen:** Der Nachweis ist für Claude Code nicht zugänglich oder setzt eine eigene Prüfung voraus.

#### Anforderungen

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| A-1 | Produktvision | [01-einleitung.md](../requirements/01-einleitung.md) | Vision, Projektumfang, MVP-Abgrenzung | erfüllt | – |
| A-2 | Stakeholder und Nutzerrollen | [02-stakeholder.md](../requirements/02-stakeholder.md) | Stakeholderanalyse, nach Interviews validiert (#5) | erfüllt | – |
| A-3 | Funktionale Anforderungen | [04-1-epics-user-stories.md](../requirements/04-1-epics-user-stories.md) | REQ-01 bis REQ-08 mit Unteranforderungen | erfüllt | – |
| A-4 | User Stories und Akzeptanzkriterien | 04-1 | Fünf User Stories, AK-01.1 bis AK-05.3 (21 AK) | erfüllt | – |
| A-5 | Use Cases und Use-Case-Diagramm | [04-2-use-cases.md](../requirements/04-2-use-cases.md), `use-cases.drawio(.svg)` | UC-01 bis UC-09; Diagramm mit UC-09 (#73) | erfüllt; Kontrolle in draw.io menschlich offen | Diagramm einmal in draw.io öffnen (#73) |
| A-6 | Messbare NFRs | [05-nfr.md](../requirements/05-nfr.md), [Qualitätsszenarien](../architecture/qualitaetsszenarien.md) | NFR-01 bis NFR-06 mit Messgröße; QS-01 bis QS-06 | erfüllt | – |
| A-7 | Priorisierung und Begründung je Anforderung | 04-1 §4, 05-nfr §5 | MoSCoW mit Begründung je REQ/NFR, validiert in #40 (D1 bis D6) | erfüllt | – |

#### Architektur

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| B-1 | Architekturstil und Begründung | [architektur.md](../architecture/architektur.md) §2 | Schichtenarchitektur im Client-Server-Modell | erfüllt | – |
| B-2 | Betrachtete Alternativen | architektur.md §3 | Vergleich mit unstrukturiertem Monolithen und Microservices | erfüllt | – |
| B-3 | Komponentendiagramm und Schnittstellen | architektur.md §4, `komponenten.drawio.svg` | Fünf Komponenten mit bereitgestellten und benötigten Schnittstellen | erfüllt | – |
| B-4 | Mindestens drei ADRs | `docs/architecture/adr/` | ADR-01 bis ADR-03, Status „Akzeptiert“ | erfüllt | – |
| B-5 | Bezug Architekturentscheidungen ↔ NFRs | architektur.md §6, Qualitätsszenarien, [Traceability](../traceability.md) §7 | Maßnahmen je NFR, QS-01 bis QS-06 | erfüllt | – |

#### Detailentwurf

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| C-1 | UML-Klassendiagramm | [entwurf.md](../design/entwurf.md) §2 | Mermaid-Klassendiagramm | erfüllt | – |
| C-2 | Mindestens zwei Sequenz- oder Aktivitätsdiagramme zentraler Use Cases | entwurf.md §3, §4 | Sequenzdiagramm UC-04, Aktivitätsdiagramm UC-05 | erfüllt | – |
| C-3 | Datenmodell | entwurf.md §5 | ER-Diagramm, relationales Schema, UNIQUE-Regel | erfüllt | – |
| C-4 | Entwurfsprinzipien | entwurf.md §6 | Prinzipien und Repository-Muster | erfüllt | – |
| C-5 | Konsistenz Entwurf ↔ Implementierung | Entwurf (Umsetzungsvermerke je Issue), Traceability §7 | Code-Bezeichner gegen den Quelltext geprüft (#40, Reviewprotokoll #40, Abschnitt 3) | erfüllt (KI-geprüft) | Menschliche Stichprobe empfohlen |

#### Implementierung

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| D-1 | Lauffähige Anwendung | `src/hallenbuchung/` | <ul><li>Automatisierte Browserläufe AT-01 bis AT-08 (93/93, #36)</li><li>Menschliche Akzeptanzprüfung vom 10.12.2026</li></ul>In dieser Phase nicht erneut gestartet | erfüllt (historischer Nachweis) | Abschlusslauf nach #42/#43 |
| D-2 | Strukturierter Quellcode | Schichten Routen → Services → Repository-Schnittstellen → SQLite (ADR-01) | Entwurf §2.2, Reviewprotokolle | erfüllt | – |
| D-3 | Coding-Standard | [coding-standard.md](../coding-standard.md), `pyproject.toml` | Ruff am 14.12.2026: „All checks passed!“ | erfüllt | – |
| D-4 | Aussagekräftige Kommentare und Docstrings | Modulköpfe, Google-Docstrings, Block- und Inline-Kommentare | KI-Reviews nach Checkliste A–J; Ruff W505 | teilweise erfüllt | Menschliche Prüfung nur begonnen (06.12.2026, A1); siehe 2.4 |
| D-5 | README mit Installation, Start und Bedienung | [README](../../README.md) | Installation und Start vorhanden (Abschnitt „Installation und Start“), Testzugänge | teilweise erfüllt | Mit #43: eigener Abschnitt „Bedienung“ fehlt; veraltete Angaben (2.5, D-01 bis D-04) |

#### Testing

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| E-1 | Unit-Tests | `tests/unit/` | 110 Ausführungen bestanden (#34, historisch) | erfüllt | Abschlusslauf |
| E-2 | Integrationstests | `tests/integration/` | 251 Ausführungen bestanden (#35, historisch) | erfüllt | Abschlusslauf |
| E-3 | Akzeptanztests | [akzeptanztests.md](akzeptanztests.md), `tests/akzeptanz/` | AT-01 bis AT-08: automatisiert, 19/21 AK auch menschlich | erfüllt; Sonderprüfungen menschlich offen | siehe 2.4 |
| E-4 | Testkonzept | [testkonzept.md](testkonzept.md) | #38 | erfüllt | – |
| E-5 | Testbericht | [testbericht.md](testbericht.md) | #38 | erfüllt | Ergebnisse nach dem Abschlusslauf ergänzen |
| E-6 | Dokumentierte Testabdeckung | [reviewprotokoll-37.md](reviewprotokoll-37.md), Testbericht §5 | 485/485 Anweisungen, 66/66 Zweige; NFR-05 10/10 nur aus Unit-Tests; CI-Prüfung | erfüllt | – |
| E-7 | Bekannte Fehler und Reviewbefunde | Testbericht §10, Reviewprotokolle, [Release Notes v0.9](../release-notes-v0.9.md) | offene Befunde einzeln geführt | erfüllt | Stand in 2.3 |

#### Evolution und Konfigurationsmanagement

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| F-1 | Aussagekräftige Commit-Historie | Git | 164 Commits auf diesem Branch, davon 131 mit Issue-Nummer in der Nachricht; Merge-Commit je PR | erfüllt | – |
| F-2 | Issues, Branches und Pull Requests | GitHub | <ul><li>Branches lokal und auf `origin` geprüft (ein Branch je Issue)</li><li>Merge-Commits nennen #58, PR #67 bis #70, #72, #76 und #77; PR #82 (#39) und #84 (#41) nennt der Projektverantwortliche in seinen Aufträgen</li><li>Die Issues selbst sind für Claude Code nicht abrufbar</li></ul> | teilweise erfüllt; menschlich zu prüfen | Board, Issues und PRs auf GitHub sichten; Issues erst nach Freigabe schließen |
| F-3 | Release-Tags | Git-Tags | `git ls-remote --tags origin`:<ul><li>v0.1 → `9eb6e4f`</li><li>v0.2 → `96b0e9c`</li><li>v0.3 → `a7f425e`</li><li>v0.9 → `665bc04`</li></ul> | erfüllt (Tags) | – |
| F-4 | GitHub-Releases | GitHub | Release-Objekte für Claude Code nicht einsehbar. Laut Projektverantwortlichem (Auftrag zu #40) ist Release v0.9 veröffentlicht | menschlich zu prüfen | Releaseseite kontrollieren; README- und CHANGELOG-Status mit #43 nachziehen (D-02, D-03) |
| F-5 | CHANGELOG | [CHANGELOG.md](../../CHANGELOG.md) | Abschnitte v0.1 bis v0.9 und Unreleased | teilweise erfüllt | Mit #43: veralteter Status von v0.9 (D-03) |
| F-6 | Nachvollziehbare Projektentwicklung | Retrospektiven, Reviewprotokolle, KI-Protokoll, CHANGELOG | – | erfüllt | – |
| F-7 | Änderungsanforderung (laut späterem Hinweis des Professors als Pflicht gestrichen) | – | Der Hinweis ist in keinem Projektdokument belegt. Nur `CLAUDE.md` nennt eine „berichtete Änderung der Kursvorgabe“ für #32/#33. 05-nfr und ADR-03 führen CR-01 nur als Planbeispiel | **offen** (Dokumentation des Hinweises); Umsetzung voraussichtlich nicht erforderlich | Hinweis mit Datum und Form (z. B. Mail, Ankündigung) durch den Projektverantwortlichen dokumentieren; #32/#33 entsprechend schließen oder umwidmen. Kein Nachweis erfunden |

#### Traceability und Reflexion

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| G-1 | Durchgängige Rückverfolgbarkeit | [traceability.md](../traceability.md) §7 und Anhang A | Alle REQ/NFR bis Code und Test; alle 200 TC mit Testfunktion; Prüfung am 14.12.2026: 0 TC ohne Zuordnung | erfüllt | Menschliche Prüfung der Matrix offen |
| G-2 | Reflexion (1–2 Seiten) | nur Sprint-Retrospektiven ([retrospektiven.md](../retrospektiven.md)) | – | **offen** (#42) | #42 bearbeiten |
| G-3 | Vollständige Offenlegung der KI-Nutzung | [ki-nutzung.md](../ki-nutzung.md), [Promptprotokoll](../ki/prompts.md) | #41 (PR #84) | erfüllt | Fortschreibung für #42 bis #45 |

#### Repository und Abgabe

| Nr. | Vorgabe | Vorhandenes Artefakt | Nachweis | Status | Offene Maßnahmen |
|---|---|---|---|---|---|
| H-1 | Lesezugriff des Professors auf das private Repository | README (Hinweis zur Abgabe) | Für Claude Code nicht prüfbar | **menschlich zu prüfen** | In den GitHub-Einstellungen (Collaborators) kontrollieren und mit Datum dokumentieren |
| H-2 | Keine Geheimnisse und keine lokalen Dateien im Repository | `.gitignore`, `git ls-files` | 121 versionierte Dateien. Keine Datenbank-, `.env`-, Schlüssel-, Coverage- oder Cache-Dateien, auch nicht in der Historie (`git log --all --diff-filter=A`). Musterprüfung auf Tokens und Schlüssel ohne Treffer. Gefunden nur die dokumentierten Test-Schlüssel `nur-fuer-tests` und die fiktiven Demo-Passwörter | erfüllt | – |
| H-3 | GitHub Actions | `.github/workflows/ci.yml` | Für Claude Code nicht einsehbar (R38-01). Vom Projektverantwortlichen per Bildschirmfoto bestätigt: #38, #39 und `665bc04` (KI-Protokoll, #41) | teilweise erfüllt; menschlich zu prüfen | CI-Lauf dieses Branches und des späteren Merges kontrollieren |
| H-4 | Online-Bereitstellung | – | Nicht vorhanden; MVP läuft lokal (README) | offen bzw. zu klären | Ob verlangt, ist hier nicht belegt; Entscheidung des Projektverantwortlichen |

### 2.3 Offene Reviewbefunde

| Befund | Inhalt | Stand 14.12.2026 | Nächster Schritt |
|---|---|---|---|
| R40-12 | Unmaskierte Striche in zwei Tabellen | **behoben** in `c5437e7` (Abschnitt 1). Verweis im Reviewprotokoll #40 ergänzt (Zeile R40-12 und Abschnitt 17) | – |
| R26-05 | Englische Standardseite „400 Bad Request“ bei fehlendem oder abgelaufenem CSRF-Token | offen (Darstellung), keine Sicherheitslücke. **Nachtrag:** behoben am 14.12.2026, Abschnitt 3 | Vorschlag in 2.6; umgesetzt nach Auftrag des Projektverantwortlichen (Abschnitt 3) |
| R37-01, R38-02, R39-01 | Issue-Texte von #37, #38 und #39 nicht abrufbar | offen; keine Bestätigung in den Projektdokumenten | Originaltexte bestätigen (z. B. Screenshot wie bei #34 bis #36) |
| R40-01 | Issue-Text von #40 | teilweise: Die Originalbeschreibung ist im Auftrag zitiert (P-23); Kommentare nicht geprüft | Bestätigung, dass keine Kommentare mit Zusatzanforderungen existieren |
| R38-01 | CI-Status nicht einsehbar | teilweise bestätigt (#38, #39, `665bc04`; KI-Protokoll, Statusnachtrag) | wie H-3 |
| Menschliches Quellcode-Review | – | nur begonnen am 06.12.2026: Urteil zu A1, danach kompakte Prüfung ohne dokumentierte Einzelergebnisse ([KI-Protokoll](../ki-nutzung.md#stand-der-eigenen-prüfungen-statusnachtrag-14122026)). In keinem Reviewprotokoll eingetragen | Entscheidung: gezielte menschliche Prüfung kritischer Stellen mit dokumentierten Ergebnissen oder bewusste Offenlegung als Grenze |

### 2.4 Noch erforderliche menschliche Prüfungen

Keine der folgenden Prüfungen ist als bestanden eingetragen:

1. Quellcodeprüfung: Spalten „Menschliche Prüfung“ in allen Reviewprotokollen. Formale Inspektion nicht durchgeführt.
2. Menschliche Sonderprüfungen aus #36:
   - echte Gleichzeitigkeit, direkte bzw. manipulierte HTTP-Anfragen, Datenbankprüfungen;
   - echte Geräte, Screenreader;
   - gesonderte Tastatur-, Graustufen- und Zoomprüfung;
   - Start ohne SECRET_KEY (AT-01, Schritt 8).
3. Stichprobe der Hallenquellen (#71); Kontrolle des Use-Case-Diagramms in draw.io (#73).
4. Qualitätsszenarien-Abgleich (v0.2), Entwurfsreview (v0.3), Konsistenzprüfung der Traceability.
5. Lesezugriff des Professors (H-1), GitHub-Releases (F-4), CI-Läufe (H-3), Issues und Board (F-2).

### 2.5 Dokumentationsprüfung aller versionierten Markdown-Dateien

Geprüft mit temporären Skripten (nicht im Repository) über `git ls-files '*.md'`, 59 Dateien:

| Prüfung | Ergebnis |
|---|---|
| Relative Links und Überschriftenanker | 0 Fehler |
| Tabellenstruktur (Spaltenzahl je Tabelle, maskierte Striche ausgenommen) | 0 Fehler |
| Doppelte Überschriften | nur in `CHANGELOG.md` (wiederkehrende Abschnitte je Release) und `retrospektiven.md` (je Sprint). Kein Link zielt auf sie; GitHub vergibt Suffixe. Kein Handlungsbedarf |
| Anforderungs-IDs | REQ-01 bis REQ-08 mit Unteranforderungen, NFR-01 bis NFR-06, UC-01 bis UC-09, AK (21), QS-01 bis QS-06, AT-01 bis AT-08: keine unbekannten IDs |
| Testfall-IDs | 200 IDs in den Tests, alle in `testfaelle.md` und in der Traceability. TC-11 und TC-19 erscheinen in `testfaelle.md` nur in der Aussage „TC-11 bis TC-19 werden nicht verwendet“; die Lücke ist dort und im Testkonzept begründet |
| Platzhalter | keine offenen Platzhalter außer den in #41 bewusst als offen gekennzeichneten Prüfungen |

**Gefundene Dokumentationsmängel** (nicht behoben, Zuordnung zu #43, da README und CHANGELOG betreffen):

| ID | Datei | Befund | Vorschlag |
|---|---|---|---|
| D-01 | README, Abschnitt „Releases“ | v0.9 steht auf „vorbereitet (#39), Veröffentlichung nach dem Merge“, obwohl Tag `v0.9` auf `665bc04` existiert | Status nach Kontrolle der Releaseseite aktualisieren (#43) |
| D-02 | CHANGELOG, Kopf von v0.9 und „Weitere geplante Releases“ | „Git-Tag … folgen nach dem Merge“ bzw. „vorbereitet, Veröffentlichung nach dem Merge von #39“ veraltet | Mit #43 als veröffentlicht kennzeichnen, historischen Text sonst erhalten |
| D-03 | README, „Geplanter Funktionsumfang“, „Projektstand“, „Technik“ | Überschrift „geplant“ für umgesetzte Funktionen; Projektstand als Folge datierter Branch-Stände (z. B. „Services, Routen und Oberfläche sind noch nicht implementiert“); PLZ-Suche fehlt im Funktionsumfang; kein Abschnitt „Bedienung“ | Mit #43 auf den Endstand bringen; Verlauf ggf. auf das CHANGELOG verweisen |
| D-04 | README, „Projektphasen“, Phase 5 | „Änderungsanforderung“ als Inhalt, obwohl laut Hinweis gestrichen (F-7) | Nach Dokumentation des Hinweises anpassen |
| D-05 | `docs/*/README.md`, `src/README.md`, `tests/README.md` | Überschriften „Geplante Inhalte“ bzw. „pytest ist vorgesehen“ aus Issue #1 sind überholt | Mit #43 sprachlich auf den Ist-Stand bringen (niedrig) |

Historische Angaben, etwa „Offen“ in den Release-Notes v0.9 und im CHANGELOG-Abschnitt v0.9, geben den damaligen Stand wieder und werden nicht geändert.

### 2.6 R26-05: Vorschlag für eine deutsche CSRF-Fehlerseite (noch nicht umgesetzt)

**Ist-Zustand:**

- `CSRFProtect` in `create_app()` lehnt Formulare ohne oder mit abgelaufenem Token mit `CSRFError` ab. Das ist eine Unterklasse von `BadRequest`, Status 400.
- Einen eigenen Handler gibt es nicht. Deshalb erscheint die englische Werkzeug-Seite.
- Für 404 und 500 gibt es bereits deutsche Seiten (`routes.py`, `nicht_gefunden`, `interner_fehler`).

**Vorschlag (geringer Aufwand):**

1. In `routes.py` einen Handler `@bp.app_errorhandler(CSRFError)` nach dem Muster von `nicht_gefunden` ergänzen.
   - Er gibt eine deutsche Seite mit Status **400** zurück, ohne technische Details.
   - Text etwa: „Das Formular ist abgelaufen oder ungültig. Bitte lade die Seite neu und versuche es erneut.“
   - Dazu ein Link zur Hallenübersicht.
2. Neue Vorlage, z. B. `formular_abgelaufen.html` im Stil von `fehler.html`, mit Modulkopf und Du-Ansprache. Alternativ `fehler.html` mit einem Parameter wiederverwenden. Die eigene Vorlage ist einfacher und ändert die 500-Seite nicht.
3. Tests:
   - neuer Integrationstest, z. B. TC-210: POST ohne Token auf `/anmelden`, `/abmelden`, Buchen und Stornieren liefert 400, deutschen Text, keinen englischen Text „Bad Request“ und keine Zustandsänderung;
   - die bestehenden Tests TC-54, TC-88, TC-119 und TC-181, die den Status 400 ohne Token prüfen, bleiben gültig.
4. Dokumentation: Entwurf §2.1 (Fehlerbehandlung), Testfälle, Traceability (Checkliste J1), Reviewprotokoll #26 (R26-05 erledigt), CHANGELOG.

**Abgrenzung und Risiken:**

- Nur `CSRFError` wird abgefangen. Die gewollten 400-Antworten der PLZ-Prüfung und der Zeitfensteransicht rendern ihre Seiten selbst und bleiben unberührt.
- Andere `BadRequest`-Fälle bleiben englisch; das ist bewusst klein gehalten.
- Sicherheitslage unverändert: Die Anfrage wird weiter ohne Zustandsänderung abgelehnt.
- Aufwand geschätzt: ca. 15 Zeilen Code, eine Vorlage, ein bis zwei Testfunktionen, Dokumentation. Dazu Ruff, der vollständige Testlauf und NFR-05 (BuchungService unberührt).

**Entscheidung:** offen, beim Projektverantwortlichen. Ohne Freigabe bleibt R26-05 eine dokumentierte Einschränkung.

**Nachtrag 14.12.2026:** Der Projektverantwortliche hat die Umsetzung beauftragt. Umsetzung, Abweichungen vom Vorschlag und Nachweise stehen in Abschnitt 3.

### 2.7 Durchgeführte Werkzeugläufe in dieser Phase

| Lauf | Ergebnis |
|---|---|
| `ruff check .` (Projektkonfiguration, `.venv`) | „All checks passed!“ |
| Link-, Anker-, Tabellen-, Duplikat- und ID-Prüfung | wie in 2.5 |
| Prüfung auf Geheimnisse und lokale Dateien | wie H-2 |
| `git diff --check` | ohne Befund |
| pytest, Coverage, Browserläufe, Mutationstests | **nicht ausgeführt** (Abgrenzung von Phase 1). Der Anwendungscode ist seit `46d2ec4` unverändert |

### 2.8 Verbleibende Aufgaben bis zur Abgabe (18.12.2026)

1. #42: Reflexion (1–2 Seiten).
2. #43: README und CHANGELOG auf den Endstand (D-01 bis D-05), Abschnitt „Bedienung“.
3. Entscheidung zu R26-05 (2.6) und ggf. Umsetzung mit Tests.
4. Hinweis zur gestrichenen Änderungsanforderung dokumentieren (F-7); #32/#33 klären.
5. Menschliche Prüfungen nach 2.4 durchführen oder als Grenze offenlegen; Issue-Texte bestätigen (R37-01, R38-02, R39-01, R40-01).
6. Lesezugriff des Professors kontrollieren und dokumentieren (H-1).
7. #44 Phase 2: vollständiger Abschlusslauf (Ruff, pytest mit Zweigüberdeckung, NFR-05, ggf. Browserläufe) auf dem finalen Stand, CI-Kontrolle, Freigabeurteil.
8. Ggf. Online-Bereitstellung (H-4), Release v1.0 mit Tag, Abgabe (#45).

## 3. R26-05: Umsetzung der deutschen CSRF-Fehlerseite (14.12.2026)

**Auftrag:** „Arbeitsauftrag: R26-05 – Deutsche CSRF-Fehlerseite implementieren“ des Projektverantwortlichen; Claude Code (Opus 5.5) im Auto-Modus auf Branch `qualitaetskontrolle-44`. Bewertet wird hier nur R26-05. #44 insgesamt bleibt bis Phase 2 offen.

### 3.1 Ausgangslage und Analyse

- Ausgangsstand `122217a`, Arbeitsbaum sauber, Branch `qualitaetskontrolle-44`.
- `CSRFProtect(app)` in `create_app` prüft jede POST-Anfrage in einer `before_request`-Funktion. Fehlt das Token oder ist es ungültig bzw. abgelaufen, löst Flask-WTF `CSRFError` aus, bevor eine Route läuft. `CSRFError` ist eine Unterklasse von `BadRequest` (Status 400). Einen Handler gab es nicht; Flask zeigte die englische Standardseite.
- **Reihenfolge:** Die CSRF-Prüfung ist vor dem Blueprint-Hook `lade_angemeldeten_nutzer` registriert. Bei einer abgelehnten Anfrage ist `g.nutzer` deshalb nicht gesetzt. Ohne Gegenmaßnahme zeigte die Fehlerseite angemeldeten Nutzern die Gastnavigation.
- **Konfiguration:** Im Repository gibt es keine `WTF_CSRF_*`-Einstellung und keine Ausnahme mit `csrf.exempt`; es gilt der Flask-WTF-Standard.
- Die gewollten 400-Antworten der PLZ-Prüfung und der Zeitfensteransicht rendern ihre Seiten selbst und sind keine `CSRFError`.

### 3.2 Umsetzung

- **`routes.py`:**
  - Import von `CSRFError`.
  - Neuer Handler `anfrage_abgelehnt` über `@bp.app_errorhandler(CSRFError)`. Er lädt den angemeldeten Nutzer nach (`lade_angemeldeten_nutzer()`, nur lesend; nötig wegen der Reihenfolge in 3.1) und gibt `anfrage_abgelehnt.html` mit `HTTPStatus.BAD_REQUEST` zurück.
  - Der Fehlergrund aus `CSRFError` wird bewusst nicht ausgegeben.
  - Modulkopf um „Überarbeitet“ und den KI-Hinweis ergänzt.
- **Neue Vorlage `templates/anfrage_abgelehnt.html`** nach dem Aufbau von `nicht_gefunden.html`:
  - Überschrift „Anfrage abgelehnt“ und Erklärung in Du-Form;
  - Hinweis, dass nichts gebucht, storniert oder geändert wurde;
  - Link zur Hallenübersicht;
  - keine Tokens, Gründe oder technischen Details.
- **Unverändert:** CSRF-Konfiguration und `create_app`, alle Routen, 404- und 500-Seite, PLZ-Prüfung, Anmelden und Abmelden, Datenmodell, Services, Repositorys, Abhängigkeiten. Keine Route ist von der CSRF-Prüfung ausgenommen.
- **Abweichungen vom Vorschlag in 2.6:**
  - Vorlagenname `anfrage_abgelehnt.html` statt `formular_abgelaufen.html`, weil auch fehlende und manipulierte Tokens die Seite auslösen.
  - Nachladen des angemeldeten Nutzers (3.1).
  - Vier Testfunktionen statt ein bis zwei, wie im Auftrag gefordert.

### 3.3 Sicherheitsvorgaben des Auftrags

| Vorgabe | Nachweis | Ergebnis |
|---|---|---|
| HTTP-Status bleibt 400 | TC-210, TC-211 (8 Ausführungen); TC-54, TC-88, TC-119, TC-181 unverändert bestanden | erfüllt |
| Ungültige CSRF-Anfragen werden vollständig abgelehnt | Der Handler läuft erst nach der Ablehnung durch `CSRFProtect`; keine Route wird ausgeführt (TC-210, TC-211) | erfüllt |
| CSRF-Schutz vollständig aktiv | `__init__.py` unverändert (Diff); alle neuen Tests mit aktivem Schutz | erfüllt |
| Keine Zustandsänderung durch abgelehnte Anfragen | TC-210, TC-211 prüfen Session und Buchungen in der Datenbank | erfüllt |
| Keine Ausnahme für einzelne POST-Routen | keine `csrf.exempt` im Quellcode (Suche), Diff | erfüllt |
| Keine Änderung der CSRF-Konfiguration | keine `WTF_CSRF_*`-Einstellung (Suche), Diff | erfüllt |

### 3.4 Tests

TC-210 bis TC-213 in `tests/integration/test_csrf_fehlerseite.py`: 4 Testfunktionen mit 10 Ausführungen, echter CSRF-Schutz, isolierte Testdatenbank. Testfälle, Orakel und Ergebnisse: [testfaelle.md](testfaelle.md), Abschnitt 3.15.

**Wirksamkeitsprobe:** Ohne `lade_angemeldeten_nutzer()` im Handler scheitern 3 von 4 Ausführungen von TC-210 (Abmelden, Buchen, Stornieren). Danach wurde der Code wiederhergestellt; der Diff ist identisch mit dem geprüften Stand.

### 3.5 Werkzeugläufe (Claude Code, 14.12.2026, lokale `.venv`)

| Lauf | Vor der Änderung | Nach der Änderung |
|---|---|---|
| `pytest --cov=hallenbuchung --cov-branch` | 361 passed, 0 failed (154,18 s) | **371 passed**, 0 failed (155,77 s) |
| Anweisungen gesamt | 485 / 485 | **490 / 490 = 100 %** |
| Zweige gesamt | 66 / 66 | **66 / 66 = 100 %** |
| `routes.py` | 168 / 168, 24 / 24 Zweige | 173 / 173, 24 / 24 Zweige |
| NFR-05: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`, ausgewertet mit `pruefe_nfr05.py` | nicht erneut gemessen (Referenz #37: 10 / 10) | 110 passed, **10 / 10 Zweige = 100 %**, „ERFÜLLT“ |
| Neue Tests allein | – | 10 passed |
| `ruff check .` (Projektkonfiguration) | – | „All checks passed!“ |
| Ruff zusätzlich mit `E`, `W`, `D` (Google-Konvention) für `routes.py` und die neue Testdatei | – | ohne Befund |
| `git diff --check` | – | ohne Befund |

Die Messdateien der Überdeckung lagen außerhalb des Repositorys. Browserläufe wurden nicht ausgeführt.

### 3.6 Code-Review (KI-Review durch Claude Code)

Geprüft wurde der Diff anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A bis J: Entwurfsübereinstimmung, Verantwortlichkeiten, Typen, Namen, Kommentare und Docstrings, Fehlerbehandlung, Datenintegrität, Sicherheit und Verständlichkeit. Das ist ein **KI-Review**, keine menschliche Prüfung und keine formale Inspektion.

| Befund | Art | Beschreibung | Maßnahme | Status |
|---|---|---|---|---|
| R44-01 | Mittel | Fehlerseite zeigte angemeldeten Nutzern die Gastnavigation, weil die CSRF-Prüfung vor `lade_angemeldeten_nutzer` läuft (3.1) | Nachladen im Handler mit Blockkommentar zum Warum; Wirksamkeitsprobe (3.4) | behoben vor dem Commit |
| R44-02 | Niedrig | Zu lange Docstring-Zeilen in der neuen Testdatei (W505, E501) | umgebrochen | behoben vor dem Commit |
| R44-03 | Hinweis | Eine Ersetzung mit PowerShell hat die neue Testdatei während der Bearbeitung falsch kodiert (Umlaute, BOM); 8 Testfehlschläge | mit Python repariert, UTF-8 ohne BOM, CRLF; erneuter Lauf grün | behoben vor dem Commit |
| R44-04 | Hinweis | Andere `BadRequest`-Fälle außer `CSRFError` zeigen weiter die englische Standardseite | bewusst nicht geändert (Auftrag: allgemeine 400-Behandlung unverändert) | akzeptierte Abgrenzung |
| R44-05 | Hinweis | Der zeitliche Ablauf eines Tokens wird nicht eigens getestet; TC-211 deckt die Klasse „ungültiges Token“ ab | Verhalten beruht auf Flask-WTF (wie Reviewprotokoll #26, Nachtrag) | dokumentiert |
| R44-06 | Hinweis | Scheitert das Nachladen des Nutzers selbst (z. B. Datenbankfehler), greift der bestehende 500-Handler | gleiches Verhalten wie bei jeder anderen Seite | dokumentiert |

**Menschliche Prüfung:** ausstehend. Der Projektverantwortliche hat Code, Vorlage und Tests noch nicht selbst geprüft; eine Sichtprüfung der Seite im Browser steht ebenfalls aus.

**Nachtrag 14.12.2026:** Die Browserprüfung der Seite (Schritte A bis F) wurde vom Projektverantwortlichen privat durchgeführt und am 14.12.2026 nachträglich als bestanden bestätigt (Abschnitt 3.9). Das menschliche Quellcode-Review von Code, Vorlage und Tests bleibt **ausstehend**.

### 3.7 Geänderte Dateien

- Code: `src/hallenbuchung/routes.py`; neu `src/hallenbuchung/templates/anfrage_abgelehnt.html`.
- Tests: neu `tests/integration/test_csrf_fehlerseite.py`.
- Dokumentation: `docs/testing/testfaelle.md`, `docs/testing/testbericht.md`, dieses Protokoll, `docs/testing/reviewprotokoll-26.md`, `docs/design/entwurf.md`, `docs/traceability.md`, `docs/ki-nutzung.md`, `tests/README.md`, `CHANGELOG.md`.

### 3.8 Ergebnis

**R26-05 ist behoben.** Abgelehnte CSRF-Prüfungen zeigen eine deutsche Fehlerseite; Status 400 und CSRF-Schutz sind unverändert, abgelehnte Anfragen ändern keinen Zustand. Commit: „CSRF-Fehlerseite auf Deutsch anzeigen (R26-05, #44)“. Seine ID kann nicht im selben Commit stehen; sie steht im Abschlussbericht an den Projektverantwortlichen und in der Git-Historie und wird in Phase 2 nachgetragen. **Nachtrag 14.12.2026:** Commit `b3164c4`, gepusht nach `origin/qualitaetskontrolle-44`.

Offen bleiben die menschliche Prüfung (3.6) und die übrigen Punkte aus 2.8.

**Nachtrag 14.12.2026:** Die menschliche Browserprüfung ist erledigt (3.9). Offen bleiben das menschliche Quellcode-Review (3.6) und die übrigen Punkte aus 2.8. #44 bleibt offen.

### 3.9 Nachtrag: menschliche Browserprüfung (bestätigt am 14.12.2026)

**Herkunft:** Der Projektverantwortliche hat die Browserprüfung selbst und privat durchgeführt und sie am 14.12.2026 im Arbeitsauftrag an Claude Code nachträglich als vollständig bestanden bestätigt. Grundlage waren die Schritte A bis F der Anleitung, die Claude Code am selben Tag erstellt hat: Das versteckte Feld `csrf_token` wird über die Browserkonsole entfernt, dann wird das Formular abgeschickt.

**Transparenz:**
- Das tatsächliche Ausführungsdatum und die Browserversion sind nicht dokumentiert.
- In diesem Arbeitsauftrag liegen keine Bildschirmfotos der Prüfung vor. Einzelbeobachtungen je Schritt wurden nicht berichtet.
- Die Ergebnisse sind deshalb als **nachträglich durch den Projektverantwortlichen bestätigt** gekennzeichnet.
- Claude Code und ChatGPT haben die Browserprüfung nicht durchgeführt. Claude Code hat nur einen lokalen Testserver mit separater Testdatenbank und die Anleitung vorbereitet und diesen Nachtrag dokumentiert.

| Schritt | Prüfung | Erwartetes Ergebnis (Anleitung) | Ergebnis |
|---|---|---|---|
| A | Anmeldung ohne CSRF-Token (als Gast) | Status 400; Überschrift „Anfrage abgelehnt“ mit deutschem Hinweis und Link zur Hallenübersicht; keine technischen Fehlermeldungen; weiter Gast | bestanden (nachträglich bestätigt) |
| B | Normale Anmeldung mit gültigem CSRF-Token | angemeldet; Kopf zeigt „Angemeldet als …“, „Meine Buchungen“ und „Abmelden“ | bestanden (nachträglich bestätigt) |
| C | Buchung ohne CSRF-Token (angemeldet) | Status 400 und deutsche Seite; Navigation des angemeldeten Nutzers bleibt sichtbar; keine Buchung, Zeitfenster weiter frei | bestanden (nachträglich bestätigt) |
| D | Stornierung ohne CSRF-Token (angemeldet) | Status 400 und deutsche Seite; Navigation bleibt sichtbar; Buchung bleibt erhalten | bestanden (nachträglich bestätigt) |
| E | Abmeldung ohne CSRF-Token | Status 400 und deutsche Seite; weiter angemeldet | bestanden (nachträglich bestätigt) |
| F | Positive Gegenprobe mit gültigem CSRF-Token | Buchen, Stornieren und Abmelden funktionieren wie gewohnt, ohne Fehlerseite | bestanden (nachträglich bestätigt) |

**Nicht menschlich geprüft:**
- Anfragen mit ungültigem, also manipuliertem Token: nur automatisiert mit TC-211.
- Abgrenzung zur PLZ-Fehlerseite: nur automatisiert mit TC-213.
- Menschliches Quellcode-Review: offen.

Die automatisierten Ergebnisse von TC-210 bis TC-213 (3.4, 3.5) bleiben davon getrennt und unverändert.

**Nachtrag 16.12.2026 (#45):** Nach Angabe des Projektverantwortlichen hat er die manuellen Browserprüfungen persönlich in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom durchgeführt. Welche Prüfung in welchem Browser stattfand und welche Browserversionen verwendet wurden, ist nicht dokumentiert. Die Angabe „100 % Zoom“ beschreibt die Einstellung dieser Prüfungen; die gesonderte Zoomprüfung gehört zu den Sonderprüfungen in 4.7.

## 4. Phase 2: Abschließende Qualitätskontrolle (15.12.2026)

**Auftrag:** „Issue #44 – Abschließende Qualitätskontrolle (Phase 2)“ des Projektverantwortlichen vom 15.12.2026.

**Art:** KI-unterstützte Qualitätskontrolle durch Claude Code (Opus 5.5).

- Messwerte selbst ermittelt (4.2).
- Keine Browserläufe.
- Keine Änderung an Anwendungscode und Tests.
- Keine menschliche Prüfung und keine formale Inspektion.

### 4.1 Integration von `main`

| Prüfpunkt | Ergebnis |
|---|---|
| Ausgangszustand | Branch `qualitaetskontrolle-44`, Working Tree sauber, lokal = `origin/qualitaetskontrolle-44` = `c88ba49` |
| `origin/main` nach `git fetch` | `b47f228`, Merge von #43 (Eltern `b2ede3e` und `acf72b7`); `acf72b7` ist enthalten |
| Commits von #44 | `c5437e7`, `b3164c4` und `c88ba49` im Branch vorhanden |
| Integration | lokaler Merge-Commit `ab7bb7a` (Eltern `c88ba49` und `b47f228`); kein Rebase, kein Reset, kein Force-Push |
| Konflikt `docs/ki-nutzung.md` | Beide Seiten erhalten: Abschnitte #42 und #43 aus `main`, danach Abschnitt #44 (Reihenfolge nach Issue-Nummer) |
| Konflikt `tests/README.md` | Statuszeile aus #43 und die Ergänzung zur CSRF-Fehlerseite aus #44 erhalten |
| Automatisch zusammengeführt, kontrolliert | `CHANGELOG.md`: Der Merge hatte einen zweiten Abschnitt „Hinzugefügt“ unter „Unreleased“ erzeugt. Beide Einträge stehen jetzt in einem Abschnitt (R44-07). `docs/testing/README.md`: Einträge beider Seiten vorhanden |
| Übernommen ohne Konflikt | `docs/reflexion.md` (#42); README, Release Notes und Ordner-READMEs aus #43 |

### 4.2 Abschlusslauf (Claude Code, 15.12.2026)

Ausgeführt auf `ab7bb7a` mit sauberem Working Tree, lokale `.venv`, Python 3.12.10. Die Befehle entsprechen `.github/workflows/ci.yml`. Messdateien lagen außerhalb des Repositorys.

| Lauf | Ergebnis | Referenz (Phase 1, R26-05) | Abweichung |
|---|---|---|---|
| `ruff check .` | „All checks passed!“ | ohne Befund | keine |
| `pytest --cov=hallenbuchung --cov-branch` | **371 passed**, 0 failed (173,43 s) | 371 passed | keine |
| davon Unit / Integration | 110 / 261 (`pytest --collect-only`) | 110 / 261 | keine |
| Anweisungen | **490 / 490 = 100 %** | 490 / 490 | keine |
| Zweige | **66 / 66 = 100 %** | 66 / 66 | keine |
| NFR-05: `pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`, ausgewertet mit `pruefe_nfr05.py` | 110 passed; **10 / 10 Zweige = 100 %**, „ERFÜLLT“ | 10 / 10 | keine |
| Browserläufe AT-01 bis AT-08 | **nicht wiederholt**; historischer Stand 93/93 vom 10.12.2026 (#36) | – | – |

Je Modul sind alle Anweisungen und Zweige abgedeckt. Die Dokumentationsänderungen nach dem Lauf betreffen nur Markdown-Dateien; ein erneuter Lauf war deshalb nicht nötig.

**Zählweise:** 204 Testfall-IDs (TC-01 bis TC-10, TC-20 bis TC-213) entsprechen 204 Testfunktionen. Durch Parametrisierung ergeben sie 371 pytest-Ausführungen.

### 4.3 Dokumentationsprüfung

Geprüft mit temporären Skripten (nicht im Repository) über `git ls-files '*.md'`, 60 Dateien, nach den Änderungen dieser Phase:

| Prüfung | Ergebnis |
|---|---|
| Relative Links und Überschriftenanker | 0 Fehler |
| Tabellenstruktur | 0 Fehler; R40-12 damit auch auf dem integrierten Stand behoben |
| Testfall-IDs | Alle 204 IDs aus den Testfunktionen stehen in `testfaelle.md` und in Anhang A der Traceability; keine doppelt, keine ohne Test |
| Versionsangaben | Tags v0.1 bis v0.3 nur als Tags, v0.9 als Pre-release (vom Projektverantwortlichen bestätigt), v1.0 als geplant; Zieltermin 17.12.2026 (Planung) und Abgabe 18.12.2026 bewusst getrennt |
| Geheimnisse und lokale Dateien | 124 versionierte Dateien; keine Datenbank-, `.env`-, Coverage- oder Cache-Dateien; Musterprüfung ohne Treffer außer dem dokumentierten Testwert `kein-gueltiges-token` in TC-211 |
| Zeilenenden und Kodierung | geänderte Dateien UTF-8 ohne BOM, Zeilenenden wie zuvor |
| `git diff --check` | ohne Befund |

### 4.4 Status der Kontrollpunkte aus 2.2 und 2.5

Abschnitt 2.2 enthält 43 Kontrollpunkte (A-1 bis H-4), Abschnitt 2.5 die Dokumentationsmängel D-01 bis D-05. Der Auftrag zu Phase 2 nennt 41 Kontrollpunkte; im Protokoll stehen tatsächlich 43.

**Kategorien:**

- **erfüllt und nachgewiesen:** Artefakt vorhanden, Nachweis im Repository oder durch einen Werkzeuglauf.
- **durch KI geprüft:** inhaltlich nur von Claude Code geprüft.
- **durch Menschen bestätigt:** vom Projektverantwortlichen selbst geprüft und bestätigt.
- **noch offen**
- **nicht mehr erforderlich**
- **nicht überprüfbar:** für Claude Code nicht zugänglich.

Mehrere Kategorien je Punkt sind möglich.

| Nr. | Status 15.12.2026 | Begründung |
|---|---|---|
| A-1 | erfüllt und nachgewiesen | unverändert |
| A-2 | erfüllt und nachgewiesen | unverändert; Interviews in `requirements/erhebung/` |
| A-3 | erfüllt und nachgewiesen | unverändert |
| A-4 | erfüllt und nachgewiesen | unverändert |
| A-5 | erfüllt und nachgewiesen; noch offen (menschlich) | Kontrolle des Diagramms in draw.io (#73) nicht dokumentiert |
| A-6 | erfüllt und nachgewiesen | unverändert |
| A-7 | erfüllt und nachgewiesen; durch Menschen bestätigt | MoSCoW vom Projektverantwortlichen validiert (#40) |
| B-1 bis B-5 | erfüllt und nachgewiesen | unverändert |
| C-1 bis C-4 | erfüllt und nachgewiesen | unverändert; Entwurf um R26-05 ergänzt (Abschnitt 3) |
| C-5 | durch KI geprüft; noch offen (menschlich) | menschliche Stichprobe empfohlen |
| D-1 | erfüllt und nachgewiesen | 371/371 am 15.12.2026; Browserläufe historisch (10.12.2026); CSRF-Seite im Browser durch Menschen bestätigt (3.9) |
| D-2 | erfüllt und nachgewiesen | unverändert |
| D-3 | erfüllt und nachgewiesen | Ruff am 15.12.2026 ohne Befund |
| D-4 | durch KI geprüft; noch offen (menschlich) | menschliches Quellcode-Review nur begonnen (06.12.2026, A1) |
| D-5 | erfüllt und nachgewiesen; durch KI geprüft | README mit Installation, Konfiguration, Start, Bedienung und Testkonten (#43, `acf72b7`); Prüfung der Texte durch den Projektverantwortlichen laut KI-Protokoll ausstehend |
| E-1 | erfüllt und nachgewiesen | 110 Unit-Ausführungen am 15.12.2026 |
| E-2 | erfüllt und nachgewiesen | 261 Integrationsausführungen am 15.12.2026 |
| E-3 | erfüllt und nachgewiesen; durch Menschen bestätigt (19/21 AK, 10.12.2026); noch offen (Sonderprüfungen) | siehe 4.6 |
| E-4 | erfüllt und nachgewiesen | unverändert |
| E-5 | erfüllt und nachgewiesen | Testbericht mit Nachtrag vom 15.12.2026 |
| E-6 | erfüllt und nachgewiesen | 490/490, 66/66, NFR-05 10/10 am 15.12.2026 |
| E-7 | erfüllt und nachgewiesen | Befundstand in 4.5 |
| F-1 | erfüllt und nachgewiesen | 173 Commits auf diesem Branch, davon 140 mit Issue-Nummer in der Nachricht |
| F-2 | nicht überprüfbar; noch offen (menschlich) | Issues, Board und PRs für Claude Code nicht einsehbar |
| F-3 | erfüllt und nachgewiesen | Tags v0.1, v0.2, v0.3, v0.9 |
| F-4 | durch Menschen bestätigt (v0.9); nicht überprüfbar (v0.1 bis v0.3) | Pre-release „v0.9 – Implementierung und Tests“ am 15.12.2026 vom Projektverantwortlichen geprüft; für v0.1 bis v0.3 dokumentiert das README nur die Tags |
| F-5 | erfüllt und nachgewiesen | CHANGELOG aus #43 und Phase 2 |
| F-6 | erfüllt und nachgewiesen | unverändert |
| F-7 | nicht mehr erforderlich | Nach Angabe des Projektverantwortlichen hat der Professor die Änderungsanforderung mündlich gestrichen. Ein schriftlicher Nachweis liegt nicht vor und wird nicht behauptet. Dokumentiert in README (Phase 5), [Reflexion](../reflexion.md) und KI-Protokoll. #32 und #33 schließt allein der Projektverantwortliche |
| G-1 | erfüllt und nachgewiesen; noch offen (menschlich) | 204/204 Testfall-IDs zugeordnet (4.3); menschliche Prüfung der Matrix offen |
| G-2 | erfüllt und nachgewiesen | [Reflexion](../reflexion.md) (#42), rund 830 Wörter |
| G-3 | erfüllt und nachgewiesen | KI-Protokoll fortgeschrieben bis #44 |
| H-1 | nicht überprüfbar; noch offen (menschlich) | Lesezugriff des Professors nicht nachgewiesen; eine Einladung allein genügt nicht (4.7) |
| H-2 | erfüllt und nachgewiesen | 4.3 |
| H-3 | durch Menschen bestätigt (PR #86); noch offen (Branch `qualitaetskontrolle-44` nach Push, Merge nach `main`) | Erfolg der CI-Prüfungen von PR #86 vom Projektverantwortlichen bestätigt |
| H-4 | noch offen | Vorschlag in 4.8; Entscheidung und Umsetzung beim Projektverantwortlichen |
| D-01 | erfüllt und nachgewiesen; durch KI geprüft | Releasetabelle (#43) |
| D-02 | erfüllt und nachgewiesen; durch KI geprüft | Nachtrag v0.9 im CHANGELOG (#43) |
| D-03 | erfüllt und nachgewiesen; durch KI geprüft | Funktionsumfang, Bedienung, Projektstand (#43, aktualisiert in Phase 2) |
| D-04 | erfüllt und nachgewiesen; durch KI geprüft | Phase 5 ohne Änderungsanforderung (#43) |
| D-05 | erfüllt und nachgewiesen; durch KI geprüft | Ordner-READMEs (#43) |

### 4.5 Status der Reviewbefunde

| Befund | Status 15.12.2026 |
|---|---|
| R40-12 | **behoben** (`c5437e7`); auf dem integrierten Stand erneut geprüft: 0 Tabellenfehler |
| R26-05 | **behoben** (`b3164c4`); TC-210 bis TC-213 bestanden; Browserprüfung A bis F durch Menschen bestätigt (3.9); menschliches Code-Review offen |
| R44-01 bis R44-03 | behoben vor dem Commit (3.6) |
| R44-04 | akzeptierte Abgrenzung; im README als Einschränkung genannt |
| R44-05, R44-06 | dokumentiert |
| R44-07 | Doppelter Abschnitt „Hinzugefügt“ im CHANGELOG nach dem Merge; **behoben** im Merge-Commit `ab7bb7a` |
| R44-08 | Veraltete Stände nach der Integration: README (Messung vom 10.12.2026, Einschränkung „englische Seite“, „#43 in Arbeit“), Testing- und Test-README (361 Tests); **behoben** in Phase 2 |
| F1 bis F5 (#43) | behoben in `acf72b7` |
| R30-14, R75-07 | akzeptierte Einschränkung (Rückfrage vor dem Stornieren nur mit JavaScript) |
| R37-01, R38-02, R39-01 | noch offen: Issue-Texte nicht abrufbar; Bestätigung durch den Projektverantwortlichen |
| R40-01 | teilweise; Kommentare zu #40 nicht geprüft |
| R38-01 | teilweise bestätigt (#38, #39, `665bc04`, PR #86); weitere CI-Läufe wie H-3 |
| Menschliches Quellcode-Review | noch offen; keine formale Inspektion |

### 4.6 Abdeckungsmatrix der Professorenvorgaben

**Quelle:** Die Liste der Vorgaben stammt aus dem Auftrag des Projektverantwortlichen zu Phase 2. Claude Code hat weder die Vorlesungsfolien noch die Projektaufgabe gelesen; Seitenangaben fehlen deshalb. Bewertet wird nur, ob ein Nachweis im Repository vorhanden ist, nicht die inhaltliche Qualität im Sinne der Lehrveranstaltung.

| Vorgabe | Nachweis | Status | Fehlender Nachweis |
|---|---|---|---|
| Projektorganisation und Vorgehensmodell | README (Projektphasen, Releases), Issues und Milestones (Reflexion), [Retrospektiven](../retrospektiven.md) Sprint 1 bis 3 | teilweise nachgewiesen | Kein eigenes Dokument zum Vorgehensmodell gefunden; Retrospektiven nur für Sprint 1 bis 3. Ob mehr verlangt ist, kann Claude Code nicht beurteilen |
| Produktvision und Ziele | [01-einleitung](../requirements/01-einleitung.md), [03-ziele](../requirements/03-ziele.md) mit Zieldiagramm | erfüllt | – |
| Stakeholder und Interviews | [02-stakeholder](../requirements/02-stakeholder.md), Leitfaden, zwei Interviews, Auswertung in `requirements/erhebung/` | erfüllt | – |
| Funktionale und nichtfunktionale Anforderungen | [04-1](../requirements/04-1-epics-user-stories.md), [05-nfr](../requirements/05-nfr.md) | erfüllt | – |
| Priorisierung und Akzeptanzkriterien | MoSCoW in 04-1 und 05-nfr, 21 AK | erfüllt; durch Menschen bestätigt (#40) | – |
| Use Cases | [04-2](../requirements/04-2-use-cases.md), Use-Case-Diagramm | erfüllt | Kontrolle in draw.io |
| Architektur und Architekturentscheidungen | [architektur.md](../architecture/architektur.md), Komponenten- und Verteilungsdiagramm, ADR-01 bis ADR-03 | erfüllt | – |
| Qualitätsziele und Qualitätsszenarien | 05-nfr, [QS-01 bis QS-06](../architecture/qualitaetsszenarien.md) | erfüllt | menschlicher Abgleich (2.4, Nr. 4) |
| Detailentwurf und UML-Diagramme | [entwurf.md](../design/entwurf.md): Klassen-, Sequenz-, Aktivitäts- und ER-Diagramm | erfüllt | – |
| Implementierung | `src/hallenbuchung/`, Schichten nach ADR-01 | erfüllt | – |
| Coding-Standard | [coding-standard.md](../coding-standard.md), Ruff-Konfiguration, Ruff ohne Befund | erfüllt | – |
| Kommentare und Docstrings | Modulköpfe, Google-Docstrings, KI-Reviews nach Checkliste | durch KI geprüft | menschliche Prüfung |
| Statische Qualitätssicherung | [Review-Checkliste](review-checkliste.md), Reviewprotokolle, Ruff in CI | erfüllt (KI-Reviews) | menschliches Review, keine formale Inspektion |
| Dynamische Qualitätssicherung | [Testkonzept](testkonzept.md), [Testfälle](testfaelle.md) mit Äquivalenzklassen und Grenzwerten | erfüllt | – |
| Unit-Tests | `tests/unit/`, 110 Ausführungen | erfüllt | – |
| Integrationstests | `tests/integration/`, 261 Ausführungen | erfüllt | – |
| Akzeptanztests | [akzeptanztests.md](akzeptanztests.md), AT-01 bis AT-08; Browserläufe 93/93 (10.12.2026); menschlich 19/21 AK | erfüllt | Sonderprüfungen (2.4, Nr. 2) |
| Testabdeckung | 490/490, 66/66; NFR-05 10/10 (4.2) | erfüllt | – |
| Testbericht | [testbericht.md](testbericht.md) mit Nachtrag vom 15.12.2026 | erfüllt | Freigabe durch den Projektverantwortlichen |
| Traceability | [traceability.md](../traceability.md) §7 und Anhang A | erfüllt | menschliche Prüfung der Matrix |
| KI-Nutzungsdokumentation | [ki-nutzung.md](../ki-nutzung.md), [Promptprotokoll](../ki/prompts.md) | erfüllt | – |
| Retrospektiven und Reflexion | [Retrospektiven](../retrospektiven.md) Sprint 1 bis 3, [Reflexion](../reflexion.md) | erfüllt (Reflexion); teilweise (Retrospektiven) | Retrospektiven zu Implementierung und Test fehlen; ob verlangt, nicht beurteilbar |
| README und CHANGELOG | [README](../../README.md), [CHANGELOG](../../CHANGELOG.md) (#43, Phase 2) | erfüllt | – |
| Releases und Abgabedokumentation | Tags v0.1 bis v0.9, Pre-release v0.9, [Release Notes v0.9](../release-notes-v0.9.md) | teilweise | Release v1.0 und Abgabe (#45); Lesezugriff des Professors (H-1) |
| Änderungsanforderung (#32, #33) | README Phase 5, Reflexion | nicht mehr erforderlich | schriftlicher Nachweis liegt nicht vor (F-7) |

### 4.7 Noch erforderliche menschliche Prüfungen

Keine der folgenden Prüfungen ist als bestanden eingetragen:

1. **GitHub, nur durch den Projektverantwortlichen:**
   - Lesezugriff des Professors: Unter „Settings → Collaborators“ muss der Professor als Mitglied erscheinen, nicht nur als „Pending invite“. Bestätigung mit Datum dokumentieren.
   - CI-Lauf dieses Branches nach dem Push und nach dem Merge nach `main`.
   - Issues, Board und PRs (F-2); Issue-Texte R37-01, R38-02, R39-01, R40-01.
   - #32 und #33 entsprechend der mündlichen Streichung schließen oder kommentieren.
2. **Quellcode:** Menschliches Review mindestens der kritischen Stellen (Buchen, Stornieren, Anmeldung, CSRF-Handler) oder ausdrückliche Offenlegung als Grenze.
3. **Sonderprüfungen aus #36** (2.4, Nr. 2), Kontrolle des Use-Case-Diagramms in draw.io, Stichprobe der Hallenquellen.
4. **Texte:** README, CHANGELOG, dieses Protokoll und der Testbericht-Nachtrag.
5. **Freigabe:** Testbericht und #44 insgesamt.

**Nachtrag 16.12.2026 (#45): menschliche Prüfungen laut Bestätigung des Projektverantwortlichen durchgeführt**

Der Projektverantwortliche hat Claude Code am 16.12.2026 im Arbeitsauftrag zu #45 mitgeteilt, dass er sämtliche oben unter 1 bis 5 aufgeführten offenen menschlichen Prüfungen persönlich durchgeführt und abgeschlossen hat. Die Prüfungen fanden außerhalb des Chats mit Claude Code statt.

- **Art:** menschliche Prüfung durch den Projektverantwortlichen, **keine KI-Prüfung**. Claude Code hat an keiner dieser Prüfungen mitgewirkt und dokumentiert hier nur die Bestätigung.
- **Grundlage:** allein die Bestätigung des Projektverantwortlichen. Bildschirmfotos oder andere Belege liegen Claude Code nicht vor.

| Nr. | Prüfung | Stand 16.12.2026 |
|---|---|---|
| 1 | GitHub: Lesezugriff des Professors, CI-Läufe nach Push und Merge von #44, Issues, Board und PRs, Issue-Texte R37-01, R38-02, R39-01 und R40-01, Umgang mit #32 und #33 | persönlich durchgeführt und abgeschlossen (bestätigt am 16.12.2026) |
| 2 | Menschliches Quellcode-Review mindestens der kritischen Stellen (Buchen, Stornieren, Anmeldung, CSRF-Handler) | persönlich durchgeführt und abgeschlossen (bestätigt am 16.12.2026) |
| 3 | Sonderprüfungen aus #36, Kontrolle des Use-Case-Diagramms in draw.io, Stichprobe der Hallenquellen | persönlich durchgeführt und abgeschlossen (bestätigt am 16.12.2026) |
| 4 | Prüfung der Texte: README, CHANGELOG, dieses Protokoll, Nachtrag im Testbericht | persönlich durchgeführt und abgeschlossen (bestätigt am 16.12.2026) |
| 5 | Freigabe des Testberichts und von #44 insgesamt | persönlich durchgeführt und abgeschlossen (bestätigt am 16.12.2026) |

**Ergänzende Angaben und eigene Nachprüfung (16.12.2026):**

| Punkt | Angabe des Projektverantwortlichen | Nachprüfung durch Claude Code (öffentliche GitHub-API, 16.12.2026) |
|---|---|---|
| Zugriff des Professors (H-1) | Das Repository ist öffentlich; der Professor kann den Quellcode ohne Einladung als Collaborator lesen | Die API meldet das Repository als öffentlich (`private: false`). Den Zeitpunkt der Umstellung liefert sie nicht |
| CI auf `main` (H-3) | Lauf #136 für `decbe4d` erfolgreich | bestätigt: Workflow „Continuous Integration“, Ereignis `push` auf `main`, Commit `decbe4d`, gestartet am 15.12.2026 um 05:03 Uhr MEZ, Ergebnis `success`; alle Schritte erfolgreich, darunter Ruff, pytest mit Zweigüberdeckung und die NFR-05-Prüfung |
| Browserprüfungen | manuell und persönlich in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom durchgeführt (Nachtrag in 3.9) | nicht nachprüfbar |
| #32 und #33 | – | Beide am 06.12.2026 von `waleedamd786` geschlossen, jeweils mit dem Kommentar: „Nach Rücksprache mit dem Professor sind Änderungsanforderungen kein verpflichtender Bestandteil des Projekts und werden nicht bewertet. Das Issue wird deshalb als „not planned“ geschlossen.“ GitHub führt als Schließgrund jedoch `completed`, nicht `not planned` |

**Weiterhin nicht mitgeteilt und deshalb nicht dokumentiert:**

- Ausführungsdaten und Einzelergebnisse je Prüfung, auch etwaige Befunde des Quellcode-Reviews und der Sonderprüfungen.

**Issue-Texte (R37-01, R38-02, R39-01, R40-01):** Claude Code hat die Texte, Kommentare und Pull Requests von #37 bis #40 am 16.12.2026 über die öffentliche GitHub-API gelesen und mit der Dokumentation abgeglichen: R37-01, R38-02 und R40-01 behoben; R39-01 teilweise erfüllt, weil die Traceability erst nach dem Tag `v0.9` mit #40 aktualisiert wurde. Einzelheiten stehen in den Nachträgen der [Reviewprotokolle #37](reviewprotokoll-37.md), [#38](reviewprotokoll-38.md), [#39](reviewprotokoll-39.md) und [#40](reviewprotokoll-40.md). Das ist eine KI-Prüfung.

**Nicht Teil von 4.7 und deshalb weiterhin offen:**

- formale Inspektion;
- Qualitätsszenarien-Abgleich (v0.2), Entwurfsreview (v0.3) und Konsistenzprüfung der Traceability aus 2.4, Nr. 4 (vgl. C-5 und G-1 in 4.4).

Der Text oben und die Tabellen in 4.4 und 4.5 bleiben als Stand vom 15.12.2026 unverändert.

### 4.8 Vorschlag zur Online-Bereitstellung (nicht durchgeführt)

**Technische Ausgangslage im Code:**

- `create_app()` bricht ohne `HALLENBUCHUNG_SECRET_KEY` ab.
- Der Pfad der Datenbank ist über `HALLENBUCHUNG_DATENBANK` einstellbar.
- `initialisiere_datenbank` legt Schema, Startdaten und die zwei Testkonten beim ersten Start an und ist idempotent.
- Es gibt keinen WSGI-Produktionsserver in `requirements.txt`; `flask run` ist nur für die Entwicklung gedacht.
- `SESSION_COOKIE_SECURE` ist nicht gesetzt.

**Vorschlag (ohne Codeänderung):** ein kostenloser Python-Hoster mit dauerhaftem Dateisystem, eigener WSGI-Anbindung und HTTPS auf einer Subdomain des Anbieters, zum Beispiel PythonAnywhere.

1. Konto anlegen; Bedingungen und aktuelle Python-Version 3.12 vorher prüfen.
2. Repository auf den Server bringen: Klonen mit einem nur lesenden, zeitlich begrenzten Zugriffstoken, oder Hochladen eines Archivs des Merge-Stands. Das Token nicht im Repository speichern.
3. Virtuelle Umgebung mit `pip install -r requirements.txt`.
4. In der WSGI-Datei des Hosters (nicht im Repository):
   - einen neu erzeugten `HALLENBUCHUNG_SECRET_KEY` setzen;
   - `HALLENBUCHUNG_DATENBANK` auf eine Datei im Home-Verzeichnis setzen;
   - `src` in den Suchpfad aufnehmen;
   - `app = create_app()`;
   - für HTTPS `app.config["SESSION_COOKIE_SECURE"] = True`.
5. HTTPS-Erzwingung des Hosters aktivieren.
6. Prüfen: Anmeldung mit `demo1@example.test`, Buchen, Stornieren, CSRF-Fehlerseite, Abmelden.

**Alternative:** Dienste mit flüchtigem Dateisystem (z. B. kostenlose Container-Hoster) setzen die SQLite-Datenbank bei jedem Neustart zurück; für eine Demo mit Startdaten wäre das vertretbar, Buchungen gingen aber verloren. Dort wäre zusätzlich ein WSGI-Server wie `gunicorn` nötig, also eine neue Abhängigkeit.

**Zugang für den Professor:** Link und die fiktiven Testkonten aus dem README direkt mitteilen. Die Testkonten sind öffentlich bekannt; jeder mit dem Link kann buchen. Nach der Bewertung die Anwendung abschalten oder die Datenbank löschen.

**Grenzen:** Gebucht, angelegt und veröffentlicht wurde nichts. Ob ein Online-Link verlangt ist, ist nur durch den Auftrag des Projektverantwortlichen belegt.

### 4.9 Ergebnis von Phase 2 (KI-Urteil)

- **Tatsächliche Fehler:** keine offenen. R44-07 und R44-08 sind behoben.
- **Offene Nachweise:** 4.7, besonders Lesezugriff des Professors (H-1), CI nach Push und Merge (H-3) und das menschliche Quellcode-Review.
- **Optionale Verbesserungen:**
  - Online-Bereitstellung (4.8);
  - Dokument zum Vorgehensmodell bzw. Retrospektiven ab Sprint 4, falls verlangt;
  - deutsche Seite für sonstige 400-Fehler (R44-04).

**Urteil von Claude Code:** Der integrierte Stand ist aus Sicht der automatisierten und dokumentarischen Prüfungen abgabereif. Die Freigabe von #44 trifft allein der Projektverantwortliche nach den Prüfungen aus 4.7.

**Nachtrag 16.12.2026 (#45):** Die offenen Nachweise aus 4.7 hat der Projektverantwortliche nach eigener Bestätigung persönlich erbracht, einschließlich der Freigabe von #44 (Nachtrag in 4.7). H-1 ist durch das öffentliche Repository erledigt; H-3 ist für `decbe4d` durch Lauf #136 belegt. Offen bleiben die im Nachtrag zu 4.7 genannten Prüfungen außerhalb von 4.7. Die Online-Bereitstellung (4.8) ist weiterhin nicht durchgeführt; Issue #45 verlangt laut seinem Text das finale Release und die Einreichung des Repository-Links in Moodle. Zu den Befunden aus 4.5: R37-01, R38-02 und R40-01 behoben; R39-01 teilweise erfüllt, weil die Traceability erst nach dem Tag `v0.9` mit #40 aktualisiert wurde (Nachtrag in 4.7).

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus 5.5) am 14.12.2026 für #44; Abschnitt 2 (Phase 1) am selben Tag ergänzt. Werkzeugläufe: nur Ruff und temporäre Prüfskripte; keine Tests ausgeführt, kein Anwendungscode geändert. Die Liste der Professorenvorgaben stammt aus dem Auftrag des Projektverantwortlichen (Projektaufgabe, von ChatGPT eingesehen); Claude Code hat die Projektaufgabe nicht gelesen. Abschnitt 3 (R26-05) am selben Tag ergänzt; dafür hat Claude Code Anwendungscode geändert und Tests ausgeführt (Abschnitt 3.5). Eine menschliche Prüfung steht aus. Abschnitt 4 (Phase 2) am 15.12.2026 ergänzt; dafür hat Claude Code `main` integriert und Ruff, pytest mit Zweigüberdeckung und die NFR-05-Prüfung selbst ausgeführt, aber keinen Anwendungscode und keine Tests geändert. Nachträge vom 16.12.2026 (#45) mit Claude Code (Opus 5.5): nur Dokumentation der Bestätigung des Projektverantwortlichen, keine eigene Prüfung.
