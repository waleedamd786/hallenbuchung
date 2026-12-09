# Reviewprotokoll – Professionelles und responsives Webdesign (Issue #75)

> **Prüfarten, klar getrennt:**
> - **KI-unterstütztes Review:** Claude Code (Opus) hat den vollständigen Diff in zwei Durchgängen anhand der [Review-Checkliste](review-checkliste.md), Abschnitte A–J, gelesen:
>   - Erster Durchgang am 07./08.12.2026, während und nach der Implementierung, über Code, Templates, CSS und Tests (R75-01 bis R75-03).
>   - Zweiter Durchgang am 09.12.2026 vor dem Commit, zusätzlich über Kommentare, Testdokumentation und die Doku (R75-04 bis R75-08).
> - **Automatisierte Browserläufe:** AT-08 (18/18) und die Regression AT-01 bis AT-07 liefen in Headless Chrome 158 über das DevTools-Protokoll (Abschnitt 4). Das ist keine menschliche Prüfung.
> - **Werkzeugläufe:** Ruff (Projektkonfiguration und erweiterter Lauf), pytest mit Zweigüberdeckung, getrennte NFR-05-Messung, 14 Wirksamkeitsproben (M51 bis M64) und Kontrastberechnung, alle ausgeführt durch Claude Code.
> - **Noch ausstehend:**
>   - menschliche Quellcodeprüfung;
>   - persönliche Testausführung;
>   - menschliche Ausführung von AT-08, einschließlich der Sichtprüfung auf einem echten Smartphone und Tablet;
>   - Prüfung mit Tastatur und Screenreader durch einen Menschen.
>
>   Die Spalte „Menschliche Prüfung“ in Abschnitt 5 füllt der Projektverantwortliche selbst aus.

| Angabe | Inhalt |
|---|---|
| Prüfgegenstand | Arbeitsstand auf Branch `professionelles-webdesign` (Basis `60c3b44`, Merge von PR #73/#74) vor dem Commit |
| Dateien (Code) | neu: `static/css/hallenbuchung.css`, `static/img/logo.svg`, `static/img/sporthalle.svg`, `static/img/spielfeld.svg`, `templates/_symbole.html`, `templates/nicht_gefunden.html`; geändert: `routes.py` (Du-Meldungen, `_anzahl_reale_hallen`, 404-Handler `nicht_gefunden`), `base.html`, `start.html`, `zeitfenster.html`, `meine_buchungen.html`, `anmelden.html`, `fehler.html` |
| Dateien (Tests) | neu: `tests/integration/test_webdesign.py` (TC-172 bis TC-185). Angepasst sind Selektoren (reguläre Ausdrücke) und erwartete Texte in sechs Integrationstestdateien; die Orakel prüfen dieselben Eigenschaften (Abschnitt 3) |
| Grundlage | Auftrag des Projektverantwortlichen zu #75; [Gestaltungskonzept](../design/gestaltungskonzept.md); REQ-01 bis REQ-05; NFR-01 bis NFR-06; ADR-01 bis ADR-03; CLAUDE.md; [Coding-Standard](../coding-standard.md); offene Befunde R30-12, R30-13, R71-06 |
| Unverändert | Datenmodell, `schema.sql`, Hallendaten, Repositorys, Services, `__init__.py`, Abhängigkeiten, Linter-Konfiguration, HTTP-Methoden, Formularfelder, CSRF-Schutz, Berechtigungsprüfungen |
| Abgrenzung | Frühere Reviews: [#25/#31/#35](reviewprotokoll-25-31.md), [#26](reviewprotokoll-26.md) bis [#30](reviewprotokoll-30.md), [#71](reviewprotokoll-71.md), [#73](reviewprotokoll-73.md). Deren offene menschliche Prüfungen bleiben offen |

Schweregrade wie in den bisherigen Reviewprotokollen: **Hoch**, **Mittel**, **Niedrig**, **Hinweis**.

## 1. Statische Codeanalyse (Ruff 0.17.6)

| Zeitpunkt | Konfiguration | Ergebnis |
|---|---|---|
| Abschlusslauf 09.12.2026 | Projektkonfiguration (`ruff check .`) | **0 Meldungen** („All checks passed!“) |
| Abschlusslauf 09.12.2026 | `ruff check src tests --select E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL --line-length 79`, Google-Konvention, `max-doc-length 72` | **0 Meldungen** |

CSS, SVG und Templates prüft Ruff nicht; sie wurden im Review gelesen (Abschnitt 5). Ein grüner Linter ersetzt kein Review.

## 2. Befunde

| ID | Schwere | Ort | Befund | Bewertung / Korrektur | Nachweis | Status |
|---|---|---|---|---|---|---|
| R75-01 | Mittel | `hallenbuchung.css` (`.kopf`) | Die fixierte Kopfzeile belegte bei 320–390 px etwa ein Viertel der Bildschirmhöhe; Inhalte waren nach dem Scrollen verdeckt | Fixierung erst ab 40rem (`@media (min-width: 40rem)`); darunter scrollt die Kopfzeile mit | Bildschirmfotos v3/v4, AT-08 Schritt 15 | behoben |
| R75-02 | Niedrig | `hallenbuchung.css` (`.hallenkopf-ort`) | Auf der Zeitfensterseite stand das Standortsymbol bei schmalen Breiten allein in einer Zeile über dem Ortstext | Kein Umbruch zwischen Symbol und Text, `align-items: flex-start`, Symbol mit Abstand nach oben | Bildschirmfotos v4 (320/375/390 px) | behoben |
| R75-03 | Mittel | `hallenbuchung.css` (`--farbe-linie-stark`) | Der Rand der Eingabefelder hatte auf Weiß nur 2,21:1 Kontrast (unter 3:1 für Bedienelemente) | Farbe `#9fb3aa` → `#76897f` (3,71:1) | Kontrastberechnung, [Gestaltungskonzept](../design/gestaltungskonzept.md) Abschnitt 2 | behoben |
| R75-04 | Niedrig | sechs angepasste Testdateien | Nach dem Anpassen der Selektoren beschrieben Docstrings noch „Tabellenzeile“ bzw. „Tabelle“. Die Modulköpfe hatten keinen Überarbeitungsvermerk | Docstrings an die Kartenstruktur angepasst; Zeile „Überarbeitet: 07.12.2026, Issue #75 …“ ergänzt; Urheberschaft und Daten erhalten | Diff, Ruff | behoben |
| R75-05 | Hinweis | `hallenbuchung.css` | Nicht verwendete Regeln (u. a. eine Druckregel ohne Anforderung) | Entfernt; jede verbliebene Klasse wird in einem Template verwendet | Suche Klasse ↔ Template | behoben |
| R75-06 | Hinweis | `zeitfenster.html` | Seitentitel war für alle Hallen gleich („Zeitfenster – HallenBuchung“); bei mehreren Tabs nicht unterscheidbar | Titel „{Hallenname} – Zeitfenster – HallenBuchung“ | Diff, Bildschirmfotos | behoben |
| R75-07 | Hinweis | `meine_buchungen.html` | Die Rückfrage vor dem Stornieren bleibt ein Inline-Handler `onsubmit`; ohne JavaScript entfällt sie | Unverändert und bewusst nicht verdeckt (R30-14); der Server prüft unabhängig davon. Bei einer späteren Content-Security-Policy wäre der Handler in eine Datei auszulagern | TC-127, AT-08 Schritte 12/13 | offen (wie R30-14) |
| R75-08 | Hinweis | `start.html`, `sporthalle.svg` | Die dekorative Einstiegsgrafik wird auch auf Smartphones geladen (3,3 KB) | Hingenommen: geringe Größe, keine Fremdanfrage; Ausblenden brächte keinen messbaren Vorteil (NFR-01 eingehalten) | NFR-01-Messung | hingenommen |

**Während der Implementierung behoben, ohne eigene ID:**
- Der Fußzeilentext enthielt zunächst das Wort „Demo-Halle“ und verletzte so das Orakel von TC-113. Der Text wurde umformuliert; TC-113 wurde nicht geändert.
- Der Ausdruck für POST-Formulare in TC-184 hing von der Reihenfolge der Attribute ab und übersah das Anmeldeformular. Er wurde reihenfolgeunabhängig gemacht. Der Test wurde dadurch strenger, nicht schwächer.

## 2a. Erledigte Befunde aus früheren Issues

| Befund | Bisher | Erledigung in #75 | Nachweis |
|---|---|---|---|
| R30-12 (Anrede) | Rückfrage duzt, übrige Texte siezen | Gesamte Oberfläche duzt; Änderungsvermerk in REQ-02.4/02.5, AK-02.4/02.5 und UC-09 (2b, 3a) | TC-183 (Suche nach Sie-Formen auf allen Seiten), Mutation M58 |
| R30-13 (404-Seite) | Englische Werkzeug-Standardseite „404 Not Found“ | Eigene deutsche Seite `nicht_gefunden.html` über `app_errorhandler(404)`, mit Navigation und Link zur Übersicht; Status bleibt 404 | TC-180 (3 Fälle), TC-181, Mutationen M51/M52, AT-08 Schritt 14 |
| R71-06 (schmale Bildschirme) | Übersicht 472 px breit bei 390 px Bildschirm | Hallenkarten statt Tabelle, Raster mit 1/2/3 Spalten; kein waagerechtes Scrollen bei 320–1920 px | Abschnitt 4, AT-08 Schritte 15/16 |

In [reviewprotokoll-30.md](reviewprotokoll-30.md) und [reviewprotokoll-71.md](reviewprotokoll-71.md) wurde nur der Status nachgetragen.

## 3. Dynamische Prüfung

**Testlauf (09.12.2026, Windows 10, Python 3.12.10):**
- `pytest --cov=hallenbuchung --cov-branch`: **316 passed**, bisher 297, also 19 neue Ausführungen.
- Gesamtüberdeckung: 470/470 Anweisungen und 64/64 Zweige = **100 %**. Davon `routes.py`: 168 Anweisungen und 24 Zweige, beide 100 %.
- **NFR-05**, getrennt gemessen (`pytest tests/unit --cov=hallenbuchung.services.buchung_service --cov-branch`): 91 passed; `buchung_service.py` 39/39 Anweisungen und 10/10 Zweige = **100 %** (Ziel ≥ 80 %).

**Angepasste Bestandstests:** Weil Tabellen durch Karten ersetzt wurden, wurden die regulären Ausdrücke angepasst, die Zeilen aus dem HTML lesen (`HALLENZEILE`, `ZEITFENSTERZEILE`, `BUCHUNGSZEILE`, `TABELLENZEILE`). Sie lesen weiterhin dieselben Werte: Hallen-ID, Name, Stadt, PLZ, Adresse, Zeitfensternummer, Status, Uhrzeit und Buchungs-ID. Erwartete Texte wurden nur dort geändert, wo #75 den Wortlaut bewusst ändert (Du-Form, Hinweistext). Kein Test wurde entfernt, keine Zusicherung gelockert.

**Wirksamkeitsproben (Mutationen, einzeln eingesetzt und wieder zurückgenommen):**

| Nr. | Eingriff | Erkannt durch |
|---|---|---|
| M51 | 404-Handler entfernt | TC-180 |
| M52 | 404-Seite mit Status 200 | TC-180 |
| M53 | Kennzahl fest auf 30 | TC-178 |
| M54 | Text „Belegt“ entfernt | TC-182 |
| M55 | Symbol bei „Frei“ entfernt | TC-182 |
| M56 | Trefferzahl immer im Singular | TC-176 |
| M57 | Fußhinweis gekürzt | TC-179 |
| M58 | Sie-Form zurück | TC-183 |
| M59 | CSRF-Feld im Anmeldeformular entfernt | TC-184 |
| M60 | Alternativtext des Logos entfernt | TC-185 |
| M61 | `aria-hidden` an Symbolen entfernt | TC-185 |
| M62 | Sprunglink entfernt | TC-185 |
| M63 | Demo-Abzeichen invertiert | TC-175 |
| M64 | Externes Stylesheet eingebunden | TC-173 |

14 von 14 Mutationen wurden erkannt.

## 4. Browserläufe und Sichtprüfung (durch Claude Code)

Die Läufe nutzten Headless Chrome 158.0.8127.108 über das DevTools-Protokoll. Jeder Lauf hatte eine eigene temporäre SQLite-Datenbank und eine eigene App-Instanz auf Port 5070 mit festem Anwendungsdatum 10.12.2026. Port 5000 blieb unberührt.

| Lauf | Ergebnis | Bemerkung |
|---|---|---|
| AT-08 (neu) | **18/18** | [akzeptanztests.md](akzeptanztests.md), AT-08 |
| AT-01 | 8/8 | |
| AT-02 | 1/8 | vorbestehend: Das Orakel erwartet den Datenstand vor #71/#73 (3 Hallen, URL ohne `plz`). Mit den Originalskripten auf `main` (`60c3b44`) ergibt sich dieselbe Abweichung. Fachlich ersetzt durch AT-06/AT-07 |
| AT-03 | 9/10 | vorbestehend, gleiche Ursache (Schritt 1 erwartet 3 Hallenlinks); auf `main` identisch |
| AT-04 | 13/13 | NFR-02: 3 Klicks |
| AT-05 | 13/13 | |
| AT-06 | 8/8 | |
| AT-07 | 10/10 | |

**Responsive Prüfung:**
- Gemessen bei 320, 375, 390, 768, 1024, 1440 und 1920 px Breite.
- Zehn Seitenzustände:
  - Startseite;
  - Filter Kiel, PLZ 25746, keine Treffer, ungültige PLZ;
  - Anmeldung;
  - Zeitfenster als Gast und angemeldet;
  - Meine Buchungen;
  - 404.
- Gemessen wurde `scrollWidth` von Dokument und Body sowie der Überstand einzelner Elemente über den Rand.
- In allen vier Läufen (v1 bis v4) gab es **kein waagerechtes Scrollen**.
- Die Fotos lagen nur temporär im Arbeitsordner von Claude Code und sind nicht im Repository.

**Sichtprüfung der Bildschirmfotos durch Claude Code:** Daraus ergaben sich R75-01 und R75-02. Im Stand v4 war kein weiterer optischer Mangel erkennbar. Das ist die Einschätzung der KI, keine menschliche Abnahme; echte Geräte wurden nicht geprüft.

**NFR-Nachweise:**

| NFR | Nachweis | Ergebnis |
|---|---|---|
| NFR-01 | Serverseitig, wiederholte Messungen mit Flask-Testclient: Übersicht, PLZ-Suche, Zeitfenster mit 1000 Buchungen | Mediane 2,08 / 1,34 / 3,28 ms (Maxima 2,37 / 1,49 / 3,57 ms) |
| NFR-01 | Browser, AT-03: Navigation bis `loadEventEnd`, 10 Messungen bei 1000 Buchungen | Median 12,6 ms, Maximum 73,3 ms (≤ 1 s) |
| NFR-02 | AT-04 und AT-08 Schritt 10: „Zeitfenster anzeigen“ → Datum → „Buchen“ | 3 Klicks nach der Anmeldung |
| NFR-03 | Bestandstests TC-36, TC-37, TC-46, TC-53; TC-184 (kein `passwort_hash` in Formularen) | bestanden |
| NFR-04 | Bestandstests TC-21, TC-23, TC-93, TC-94 (UNIQUE, gleichzeitige Anfragen) | bestanden |
| NFR-05 | getrennte Messung (Abschnitt 3) | 100 % Zweige |
| NFR-06 | Bestandstests mit alternativen Startdaten (TC-44, TC-84, TC-95); Kennzahlen aus Daten (TC-178) | bestanden |

## 5. Checkliste A–J (KI-Review) mit Spalte für die menschliche Prüfung

| Abschnitt | KI-Review (Claude Code) | Nachweis / Werkzeug | Menschliche Prüfung |
|---|---|---|---|
| A Entwurf | Schichten unverändert; Routen ohne SQL; Hilfsfunktion `_anzahl_reale_hallen` zählt nur bereits geladene Hallen (keine neue Abfrage) | Diff `routes.py` | ausstehend |
| B Verantwortlichkeiten | Darstellung nur in Templates/CSS; Meldungstexte weiter als Konstanten in `routes.py` | Diff | ausstehend |
| C Namen, Kommentare, Docstrings | Deutsche Fachbezeichner fortgeführt; CSS-Kopf und Abschnittskommentare; Jinja-Kopfkommentare; Docstrings neuer Funktionen | Ruff (D, W505) | ausstehend |
| D Typen | `_anzahl_reale_hallen(hallen) -> int`, Handler typisiert | Ruff (ANN) | ausstehend |
| E Fehlerbehandlung | 404-Handler gibt nur Seite und Status zurück; fachliche 404 unverändert; 500-Seite ohne technische Details | TC-180, TC-181 | ausstehend |
| F Ressourcen | keine neuen Verbindungen oder Dateizugriffe | Diff | ausstehend |
| G Datenintegrität | keine Änderung an Schreibpfaden, UNIQUE und Transaktionen | Bestandstests | ausstehend |
| H Tests | 14 neue Testfälle, 19 Ausführungen; Orakel aus Auftrag und Gestaltungskonzept, nicht aus dem Ist-Verhalten | `test_webdesign.py`, Mutationen | ausstehend |
| I Verständlichkeit | CSS nach sechs Abschnitten gegliedert, Variablen statt Zahlen, Symbole als Makro statt Wiederholung | Lesen | ausstehend |
| J Web, Session, Formulare | Siehe Sicherheitsprüfung (Abschnitt 6) | TC-184, TC-173 | ausstehend |

## 6. Sicherheitsprüfung (KI)

| Punkt | Ergebnis |
|---|---|
| CSRF | Jedes POST-Formular (Anmelden, Abmelden, Buchen, Stornieren) enthält weiterhin `csrf_token`; CSRF-Schutz aktiv (TC-184, TC-181 Status 400 ohne Token) |
| Identität | Kein Formular überträgt `nutzer_id` oder `passwort_hash`; Nutzer-ID weiter nur aus der Session (TC-184) |
| Ausgabe | Kein `|safe`, kein `Markup`; Autoescaping unverändert aktiv. Symbole sind statisches SVG im Makro, ohne Benutzereingaben |
| Externe Ressourcen | Keine externen Skripte, Stylesheets, Schriften oder Bilder (TC-173); damit auch keine Datenweitergabe an Dritte |
| Fehlerseiten | 404 und 500 ohne Pfade, Tracebacks oder Versionsangaben |
| Weiterleitungen | Keine neuen Weiterleitungen; kein `next`-Parameter |
| Inline-JavaScript | Unverändert nur die Rückfrage (R75-07 / R30-14) |

Keine sicherheitsrelevanten Befunde.

## 7. Offene Punkte

1. Menschliche Quellcodeprüfung und Eintrag in die Spalte „Menschliche Prüfung“ (Abschnitt 5).
2. Menschliche Ausführung von AT-08, auch auf einem echten Smartphone und Tablet.
3. Prüfung mit Tastatur und Screenreader durch einen Menschen. Eine vollständige Barrierefreiheitsprüfung wurde nicht durchgeführt.
4. R75-07 / R30-14: Inline-Handler der Rückfrage bleibt.
5. AT-02/AT-03: Die vorbestehenden Orakel sind auf den Datenstand vor #71/#73 ausgerichtet. Ob sie angepasst werden, entscheidet der Projektverantwortliche; in #75 wurde nichts geändert.
6. GitHub Actions nach dem Push prüfen.
