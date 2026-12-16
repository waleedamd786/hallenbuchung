# Reviewprotokoll – Testbericht erstellen und Testkonzept abschließend überprüfen (Issue #38)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review (Claude Code, Opus, 10.12.2026):** Prüfung des vorhandenen Testvorgehens auf Vollständigkeit (R34-07), Erstellung von [Testkonzept](testkonzept.md) und [Testbericht](testbericht.md), Konsistenz von Zahlen und Querverweisen.
> - **Werkzeugläufe:** keine Testausführung (Dokumentationsissue; laut Auftrag keine erneute Ausführung der 361 Tests und keine Browserläufe). Ausgeführt wurden nur `git diff` gegen die gemessenen Stände, eine automatische Prüfung der relativen Markdown-Verweise und die Diff-Prüfung.
> - **Menschliche Prüfung:** Ausstehend (Abschnitt 5).

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Testdokumentation auf Branch `testbericht-38` (Basis `04af0cd`, Merge von #37) |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #38 vom 10.12.2026 |
| Issue-Text | Nicht abrufbar: Das Repository ist privat, `gh` fehlt, die API liefert 404. Grundlage ist der Arbeitsauftrag (R38-02) |
| Ausgangslage | Working Tree sauber; #37 in `main` gemergt (`04af0cd`); `main` per Fast-Forward aktualisiert; der Status von GitHub Actions ist für Claude Code nicht einsehbar (R38-01) |
| Neu | [testkonzept.md](testkonzept.md), [testbericht.md](testbericht.md), dieses Protokoll |
| Geändert | [testfaelle.md](testfaelle.md) (Hinweis in Abschnitt 6), [Testing-README](README.md), [Traceability](../traceability.md), [KI-Nutzung](../ki-nutzung.md), [CHANGELOG](../../CHANGELOG.md) |
| Unverändert | Anwendungscode, alle Tests, Konfiguration, CI, frühere Reviewprotokolle |
| Abgrenzung | Kein Release v0.9 (#39), keine MoSCoW-Validierung (#40), keine neuen Tests, keine Mutationstests |

## 1. Gelesene Grundlagen

`CLAUDE.md`; [04-1](../requirements/04-1-epics-user-stories.md) (REQ, AK, MoSCoW); [05-nfr](../requirements/05-nfr.md); [Qualitätsszenarien](../architecture/qualitaetsszenarien.md) (QS-05); [testfaelle.md](testfaelle.md) (Abschnitte 1, 2, 4, 5, 6 und benötigte Testfallzeilen); [akzeptanztests.md](akzeptanztests.md); Reviewprotokolle [25/31](reviewprotokoll-25-31.md) bis [37](reviewprotokoll-37.md) (Befundtabellen und Statusspalten); [Traceability](../traceability.md); [Coding-Standard](../coding-standard.md); [`ci.yml`](../../.github/workflows/ci.yml); [KI-Nutzung](../ki-nutzung.md); [CHANGELOG](../../CHANGELOG.md).

Gegenprüfung des Softwarestands: `git diff 46d2ec4 04af0cd -- src tests/unit tests/integration` ist leer. Die Messungen aus #36 (`46d2ec4`) und #37 (`1698681`) gelten deshalb unverändert für `04af0cd`.

**Vorlesungsquellen:** Claude Code hat keine Vorlesungsfolien selbst gelesen. Der Bezug auf `06-2-blackbox-whitebox.pdf` beruht auf der Einsicht durch ChatGPT, die der Projektverantwortliche übermittelt hat (Reviewprotokoll #37, Abschnitt 9.1, und Auftrag zu #38). Der Bezug auf Kapitel 5 beruht auf `CLAUDE.md` und dem Coding-Standard.

## 2. R34-07 – Vollständigkeit des Testkonzepts

**Ursprünglicher Befund:** „Es gibt kein eigenes Testkonzept-Dokument; das Vorgehen steht in testfaelle.md, Abschnitt 1, und in CLAUDE.md.“ Die Vollständigkeit war spätestens mit #38 abschließend zu prüfen.

**Prüfung der geforderten Inhalte** (vorher bezeichnet den Stand vor #38, nachher das neue [Testkonzept](testkonzept.md)):

| Inhalt | Vorher | Nachher (Abschnitt im Testkonzept) |
|---|---|---|
| Testziele | nur implizit (NFR, CLAUDE.md) | 1 |
| Testgegenstände, Umfang | verstreut | 2 |
| Teststufen | testfaelle.md 1 (je Issue) | 3 |
| Teststrategie | CLAUDE.md | 4 |
| Umgebung, Werkzeuge | testfaelle.md 1 (Stand 05.12.), Reviewprotokolle | 5 |
| Testdaten, Datenbankisolation | testfaelle.md 1, tests/README | 6 |
| Ableitung aus Anforderungen und AK; Äquivalenzklassen; Grenzwerte | testfaelle.md 1 (kurz) | 7 |
| Kombinationsstrategien | fehlte | 7: nur gezielt, ausdrücklich ohne systematisches Verfahren |
| Blackbox und Whitebox; C0 und C1 | testfaelle.md 1, QS-05 | 4, 7 |
| Exploratives Testen | fehlte | 7 und 13: nicht durchgeführt (ehrlich gekennzeichnet) |
| Testorakel; erwartete und tatsächliche Ergebnisse | testfaelle.md 1, CLAUDE.md | 8 |
| Eintritts- und Austrittskriterien | fehlten | 9 (nachträglich festgehalten, entsprechen der Praxis) |
| Befundbehandlung | Reviewprotokolle (implizit) | 10 |
| Verantwortlichkeiten | CLAUDE.md, ki-nutzung.md | 10 |
| GitHub Actions | ci.yml | 11 |
| Menschliche Prüfungen | akzeptanztests.md, Anleitung | 11 |
| Rückverfolgbarkeit | traceability.md | 12 |
| Grenzen | verstreut | 14 und Testbericht 9 |
| Geplant gegenüber durchgeführt | fehlte | 13 |

**Ergebnis:** R34-07 ist **erledigt** (KI-Bewertung). Es bleiben bewusst benannte Einschränkungen:
- Das Konzept ist **nachträglich** erstellt; die Eintritts- und Austrittskriterien waren vorher nicht ausdrücklich festgelegt.
- Kontrollflussgraphen, Bedingungs-, MC/DC- und Pfadüberdeckung, exploratives Testen und paarweises Kombinieren wurden **nicht** angewendet und sind so gekennzeichnet.

## 3. R37-04 – Grenzen der Testabdeckung

Ursprünglich: Templates, `schema.sql` und SQL-Texte erfasst Coverage.py nicht; das war im Testbericht als Grenze zu nennen. Erledigt im [Testbericht](testbericht.md), Abschnitt 9, Punkte 1 bis 8: Fehlerfreiheit, ausgeführter gegenüber geprüftem Code, C0, C1, fehlende Bedingungs- und Pfadüberdeckung, Templates und SQL, Grenzen der automatisierten und der menschlichen Prüfung. **Erledigt.**

## 4. Konsistenz, Querverweise und Kriterien von #38

**Zahlenprüfung (Claude Code):**

| Prüfung | Ergebnis |
|---|---|
| 110 + 251 = 361 pytest-Ausführungen | stimmt mit Reviewprotokoll #37 und `--collect-only` aus #37 überein |
| 88 + 5 = 93 Browserprüfschritte; je AT 8, 8, 10, 13, 13, 8, 10, 18 | stimmt mit akzeptanztests.md überein (Summe 88) |
| Modulwerte ergeben 485 Anweisungen und 66 Zweige | Summe nachgerechnet |
| 21 AK = 2 + 7 + 2 + 7 + 3 | stimmt mit 04-1 überein |
| 19 von 21 AK menschlich (ohne AK-04.4 und AK-05.3; AK-04.3 und AK-04.5 nur Oberfläche) | stimmt mit Reviewprotokoll #36, Abschnitt 1a, überein |
| Testfall-IDs in Testbericht 6.1 bis 6.3 | Stichprobe von 19 IDs gegen testfaelle.md, Bezug passend |
| Keine irreführende Summe | pytest, Browserschritte und CI-Prüffälle getrennt ausgewiesen |

**Querverweise:** Ein Skript hat alle relativen Markdown-Verweise in den drei neuen und fünf geänderten Dateien geprüft, nämlich Zielpfade und Überschriftenanker: **411 Verweise, 0 Fehler**.

**Kriterien von #38 (aus dem Arbeitsauftrag, R38-02):**

| Nr. | Kriterium | Nachweis | Urteil (KI) |
|---|---|---|---|
| K1 | Testkonzept vollständig mit allen geforderten Inhalten; geplant und durchgeführt unterschieden | Abschnitt 2; Testkonzept 13 | erfüllt |
| K2 | R34-07 bearbeitet | Abschnitt 2 | erledigt |
| K3 | Testbericht mit der Struktur 4.1 bis 4.11 | Testbericht, Abschnitte 1 bis 11 | erfüllt |
| K4 | Nur dokumentierte Versionen, Umgebungen und Messdaten | Testbericht 3 bis 5 mit Quellen | erfüllt |
| K5 | Bewertung REQ-01 bis REQ-05, 21 AK, NFR-01 bis NFR-06 mit Verfahren, Nachweis, Ergebnis, Status und Verweis | Testbericht 6 | erfüllt |
| K6 | Statische QS mit Trennung von menschlicher und KI-Prüfung | Testbericht 7 | erfüllt |
| K7 | Menschliche Akzeptanzprüfung ohne erfundene Prüfungen | Testbericht 8 | erfüllt |
| K8 | R37-04 bearbeitet | Abschnitt 3 | erledigt |
| K9 | Befundtabelle: behoben, akzeptiert, offen | Testbericht 10 | erfüllt |
| K10 | Sachliches Urteil; technische Freigabe getrennt von Abgabe | Testbericht 11 | erfüllt |
| K11 | Vorlesungsbezug mit Quellentransparenz | Testbericht „Quellen“, Testkonzept „Quellen“ | erfüllt |
| K12 | CI-Status geprüft, sofern zugänglich | nicht zugänglich (R38-01) | offen |

## 5. Checkliste (KI-Review) mit Spalte für die menschliche Prüfung

| Punkt | Ergebnis KI-Review (Claude Code) | Menschliche Prüfung |
|---|---|---|
| Keine erfundenen Ergebnisse | Alle Werte mit Quelle; Werte ohne Dokumentation als „nicht dokumentiert“ gekennzeichnet | ausstehend |
| Keine vorgetäuschten Prüfungen | Menschliches Quellcode-Review, echte Geräte und Screenreader ausdrücklich als nicht durchgeführt | ausstehend |
| Keine Fehlerfreiheitsbehauptung | Testbericht 9 und 11 | ausstehend |
| Keine doppelte Dokumentation | Testbericht verweist für Einzelheiten auf die Originalprotokolle; das Testkonzept ersetzt keine Testfalltabellen | ausstehend |
| Quellentransparenz | Folien: von ChatGPT eingesehen, von Claude Code nicht | ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Maßnahme | Status |
|---|---|---|---|---|---|
| R38-01 | Hinweis | GitHub Actions | Den Status der CI-Läufe (#37 und NFR-05-Schritt) kann Claude Code nicht einsehen | Bestätigung durch den Projektverantwortlichen; im Testbericht 4 und 11 benannt | offen |
| R38-02 | Hinweis | Issue #38 | Der Originaltext von Issue #38 war nicht abrufbar | Kriterien aus dem Auftrag abgeleitet (Abschnitt 4); bitte bestätigen | offen |
| R38-03 | Niedrig | [testfaelle.md](testfaelle.md), Abschnitt 6 | Mehrere Punkte unter „Offene Nachweise“ geben einen älteren Stand wieder (z. B. „Offen ist die menschliche Ausführung von AT-05“) | Historische Punkte nicht umgeschrieben; am Anfang von Abschnitt 6 ein Hinweis auf den Testbericht als aktuellen Stand ergänzt | behoben |
| R38-04 | Hinweis | [reviewprotokoll-25-31.md](reviewprotokoll-25-31.md) | S-21 („Keine Basisausnahme“, „offen (#29/#30)“) und D-08 („AK-04.4 nur auf Repository-Ebene“, „offen (#29)“) tragen noch den alten Status. D-08 ist sachlich durch TC-93 und TC-94 (#29) überholt. S-21 wurde nicht erneut bewertet; `fehler.py` hat weiterhin keine gemeinsame Basisausnahme, ohne bekannte fachliche Auswirkung | Abschlusskorrektur (Abschnitt 8): D-08 erledigt (TC-93, TC-94); S-21 als Designentscheidung akzeptiert. Nachtrag im ursprünglichen Protokoll, Abschnitt 6; historische Status erhalten | erledigt |
| R38-05 | Hinweis | Testkonzept | Nachträglich erstellt; die Eintritts- und Austrittskriterien sind rückblickend festgehalten | Transparent gekennzeichnet (Testkonzept, Abschnitt 9) | dokumentiert |

**Nachtrag 16.12.2026 (#45) zu R38-02:** Originaltext von Issue #38 über die öffentliche GitHub-API gelesen (Claude Code, 16.12.2026): „Testfälle, Ergebnisse, Testabdeckung und gefundene Fehler dokumentieren“. Issue #38 und PR #81 haben keine Kommentare oder Reviews. Die Kriterien K3, K5 und K9 (Abschnitt 4) decken den Text ab: Testergebnisse ([Testbericht](testbericht.md), Abschnitt 4), Testabdeckung (Abschnitt 5), Fehler und Befunde (Abschnitt 10), Testfälle in [testfaelle.md](testfaelle.md). Status R38-02: **behoben**. Die Tabelle oben bleibt unverändert.

## 7. Offene Punkte

1. CI-Status bestätigen (R38-01) und Originaltext von #38 bestätigen (R38-02); weiterhin R37-01.
2. ~~Entscheidung zu S-21 (R38-04) und zu R26-05.~~ S-21 akzeptiert, D-08 erledigt; R26-05: keine Sicherheitslücke, Darstellung für #44 vorgemerkt (Abschnitt 8).
3. Menschliche Prüfung von Testkonzept, Testbericht und diesem Protokoll; ein menschliches Quellcode-Review fand bisher nicht statt.
4. MoSCoW-Validierung mit #40, Release mit #39.


## 8. Abschlusskorrekturen (10.12.2026)

| ID | Schwere | Ort | Befund | Bewertung / Maßnahme | Status |
|---|---|---|---|---|---|
| R38-06 | Hinweis | [reviewprotokoll-26.md](reviewprotokoll-26.md), R26-05 | Abgelaufenes CSRF-Token: englische Standardseite „400 Bad Request“ | **Sicherheit:** kein Befund; die Anfrage wird ohne Zustandsänderung abgelehnt (TC-54, zentrales `CSRFProtect`). **Darstellung:** verbesserungsfähig, keine eigene 400-Seite. Nachtrag im Reviewprotokoll #26 | Darstellung für #44 vorgemerkt |
| R38-07 | Niedrig | [testbericht.md](testbericht.md) | Präzisierungen nötig: Seit `46d2ec4` sind Browser-Skripte und NFR-05-Prüfmechanik ergänzt worden; die Messbedingungen von NFR-01 (Datenbestand, Messart, Stand) fehlten teilweise; die Zuordnung der Ergebnisse zu Softwareständen war ungenau | Abschnitt 1 präzisiert; Abschnitt 4 trennt die drei Prüfarten ausdrücklich und nennt den Stand je Messung; NFR-01 in 6.3 mit Datenbestand, Messart und Stand je Messung; Befundtabelle in 10 um D-08, S-21 und R26-05 aktualisiert | behoben |

**Konsistenzprüfung des Testberichts (Claude Code):**
- **pytest-Tests, Browserprüfschritte und CI-Prüffälle:** getrennt ausgewiesen, keine Summe.
- **Stände:**
  - pytest und Überdeckung: `1698681`;
  - Browserläufe: Anwendungscode `46d2ec4`;
  - CI-Prüffälle: `testabdeckung-37` (`4533ca9`);
  - menschliche Prüfung: `4ac7169`.

  Der Anwendungscode ist in allen Ständen identisch.
- **Menschliche Prüfung:** Kein nicht durchgeführter menschlicher Schritt ist als bestanden markiert (6.1 bis 6.3 und 8 gegen [akzeptanztests.md](akzeptanztests.md) und Reviewprotokoll #36, Abschnitt 1a, geprüft).
- **Erledigte Befunde:** R34-07 und R37-04 bleiben erledigt.
- **Offene Befunde:** R38-01 und R38-02 bleiben bis zur persönlichen Bestätigung offen.
- **Verweise:** Die betroffenen Verweise in den sechs geänderten Dateien sind erneut automatisch geprüft: 311 Verweise einschließlich Überschriftenanker, 0 Fehler. Die Spaltenzahl aller Tabellen ist einheitlich.

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #38. Keine Tests erneut ausgeführt; alle Zahlen stammen aus den verlinkten Protokollen. Eine menschliche Prüfung hat nicht stattgefunden. Nachtrag vom 16.12.2026 (#45) mit Claude Code (Opus 5.5): Abgleich mit dem über die öffentliche GitHub-API gelesenen Issue-Text.
