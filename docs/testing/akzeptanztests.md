# Akzeptanztests – HallenBuchung

**Stand:** 06.12.2026. Diese Datei beschreibt manuelle Akzeptanztests im Browser. Sie ergänzen die automatisierten Testfälle in [testfaelle.md](testfaelle.md) um die Sicht der Nutzerin bzw. des Nutzers. Erwartete Ergebnisse stammen aus den Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)), den Use Cases ([04-2](../requirements/04-2-use-cases.md)) und den dokumentierten Entscheidungen des Projektverantwortlichen.

**Regel:** Die Spalten „Tatsächliches Ergebnis“, „Urteil“, „Prüfer“ und „Datum“ gelten für die **menschliche** Ausführung und werden ausschließlich von der Person ausgefüllt, die den Test selbst im Browser durchführt. Solange dort „offen“ steht, ist die menschliche Ausführung nicht erfolgt. Automatisierte Browserläufe werden getrennt davon dokumentiert und gelten nicht als menschliche Prüfung.

## AT-01 – Anmelden und Abmelden (REQ-01)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-01.1, REQ-01.2; AK-01.1 (Anmeldestatus), AK-01.2; UC-01 mit Alternativszenario 3a; NFR-03; Entscheidungen zu #26: Abmelden, E-Mail-Normalisierung, neutrale Meldung, SECRET_KEY aus der Umgebung |
| Automatisierte Entsprechung | TC-45 bis TC-57 ([testfaelle.md](testfaelle.md), Abschnitt 3.1) |
| Umgebung | Betriebssystem: offen · Browser und Version: offen · Python: offen · Commit-Hash: offen |
| Vorbedingung | Abhängigkeiten aus `requirements-dev.txt` installiert; keine lokale Datenbank aus älteren Ständen (siehe README); Start im Projektverzeichnis wie im README beschrieben, mit gesetzter Umgebungsvariable `HALLENBUCHUNG_SECRET_KEY` |
| Testdaten | Fiktive Demo-Konten aus dem README (`demo1@example.test` / `Demo1-Passwort!`) |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/anmelden` öffnen | Formular mit Feldern „E-Mail-Adresse“ und „Passwort“; Kopfzeile zeigt den Link „Anmelden“ | offen | offen |
| 2 | `demo1@example.test` mit falschem Passwort anmelden | Hinweis „E-Mail-Adresse oder Passwort ist nicht korrekt.“; weiterhin Gast (AK-01.2, UC-01 3a) | offen | offen |
| 3 | Unbekannte Adresse `nobody@example.test` mit beliebigem Passwort | Derselbe Hinweis wie in Schritt 2; weiterhin Gast | offen | offen |
| 4 | `Demo1@Example.test` (Großbuchstaben) mit `Demo1-Passwort!` anmelden | Weiterleitung auf die Startseite; Kopfzeile „Angemeldet als demo1@example.test“ und Schaltfläche „Abmelden“ (AK-01.1, Anmeldestatus) | offen | offen |
| 5 | Seite neu laden | Weiterhin angemeldet | offen | offen |
| 6 | „Abmelden“ betätigen | Weiterleitung auf die Startseite; Gaststatus, Link „Anmelden“ sichtbar | offen | offen |
| 7 | Zurück-Taste des Browsers, danach Seite neu laden | Nach dem Neuladen weiterhin Gast | offen | offen |
| 8 | Anwendung ohne gesetzte Umgebungsvariable `HALLENBUCHUNG_SECRET_KEY` starten | Kein Start; Fehlermeldung „Kein SECRET_KEY gesetzt. Bitte die Umgebungsvariable HALLENBUCHUNG_SECRET_KEY setzen.“ | offen | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| offen | offen | offen | – |

### AT-01 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 06.12.2026, 23:02 Uhr Ortszeit |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol |
| Werkzeug | Skript nur mit der Python-Standardbibliothek (WebSocket-Client, `subprocess`), außerhalb des Repositorys im Scratchpad; keine neue Projektabhängigkeit. Eingaben über `Input.insertText` und Klicks auf die Formularschaltflächen |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3, Flask-WTF 1.3.0; Start mit `flask --app hallenbuchung run` (Port 5057); zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad über `HALLENBUCHUNG_DATENBANK` |
| Codestand | Commit `b12437b` zuzüglich der Korrekturen R26-11/R26-12, die mit Commit `7852340` committet wurden; der geprüfte Quellcode entspricht damit Commit `7852340` (siehe [Reviewprotokoll #26](reviewprotokoll-26.md)) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Felder E-Mail und Passwort vorhanden; verstecktes CSRF-Token (91 Zeichen); Link „Anmelden“ sichtbar, keine Schaltfläche „Abmelden“ | ja |
| 2 | Meldung „E-Mail-Adresse oder Passwort ist nicht korrekt.“; weiterhin Gast | ja |
| 3 | Dieselbe Meldung wie in Schritt 2; weiterhin Gast | ja |
| 4 | Eingabe ` Demo1@Example.test `: Weiterleitung auf `/`; Kopfzeile „Angemeldet als demo1@example.test“, Schaltfläche „Abmelden“ sichtbar. Session-Cookie `session` mit `HttpOnly` und `SameSite=Lax` | ja |
| 5 | Nach dem Neuladen weiterhin angemeldet | ja |
| 6 | Weiterleitung auf `/`; Gaststatus, Link „Anmelden“ sichtbar | ja |
| 7 | Nach `history.back()` Seite `/` ohne Schaltfläche „Abmelden“; nach dem Neuladen weiterhin Gast | ja |
| 8 | `flask run` ohne `HALLENBUCHUNG_SECRET_KEY`: Exitcode 1, letzte Meldung „RuntimeError: Kein SECRET_KEY gesetzt. Bitte die Umgebungsvariable HALLENBUCHUNG_SECRET_KEY setzen.“; kein Datenbankordner angelegt | ja |

**Ergebnis des automatisierten Laufs:** 8 von 8 Schritten wie erwartet. Die menschliche Ausführung im sichtbaren Browser (Tabelle oben) bleibt offen.

**Hinweise:**
- Der automatisierte Lauf ersetzt nicht den Blick einer Person auf Darstellung und Verständlichkeit der Meldungen.
- Browser entfernen beim Feldtyp `email` umgebende Leerzeichen meist selbst. Die serverseitige Normalisierung von Leerzeichen ist deshalb automatisiert mit TC-48 nachgewiesen.
- AT-01 zählt keine Klicks. Der Nachweis zu NFR-02 (höchstens 3 Klicks bis zur Buchung) folgt mit #29.
- Der Teil von AK-01.1 „darf die Buchungsfunktionen aufrufen“ wird erst mit #29 prüfbar.

## AT-02 – Hallenübersicht und Stadtfilter (REQ-02)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-02.1, REQ-02.2; AK-02.1, AK-02.2; US-02; UC-02 (Besucher ohne Anmeldung) und UC-08 mit Alternativszenario 3a (leere Ergebnisliste); Issue #27 |
| Automatisierte Entsprechung | TC-58 bis TC-67 ([testfaelle.md](testfaelle.md), Abschnitt 3.2) |
| Umgebung | Betriebssystem: offen · Browser und Version: offen · Python: offen · Commit-Hash: offen |
| Vorbedingung | Anwendung wie im README gestartet; nicht angemeldet (Gast); Startdaten unverändert |
| Testdaten | Demo-Hallen aus den Startdaten: „Demo-Halle Nord“ und „Demo-Halle Süd“ (Flensburg), „Demo-Halle West“ (Heide); „Kiel“ als Stadt ohne Halle |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/` als Gast öffnen | Hallenübersicht ohne Weiterleitung zur Anmeldung; Kopfzeile zeigt den Link „Anmelden“ (UC-02) | offen | offen |
| 2 | Liste ansehen | Drei Hallen mit Name und Stadt; Auswahlfeld „Stadt“ steht auf „Alle Städte“ (AK-02.1) | offen | offen |
| 3 | Im Feld „Stadt“ „Flensburg“ wählen und „Filtern“ betätigen | Adresse endet auf `/?stadt=Flensburg`; „Flensburg“ bleibt ausgewählt | offen | offen |
| 4 | Liste ansehen | Nur „Demo-Halle Nord“ und „Demo-Halle Süd“; Link „Filter zurücksetzen“ sichtbar (AK-02.2) | offen | offen |
| 5 | „Heide“ wählen und „Filtern“ betätigen | Adresse endet auf `/?stadt=Heide`; „Heide“ bleibt ausgewählt | offen | offen |
| 6 | Liste ansehen | Nur „Demo-Halle West“ (AK-02.2) | offen | offen |
| 7 | „Filter zurücksetzen“ betätigen | Adresse `/`; wieder alle drei Hallen; „Alle Städte“ ausgewählt | offen | offen |
| 8 | `http://127.0.0.1:5000/?stadt=Kiel` aufrufen | Keine Hallenzeile; verständlicher Hinweis „Keine Halle gefunden …“; Filter „Kiel“ genannt; Link „Filter zurücksetzen“ (UC-08 3a) | offen | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| offen | offen | offen | – |

### AT-02 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 06.12.2026, 23:43 Uhr Ortszeit |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol |
| Werkzeug | Skript nur mit der Python-Standardbibliothek (Grundgerüst aus dem Lauf zu AT-01), außerhalb des Repositorys im Scratchpad; keine neue Projektabhängigkeit. Die Stadt wird per JavaScript im Auswahlfeld gesetzt, danach werden „Filtern“ bzw. „Filter zurücksetzen“ angeklickt; Schritt 8 über die Adresse |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; Start mit `flask --app hallenbuchung run` (Port 5058); zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad über `HALLENBUCHUNG_DATENBANK` |
| Codestand | Branch `req-02-hallenuebersicht`, nicht committeter Arbeitsstand auf Basis `620e354` (entspricht dem Prüfgegenstand im [Reviewprotokoll #27](reviewprotokoll-27.md)) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Adresse `/`, keine Weiterleitung; Link „Anmelden“ sichtbar, kein Anmeldestatus | ja |
| 2 | Tabellenzeilen: Demo-Halle Nord / Flensburg, Demo-Halle Süd / Flensburg, Demo-Halle West / Heide; Auswahl „Alle Städte“; Optionen Alle Städte, Flensburg, Heide | ja |
| 3 | Adresse `/?stadt=Flensburg`; Auswahl bleibt „Flensburg“ | ja |
| 4 | Zeilen: Demo-Halle Nord / Flensburg, Demo-Halle Süd / Flensburg; Link „Filter zurücksetzen“ sichtbar | ja |
| 5 | Adresse `/?stadt=Heide`; Auswahl bleibt „Heide“ | ja |
| 6 | Zeile: Demo-Halle West / Heide | ja |
| 7 | Adresse `/`; Auswahl „Alle Städte“; drei Hallen; kein Zurücksetzen-Link | ja |
| 8 | Adresse `/?stadt=Kiel`; keine Hallenzeile; Hinweis „Keine Halle gefunden. Bitte eine andere Stadt wählen oder den Filter zurücksetzen.“; Link „Filter zurücksetzen“ sichtbar | ja |

**Ergebnis des automatisierten Laufs:** 8 von 8 Schritten wie erwartet. Die menschliche Ausführung im sichtbaren Browser (Tabelle oben) bleibt offen.

**Hinweise:**
- Der automatisierte Lauf ersetzt nicht den Blick einer Person auf Darstellung und Verständlichkeit.
- Die Startdaten enthalten keine Stadt ohne Halle. Das leere Ergebnis (Schritt 8) ist deshalb nur über die Adresse erreichbar, nicht über das Auswahlfeld.
- AT-02 misst keine Antwortzeiten; NFR-01 betrifft die Zeitfensteranzeige (#28).

## AT-03 – Zeitfenster und Belegungsstatus (REQ-03)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-03.1, REQ-03.2; AK-03.1, AK-03.2; US-03; UC-03 mit Alternativszenario 3a und Nachbedingung „keine Buchung“; NFR-01 (informativ); Issue #28 |
| Automatisierte Entsprechung | TC-68 bis TC-85 ([testfaelle.md](testfaelle.md), Abschnitt 3.3) |
| Umgebung | Betriebssystem: offen · Browser und Version: offen · Python: offen · Commit-Hash: offen |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK`; nicht angemeldet (Gast). Testbuchungen werden mit einem SQLite-Werkzeug direkt in diese Testdatenbank geschrieben, weil das Buchen erst mit #29 umgesetzt wird |
| Testdaten | Demo-Halle Nord (Halle 1) und Demo-Halle Süd (Halle 2); 10.12.2026 und 11.12.2026; Testbuchungen für Halle 1 am 10.12.2026 |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/` als Gast öffnen | Hallenübersicht; je Halle ein Link „Zeitfenster anzeigen“ | offen | offen |
| 2 | Bei „Demo-Halle Nord“ „Zeitfenster anzeigen“ wählen | Seite „Zeitfenster: Demo-Halle Nord (Flensburg)“ mit Datumsfeld und Hinweis „Bitte ein Datum wählen.“ | offen | offen |
| 3 | Datum 10.12.2026 wählen und „Anzeigen“ betätigen | Adresse endet auf `?datum=2026-12-10`; „Datum: 10.12.2026“ | offen | offen |
| 4 | Zeitfenster ansehen | Fünf Zeitfenster 17:00–18:00 bis 21:00–22:00, alle „frei“ (AK-03.1) | offen | offen |
| 5 | Testbuchung Halle 1, 10.12.2026, Zeitfenster 2 in die Testdatenbank schreiben | Eine Buchung vorhanden | offen | offen |
| 6 | Seite neu laden | 18:00–19:00 „belegt“ (AK-03.2) | offen | offen |
| 7 | Übrige Zeitfenster ansehen | Die anderen vier „frei“ | offen | offen |
| 8 | Zeitfenster 1, 3, 4 und 5 ebenso buchen, Seite neu laden | Alle fünf „belegt“, keine Fehlermeldung (UC-03 3a) | offen | offen |
| 9 | Demo-Halle Süd am 10.12.2026 und Demo-Halle Nord am 11.12.2026 öffnen | Jeweils alle fünf „frei“ | offen | offen |
| 10 | Buchungen in der Testdatenbank vor und nach weiteren Abrufen vergleichen | Unverändert fünf Buchungen; die Anzeige ändert nichts | offen | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| offen | offen | offen | – |

### AT-03 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026, 00:22 Uhr Ortszeit |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol |
| Werkzeug | Skript nur mit der Python-Standardbibliothek (Grundgerüst aus AT-01/AT-02), außerhalb des Repositorys im Scratchpad; keine neue Projektabhängigkeit. Klicks auf den Hallenlink und „Anzeigen“, Datum per JavaScript im Datumsfeld gesetzt; Testbuchungen mit `sqlite3` direkt in die isolierte Datenbank geschrieben |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; Start mit `flask --app hallenbuchung run` (Port 5059); zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad über `HALLENBUCHUNG_DATENBANK` |
| Codestand | Branch `req-03-zeitfenster`, Arbeitsstand vor dem Commit auf Basis `8c28c23` (Prüfgegenstand im [Reviewprotokoll #28](reviewprotokoll-28.md)) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Gaststatus; Titel „Hallenübersicht“; Links `/hallen/1/zeitfenster`, `/hallen/2/zeitfenster`, `/hallen/3/zeitfenster` | ja |
| 2 | Adresse `/hallen/1/zeitfenster`; Titel „Zeitfenster: Demo-Halle Nord (Flensburg)“; Hinweis „Bitte ein Datum wählen.“ | ja |
| 3 | Adresse `/hallen/1/zeitfenster?datum=2026-12-10`; „Datum: 10.12.2026“; 0 Buchungen in der Datenbank | ja |
| 4 | Zeiten 17:00–18:00, 18:00–19:00, 19:00–20:00, 20:00–21:00, 21:00–22:00; alle „frei“ | ja |
| 5 | Testbuchung Halle 1, 10.12.2026, Zeitfenster 2 geschrieben | ja |
| 6 | Nach dem Neuladen 18:00–19:00 „belegt“ | ja |
| 7 | Status frei, belegt, frei, frei, frei | ja |
| 8 | Nach vier weiteren Testbuchungen alle fünf „belegt“; keine Fehlermeldung | ja |
| 9 | Demo-Halle Süd am 10.12.2026 und Demo-Halle Nord am 11.12.2026: jeweils alle fünf „frei“ | ja |
| 10 | Fünf Buchungen vor und nach drei weiteren Abrufen (gültig, ungültiges Datum, unbekannte Halle) identisch | ja |

**Zusätzliche Beobachtungen:** `?datum=2026-02-30` zeigt „Ungültiges Datum. Bitte ein Datum im Format JJJJ-MM-TT wählen.“ ohne Zeitfenster; Halle 999 zeigt „Diese Halle gibt es nicht.“ ohne Zeitfenster. **Informative Browsermessung NFR-01:** Nach Auffüllen auf 1.000 Buchungen zehnmal neu geladen; Navigation bis `loadEventEnd` Median 9,7 ms, Maximum 10,3 ms (Einzelwerte im [Reviewprotokoll #28](reviewprotokoll-28.md), Abschnitt 4).

**Ergebnis des automatisierten Laufs:** 10 von 10 Schritten wie erwartet. Die menschliche Ausführung im sichtbaren Browser (Tabelle oben) bleibt offen.

**Hinweise:**
- Der automatisierte Lauf ersetzt nicht den Blick einer Person auf Darstellung und Verständlichkeit.
- Testbuchungen entstehen bis #29 nur direkt in der Testdatenbank, nie in einer lokal genutzten Datenbank.

---

**KI-Nutzung:** Testentwurf AT-01 und automatisierter Browserlauf mit Claude Code (Opus) am 06.12.2026 nach dem freigegebenen Implementierungsplan zu #26. Testentwurf AT-02 und automatisierter Browserlauf mit Claude Code (Opus) am 06.12.2026 nach dem Arbeitsauftrag zu #27. Testentwurf AT-03 und automatisierter Browserlauf mit Claude Code (Opus) am 07.12.2026 nach dem Arbeitsauftrag zu #28. Die menschliche Ausführung im Browser und die Eintragung ihrer Ergebnisse erfolgen durch den Projektverantwortlichen.
