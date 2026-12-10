# Reviewprotokoll – Akzeptanztests abschließend durchführen und dokumentieren (Issue #36)

> **Prüfarten, klar getrennt:**
> - **Automatisierte Akzeptanzläufe (KI):** Claude Code (Opus) hat am 10.12.2026 AT-01 bis AT-08 und den Lauf mit Altbestand in Headless Chrome ausgeführt, jeweils mit eigener, neuer Datenbank. Das sind keine menschlichen Akzeptanztests.
> - **KI-unterstütztes Review:** Abgleich der Akzeptanztestdokumentation mit Anforderungen, Akzeptanzkriterien und Use Cases; Review der übernommenen Browser-Skripte und der neuen Anleitung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweitert), ein vollständiger pytest-Lauf mit Anweisungs- und Zweigüberdeckung.
> - **Noch ausstehend:** die menschliche Ausführung aller Akzeptanztests nach der [Anleitung](anleitung-menschliche-akzeptanztests.md) und die menschliche Prüfung dieses Protokolls. Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Akzeptanztests AT-01 bis AT-08 ([akzeptanztests.md](akzeptanztests.md)) auf Branch `akzeptanztests-36` (Basis `46d2ec4`, Merge von #35) |
| Auftrag | Arbeitsauftrag des Projektverantwortlichen zu #36 vom 10.12.2026 |
| Issue-Text | Nicht abrufbar (privates Repository, kein `gh`). Grundlage ist der Arbeitsauftrag; der Abgleich mit dem Originaltext steht aus (R36-05) |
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
| Ruff, erweitert für `tests/akzeptanz/` | 487 Meldungen, überwiegend fehlende Docstrings und Typangaben, Mehrfachanweisungen, lange Funktionen (R36-02) |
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
| Keine vorgetäuschten Prüfungen | Alle menschlichen Spalten „offen“ | akzeptanztests.md, Anleitung | ausstehend |

## 6. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Korrektur | Status |
|---|---|---|---|---|---|
| R36-01 | Mittel | Browser-Skripte | Die automatisierten Akzeptanzläufe waren nur im temporären Arbeitsordner gespeichert und damit nicht dauerhaft wiederholbar | In `tests/akzeptanz/` übernommen (Abschnitt 3) | behoben |
| R36-02 | Hinweis | `tests/akzeptanz/` | Die Skripte erfüllen den erweiterten Ruff-Regelsatz (487 Meldungen) und den Coding-Standard nur eingeschränkt (Hilfsfunktionen ohne Docstrings und Typangaben, kurze Variablennamen); die Projektkonfiguration meldet nichts | Bewusst nicht überarbeitet: Prüfwerkzeug, kein Anwendungscode; eine Überarbeitung von rund 2800 Zeilen wäre ein Refactoring ohne Auftrag. Entscheidung des Projektverantwortlichen | offen |
| R36-03 | Niedrig | AT-01 bis AT-07 | Die Vorgabetabellen enthalten historische Wortlaute (Sie-Ansprache, alter Hinweistext, „Tabelle“); die gültigen Wortlaute stehen in den Hinweisen zu #75 | Nicht geändert, um historische Prüfgrundlagen zu erhalten; die Anleitung verwendet die aktuellen Wortlaute | hingenommen |
| R36-04 | Hinweis | AK-04.4 | Gleichzeitigkeit ist von Hand nicht verlässlich herstellbar | Näherung in AT-04/7 und Anleitung Nr. 21; Nachweis TC-93, TC-94 | hingenommen |
| R36-05 | Hinweis | Dokumentation | Der Text von Issue #36 war nicht abrufbar | Abgleich durch den Projektverantwortlichen | offen |
| R36-06 | Hinweis | Feste Hilfswerte | Die Skripte erwarten Chrome unter dem Standardpfad und Windows | in der README dokumentiert | hingenommen |

Es gibt keine Abweichung im Anwendungsverhalten; der Anwendungscode wurde nicht geändert.

## 7. Offene Punkte

1. Menschliche Ausführung aller Akzeptanztests nach der [Anleitung](anleitung-menschliche-akzeptanztests.md), einschließlich Smartphone, Tablet, Tastatur und persönlicher visueller Abnahme; nicht verfügbare Geräte kennzeichnen.
2. Eintrag der Ergebnisse in [akzeptanztests.md](akzeptanztests.md) und in die Spalte „Menschliche Prüfung“ (Abschnitt 5).
3. Abgleich mit dem Text von Issue #36 (R36-05) und Entscheidung zu R36-02.
4. R34-07 (Vollständigkeit des Testkonzepts) bleibt bis #38 vorgemerkt.
5. GitHub Actions nach dem Push prüfen.

---

**KI-Nutzung:** Automatisierte Läufe, Übernahme der Skripte, Anleitung und dieses Protokoll erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #36. Die Ergebnisse stammen aus tatsächlichen Läufen. Eine menschliche Prüfung hat nicht stattgefunden.
