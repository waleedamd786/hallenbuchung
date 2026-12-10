# Reviewprotokoll – Akzeptanztests abschließend durchführen und dokumentieren (Issue #36)

> **Prüfarten, klar getrennt:**
> - **Automatisierte Akzeptanzläufe (KI):** Claude Code (Opus) hat am 10.12.2026 AT-01 bis AT-08 und den Lauf mit Altbestand in Headless Chrome ausgeführt, jeweils mit eigener, neuer Datenbank. Das sind keine menschlichen Akzeptanztests.
> - **KI-unterstütztes Review:** Abgleich der Akzeptanztestdokumentation mit Anforderungen, Akzeptanzkriterien und Use Cases; Review der übernommenen Browser-Skripte und der neuen Anleitung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweitert), ein vollständiger pytest-Lauf mit Anweisungs- und Zweigüberdeckung.
> - **Menschliche Akzeptanzprüfung (Projektverantwortlicher, 10.12.2026):** Alle browserbezogenen Schritte von AT-01 bis AT-08 und der Altbestand wurden persönlich im Browser (Chrome) nach der [Anleitung](anleitung-menschliche-akzeptanztests.md) ausgeführt; ein Teil ist mit Bildschirmfotos belegt, der Rest wurde nachträglich ohne Einzelbericht als erfolgreich bestätigt. Alle bestanden, keine Abweichung. Claude Code hat die Angaben nur übertragen. Einzelheiten: [akzeptanztests.md](akzeptanztests.md), Abschnitt „Menschliche Akzeptanzprüfung“.
> - **Noch ausstehend:** die technischen Sonderprüfungen und Geräteprüfungen, die nicht menschlich geprüft sind (Abschnitt 1a, Nachweislücke 1), ein menschliches Quellcode-Review und die menschliche Prüfung dieses Protokolls. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Akzeptanztests AT-01 bis AT-08 ([akzeptanztests.md](akzeptanztests.md)) auf Branch `akzeptanztests-36` (Basis `46d2ec4`, Merge von #35) |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #36 vom 10.12.2026 |
| Issue-Text | Zunächst nicht abrufbar (privates Repository, kein `gh`). Am 10.12.2026 hat der Projektverantwortliche den Originaltext per GitHub-Screenshot bestätigt: „Akzeptanzkriterien aller Must-Anforderungen überprüfen“. Abgleich in Abschnitt 1a (R36-05) |
| Grundlage | REQ-01 bis REQ-05 mit AK-01.1 bis AK-05.3 ([04-1](../requirements/04-1-epics-user-stories.md)), UC-01 bis UC-09 ([04-2](../requirements/04-2-use-cases.md)), NFR-01 bis NFR-06 ([05](../requirements/05-nfr.md)), nachträgliche Erweiterungen #71, #73, #75 einschließlich R75-09 und R75-11 |
| Neu | `tests/akzeptanz/` (Browser-Skripte und README), [anleitung-menschliche-akzeptanztests.md](anleitung-menschliche-akzeptanztests.md), dieses Protokoll |
| Unverändert | gesamter Anwendungscode, alle Unit- und Integrationstests, Konfiguration, Abhängigkeiten |
| Abgrenzung | Kein Vorgriff auf #37 (Gesamtüberdeckung), #38 (Testbericht, Testkonzept R34-07) und #39 (Release) |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Abdeckung der Anforderungen und Akzeptanzkriterien

| Anforderung | Akzeptanzkriterien | Akzeptanztest (Schritte) | Bewertung |
|---|---|---|---|
| REQ-01 Anmeldung | AK-01.1, AK-01.2 | AT-01 (1–8); Abmelden als Ergänzung | vollständig |
| REQ-02 Hallenübersicht, Stadtfilter | AK-02.1, AK-02.2 | AT-02 (1–8), AT-06 (2–4), AT-08 (2–3) | vollständig |
| REQ-02.3 bis REQ-02.5 Postleitzahlsuche (#73) | AK-02.3 bis AK-02.7 | AT-07 (2–7); AK-02.4 und AK-02.6 sind in AT-07 nur als Bereich „AK-02.3 bis AK-02.7“ genannt | vollständig |
| REQ-03 Zeitfenster | AK-03.1, AK-03.2 | AT-03 (1–10), AT-06, AT-07 (8) | vollständig |
| REQ-04 Buchen | AK-04.1 bis AK-04.3 | AT-04 (1–10) | vollständig |
| REQ-04 Gleichzeitigkeit | AK-04.4, NFR-04 | im Browser nicht verlässlich nachstellbar; AT-04 Schritt 7 prüft die Näherung, der Nachweis liegt bei TC-93 und TC-94 | begründet automatisiert |
| REQ-04.4 vergangene Tage | AK-04.5 bis AK-04.7 | AT-04 (11–13) | vollständig |
| REQ-05 eigene Buchungen | AK-05.1 bis AK-05.3 | AT-05 (1–12 mit 6a/6b) | vollständig |
| Reale Hallen (#71) | Entscheidung des Projektverantwortlichen | AT-06 (1–8) | vollständig |
| Webdesign (#75) | Gestaltungskonzept, R30-12, R30-13 | AT-08 (1–18) | vollständig |
| Ehemalige Demo-Hallen (R75-09, R75-11) | Entscheidungen vom 09.12.2026 | Lauf mit Altbestand (5 Prüfungen), AT-06/1, AT-08/18 | vollständig |
| NFR-01, NFR-02 | Antwortzeit, ≤ 3 Klicks | AT-03 (Messung), AT-04 Schritt 4, AT-08 Schritt 10 | vollständig |

Kein Akzeptanzkriterium ist ohne Akzeptanztest oder begründeten automatisierten Nachweis. Neue Akzeptanztests wurden nicht angelegt.

## 1a. Abgleich mit der ursprünglichen Aufgabenstellung von Issue #36

Originaltext laut GitHub-Screenshot, bestätigt vom Projektverantwortlichen am 10.12.2026: „Akzeptanzkriterien aller Must-Anforderungen überprüfen“.

**Priorisierung:** Laut [04-1](../requirements/04-1-epics-user-stories.md), Abschnitt 4, sind REQ-01 bis REQ-05 **Must**; ihre Unteranforderungen (REQ-01.1 bis REQ-05.3, einschließlich REQ-02.3 bis REQ-02.5 aus #73 und REQ-04.4) übernehmen die Priorität. Should- und Could-Anforderungen gibt es nicht; REQ-06 bis REQ-08 sind Won't und werden nicht geprüft. Für NFR-01 bis NFR-06 legt [05](../requirements/05-nfr.md), Abschnitt 5, **keine** MoSCoW-Priorität fest; sie werden als Qualitätsanforderungen des MVP mit ihrem Nachweis aufgeführt, ohne sie einer Priorität zuzuordnen.

**Legende:** „autom. AT“ = automatisierter Browserlauf von Claude Code am 10.12.2026 (bestanden); „TC“ = Unit- bzw. Integrationstests (alle bestanden im Lauf mit 361 Tests); „Menschlich“ = eigene Ausführung durch den Projektverantwortlichen am 10.12.2026 nach der [Anleitung](anleitung-menschliche-akzeptanztests.md); „bestanden“ nur für Prüfungen, die der Projektverantwortliche ausgeführt und bestätigt hat; „nachträglich bestätigt, ohne Einzelbericht“ heißt: persönlich durchgeführt und als erfolgreich bestätigt, ohne einzeln berichtete Beobachtung; „offen“ bei nicht menschlich geprüften Teilen. Abweichende Prüfdaten: Buchung 17:00–18:00 am 11.12.2026 statt 18:00–19:00.

| Must-Anforderung | AK | Akzeptanztest (Schritte, autom. AT bestanden) | Unit- und Integrationstests | Anleitung Nr. | Menschlich |
|---|---|---|---|---|---|
| REQ-01 Anmeldung | AK-01.1 | AT-01/4–5; Zugriff auf Buchungsfunktionen AT-04/1–4 | TC-36, TC-45, TC-52; TC-22, TC-87 | 14–16 | bestanden (Anmeldung, danach Buchen möglich; Schreibweise mit Großbuchstaben nachträglich bestätigt, ohne Einzelbericht) |
| | AK-01.2 | AT-01/2–3 | TC-37, TC-46, TC-53, TC-204 | 12–13 | bestanden (falsches Passwort abgelehnt; unbekannte E-Mail nachträglich bestätigt, ohne Einzelbericht) |
| REQ-02 Hallenübersicht, Stadtfilter | AK-02.1 | AT-02/2, AT-06/2, AT-08/2 | TC-29, TC-58, TC-62, TC-140 | 2 | bestanden (30 Hallen, sechs Städte) |
| | AK-02.2 | AT-02/3–6 | TC-30, TC-59, TC-64, TC-139, TC-168 | 3 | bestanden (Heide mit genau fünf Hallen; Flensburg, Kiel und Hamburg nachträglich bestätigt, ohne Einzelbericht) |
| REQ-02.3 bis REQ-02.5 Postleitzahlsuche | AK-02.3 | AT-07/2 | TC-146, TC-149, TC-154, TC-158, TC-164, TC-165 | 4 | bestanden (25746: genau fünf Hallen) |
| | AK-02.4 | AT-07/4 | TC-148, TC-151, TC-161 | 6 | bestanden („123“: verständliche Fehlermeldung; weitere Eingabevalidierungen nachträglich bestätigt, ohne Einzelbericht) |
| | AK-02.5 | AT-07/3 | TC-150, TC-160 | 5 | bestanden (99999: keine Treffer, verständlicher Hinweis) |
| | AK-02.6 | AT-07/5–6 | TC-152, TC-155, TC-166, TC-167 | 7 | bestanden (kombinierter Stadt- und PLZ-Filter, nachträglich bestätigt, ohne Einzelbericht) |
| | AK-02.7 | AT-07/7, AT-02/7 | TC-169 | 8 | bestanden (Zurücksetzen nach Stadtfilter: alle 30 Hallen; übriges Zurücksetzen nachträglich bestätigt, ohne Einzelbericht) |
| REQ-03 Zeitfenster | AK-03.1 | AT-03/4 | TC-32, TC-73 | 9 | bestanden (abgewandelt: 11.12.2026, fünf freie Zeitfenster in zeitlicher Reihenfolge) |
| | AK-03.2 | AT-03/6–7 | TC-70, TC-74 | 20 | bestanden (gebuchtes Zeitfenster belegt, auch für das zweite Konto) |
| REQ-04 Buchen | AK-04.1 | AT-04/4 | TC-01, TC-22, TC-142 | 16 | bestanden (abgewandelt: 17:00–18:00; Bestätigung, belegt) |
| | AK-04.2 | AT-04/7 | TC-05, TC-86 | 21 | bestanden (Doppelbuchungsversuch im zweiten Browserfenster, nachträglich bestätigt, ohne Einzelbericht) |
| | AK-04.3 | AT-04/8–9 | TC-87, TC-89 | 9–10 | bestanden für die Gastansicht (nachträglich bestätigt, ohne Einzelbericht); direkter Aufruf der Buchungsadresse nicht menschlich geprüft, nur automatisiert |
| | AK-04.4 | **kein Browser-Akzeptanztest** (nicht verlässlich nachstellbar); Näherung AT-04/7 | **TC-93, TC-94** (je 30 parallele Versuche), TC-23 | 21 (Näherung) | offen (echte gleichzeitige HTTP-Anfragen ausdrücklich nicht menschlich geprüft) |
| REQ-04.4 vergangene Tage | AK-04.5 | AT-04/11 (Oberfläche) | TC-99 (Service), TC-103 (direkte Anfrage) | 19 | bestanden für die Oberfläche (nachträglich bestätigt, ohne Einzelbericht); direkt übermittelte Anfrage nur automatisiert (TC-103) |
| | AK-04.6 | AT-04/12 | TC-100, TC-104 | 18 | bestanden (Buchung für heute, nachträglich bestätigt, ohne Einzelbericht) |
| | AK-04.7 | AT-04/13 | TC-100, TC-104 | 16 | bestanden (abgewandelt: am 10.12.2026 für den 11.12.2026, 17:00–18:00 gebucht) |
| REQ-05 eigene Buchungen | AK-05.1 | AT-05/4–5 | TC-39, TC-106, TC-110, TC-111 | 22–23 | bestanden (eigene Buchung mit Halle, Datum, Uhrzeit; das zweite Konto sieht sie nicht) |
| | AK-05.2 | AT-05/6b–8 | TC-09, TC-40, TC-114, TC-115, TC-143 | 26 | bestanden (Rückfrage, „Abbrechen“, Stornierung mit Bestätigung; Zeitfenster wieder frei und buchbar) |
| | AK-05.3 | AT-05/9–10 | TC-10, TC-41, TC-116 | 24 | offen (manipulierte Anfrage ausdrücklich nicht menschlich geprüft) |

**Nichtfunktionale Anforderungen (ohne MoSCoW-Priorität):**

| NFR | Automatisierter Nachweis | Akzeptanztest | Menschlich |
|---|---|---|---|
| NFR-01 Anzeige ≤ 1 s | TC-85, TC-145, TC-171 | AT-03 (Browsermessung: Median 12,4 ms) | subjektive Beobachtung nicht berichtet (offen) |
| NFR-02 ≤ 3 Klicks | – (Klickzählung nur im Browser) | AT-04/4 und AT-08/10: 3 Klicks | Einhaltung von höchstens 3 Klicks nachträglich bestätigt; Klickzahl nicht berichtet (Anleitung Nr. 16) |
| NFR-03 nur Passwort-Hashes | TC-36, TC-37, TC-53, TC-204 | AT-01 (indirekt) | – |
| NFR-04 Gleichzeitigkeit | TC-23, TC-93, TC-94, TC-122 | nicht nachstellbar (R36-04) | – |
| NFR-05 ≥ 80 % Zweige BuchungService | 10/10 Zweige = 100 % | – | – |
| NFR-06 andere Startdaten | TC-44, TC-84, TC-95, TC-124 | – | – |

**Nachweislücken, ausdrücklich benannt:**
1. **Menschliche Ausführung (10.12.2026):** Für 19 der 21 Akzeptanzkriterien liegt sie vor. Teils ist sie mit Bildschirmfotos belegt, teils wurde sie nachträglich ohne Einzelbericht bestätigt.
   - **AK-04.3 und AK-04.5:** Nur die Oberfläche ist menschlich geprüft. Der direkte Aufruf bzw. die direkt übermittelte Anfrage ist nur automatisiert nachgewiesen.
   - **Nicht menschlich geprüft:**
     - AK-04.4 (echte gleichzeitige HTTP-Anfragen; die Doppelbuchung im zweiten Fenster ist AK-04.2);
     - AK-05.3 (manipulierte HTTP-Anfrage);
     - Datenbankprüfungen (AT-03/5, 8, 10; AT-04/10);
     - Quellenabgleich AT-06/9;
     - echtes Smartphone oder Tablet, Screenreader;
     - gesonderte Tastatur-, Graustufen- und Zoomprüfung;
     - Start ohne SECRET_KEY;
     - menschliches Quellcode-Review.

   Für diese Teile gibt es nur die automatisierten Nachweise.
2. **AK-04.4:** Kein Akzeptanztest im Browser; nachgewiesen nur durch Integrationstests (TC-93, TC-94). Die Anleitung prüft eine Näherung (Nr. 21).
3. **Szenariodatum:** AK-03.1, AK-03.2 und AK-04.5 bis AK-04.7 nennen den 10.12.2026. Die automatisierten Läufe setzen dieses Datum über `HEUTE`; die menschliche Ausführung verwendet das tatsächliche Datum („heute“, „gestern“, „morgen“). Das ist gleichwertig, aber nicht wörtlich dasselbe Szenario.
4. **Priorisierung:** 04-1 vermerkt, dass die Prioritäten „zu validieren“ sind; das bleibt eine Aufgabe des Projektverantwortlichen und wird hier nicht geändert. Nach seiner Entscheidung vom 10.12.2026 wird die Priorisierung mit Issue #40 abschließend überprüft.

Darüber hinaus gibt es keine Lücke: Jedes Akzeptanzkriterium aller Must-Anforderungen hat einen bestandenen automatisierten Nachweis, und alle bis auf AK-04.4 haben einen bestandenen automatisierten Akzeptanztest im Browser.

**Ergebnis:** Die Aufgabenstellung von #36 ist für die automatisierten Nachweise erfüllt (KI-Bewertung); R36-05 ist abgeschlossen. Am 10.12.2026 hat der Projektverantwortliche die Akzeptanzkriterien im Browser selbst überprüft; alle bestanden, ohne Abweichung. Offen bleiben nur die in Nachweislücke 1 genannten, nicht menschlich geprüften Teile.

## 2. Automatisierte Läufe (Claude Code, 10.12.2026)

Ergebnisse und Einzelwerte: [akzeptanztests.md](akzeptanztests.md), Abschnitt „Läufe zu Issue #36“.

Codestand `46d2ec4` (Arbeitsstand ohne Änderungen am Anwendungscode), Windows 10, Headless Chrome 158.0.8127.108, Python der Projekt-`.venv`, Systemdatum 10.12.2026; feste Anwendungsdatumsangabe 10.12.2026 über `HEUTE` bei AT-04 bis AT-08 und Altbestand. Jeder Lauf mit eigener, neuer Datenbank im Scratchpad und eigenem Chrome-Profil; Ports 5057 bis 5070.

| Lauf | Prüfschritte | Ergebnis | Dauer | Bemerkung |
|---|---|---|---|---|
| AT-01 | 8 | 8/8 bestanden | 11 s | Session-Cookie `HttpOnly`, `SameSite=Lax`; Start ohne SECRET_KEY bricht ab, keine Datenbank angelegt |
| AT-02 | 8 | 8/8 bestanden | 14 s | 30 Karten wie per SQL, keine Demo-Halle, sechs Städte |
| AT-03 | 10 | 10/10 bestanden | 19 s | NFR-01 im Browser mit 1000 Buchungen: Median 12,4 ms, Maximum 14,9 ms |
| AT-04 | 13 | 13/13 bestanden | 24 s | NFR-02: 3 Klicks (Zeitfenster anzeigen, Datumslink, Buchen) |
| AT-05 | 13 | 13/13 bestanden | 19 s | Rückfrage, fremde Buchung abgelehnt |
| AT-06 | 8 | 8/8 bestanden | 24 s | aktueller Hinweistext |
| AT-07 | 10 | 10/10 bestanden | 21 s | |
| AT-08 | 18 | 18/18 bestanden | 28 s | 3 Klicks; Tablet zwei Spalten; Tastatur-Fokusfolge beginnt mit „Zum Inhalt springen“; Hinweis auf 10 von 10 Seiten |
| Altbestand (R75-09) | 5 | 5/5 bestanden | 15 s | Nord bleibt wegen Buchung, Süd und West entfernt; Abzeichen; Stornieren |
| **Summe** | **93** | **93/93** | | keine Abweichung |

**Lauf nach den Korrekturen zu R36-02 (10.12.2026):** Nach den Änderungen an `at01_cdp.py` bis `at04_cdp_v2.py` (gemeinsame Hilfen für alle Läufe) und `bilder.py` wurden alle neun Läufe erneut ausgeführt: AT-01 8/8, AT-02 8/8, AT-03 10/10, AT-04 13/13, AT-05 13/13, AT-06 8/8, AT-07 10/10, AT-08 18/18, Altbestand 5/5 – **93/93**, keine Abweichung.

Vorlauf: Vor der Übernahme ins Repository liefen AT-01 bis AT-04 bereits einmal aus dem Scratchpad (je bestanden); dieser Vorlauf wurde abgebrochen, damit der dokumentierte Lauf mit den übernommenen Dateien erfolgt.

## 3. Reproduzierbarkeit der Browserläufe

Die Skripte lagen bisher nur im temporären Arbeitsordner von Claude Code und wären bei dessen Bereinigung verloren gegangen. Sie sind jetzt unter [`tests/akzeptanz/`](../../tests/akzeptanz/README.md) gesichert:
- Prüflogik und Sollwerte unverändert; nur Ruff-Befunde der Projektkonfiguration behoben (37 Meldungen: Zeilenlängen, Importreihenfolge, ungenutzte Variablen und `noqa`-Kommentare, `check=False`, Klammern um verkettete Zeichenketten), Importpfade auf einen Ordner vereinheitlicht und Modulköpfe nach dem Coding-Standard ergänzt.
- `at71_cdp.py` und `at73_cdp.py` heißen jetzt `at06_cdp.py` und `at07_cdp.py`, `altbestand75.py` und `bilder75.py` jetzt `altbestand_cdp.py` und `bilder.py`.
- Keine neuen Abhängigkeiten (nur Standardbibliothek und Google Chrome). pytest sammelt die Skripte nicht.
- Der dokumentierte Lauf wurde mit genau diesen Dateien aus dem Repository ausgeführt.

## 4. Werkzeugläufe

| Lauf | Ergebnis |
|---|---|
| Ruff, Projektkonfiguration (`ruff check .`, einschließlich `tests/akzeptanz/`) | 0 Meldungen (nach Behebung der 37 Meldungen in den übernommenen Skripten) |
| Ruff, erweitert (`--select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL`, Google-Konvention, 79/72 Zeichen) für `src` und `tests` ohne `tests/akzeptanz/` | 0 Meldungen |
| Ruff, erweitert für `tests/akzeptanz/` | erster Lauf 487 Meldungen; nach den Korrekturen zu R36-02 466; nach dem Nachtrag der Docstrings 368 (Abschnitt 6a) |
| Vollständiger pytest-Lauf (`pytest --cov=hallenbuchung --cov-branch`) | **361 passed**; 485/485 Anweisungen, 66/66 Zweige = 100 %; `buchung_service.py` 40/40 und 10/10 (NFR-05) |

Keine Mutationstests und keine erneute Analyse der Unit- und Integrationstests (Auftrag).

## 5. Checkliste für die Akzeptanztests (KI-Review) mit Spalte für die menschliche Prüfung

| Punkt | Ergebnis KI-Review (Claude Code) | Nachweis | Menschliche Prüfung |
|---|---|---|---|
| Vollständigkeit | Alle AK und die freigegebenen Erweiterungen haben Akzeptanzschritte (Abschnitt 1) | Abgleich 04-1, akzeptanztests.md | ausstehend |
| Testorakel | Erwartete Ergebnisse aus AK, Entscheidungen und Startdaten, nicht aus dem beobachteten Verhalten; Skripte lesen Trefferlisten per SQL | Lesen | ausstehend |
| Isolation | Eigene Datenbank und eigenes Chrome-Profil je Lauf; Port 5000 unberührt | Skripte, Lauf | ausstehend |
| Nachvollziehbarkeit | Commit, Browser, Datum, Ergebnisse je Schritt dokumentiert; Skripte im Repository | akzeptanztests.md | ausstehend |
| Anleitung | Zusammenhängender Ablauf mit 40 Schritten, Bezügen, Erwartungen, Spalten für Beobachtung und Urteil; nicht verfügbare Geräte kennzeichenbar | Anleitung | ausstehend |
| Keine vorgetäuschten Prüfungen | Menschliche Spalten enthalten nur die vom Projektverantwortlichen berichteten Ergebnisse vom 10.12.2026; nicht ausgeführte Schritte bleiben „offen“, ausdrücklich nicht geprüfte Teile sind als solche gekennzeichnet | akzeptanztests.md, Anleitung, Abschnitt 1a | ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Korrektur | Status |
|---|---|---|---|---|---|
| R36-01 | Mittel | Browser-Skripte | Die automatisierten Akzeptanzläufe waren nur im temporären Arbeitsordner gespeichert und damit nicht dauerhaft wiederholbar | In `tests/akzeptanz/` übernommen (Abschnitt 3) | behoben |
| R36-02 | Hinweis | `tests/akzeptanz/` | Die Skripte erfüllen den erweiterten Ruff-Regelsatz (487 Meldungen) und den Coding-Standard nur eingeschränkt (Hilfsfunktionen ohne Docstrings und Typangaben, kurze Variablennamen); die Projektkonfiguration meldet nichts | Gruppiert und bewertet (Abschnitt 6a): keine Programmierfehler, keine Sicherheitslücke; Zuverlässigkeitsrisiken (`assert`, Operatorvorrang) und einfache Stilbefunde behoben; Docstrings aller 98 öffentlichen Funktionen, Klassen und Methoden nachgetragen; 368 rein stilistische bzw. begründete Meldungen dokumentiert und akzeptiert | abgeschlossen (Entscheidung des Projektverantwortlichen vom 10.12.2026) |
| R36-03 | Niedrig | AT-01 bis AT-07 | Die Vorgabetabellen enthalten historische Wortlaute (Sie-Ansprache, alter Hinweistext, „Tabelle“); die gültigen Wortlaute stehen in den Hinweisen zu #75 | Nicht geändert, um historische Prüfgrundlagen zu erhalten; die Anleitung verwendet die aktuellen Wortlaute | akzeptiert (Entscheidung des Projektverantwortlichen vom 10.12.2026) |
| R36-04 | Hinweis | AK-04.4 | Gleichzeitigkeit ist von Hand nicht verlässlich herstellbar | Näherung in AT-04/7 und Anleitung Nr. 21; Nachweis TC-93, TC-94 | akzeptiert (Entscheidung des Projektverantwortlichen vom 10.12.2026) |
| R36-05 | Hinweis | Dokumentation | Der Text von Issue #36 war zunächst nicht abrufbar | Originaltext am 10.12.2026 per Screenshot bestätigt; Abgleich mit allen Must-Anforderungen, AK, Testfall-IDs und NFR in Abschnitt 1a; Nachweislücken benannt | abgeschlossen |
| R36-06 | Hinweis | Feste Hilfswerte | Die Skripte erwarten Chrome unter dem Standardpfad und Windows | in der README dokumentiert | akzeptiert (Entscheidung des Projektverantwortlichen vom 10.12.2026) |

Es gibt keine Abweichung im Anwendungsverhalten; der Anwendungscode wurde nicht geändert.

## 6a. Bewertung der erweiterten Ruff-Befunde (R36-02)

Zusätzlich zum erweiterten Regelsatz wurde einmal gezielt mit den Sicherheits- und Zuverlässigkeitsregeln (`S`, `B`, `BLE`, `PLE`, `PLW`, `PERF`, `TRY`) geprüft. Keine Ruff-Regel wurde deaktiviert; die Projektkonfiguration ist unverändert.

| Gruppe | Regeln (Anzahl im ersten Lauf) | Bewertung | Maßnahme |
|---|---|---|---|
| Programmierfehler | Pyflakes `F`, Bugbear `B`, `PLE`, `PLW` | **keine Meldung** | – |
| Zuverlässigkeit der Prüfungen | `S101` `assert` im WebSocket-Handshake (4) | Bei `python -O` entfiele die Prüfung; ein fehlgeschlagener Handshake bliebe unbemerkt | **behoben:** explizite Prüfung mit `ConnectionError` |
| | `RUF021` `and`/`or` ohne Klammern im Orakel von AT-04 Schritt 9 (1) | Bedeutung war korrekt, aber schwer lesbar | **behoben:** Klammern gesetzt |
| Sicherheit | `S603` `subprocess` ohne Shell (21), `S310` `urlopen` (4) | Feste Argumente bzw. feste URLs auf `127.0.0.1`, keine Benutzereingaben, keine Shell; kein Risiko. Chrome öffnet den DevTools-Port nur lokal und nur für die Dauer des Laufs | akzeptiert |
| Einfacher Stil | `E702` Semikolon (8), `RUF005` (1), `RUF002` Gedankenstrich in den neuen Modulköpfen (11) | trivial | **behoben** |
| Fachlich gewollt | `RUF001`/`RUF003` Gedankenstrich in Zeichenketten (7) | Sollwerte aus der Oberfläche, z. B. „18:00–19:00“ und „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ | akzeptiert |
| Struktur der Skripte | `E402` (14), `PLC0415` (1) | Importe nach `sys.path.insert`, damit die Skripte ohne Paketinstallation laufen | akzeptiert |
| Dokumentation | `D101`, `D102`, `D103`, `D107` (98) | Öffentliche Funktionen, Klassen und Methoden ohne Docstring; CLAUDE.md und Kapitel 5 verlangen Docstrings für öffentliche Funktionen | **behoben (Nachtrag 10.12.2026):** 98 kurze Docstrings ergänzt (Zweck, bei `Cdp.rufe` auch die ausgelöste Ausnahme); private Hilfsfunktionen und bereits dokumentierte Funktionen unverändert |
| Typangaben | `ANN001`, `ANN201`, `ANN202`, `ANN204`, `ANN003` (277) | Kapitel 5 fordert Typangaben an öffentlichen Schnittstellen der Anwendung; die Skripte haben keine Schnittstelle für anderen Code | akzeptiert |
| Komplexität | `PLR2004` magische Werte (61), `PLR0915` lange Funktionen (8) | Sollwerte der Schritte (z. B. 30 Hallen, 3 Klicks, 1000 Buchungen) stehen bewusst sichtbar im Orakel; jede `main` folgt der Schrittfolge eines Akzeptanztests | akzeptiert |

**Ergebnis:** 487 → 466 Meldungen, nach dem Nachtrag der Docstrings 368 (kein `D`-Befund mehr); Projektkonfiguration 0 Meldungen. Die betroffenen Browserläufe AT-01 bis AT-08 und Altbestand wurden nach den Korrekturen erneut ausgeführt: 93/93 bestanden (Abschnitt 2).

**Nachtrag Docstrings (10.12.2026):** Auf Entscheidung des Projektverantwortlichen wurden die fehlenden Docstrings aller 98 öffentlichen Funktionen, Klassen und Methoden der Browser-Skripte ergänzt. Testlogik und Orakel sind unverändert: Ein Vergleich der Syntaxbäume ohne Docstrings mit dem vorherigen Commit `3a9c8f9` ergab für alle elf Dateien identischen ausführbaren Code; der Diff enthält nur 114 hinzugefügte Docstring-Zeilen. Deshalb wurden pytest und die Browserläufe nicht wiederholt. Ruff mit Projektkonfiguration meldet nichts; der erweiterte Regelsatz meldet noch 368 Befunde (Typangaben 277, magische Werte 61, Importstellung 15, lange Funktionen 8, gewollte Gedankenstriche 7), die mit den Begründungen der Tabelle oben akzeptiert sind und keiner verbindlichen Vorgabe widersprechen: Typangaben verlangt Kapitel 5 an öffentlichen Schnittstellen der Anwendung, nicht in eigenständigen Prüfskripten.

## 7. Offene Punkte

1. ~~Menschliche Ausführung der browserbezogenen Akzeptanztests~~ Erledigt am 10.12.2026; Ergebnisse in [akzeptanztests.md](akzeptanztests.md) und der [Anleitung](anleitung-menschliche-akzeptanztests.md) eingetragen. Weiterhin nicht menschlich geprüft:
   - echte gleichzeitige HTTP-Anfragen und manipulierte bzw. direkte HTTP-Anfragen;
   - Datenbankprüfungen und der Quellenabgleich AT-06/9;
   - echtes Smartphone oder Tablet, Screenreader;
   - gesonderte Tastatur-, Graustufen- und Zoomprüfung;
   - Start ohne SECRET_KEY.
2. Spalte „Menschliche Prüfung“ (Abschnitt 5) und menschliches Quellcode-Review: ausstehend.
3. ~~Abgleich mit dem Text von Issue #36 (R36-05) und Entscheidung zu R36-02.~~ Erledigt am 10.12.2026 (Abschnitte 1a und 6a, einschließlich Nachtrag der Docstrings).
4. R34-07 (Vollständigkeit des Testkonzepts) bleibt bis #38 vorgemerkt.
5. Die noch zu validierende MoSCoW-Priorisierung wird mit Issue #40 abschließend überprüft.
6. GitHub Actions nach dem Push prüfen.

---

**KI-Nutzung:** Automatisierte Läufe, Übernahme der Skripte, Anleitung und dieses Protokoll erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #36. Die Ergebnisse stammen aus tatsächlichen Läufen. Die menschlichen Ergebnisse vom 10.12.2026 stammen vom Projektverantwortlichen selbst (eigene Ausführung im Browser, teilweise mit Bildschirmfotos ChatGPT zur Bestätigung vorgelegt, übrige Browserschritte nachträglich persönlich bestätigt); Claude Code hat sie nur übertragen. Ein menschliches Quellcode-Review und eine menschliche Prüfung dieses Protokolls haben nicht stattgefunden.
