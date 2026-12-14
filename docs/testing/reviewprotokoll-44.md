# Reviewprotokoll #44 – Abschließende Qualitätskontrolle

**Stand:** 14.12.2026. Das Protokoll wird im Verlauf von #44 fortgeschrieben. Abschnitt 1 enthält die Korrektur zu R40-12, Abschnitt 2 die vorbereitende Qualitätskontrolle (Phase 1). Die abschließende Prüfung (Phase 2) folgt nach #42 und #43.
**Branch:** `qualitaetskontrolle-44`, erstellt von `main` = `origin/main` = `665bc04`; am 14.12.2026 mit `main` (`2dde683`) zusammengeführt (Abschnitt 2.1).
**Art:** KI-unterstützte Dokumentationskorrektur und Qualitätskontrolle durch Claude Code (Opus 5.5). Eine menschliche Prüfung hat nicht stattgefunden; sie steht aus.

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
| R26-05 | Englische Standardseite „400 Bad Request“ bei fehlendem oder abgelaufenem CSRF-Token | offen (Darstellung), keine Sicherheitslücke | Vorschlag in 2.6, Entscheidung des Projektverantwortlichen |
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

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus 5.5) am 14.12.2026 für #44; Abschnitt 2 (Phase 1) am selben Tag ergänzt. Werkzeugläufe: nur Ruff und temporäre Prüfskripte; keine Tests ausgeführt, kein Anwendungscode geändert. Die Liste der Professorenvorgaben stammt aus dem Auftrag des Projektverantwortlichen (Projektaufgabe, von ChatGPT eingesehen); Claude Code hat die Projektaufgabe nicht gelesen. Eine menschliche Prüfung steht aus.
