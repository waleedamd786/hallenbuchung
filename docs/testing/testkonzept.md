# Testkonzept – HallenBuchung

**Stand:** 10.12.2026 (Issue #38, Befund R34-07). Dieses Dokument fasst das Testvorgehen zusammen, das bisher über [testfaelle.md](testfaelle.md) (Abschnitte 1 und 2), `CLAUDE.md`, [QS-05](../architecture/qualitaetsszenarien.md#qs-05--testbarkeit) und die Reviewprotokolle verteilt war. Es ist nachträglich erstellt. Jede Festlegung ist als **geplant** (vorgesehen) oder **durchgeführt** (tatsächlich angewendet, mit Nachweis) gekennzeichnet. Die Ergebnisse stehen im [Testbericht](testbericht.md), die einzelnen Testfälle in [testfaelle.md](testfaelle.md).

## 1. Testziele

1. Nachweisen, dass die Must-Anforderungen REQ-01 bis REQ-05 mit ihren 21 Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)) erfüllt sind. Dazu kommen die freigegebenen Erweiterungen #71 (reale Hallen), #73 (Postleitzahlsuche, REQ-02.3 bis REQ-02.5) und #75 (Webdesign).
2. Die nichtfunktionalen Anforderungen NFR-01 bis NFR-06 ([05-nfr](../requirements/05-nfr.md)) und die Qualitätsszenarien QS-01 bis QS-06 messbar prüfen.
3. Fehler früh finden: Tests entstehen mit jedem Feature-Issue, Regressionstests laufen bei jeder Änderung.
4. Nachvollziehbarkeit herstellen: Jeder Testfall hat eine ID, einen Anforderungsbezug, ein Orakel, ein tatsächliches Ergebnis und ein Urteil.

## 2. Testgegenstände und Testumfang

| Im Umfang | Außerhalb des Umfangs |
|---|---|
| Paket `hallenbuchung` unter `src/`: App-Factory, Routen, Services, Repository-Schnittstellen, SQLite-Repositorys, Modelle, Fehlerklassen | Won't-Anforderungen REQ-06 bis REQ-08 (Registrierung, Hallenverwaltung, Zahlung/E-Mail/Karte): keine Implementierung, kein Test |
| Jinja-Templates, `schema.sql` und Startdaten (über Integrations- und Akzeptanztests) | Last- und Dauertests, Penetrationstests, Betrieb im Internet |
| Oberfläche im Browser (Akzeptanztests AT-01 bis AT-08, Altbestand) | Vollständige Barrierefreiheitsprüfung, andere Browser als Chrome |
| Werkzeuge der QS selbst, soweit sie Nachweise erzeugen (`tests/akzeptanz/`, `tests/qualitaet/pruefe_nfr05.py`) | Should- und Could-Anforderungen: Laut [04-1](../requirements/04-1-epics-user-stories.md), Abschnitt 4, sind keine festgelegt; die MoSCoW-Validierung folgt mit #40. Nachtrag 13.12.2026 (R40-06): REQ-02.3 bis REQ-02.5 sind jetzt Could; ihre Tests bleiben im Umfang |

## 3. Teststufen

| Stufe | Gegenstand | Werkzeug | Status |
|---|---|---|---|
| Statische QS | Code, Diffs und Dokumentation gegen [Coding-Standard](../coding-standard.md) und [Review-Checkliste](review-checkliste.md) A–J | Ruff (Projektkonfiguration, zusätzlich erweiterte Regelsätze), KI-unterstütztes Review | durchgeführt je Issue (Reviewprotokolle #25/#31 bis #37) |
| Unit-Tests | Services und Fachlogik isoliert, mit Testattrappen der Repository-Schnittstellen ([QS-05](../architecture/qualitaetsszenarien.md#qs-05--testbarkeit)) | pytest | durchgeführt: 110 Ausführungen in `tests/unit/` |
| Integrationstests | Zusammenspiel von Routen, Services, Repositorys und echter temporärer SQLite-Datenbank über den Flask-Testclient, auch nebenläufig | pytest, Flask-Testclient, SQLite | durchgeführt: 251 Ausführungen in `tests/integration/` |
| System- und Akzeptanztests | Abläufe aus Sicht der Nutzer nach den Akzeptanzkriterien im Browser | Headless Chrome über das DevTools-Protokoll ([`tests/akzeptanz/`](../../tests/akzeptanz/README.md)); menschliche Ausführung nach der [Anleitung](anleitung-menschliche-akzeptanztests.md) | durchgeführt: automatisiert 93/93 Prüfschritte; menschlich am 10.12.2026 (Abschnitt 11) |
| Regressionstests | Alle automatisierten Tests nach jeder Änderung | pytest lokal und in GitHub Actions | durchgeführt bei jedem Issue und Push |

## 4. Teststrategie

- **Anforderungsbasiert und risikoorientiert:** Der Schwerpunkt liegt auf der Buchungslogik (REQ-04, REQ-05, NFR-04, NFR-05). Dort entstehen Doppelbuchungen, fremde Zugriffe und Datumsfehler. Diese Teile haben Unit-, Integrations- und Nebenläufigkeitstests.
- **Testpyramide:** Viele schnelle Unit-Tests für Regeln, Integrationstests für Datenbank, Web und Sicherheit, wenige Ende-zu-Ende-Abläufe im Browser.
- **Kombination der Verfahren:** Blackbox-Verfahren leiten die Fälle aus der Spezifikation ab. Whitebox-Messungen (C0/C1) zeigen ungetesteten Code. Akzeptanztests prüfen den Ablauf als Ganzes. Das folgt Folie 51 von `06-2-blackbox-whitebox.pdf` (Abschnitt 14).
- **Keine Sollwerte aus dem Ist:** Erwartete Ergebnisse stammen nie aus dem beobachteten Verhalten (`CLAUDE.md`, [testfaelle.md](testfaelle.md), Abschnitt 1).
- **Anforderungen werden nicht abgeschwächt, wenn Tests scheitern** (`CLAUDE.md`).

## 5. Testumgebung und Werkzeuge

| Bestandteil | Version / Einstellung | Quelle |
|---|---|---|
| Lokales System | Windows 10 Home 10.0.19045 | [Reviewprotokoll #37](reviewprotokoll-37.md), Abschnitt 1 |
| Python | 3.12.10 in der Projekt-`.venv`; in GitHub Actions 3.12 (`actions/setup-python`) | `ci.yml`, Reviewprotokoll #37 |
| pytest / pytest-cov / Coverage.py | 9.2.0 / 7.1.0 / 7.18.0, fest in `requirements-dev.txt` | Reviewprotokoll #37 |
| Ruff | 0.17.6; Projektkonfiguration in `pyproject.toml` (79/72 Zeichen, E501, W505) | Reviewprotokoll #37 |
| SQLite | 3.49.1 (lokal); je Test eine eigene temporäre Datenbank | [testfaelle.md](testfaelle.md), Abschnitt 1 |
| Browser | Headless Chrome 158.0.8127.108 (automatisierte Läufe zu #36); Chrome (Version nicht dokumentiert) bei der menschlichen Prüfung | [akzeptanztests.md](akzeptanztests.md) |
| CI | GitHub Actions, `ubuntu-latest`: Ruff, vollständiger pytest-Lauf mit Zweigüberdeckung, getrennte NFR-05-Prüfung | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) |

## 6. Testdaten und Datenbankisolation

- **Startdaten:** `schema.sql` mit fünf Zeitfenstern 17–22 Uhr, 30 realen Hallen und den fiktiven Konten demo1/demo2 (nur Passwort-Hashes).
- **Isolation:** Jeder Integrationstest legt eine eigene temporäre SQLite-Datenbank unter `tmp_path` an. Die Browserläufe verwenden je Lauf eine neue Datenbank und ein eigenes Chrome-Profil im temporären Arbeitsordner, auf Ports ab 5057, also nie die Datenbank unter `instance/` oder Port 5000. Die menschlichen Tests nutzen eine eigene Datenbank im Temp-Ordner (Anleitung, Abschnitt 0).
- **Feste Datumsangabe:** Datumsabhängige Tests setzen das Anwendungsdatum fest (10.12.2026 über `heute` bzw. die Konfiguration `HEUTE`) und hängen nicht von der Systemuhr ab.
- **Abweichende Startdaten (NFR-06):** Testdatenbanken mit vier Zeitfenstern à 90 Minuten (TC-44, TC-84, TC-95, TC-124).
- **Keine echten Zugangsdaten:** Testdaten werden nicht committet; Datenbanken und Coverage-Dateien sind in `.gitignore`.

## 7. Testfallableitung

| Verfahren | Vorgehen | Beispiele | Status |
|---|---|---|---|
| Aus Anforderungen und Akzeptanzkriterien | Jedes AK erhält mindestens einen Testfall und einen Akzeptanzschritt. Die Zuordnung steht in [testfaelle.md](testfaelle.md) und im [Reviewprotokoll #36](reviewprotokoll-36.md), Abschnitt 1a | AK-04.1 → TC-01, TC-22, AT-04/4 | durchgeführt |
| Äquivalenzklassen (Blackbox) | Gültige und ungültige Klassen aus der Spezifikation; pro negativem Fall genau eine ungültige Klasse, meist parametrisiert | PLZ: gültig 5 Ziffern; ungültig Buchstabe, Sonderzeichen, Vollbreitenziffern (TC-148); Passwort falsch, leer oder fremd (TC-37, TC-46) | durchgeführt |
| Grenzwertanalyse (Blackbox) | Werte an und neben den Grenzen | Zeitfensternummer 0/1/4 bzw. 5 (TC-03, TC-04); gestern, heute, morgen (TC-99, TC-100); PLZ mit 4 und 6 Ziffern (TC-148); ungültige Kalenderdaten (TC-27) | durchgeführt |
| Kombinationsstrategien | Gezielte Kombinationen, wo die Spezifikation sie fordert, ohne formales Verfahren wie paarweises Testen | Stadt- und PLZ-Filter (AK-02.6: TC-152, TC-155, TC-166, TC-167); Halle, Datum und Zeitfenster variieren einzeln (TC-08) | durchgeführt (gezielt); **kein** systematisches Kombinationsverfahren |
| Whitebox: C0 und C1 | Anweisungs- und Zweigüberdeckung mit Coverage.py; fehlende Zweige werden gezielt nachgetestet | TC-25 (Fehlerzweig); TC-31/TC-33 (bedingte Ausdrücke, die Coverage.py nicht als Zweige zählt) | durchgeführt: 485/485 und 66/66 |
| Whitebox: Bedingungs-, MC/DC- und Pfadüberdeckung | – | – | **nicht durchgeführt**, nicht gefordert (Grenze, Abschnitt 14) |
| Kontrollflussgraphen | – | – | nicht als eigenes Artefakt erstellt; die Zweigmessung ersetzt die manuelle Auswertung |
| Nebenläufigkeit | Gleichzeitige Anfragen mit `threading.Barrier`, je 30 Wiederholungen | TC-23, TC-93, TC-94, TC-122 | durchgeführt |
| Exploratives Testen | – | – | **nicht als eigenes Verfahren durchgeführt oder dokumentiert**; die menschlichen Prüfungen folgten der Anleitung |
| Wirksamkeitsproben (Mutationen) | Gezielte Eingriffe in den Code prüfen, ob die Tests sie erkennen | M- und U-Proben (#73, #75, #34), I-Proben (#35, bewusst begrenzt) | durchgeführt (Stichproben) |

## 8. Testorakel, erwartete und tatsächliche Ergebnisse

- **Orakel:** Akzeptanzkriterien, Use Cases, Detailentwurf §2/§4/§5, ADR-02/ADR-03, Entscheidungen des Projektverantwortlichen sowie Startdaten, z. B. Trefferlisten per SQL in den Browserläufen.
- **Dokumentation je Testfall** in [testfaelle.md](testfaelle.md): ID, Bezug (REQ/AK/NFR/UC), Eingabe und Vorbedingung, erwartetes Ergebnis, tatsächliches Ergebnis, Urteil. Akzeptanztests: Schritt, Aktion, erwartetes und tatsächliches Ergebnis, Urteil ([akzeptanztests.md](akzeptanztests.md)).
- **ID-Vergabe:** fortlaufend und ohne Doppelung ([testfaelle.md](testfaelle.md), Abschnitt 2). TC-11 bis TC-19 bleiben frei.

## 9. Eintritts- und Austrittskriterien

Die Kriterien sind nachträglich festgehalten. Sie entsprechen dem Vorgehen, das seit #25 tatsächlich angewendet wird.

| | Kriterium |
|---|---|
| **Eintritt** (je Feature-Issue) | Anforderung und AK freigegeben; Entwurf vorhanden; eigener Branch, nicht `main`; Testdaten isoliert; Ruff mit Projektkonfiguration ohne Meldungen |
| **Austritt** (je Feature-Issue) | Alle Tests bestanden; neue Fachlogik vollständig zweigüberdeckt; NFR-05 mindestens 80 % im BuchungService allein aus Unit-Tests; Ruff ohne Meldungen; Reviewprotokoll mit Befunden; Traceability und Testfälle aktualisiert; GitHub Actions erfolgreich; Freigabe durch den Projektverantwortlichen |
| **Austritt** (Teststufen #34 bis #38) | Wie oben; dazu automatisierte Akzeptanzläufe ohne Abweichung, menschliche Akzeptanzprüfung dokumentiert und Testbericht erstellt |

## 10. Befundbehandlung und Verantwortlichkeiten

- **Befunde:** Jedes Reviewprotokoll vergibt eigene IDs (S-, D-, R<Issue>-…) mit Schweregrad (Hoch, Mittel, Niedrig, Hinweis), Ort, Bewertung, Maßnahme und Status (behoben, akzeptiert mit Begründung, offen, vorgemerkt). Abweichungen in Tests werden nicht durch Anpassen des Orakels „gelöst“. Bei einer Abweichung im Akzeptanztest gilt: Bildschirmfoto, Schritt und erwartetes bzw. beobachtetes Ergebnis notieren und als Befund erfassen (Anleitung, Abschnitt 6).
- **Verantwortlichkeiten:**
  - **Projektverantwortlicher (waleedamd786):** Freigabe von Plänen, Entscheidungen zu Befunden, menschliche Akzeptanzprüfung, Freigabe von Merges und Releases.
  - **Claude Code (KI):** Implementierung und Tests nach Auftrag, KI-unterstütztes Review, Werkzeugläufe, automatisierte Browserläufe, Dokumentation.
  - **ChatGPT (KI):** einzelne Reviews und Entwürfe ([KI-Nutzung](../ki-nutzung.md)), Bestätigung von Bildschirmfotos, Einsicht der Vorlesungsfolien zu Kapitel 6.

## 11. Automatisierte und menschliche Prüfungen

- **GitHub Actions** ([`ci.yml`](../../.github/workflows/ci.yml)) bei jedem Push und Pull Request:
  1. `ruff check .`
  2. `pytest --cov=hallenbuchung --cov-branch`
  3. Seit #37 eine getrennte NFR-05-Prüfung: Unit-Test-Messung des BuchungService und [`pruefe_nfr05.py`](../../tests/qualitaet/pruefe_nfr05.py), das allein die Zweigüberdeckung bewertet und unter 80 % oder bei ungültigen Messdaten scheitert.
- **Menschliche Prüfungen:** Am 10.12.2026 hat der Projektverantwortliche die browserbezogenen Akzeptanzprüfungen persönlich ausgeführt ([akzeptanztests.md](akzeptanztests.md), Abschnitt „Menschliche Akzeptanzprüfung“). **Nicht menschlich geprüft wurden:**
  - Quellcode-Review;
  - echte Geräte und Screenreader;
  - Tastatur-, Graustufen- und Zoomprüfung;
  - technische Sonderprüfungen.

  Die Reviewprotokolle führen dafür jeweils die Spalte „Menschliche Prüfung: ausstehend“.

## 12. Rückverfolgbarkeit

Anforderung → Akzeptanzkriterium → Testfall (TC) und Akzeptanzschritt (AT) → Ergebnis. Die Zuordnung steht in der [Traceability-Matrix](../traceability.md), je AK im [Reviewprotokoll #36](reviewprotokoll-36.md), Abschnitt 1a, und je Testfall in der Spalte „Bezug“ von [testfaelle.md](testfaelle.md).

## 13. Planung und tatsächliche Durchführung im Überblick

| Verfahren | Status |
|---|---|
| Statische QS, Ruff, Unit-, Integrations- und Akzeptanztests, Regression, C0/C1, Nebenläufigkeit, CI | durchgeführt |
| Mutationsproben | durchgeführt als Stichproben (#34, #35, #73, #75); in #35 auf Anweisung teilweise abgebrochen |
| Menschliche Akzeptanzprüfung | durchgeführt für die browserbezogenen Schritte; Sonderprüfungen nicht |
| Menschliches Quellcode-Review | nicht durchgeführt |
| Bedingungs-, MC/DC- und Pfadüberdeckung; Kontrollflussgraphen; exploratives Testen; paarweises Kombinieren | nicht durchgeführt |
| Last-, Sicherheits- (Penetration) und Barrierefreiheitstests | nicht durchgeführt (außerhalb des Umfangs) |

## 14. Grenzen der Teststrategie

- **Überdeckung:** Gemessen werden C0 und C1. Stärkere Maße aus den Folien 40–49 (Bedingungen, MC/DC, Pfade) sind nicht gemessen. Templates und SQL erfasst Coverage.py nicht direkt. Einzelheiten stehen im [Testbericht](testbericht.md), Abschnitt 9.
- **Nebenläufigkeit:** Die Tests prüfen je 30 Wiederholungen mit zwei Anfragen. Ein formaler Beweis für beliebige Last ist das nicht.
- **Akzeptanz:** Geprüft wurde nur Chrome auf Windows; echte Geräte und Hilfstechnik wurden nicht geprüft.
- **Unabhängigkeit:** Tests und Reviews entstanden überwiegend KI-unterstützt. Eine unabhängige menschliche Codeprüfung fehlt.

## Quellen

- Kai Petersen, Hochschule Flensburg, *Qualitätssicherung II – Blackbox- und Whitebox-Test*, 11.11.2026 (`06-2-blackbox-whitebox.pdf`):
  - Folien 5–15: spezifikationsbasierte Ableitung, Äquivalenzklassen, Grenzwerte;
  - Folien 29–33: Kontrollflussgraphen;
  - Folien 35–38: C0 und C1;
  - Folien 40–49: Bedingungs- und Pfadüberdeckung;
  - Folie 50: Hierarchie, C1 als praktisches Mindestkriterium;
  - Folie 51: Zusammenspiel von Blackbox-, Whitebox- und explorativen Tests.

  **Eingesehen hat die Originalfolien ChatGPT, nicht Claude Code.** Die Zuordnung beruht auf den Angaben des Projektverantwortlichen vom 10.12.2026.
- `CLAUDE.md` (Abschnitt „Qualitätssicherung“), [Qualitätsszenarien](../architecture/qualitaetsszenarien.md), [05-nfr](../requirements/05-nfr.md), [Review-Checkliste](review-checkliste.md).

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #38. Grundlage sind die vorhandenen Projektdokumente; Claude Code hat keine Vorlesungsfolien selbst gelesen. Eine menschliche Prüfung steht aus.
