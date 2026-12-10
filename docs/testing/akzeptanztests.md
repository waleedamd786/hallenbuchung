# Akzeptanztests – HallenBuchung

**Stand:** 10.12.2026 (automatisierte Läufe und menschliche Ausführung der Browserschritte zu Issue #36). Diese Datei beschreibt manuelle Akzeptanztests im Browser. Sie ergänzen die automatisierten Testfälle in [testfaelle.md](testfaelle.md) um die Sicht der Nutzerin bzw. des Nutzers. Erwartete Ergebnisse stammen aus den Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)), den Use Cases ([04-2](../requirements/04-2-use-cases.md)) und den dokumentierten Entscheidungen des Projektverantwortlichen.

**Regel:** Die Spalten „Tatsächliches Ergebnis“, „Urteil“, „Prüfer“ und „Datum“ gelten für die **menschliche** Ausführung und werden ausschließlich von der Person ausgefüllt, die den Test selbst im Browser durchführt. Solange dort „offen“ steht, ist die menschliche Ausführung nicht erfolgt. Automatisierte Browserläufe werden getrennt davon dokumentiert und gelten nicht als menschliche Prüfung. Die menschlichen Einträge vom 10.12.2026 beruhen auf den Angaben des Projektverantwortlichen zu seiner eigenen Ausführung; Claude Code hat sie nur übertragen. „Teilweise bestanden“ heißt: Der ausgeführte Teil entsprach dem Erwarteten, ein Teil des Erwarteten wurde nicht gesondert geprüft. „Nachträglich bestätigt“ heißt: Der Projektverantwortliche hat den Schritt persönlich durchgeführt und als erfolgreich bestätigt, aber keine Einzelbeobachtung berichtet. „Abgewandelt“ heißt: gleiche Äquivalenzklasse mit anderen Daten (z. B. 17:00–18:00 am 11.12.2026 statt 18:00–19:00).

## AT-01 – Anmelden und Abmelden (REQ-01)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-01.1, REQ-01.2; AK-01.1 (Anmeldestatus), AK-01.2; UC-01 mit Alternativszenario 3a; NFR-03; Entscheidungen zu #26: Abmelden, E-Mail-Normalisierung, neutrale Meldung, SECRET_KEY aus der Umgebung |
| Automatisierte Entsprechung | TC-45 bis TC-57 ([testfaelle.md](testfaelle.md), Abschnitt 3.1) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Abhängigkeiten aus `requirements-dev.txt` installiert; keine lokale Datenbank aus älteren Ständen (siehe README); Start im Projektverzeichnis wie im README beschrieben, mit gesetzter Umgebungsvariable `HALLENBUCHUNG_SECRET_KEY` |
| Testdaten | Fiktive Demo-Konten aus dem README (`demo1@example.test` / `Demo1-Passwort!`) |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/anmelden` öffnen | Formular mit Feldern „E-Mail-Adresse“ und „Passwort“; Kopfzeile zeigt den Link „Anmelden“ | Anmeldeformular genutzt; Link „Anmelden“ in der Navigation sichtbar | bestanden |
| 2 | `demo1@example.test` mit falschem Passwort anmelden | Hinweis „E-Mail-Adresse oder Passwort ist nicht korrekt.“; weiterhin Gast (AK-01.2, UC-01 3a) | Falsches Passwort abgelehnt; weiterhin Gast | bestanden |
| 3 | Unbekannte Adresse `nobody@example.test` mit beliebigem Passwort | Derselbe Hinweis wie in Schritt 2; weiterhin Gast | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 4 | `Demo1@Example.test` (Großbuchstaben) mit `Demo1-Passwort!` anmelden | Weiterleitung auf die Startseite; Kopfzeile „Angemeldet als demo1@example.test“ und Schaltfläche „Abmelden“ (AK-01.1, Anmeldestatus) | Anmeldung mit korrekten Zugangsdaten erfolgreich; Schreibweise mit Großbuchstaben zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 5 | Seite neu laden | Weiterhin angemeldet | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 6 | „Abmelden“ betätigen | Weiterleitung auf die Startseite; Gaststatus, Link „Anmelden“ sichtbar | Abmelden erfolgreich; Wechsel zwischen beiden Demokonten erfolgreich | bestanden |
| 7 | Zurück-Taste des Browsers, danach Seite neu laden | Nach dem Neuladen weiterhin Gast | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 8 | Anwendung ohne gesetzte Umgebungsvariable `HALLENBUCHUNG_SECRET_KEY` starten | Kein Start; Fehlermeldung „Kein SECRET_KEY gesetzt. Bitte die Umgebungsvariable HALLENBUCHUNG_SECRET_KEY setzen.“ | Nicht menschlich geprüft (nur automatisiert, AT-01-Browserlauf und TC-57) | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritt 8 (Start ohne SECRET_KEY) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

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
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet; nicht angemeldet (Gast); Startdaten unverändert |
| Testdaten | Die 30 realen Hallen aus den Startdaten in sechs Städten; Flensburg (3 Hallen: Dreifeldhalle Altes Gymnasium, Eineinhalbfeldhalle Auguste-Viktoria-Schule, Dreifeldhalle Hannah-Arendt-Schule) und Heide (5 Hallen); „Hamburg“ als Stadt ohne Halle. Erwartete Hallen vorab in `schema.sql` bzw. [hallendaten-quellen.md](../requirements/hallendaten-quellen.md) nachsehen |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/` als Gast öffnen | Hallenübersicht ohne Weiterleitung zur Anmeldung; Kopfzeile zeigt den Link „Anmelden“ (UC-02) | Startseite als Gast mit Logo, Navigation und Hinweis zum Studienprojekt | bestanden |
| 2 | Liste ansehen | 30 Hallen mit Name und Stadt, keine „Demo-Halle“; Auswahlfeld „Stadt“ steht auf „Alle Städte“ (AK-02.1) | 30 reale Hallen, sechs Städte | bestanden |
| 3 | Im Feld „Stadt“ „Flensburg“ wählen und „Filtern“ betätigen | Adresse endet auf `/?stadt=Flensburg&plz=` (leeres PLZ-Feld = kein PLZ-Filter, REQ-02.4); „Flensburg“ bleibt ausgewählt | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 4 | Liste ansehen | Nur die drei Flensburger Hallen laut Testdaten; Link „Filter zurücksetzen“ sichtbar (AK-02.2) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 5 | „Heide“ wählen und „Filtern“ betätigen | Adresse endet auf `/?stadt=Heide&plz=`; „Heide“ bleibt ausgewählt | Filter „Heide“ angewendet; Adresszeile zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 6 | Liste ansehen | Nur die fünf Hallen in Heide (AK-02.2) | Genau fünf Hallen in Heide | bestanden |
| 7 | „Filter zurücksetzen“ betätigen | Adresse `/`; wieder alle 30 Hallen; „Alle Städte“ ausgewählt | Wieder alle 30 Hallen; Adresszeile nicht gesondert dokumentiert | bestanden |
| 8 | `http://127.0.0.1:5000/?stadt=Hamburg` aufrufen | Keine Hallenkarte; verständlicher Hinweis „Keine Halle gefunden …“; Filter „Hamburg“ genannt; Link „Filter zurücksetzen“ (UC-08 3a) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich): alle Schritte bestanden, keine Abweichung | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

**Änderung 09.12.2026 (#75, Entfernen der Demo-Hallen):** Seit dem Abschlusskorrekturauftrag zu #75 enthalten die Startdaten nur noch die 30 realen Hallen. Testdaten und erwartete Ergebnisse der Schritte 2 bis 8 sind deshalb an die realen Hallen angepasst. Bisher erwartet: drei Demo-Hallen (Schritte 2, 4, 6, 7), Adressen ohne `&plz=` (Schritte 3, 5; das leere Feld sendet der Browser seit #73 mit) und „Kiel“ als Stadt ohne Halle (Schritt 8; seit #71 hat Kiel sechs Hallen). Geprüft werden dieselben Eigenschaften in derselben Schrittfolge; kein Schritt wurde gestrichen. Der historische Lauf vom 06.12.2026 unten bleibt unverändert.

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
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK`; nicht angemeldet (Gast). Testbuchungen werden mit einem SQLite-Werkzeug direkt in diese Testdatenbank geschrieben, weil das Buchen erst mit #29 umgesetzt wird |
| Testdaten | Dreifeldhalle Altes Gymnasium (Halle 4) und Eineinhalbfeldhalle Auguste-Viktoria-Schule (Halle 5), beide Flensburg; 10.12.2026 und 11.12.2026; Testbuchungen für Halle 4 am 10.12.2026 |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | `http://127.0.0.1:5000/` als Gast öffnen | Hallenübersicht; je Halle (30) ein Link „Zeitfenster anzeigen“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 2 | Bei „Dreifeldhalle Altes Gymnasium“ „Zeitfenster anzeigen“ wählen | Seite mit der Überschrift „Dreifeldhalle Altes Gymnasium“ und der Anschrift „Selckstraße 1, 24937 Flensburg“, Datumsfeld und Hinweis „Bitte ein Datum wählen.“ | Zeitfensterseite der Dreifeldhalle Altes Gymnasium geöffnet | bestanden |
| 3 | Datum 10.12.2026 wählen und „Anzeigen“ betätigen | Adresse endet auf `?datum=2026-12-10`; „Datum: 10.12.2026“ | Abgewandelt: 11.12.2026 statt 10.12.2026 gewählt; Adresszeile zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 4 | Zeitfenster ansehen | Fünf Zeitfenster 17:00–18:00 bis 21:00–22:00, alle „frei“ (AK-03.1) | 11.12.2026: fünf freie Zeitfenster 17:00–22:00 in zeitlicher Reihenfolge | bestanden |
| 5 | Testbuchung Halle 4, 10.12.2026, Zeitfenster 2 in die Testdatenbank schreiben | Eine Buchung vorhanden | Nicht menschlich geprüft: Datenbankprüfung (technische Sonderprüfung); Belegung stattdessen über eine eigene Buchung (AT-04) erzeugt | offen |
| 6 | Seite neu laden | 18:00–19:00 „belegt“ (AK-03.2) | Abgewandelt: gebuchtes Zeitfenster 17:00–18:00 als belegt angezeigt | bestanden |
| 7 | Übrige Zeitfenster ansehen | Die anderen vier „frei“ | Die übrigen vier Zeitfenster frei | bestanden |
| 8 | Zeitfenster 1, 3, 4 und 5 ebenso buchen, Seite neu laden | Alle fünf „belegt“, keine Fehlermeldung (UC-03 3a) | Nicht menschlich geprüft: Datenbankprüfung (technische Sonderprüfung), nur automatisiert (Schritte 5 und 8 schreiben direkt in die Testdatenbank) | offen |
| 9 | Eineinhalbfeldhalle Auguste-Viktoria-Schule am 10.12.2026 und Dreifeldhalle Altes Gymnasium am 11.12.2026 öffnen | Jeweils alle fünf „frei“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 10 | Buchungen in der Testdatenbank vor und nach weiteren Abrufen vergleichen | Unverändert fünf Buchungen; die Anzeige ändert nichts | Nicht menschlich geprüft: Datenbankprüfung (technische Sonderprüfung), nur automatisiert | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritte 5, 8 und 10 (Datenbankprüfungen) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

**Änderung 09.12.2026 (#75, Entfernen der Demo-Hallen):** Seit dem Abschlusskorrekturauftrag zu #75 enthalten die Startdaten nur noch die 30 realen Hallen. Statt Demo-Halle Nord und Süd (Halle 1 und 2) werden die realen Hallen 4 und 5 verwendet; Schritt 1 erwartet 30 statt drei Links, Schritt 2 die seit #75 gestaltete Überschrift mit Anschrift. Geprüfte Eigenschaften und Schrittfolge sind unverändert; der historische Lauf unten bleibt unverändert.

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
- Seit #29 zeigt die Zeitfensterseite zusätzlich Datumslinks und, für Angemeldete, Buchen-Buttons; die Schritte von AT-03 gelten unverändert.

## AT-04 – Zeitfenster buchen (REQ-04)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-04.1 bis REQ-04.4; AK-04.1 bis AK-04.3 und AK-04.5 bis AK-04.7; US-04; UC-04 mit 2a, 3a (vergangener Tag) und 4a (bereits belegt); NFR-02 (Klickzahl); Issue #29. AK-04.4 (Gleichzeitigkeit) ist im Browser nicht verlässlich nachstellbar und wird mit TC-93/TC-94 automatisiert geprüft |
| Automatisierte Entsprechung | TC-01 bis TC-08, TC-22, TC-86 bis TC-98 ([testfaelle.md](testfaelle.md), Abschnitt 3.4); TC-99 bis TC-105 zu REQ-04.4 (Abschnitt 3.5) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK`; zwei Browserfenster bzw. ein normales und ein privates Fenster (für demo1 und demo2) |
| Testdaten | Fiktive Demo-Konten demo1 und demo2 (README); Dreifeldhalle Altes Gymnasium (Halle 4; bis #75: Demo-Halle Nord, Halle 1); ein Tag aus der Datums-Schnellauswahl, an dem noch nichts gebucht ist |
| Zählweise NFR-02 | Startpunkt ist die Hallenübersicht, die nach erfolgreicher Anmeldung automatisch erscheint. Gezählt wird jeder Mausklick bis zur sichtbaren Bestätigung, auch die Datumsauswahl. Nicht gezählt werden die Anmeldung selbst und Scrollen |
| Datum bei Schritt 11 bis 13 | Beim Start wie im README gilt das tatsächliche heutige Datum in Europe/Berlin. „Gestern“ und „morgen“ beziehen sich darauf; das feste Szenariodatum 10.12.2026 aus AK-04.5 bis AK-04.7 lässt sich nur über die Konfiguration `HEUTE` vorgeben (automatisierter Lauf unten) |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | Im Fenster A als demo1 anmelden | Hallenübersicht; „Angemeldet als demo1@example.test“. **Ab hier Klicks zählen** | Anmeldung erfolgreich; Klickzahl nicht berichtet, Einhaltung von höchstens 3 Klicks bestätigt; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 2 | Bei „Dreifeldhalle Altes Gymnasium“ „Zeitfenster anzeigen“ klicken | Zeitfensterseite mit Datumsfeld und sieben Datumslinks ab heute; noch keine Buchen-Buttons | Zeitfensterseite geöffnet; Datumslinks zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 3 | Einen Datumslink klicken | Fünf Zeitfenster, alle „frei“, jeweils mit Button „Buchen“ | 11.12.2026: fünf freie Zeitfenster mit „Buchen“ | bestanden |
| 4 | Bei 18:00–19:00 „Buchen“ klicken | Ohne Zwischenseite zurück auf derselben Ansicht; Meldung „Das Zeitfenster wurde für Sie gebucht.“; 18:00–19:00 „belegt“ ohne Button (AK-04.1). **Klickzahl notieren (Soll: höchstens 3)** | Abgewandelt: 17:00–18:00 gebucht; Bestätigung angezeigt; Zeitfenster belegt, kein Buchen-Button mehr; Klickzahl nicht berichtet, Einhaltung von höchstens 3 Klicks bestätigt; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 5 | Seite neu laden (F5) | Keine erneute Meldung; weiterhin genau diese eine Buchung (kein erneutes Absenden) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 6 | Im Fenster B als demo2 anmelden, dieselbe Halle und denselben Tag öffnen | 18:00–19:00 „belegt“ ohne Button; 19:00–20:00 „frei“ | Zweites Konto sieht 17:00–18:00 als belegt | bestanden |
| 7 | Fenster B offen lassen; in Fenster A 19:00–20:00 buchen; danach in Fenster B bei 19:00–20:00 „Buchen“ klicken | Fenster B: Hinweis „Das Zeitfenster ist bereits belegt …“; 19:00–20:00 „belegt“; die Buchung von demo1 bleibt bestehen (AK-04.2) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht); echte gleichzeitige HTTP-Anfragen (AK-04.4) davon unberührt, nur automatisiert | bestanden |
| 8 | In Fenster B abmelden und die Zeitfensterseite desselben Tages öffnen | Keine Buchen-Buttons; Hinweis „Zum Buchen bitte anmelden.“ (AK-04.3) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 9 | Als Gast die Adresse `…/hallen/4/zeitfenster/5/buchen?datum=<Tag>` direkt aufrufen | „Method Not Allowed“; keine Buchung | Nicht menschlich geprüft: manipulierte HTTP-Anfrage nur automatisiert | offen |
| 10 | Buchungen in der Testdatenbank prüfen | Genau zwei Buchungen, beide von demo1; keine fremde Buchung verändert | Nicht menschlich geprüft: Datenbankprüfung (technische Sonderprüfung), nur automatisiert | offen |
| 11 | Als demo1 anmelden, bei „Dreifeldhalle Altes Gymnasium“ im Datumsfeld den gestrigen Tag wählen, „Anzeigen“, dann bei 18:00–19:00 „Buchen“ klicken | Meldung „Vergangene Tage können nicht gebucht werden.“; 18:00–19:00 bleibt „frei“; keine neue Buchung (AK-04.5, Oberfläche) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 12 | Ersten Datumslink (heute) wählen und ein freies Zeitfenster buchen | Bestätigung; Zeitfenster „belegt“ (AK-04.6) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 13 | Zweiten Datumslink (morgen) wählen und 18:00–19:00 buchen | Bestätigung; Zeitfenster „belegt“; die bisherigen Buchungen unverändert (AK-04.7) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |

| Gesamturteil | Klickzahl NFR-02 | Prüfer | Datum | Anmerkungen |
|---|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritte 9 (direkte HTTP-Anfrage) und 10 (Datenbankprüfung) | Klickzahl nicht berichtet; Einhaltung von höchstens 3 Klicks mit Schritt 4 bestätigt (automatisiert 3 Klicks) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

### AT-04 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

Dieser Lauf betrifft den Stand vor REQ-04.4. Den aktuellen Lauf mit AK-04.5 bis AK-04.7 beschreibt der nächste Abschnitt.

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026, etwa 00:55 Uhr Ortszeit; Wiederholung nach der Korrektur R29-16 um etwa 01:12 Uhr mit identischem Ergebnis; Systemdatum 07.12.2026 |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`, Fenster 1280 × 900) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol |
| Werkzeug | Skript nur mit der Python-Standardbibliothek (Grundgerüst aus AT-01), außerhalb des Repositorys im Scratchpad. **Klicks als echte Mausereignisse** (`Input.dispatchMouseEvent`, gedrückt und losgelassen auf der Elementmitte); Eingaben in Formularfelder über `Input.insertText`. Der zweite Nutzer in Schritt 7 bucht über einen eigenen HTTP-Client mit eigener Session gegen dieselbe laufende Anwendung |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; Start mit `flask --app hallenbuchung run` (Port 5070; Port 5060 sperrt Chrome als unsicheren Port); zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `req-04-buchung`, Arbeitsstand vor dem Commit auf Basis `50f9e7d` (Prüfgegenstand im [Reviewprotokoll #29](reviewprotokoll-29.md)) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Anmeldung demo1 → Adresse `/`, Titel „Hallenübersicht“, „Angemeldet als demo1@example.test“ (Startpunkt NFR-02) | ja |
| 2 | Klick 1 auf den Hallenlink (Nord) → `/hallen/1/zeitfenster`; sieben Datumslinks 07.12. bis 13.12.; keine Buchen-Buttons | ja |
| 3 | Klick 2 auf den Datumslink 07.12. → `?datum=2026-12-07`; alle fünf „frei“; fünf Buchen-Buttons | ja |
| 4 | Klick 3 auf „Buchen“ bei 18:00–19:00 → dieselbe Ansicht; Meldung „Das Zeitfenster wurde für Sie gebucht.“; Zeitfenster 2 „belegt“, Button entfernt; **3 Klicks** | ja |
| 5 | Datenbank vorher leer, nachher genau `(1, 2026-12-07, Nutzer 1, Halle 1, Nr. 2)` | ja |
| 6 | Neuladen: Datenbank unverändert, keine Meldung (kein doppeltes Speichern) | ja |
| 7 | demo2 öffnet die Ansicht (Nr. 3 „frei“); demo1 bucht Nr. 3 über HTTP; demo2 klickt „Buchen“ bei Nr. 3 → Hinweis „Das Zeitfenster ist bereits belegt. Bitte wählen Sie ein anderes freies Zeitfenster.“; Nr. 3 „belegt“; zwei Buchungen, beide Nutzer 1 | ja |
| 8 | demo2: verstecktes Feld `nutzer_id=1` per JavaScript in das Formular von Nr. 4 eingefügt, „Buchen“ geklickt → neue Buchung gehört Nutzer 2; die beiden Buchungen von Nutzer 1 unverändert | ja |
| 9 | GET auf `/hallen/1/zeitfenster/5/buchen?datum=2026-12-07` → „405 Method Not Allowed“; Datenbank unverändert | ja |
| 10 | Nach dem Abmelden: keine Buchen-Buttons, Anmeldehinweis sichtbar; Gast-POST mit gültigem CSRF-Token → Weiterleitung `/anmelden` mit „Zum Buchen bitte zuerst anmelden.“; Datenbank unverändert | ja |

**Klickpfad NFR-02 (gemessen):** Klick 1 Hallenlink „Zeitfenster anzeigen“ → Klick 2 Datumslink → Klick 3 „Buchen“. Ergebnis: **3 Klicks** nach der Anmeldung, Datumsauswahl mitgezählt. Der Weg über das Datumsfeld („Datum“ öffnen, Tag wählen, „Anzeigen“) braucht mehr Interaktionen und wurde nicht gezählt; er bleibt für Tage außerhalb der Schnellauswahl verfügbar (Reviewprotokoll #29, R29-02; die sieben Datumslinks hat der Projektverantwortliche am 07.12.2026 freigegeben, sie sind keine Buchungsbeschränkung).

**Ergebnis des automatisierten Laufs:** 10 von 10 Schritten wie erwartet. Datenbank-Endstand: drei Buchungen (Nr. 2 und 3 von Nutzer 1, Nr. 4 von Nutzer 2). Die menschliche Ausführung im sichtbaren Browser (Tabelle oben) bleibt offen.

**Hinweise:**
- Der automatisierte Lauf ersetzt nicht den Blick einer Person auf Darstellung, Verständlichkeit und die eigene Klickzählung.
- Schritt 8 und der Gast-POST in Schritt 10 sind Manipulationsversuche, die in der menschlichen Ausführung nicht nachgestellt werden müssen; sie sind zusätzlich durch TC-87 und TC-90 abgedeckt.

### AT-04 – Automatisierter Browserlauf mit REQ-04.4 (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026, etwa 10:55 Uhr Ortszeit; Systemdatum 07.12.2026, **Anwendungsdatum fest 10.12.2026** über `HEUTE` |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`, Fenster 1280 × 900) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol |
| Werkzeug | Skript des vorigen Laufs, um die Schritte 11 bis 13 erweitert, nur mit der Python-Standardbibliothek, außerhalb des Repositorys im Scratchpad. Klicks als echte Mausereignisse (`Input.dispatchMouseEvent`). Die direkte Anfrage in Schritt 12 sendet ein eigener HTTP-Client mit eigener Session und gültigem CSRF-Token ohne vorherigen Aufruf der Zeitfensterseite |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3, tzdata 2026.6. Start über ein kleines Startskript im Scratchpad, das `create_app({"HEUTE": …})` mit festem Datum aufruft und `app.run` auf Port 5070 startet; `flask run` kann `HEUTE` nicht setzen. Zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `req-04-buchung`, Arbeitsstand vor dem Commit auf Basis `a5e6306` (Prüfgegenstand im [Reviewprotokoll #29](reviewprotokoll-29.md), Abschnitt 7) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Anmeldung demo1 → `/`, Titel „Hallenübersicht“, „Angemeldet als demo1@example.test“ | ja |
| 2 | Klick 1 auf den Hallenlink (Nord) → sieben Datumslinks **10.12. bis 16.12.** (aus dem Anwendungsdatum, nicht aus dem Systemdatum 07.12.); keine Buchen-Buttons | ja |
| 3 | Klick 2 auf den Datumslink 10.12. → `?datum=2026-12-10`; alle fünf „frei“; fünf Buchen-Buttons | ja |
| 4 | Klick 3 auf „Buchen“ bei 18:00–19:00 → Meldung „Das Zeitfenster wurde für Sie gebucht.“; Nr. 2 „belegt“; **3 Klicks**. Buchung am heutigen Anwendungsdatum: **AK-04.6** | ja |
| 5 | Datenbank vorher leer, nachher genau `(1, 2026-12-10, Nutzer 1, Halle 1, Nr. 2)` | ja |
| 6 | Neuladen: Datenbank unverändert, keine Meldung | ja |
| 7 | demo2 klickt auf veralteter Ansicht „Buchen“ bei Nr. 3, die demo1 inzwischen gebucht hat → Hinweis „bereits belegt“; Nr. 3 „belegt“; zwei Buchungen von Nutzer 1 | ja |
| 8 | demo2 mit untergeschobenem Feld `nutzer_id=1` → neue Buchung gehört Nutzer 2; bisherige unverändert | ja |
| 9 | GET auf die Buchungsadresse → „405 Method Not Allowed“; Datenbank unverändert | ja |
| 10 | Gast: keine Buchen-Buttons, Anmeldehinweis; Gast-POST → `/anmelden` mit „Zum Buchen bitte zuerst anmelden.“; Datenbank unverändert | ja |
| 11 | **AK-04.5 über die Oberfläche:** demo1 öffnet Halle 1 am 09.12.2026; das Formular „Buchen“ für 18:00–19:00 wird angeboten; Klick → `?datum=2026-12-09` mit genau der Meldung „Vergangene Tage können nicht gebucht werden.“; Nr. 2 „frei“; Datenbank unverändert (3 Buchungen) | ja |
| 12 | **AK-04.5 als direkte HTTP-Anfrage:** eigener Client meldet sich als demo1 an und sendet sofort `POST /hallen/1/zeitfenster/2/buchen` mit `datum=2026-12-09` → Weiterleitung auf die Ansicht vom 09.12. mit dem Hinweis; Datenbank unverändert | ja |
| 13 | **AK-04.7:** demo1 wählt den Datumslink 11.12. und klickt „Buchen“ bei 18:00–19:00 → Bestätigung; Nr. 2 „belegt“; genau eine neue Buchung `(4, 2026-12-11, Nutzer 1, Halle 1, Nr. 2)`, die übrigen unverändert | ja |

**Ergebnis des automatisierten Laufs:** 13 von 13 Schritten wie erwartet. Klickpfad NFR-02 unverändert **3 Klicks** (Hallenlink, Datumslink, „Buchen“). Datenbank-Endstand: vier Buchungen (10.12.: Nr. 2 und 3 von Nutzer 1, Nr. 4 von Nutzer 2; 11.12.: Nr. 2 von Nutzer 1). Ein erster Versuch brach in Schritt 12 mit HTTP 400 ab: Das Skript hatte das CSRF-Token vor der Anmeldung gelesen, die Anmeldung leert aber die Session. Nach der Korrektur im Skript (Token nach der Anmeldung lesen) lief der vollständige Durchgang erneut von Schritt 1 an. Die Anwendung wurde dafür nicht geändert. Die menschliche Ausführung (Tabelle oben, Schritte 1 bis 13) bleibt offen.

## AT-05 – Eigene Buchungen verwalten (REQ-05)

| Angabe | Inhalt |
|---|---|
| Bezug | REQ-05.1 bis REQ-05.3; AK-05.1 bis AK-05.3; US-05; UC-05 mit 2a und 3a, UC-06 mit 2a, 2b und 3a; Issue #30 |
| Automatisierte Entsprechung | TC-09, TC-10, TC-106 bis TC-124 ([testfaelle.md](testfaelle.md), Abschnitt 3.6); Rückfrage TC-129 (Abschnitt 3.7) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK`; zwei Browserfenster mit getrennten Sitzungen, z. B. ein normales und ein privates Fenster (A: demo1, B: demo2) |
| Testdaten | Fiktive Demo-Konten demo1 und demo2 (README); Dreifeldhalle Altes Gymnasium (Halle 4; bis #75: Demo-Halle Nord, Halle 1); zwei Tage aus der Datums-Schnellauswahl |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | In Fenster B als demo2 anmelden und bei „Dreifeldhalle Altes Gymnasium“ am zweiten Datumslink 20:00–21:00 buchen | Bestätigung; Zeitfenster „belegt“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 2 | In Fenster A als demo1 anmelden und bei „Dreifeldhalle Altes Gymnasium“ am ersten Datumslink 18:00–19:00 buchen | Bestätigung „Das Zeitfenster wurde für Sie gebucht.“ | Abgewandelt: Buchung 17:00–18:00 am 11.12.2026 (siehe AT-04); Bestätigung angezeigt | bestanden |
| 3 | In Fenster A oben auf „Meine Buchungen“ klicken | Seite „Meine Buchungen“ | Seite „Meine Buchungen“ geöffnet | bestanden |
| 4 | Tabelle ansehen | Genau eine Zeile: „Dreifeldhalle Altes Gymnasium (Flensburg)“, das gebuchte Datum, „18:00–19:00“, Button „Stornieren“ (AK-05.1) | Eigene Buchung mit richtiger Halle, Datum und Uhrzeit | bestanden |
| 5 | Prüfen, ob die Buchung von demo2 erscheint | Weder das Datum noch 20:00–21:00 von demo2 sind zu sehen (AK-05.1) | Umgekehrt geprüft: das zweite Konto sieht die Buchung des ersten nicht in seiner Liste | bestanden |
| 6a | „Stornieren“ klicken und in der Rückfrage „Abbrechen“ wählen | Rückfrage „Möchtest du diese Buchung wirklich stornieren?“; nach dem Abbrechen keine Meldung, die Buchung steht weiter in der Übersicht (R30-09) | Rückfrage erscheint; „Abbrechen“ lässt die Buchung bestehen | bestanden |
| 6b | Erneut „Stornieren“ klicken und die Rückfrage mit „OK“ bestätigen | Meldung „Die Buchung wurde storniert. Das Zeitfenster ist wieder frei.“ (AK-05.2) | Buchung storniert; Stornierungsbestätigung angezeigt | bestanden |
| 7 | Übersicht ansehen | Keine Buchung mehr; Hinweis „Sie haben derzeit keine Buchungen.“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 8 | Zeitfenster der Halle am selben Tag öffnen | 18:00–19:00 „frei“ mit Button „Buchen“ (AK-05.2) | Zeitfenster wieder frei und erneut buchbar | bestanden |
| 9 | Optional, nur mit Entwicklerwerkzeugen: in Fenster A die Formularadresse eines Stornieren-Buttons auf die ID der Buchung von demo2 ändern und absenden | Meldung „Diese Buchung kann nicht storniert werden. Sie besteht nicht mehr oder gehört nicht zu Ihrem Konto.“; keine Daten von demo2 (AK-05.3) | Nicht menschlich geprüft: manipulierte HTTP-Anfrage nur automatisiert | offen |
| 10 | In Fenster B „Meine Buchungen“ und die Zeitfenster am zweiten Tag öffnen | Buchung von demo2 unverändert; 20:00–21:00 weiterhin „belegt“ (AK-05.3) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 11 | In Fenster A abmelden und `…/buchungen` direkt aufrufen | Weiterleitung zur Anmeldung mit „Bitte zuerst anmelden, um Ihre Buchungen zu verwalten.“; kein Menüpunkt „Meine Buchungen“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 12 | Optional: „Meine Buchungen“ auf einem Smartphone oder in schmaler Fensterbreite öffnen | Tabelle und Button ohne waagerechtes Scrollen erreichbar | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht); kein echtes Smartphone (schmale Fensterbreite) | bestanden |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritt 9 (manipulierte HTTP-Anfrage) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

### AT-05 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026, vor dem Abschlusslauf; Systemdatum 07.12.2026, **Anwendungsdatum fest 10.12.2026** über `HEUTE`, weil die Schritte feste Tage verwenden |
| Browser | Google Chrome 158.0.8127.108 im Headless-Modus (`--headless=new`, Fenster 1280 × 900) mit eigenem, temporärem Profil; gesteuert über das Chrome DevTools Protocol. **Nutzer A, Nutzer B und der Gast arbeiten in getrennten Browser-Kontexten** (`Target.createBrowserContext`, eigene Cookies und Sessions) |
| Werkzeug | Skript nur mit der Python-Standardbibliothek auf Grundlage des AT-04-Skripts, außerhalb des Repositorys im Scratchpad. Klicks als echte Mausereignisse (`Input.dispatchMouseEvent`); Eingaben über `Input.insertText`. Der Datenbankzustand wurde nach den Schritten direkt per SQL gelesen |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3, tzdata 2026.6; Start über das Startskript aus AT-04 (`create_app({"HEUTE": …})`, Port 5070); zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `req-05-buchungsverwaltung`, Arbeitsstand vor dem Commit auf Basis `370c897` (Prüfgegenstand im [Reviewprotokoll #30](reviewprotokoll-30.md)) |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Anmeldung demo1 (Kontext A) → `/`, „Angemeldet als demo1@example.test“. Vorbedingung: demo2 (Kontext B) bucht über die Oberfläche Nord, 11.12.2026, Nr. 4 (20:00–21:00) | ja |
| 2 | demo1 klickt Hallenlink, Datumslink 10.12. und „Buchen“ bei 18:00–19:00 → Bestätigung; Datenbank `(1, 2026-12-11, Nutzer 2, Halle 1, Nr. 4)`, `(2, 2026-12-10, Nutzer 1, Halle 1, Nr. 2)` | ja |
| 3 | Klick auf „Meine Buchungen“ im Kopf → `/buchungen` | ja |
| 4 | Genau eine Zeile: ID 2, „Demo-Halle Nord (Flensburg)“, „10.12.2026“, „18:00–19:00“ (AK-05.1) | ja |
| 5 | Buchung von demo2 (ID 1, 11.12.2026, 20:00–21:00) kommt im Seitentext nicht vor (AK-05.1) | ja |
| 6 | Klick auf „Stornieren“ → `/buchungen`, Meldung „Die Buchung wurde storniert. Das Zeitfenster ist wieder frei.“; Buchung 2 nicht mehr in der Datenbank (AK-05.2) | ja |
| 7 | Übersicht ohne Zeilen; Hinweis „Sie haben derzeit keine Buchungen.“ | ja |
| 8 | Zeitfensteransicht Nord, 10.12.2026: Nr. 2 „frei“ mit Buchen-Formular (AK-05.2) | ja |
| 9 | Manipulierter Versuch: Im Browser von demo1 wird ein Formular mit dem gültigen CSRF-Token von demo1, der Adresse `/buchungen/1/stornieren` (Buchung von demo2) und einem untergeschobenen Feld `nutzer_id=2` erzeugt und per Mausklick abgeschickt → `/buchungen` mit „Diese Buchung kann nicht storniert werden. …“; keine Daten von demo2 im Seitentext (AK-05.3) | ja |
| 10 | Datenbank unverändert `(1, 2026-12-11, Nutzer 2, Halle 1, Nr. 4)`; demo2 sieht seine Buchung weiterhin; Nr. 4 am 11.12. „belegt“ (AK-05.3) | ja |
| 11 | Gast (eigener Kontext) ruft `/buchungen` auf → `/anmelden` mit „Bitte zuerst anmelden, um Ihre Buchungen zu verwalten.“; kein Menüpunkt „Meine Buchungen“ | ja |
| 12 | Smartphone-Breite 390 × 844 (Geräteemulation): Übersicht von demo2 ohne waagerechtes Scrollen (`scrollWidth` 390 = Fensterbreite), Button „Stornieren“ vollständig sichtbar | ja |

**Ergebnis des automatisierten Laufs:** 12 von 12 Schritten wie erwartet. Datenbank-Endstand: eine Buchung (demo2, 11.12.2026, Nr. 4). AT-04 lief nach der Menüänderung als Regression erneut mit 13/13 Schritten und 3 Klicks. Die menschliche Ausführung (Tabelle oben) bleibt offen.

**Hinweise:**

- Die Schritte 6a und 6b kamen mit den Abschlusskorrekturen hinzu (R30-09); der erste automatisierte Lauf oben hatte noch einen Schritt 6 ohne Rückfrage.
- Schritt 9 ist ein Manipulationsversuch. In der menschlichen Ausführung ist er optional; automatisiert ist er zusätzlich mit TC-116 bis TC-120 abgedeckt.
- Die Gleichzeitigkeit zweier Stornierungen ist im Browser nicht verlässlich nachstellbar und wird mit TC-122 geprüft.

### AT-05 – Zweiter automatisierter Browserlauf nach den Abschlusskorrekturen (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026; Anwendungsdatum fest 10.12.2026 über `HEUTE`; Browser, Werkzeug und Umgebung wie im ersten Lauf, neue isolierte Datenbank |
| Codestand | Branch `req-05-buchungsverwaltung`, Arbeitsstand auf Basis von `b77feea` mit Rückfrage (R30-09) und Obergrenze der Pfad-IDs (R30-03) |
| Ergänzung des Skripts | Der native Dialog von `confirm()` wird über `Page.javascriptDialogOpening` erkannt und mit `Page.handleJavaScriptDialog` abgebrochen bzw. bestätigt. Gesendete Anfragen an `…/stornieren` werden über die Netzwerk-Ereignisse des DevTools-Protokolls gezählt |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 bis 5 | wie im ersten Lauf (Anmeldung, Buchung ID 2, Übersicht mit genau einer eigenen Zeile, Buchung von demo2 nicht sichtbar) | ja |
| 6a | Klick auf „Stornieren“ → Dialog vom Typ `confirm` mit dem Text „Möchtest du diese Buchung wirklich stornieren?“; Abbrechen → keine Anfrage an `/buchungen/2/stornieren`, keine Meldung, Zeile ID 2 weiterhin sichtbar, Datenbank unverändert | ja |
| 6b | Erneuter Klick, Dialog mit demselben Text, Bestätigen → genau eine Anfrage `POST /buchungen/2/stornieren`; Meldung „Die Buchung wurde storniert. …“; Buchung 2 nicht mehr in der Datenbank (AK-05.2) | ja |
| 7 bis 12 | wie im ersten Lauf (leere Übersicht, Zeitfenster wieder frei, manipulierter Versuch abgewiesen, Buchung von demo2 unverändert, Gast abgewiesen, Smartphone-Breite ohne waagerechtes Scrollen) | ja |

**Ergebnis:** 13 von 13 Schritten wie erwartet (1 bis 5, 6a, 6b, 7 bis 12). Datenbank-Endstand: eine Buchung (demo2, 11.12.2026, Nr. 4). Ein vorheriger Versuch desselben Laufs meldete bei 6b eine Abweichung, die vom Prüfskript kam und nicht von der Anwendung: Das Skript verwarf beim Warten auf das Laden der Seite das Netzwerkereignis, obwohl Meldung und Datenbank die Stornierung bereits zeigten. Nach der Korrektur des Skripts wurde der gesamte Lauf mit neuer Datenbank wiederholt. AT-04 lief als Regression erneut mit 13/13 Schritten und 3 Klicks. Die menschliche Ausführung bleibt offen.

## AT-06 – Reale Hallenstandorte (nachträgliche Erweiterung, Issue #71)

| Angabe | Inhalt |
|---|---|
| Bezug | Issue #71 (nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung); REQ-02.1, REQ-02.2, REQ-03.1, REQ-04.1, REQ-05.1, REQ-05.2; AK-02.1, AK-02.2, AK-04.1, AK-05.2; [hallendaten-quellen.md](../requirements/hallendaten-quellen.md) |
| Automatisierte Entsprechung | TC-130 bis TC-145 ([testfaelle.md](testfaelle.md), Abschnitt 3.8) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK` |
| Testdaten | Fiktives Demo-Konto demo1 (README); reale Hallen aus den Startdaten |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | Startseite als Gast öffnen | Hinweis „Diese Anwendung ist ein Studienprojekt. Die Hallenstandorte sind real, die Verfügbarkeiten und Buchungen werden ausschließlich simuliert.“; Tabelle mit den Spalten Halle, Stadt, PLZ, Adresse, Zeitfenster; 30 reale Hallen mit PLZ und Adresse, seit #75 keine Demo-Halle mehr (bis #75: zusätzlich 3 Demo-Hallen als „fiktive Demo-Halle ohne Anschrift“) | Hinweis zum Studienprojekt sichtbar; 30 reale Hallen | bestanden |
| 2 | Auswahlfeld „Stadt“ öffnen | Flensburg, Heide, Husum, Kiel, Neumünster und Rendsburg wählbar | Sechs Städte | bestanden |
| 3 | Nacheinander nach Husum, Kiel, Neumünster und Rendsburg filtern | Jeweils nur die Hallen dieser Stadt (1, 6, 8 bzw. 7) mit PLZ und Adresse | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 4 | Als demo1 anmelden, nach Rendsburg filtern, bei der ersten Halle „Zeitfenster anzeigen“ und den ersten Datumslink wählen | Fünf Zeitfenster 17:00 bis 22:00, alle „frei“; Hinweis weiterhin sichtbar | Abgewandelt: reale Halle Dreifeldhalle Altes Gymnasium (Flensburg) statt Rendsburg; fünf freie Zeitfenster; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 5 | Bei 18:00–19:00 „Buchen“ klicken | „Das Zeitfenster wurde für Sie gebucht.“; 18:00–19:00 „belegt“ | Abgewandelt: 17:00–18:00 gebucht; Bestätigung; belegt | bestanden |
| 6 | „Meine Buchungen“ öffnen | Eine Zeile mit der gebuchten realen Halle und Stadt, Datum und 18:00–19:00 | Buchung mit Halle, Datum und Uhrzeit aufgeführt | bestanden |
| 7 | „Stornieren“ klicken und die Rückfrage bestätigen | „Die Buchung wurde storniert. Das Zeitfenster ist wieder frei.“; keine Buchung mehr | Stornierung mit Rückfrage und Bestätigung | bestanden |
| 8 | Zeitfenster derselben Halle am selben Tag öffnen | 18:00–19:00 wieder „frei“ | Zeitfenster wieder frei | bestanden |
| 9 | Stichprobe: je Stadt eine Halle mit der Quelle in hallendaten-quellen.md vergleichen | Name, PLZ und Adresse stimmen mit der Quelle überein | Nicht ausdrücklich bestätigt: Quellenabgleich mit hallendaten-quellen.md, keine reine Browserprüfung | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritt 9 (Quellenabgleich, nicht ausdrücklich bestätigt) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

### AT-06 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026; **Anwendungsdatum fest 10.12.2026** über `HEUTE` (Startskript aus AT-04, Port 5070) |
| Browser und Werkzeug | Google Chrome 158.0.8127.108 headless (1280 × 900), gesteuert über das DevTools-Protokoll mit dem Skript aus AT-04/AT-05 (nur Standardbibliothek, außerhalb des Repositorys); echte Mausereignisse; Rückfrage über `Page.handleJavaScriptDialog` bestätigt; Datenbankzustand direkt per SQL gelesen |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `reale-hallendaten`, Arbeitsstand vor dem Commit auf Basis `f1a2892` |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Gast, `/`: 33 Zeilen, identisch mit der Tabelle `halle` (per SQL); Demo-Hallen mit „–“ und „fiktive Demo-Halle ohne Anschrift“; erste reale Zeile „Dreifeldhalle Altes Gymnasium, Flensburg, 24937, Selckstraße 1“; Hinweis auf das Studienprojekt einschließlich „keine Kooperation“ | ja |
| 2 | Auswahl: Flensburg, Heide, Husum, Kiel, Neumünster, Rendsburg | ja |
| 3 | Filter über Auswahlfeld und Klick auf „Filtern“: Husum 1, Kiel 6, Neumünster 8 (`/?stadt=Neum%C3%BCnster`), Rendsburg 7 Zeilen, jeweils identisch mit der Datenbank | ja |
| 4 | Anmeldung demo1, Filter Rendsburg, Hallenlink und Datumslink 10.12. → „Zeitfenster: Sporthalle BBZ am Nord-Ostsee-Kanal (Rendsburg)“, fünf Zeitfenster frei, fünf Buchen-Formulare | ja |
| 5 | „Buchen“ bei Nr. 2 → „Das Zeitfenster wurde für Sie gebucht.“; Datenbank `(1, 2026-12-10, Nutzer 1, Halle 19, Nr. 2)`; Nr. 2 „belegt“ | ja |
| 6 | „Meine Buchungen“: eine Zeile „Sporthalle BBZ am Nord-Ostsee-Kanal (Rendsburg)“, „10.12.2026“, „18:00–19:00“ | ja |
| 7 | „Stornieren“ → Dialog `confirm` „Möchtest du diese Buchung wirklich stornieren?“, bestätigt → genau eine Anfrage `POST /buchungen/1/stornieren`; Erfolgsmeldung; Datenbank leer | ja |
| 8 | Zeitfensteransicht Halle 19, 10.12.2026: Nr. 2 wieder „frei“ | ja |

**Ergebnis:** 8 von 8 Schritten wie erwartet. Schritt 9 (Quellenvergleich) ist eine menschliche Prüfung und wurde nicht automatisiert.

**Beobachtung ohne Sollwert:** In der Smartphone-Emulation (390 × 844) ist die Übersicht durch die zusätzlichen Spalten breiter als der Bildschirm (472 Pixel); der Browser verkleinert die Darstellung. Für die Übersicht gibt es keine Anforderung an schmale Bildschirme, und eine Gestaltung war nicht beauftragt (R71-06). Der Projektverantwortliche hat R71-06 am 07.12.2026 für das separate Issue zu professionellem und responsivem Webdesign vorgemerkt.

**Regression:** AT-04 (13/13, 3 Klicks) und AT-05 (13/13 einschließlich Rückfrage) liefen mit dem Stand von #71 erneut wie erwartet.

**Start der echten Anwendung mit bestehender Datenbank:**

- **Datenbank:** Im Scratchpad wurde eine Datenbank mit dem Schema und den Startdaten von `main` (vor #71) angelegt. Sie hatte die Spalten `id, name, stadt`, 3 Hallen und eine Buchung von demo2 für Demo-Halle West am 15.01.2027, Nr. 4.
- **Start:** Die Anwendung lief darauf wie im README mit `flask --app hallenbuchung run`, ausnahmsweise auf Port 5001, weil Port 5000 durch einen anderen, lokal laufenden Server belegt war.
- **Ergebnis:** Die Übersicht zeigte für demo1 33 Hallen mit PLZ und Adresse sowie den Hinweis. Die Datenbank hatte danach die Spalten `id, name, stadt, plz, adresse`, 33 Hallen und die unveränderte Buchung.
- **Belege:** Screenshots liegen im Scratchpad (nicht im Repository).

---

## AT-07 – Postleitzahlsuche (nachträgliche Erweiterung, Issue #73)

| Angabe | Inhalt |
|---|---|
| Bezug | Issue #73 (nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung); REQ-02.3 bis REQ-02.5; AK-02.3 bis AK-02.7; UC-09; Regression REQ-03.1, REQ-04.1, REQ-05.2 |
| Automatisierte Entsprechung | TC-146 bis TC-171 ([testfaelle.md](testfaelle.md), Abschnitt 3.9) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK` |
| Testdaten | Fiktives Demo-Konto demo1 (README); Hallen aus den Startdaten. Erwartete Treffer vorab in der Übersicht ohne Filter oder in `schema.sql` nachsehen, nicht aus der Suche übernehmen. |

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | Startseite als Gast öffnen | Alle 30 Hallen (bis #75 einschließlich der drei Demo-Hallen); Suchfeld „Postleitzahl“ leer mit Platzhalter „z. B. 25746“ | Alle 30 Hallen; Suchfeld zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 2 | „25746“ eingeben, „Filtern“ | Genau die Hallen mit PLZ 25746 laut Startdaten, keine Demo-Halle; Suchfeld zeigt 25746; „Gefiltert nach Postleitzahl: 25746“; Link „Filter zurücksetzen“ | PLZ 25746: genau fünf Hallen, kein Stadtfilter aktiv | bestanden |
| 3 | „99999“ eingeben, „Filtern“ | „Für Ihre Suche wurden keine Sporthallen gefunden.“; keine Tabelle | Keine Treffer; verständlicher Hinweis | bestanden |
| 4 | Nacheinander „2574“, „257466“, „25a46“, „abcde“ eingeben, jeweils „Filtern“ | Jeweils „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“; keine Tabelle, keine Fehlerseite; Eingabe bleibt im Feld | Abgewandelt: nur „123“ geprüft, verständliche Fehlermeldung; die vier genannten Eingaben zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 5 | Stadt „Kiel“ wählen, „24118“ eingeben, „Filtern“ | Nur Kieler Hallen mit 24118; beide aktiven Filter genannt | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 6 | Stadt „Heide“ wählen, „24768“ eingeben, „Filtern“ | „Für Ihre Suche wurden keine Sporthallen gefunden.“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 7 | „Filter zurücksetzen“ | Alle 30 Hallen; Stadt „Alle Städte“, Suchfeld leer, kein aktiver Filter | Zurücksetzen nach dem Stadtfilter: wieder alle 30 Hallen; nach PLZ-Suche zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 8 | Als demo1 anmelden, nach 25746 suchen, bei der ersten Halle „Zeitfenster anzeigen“ und den ersten Datumslink wählen | Fünf Zeitfenster, alle „frei“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 9 | Bei 18:00–19:00 „Buchen“ | „Das Zeitfenster wurde für Sie gebucht.“; 18:00–19:00 „belegt“ | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 10 | „Meine Buchungen“, „Stornieren“, Rückfrage bestätigen | „Die Buchung wurde storniert. Das Zeitfenster ist wieder frei.“; keine Buchung mehr | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 11 | Auf einem Smartphone das Suchfeld antippen | Ziffernblock als Bildschirmtastatur; Suche bedienbar | Nicht menschlich geprüft: kein echtes Smartphone | offen |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritt 11 (echtes Smartphone) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

### AT-07 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), 07.12.2026; **Anwendungsdatum fest 10.12.2026** über `HEUTE` (Startskript aus AT-04, Port 5070) |
| Browser und Werkzeug | Google Chrome 158.0.8127.108 headless (1280 × 900), gesteuert über das DevTools-Protokoll mit dem Skript aus AT-04/AT-05 (nur Standardbibliothek, außerhalb des Repositorys); Eingaben über `Input.insertText` in das Suchfeld, echte Mausklicks auf „Filtern“; HTTP-Status aus der Navigation Timing API; erwartete Treffer direkt per SQL aus der Datenbank |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `plz-suche`, Arbeitsstand vor dem Commit auf Basis `bf08a0e` |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | `/`: 33 Zeilen wie per SQL, Demo-Hallen 1 bis 3 enthalten; Feld mit Beschriftung „Postleitzahl“, Platzhalter „z. B. 25746“, `type="text"`, `inputmode="numeric"`, `autocomplete="postal-code"`; kein Link zum Zurücksetzen | ja |
| 2 | `/?stadt=&plz=25746`, Status 200: Hallen-IDs 7, 8, 9, 10, 11, identisch mit SQL; jede Zeile mit PLZ 25746; Suchfeld „25746“; „Gefiltert nach Postleitzahl: 25746“; Link zum Zurücksetzen | ja |
| 3 | „99999“: Status 200, keine Zeile, „Für Ihre Suche wurden keine Sporthallen gefunden.“ (per SQL: keine Halle mit 99999) | ja |
| 4 | „2574“, „257466“, „25a46“, „abcde“: jeweils Status 400, keine Zeile, „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“, Eingabe im Feld, `aria-invalid="true"` | ja |
| 5 | Kiel + 24118: IDs 14, 15, 18, identisch mit SQL; „Gefiltert nach Stadt: Kiel“ und „Gefiltert nach Postleitzahl: 24118“ | ja |
| 6 | Heide + 24768: Status 200, keine Zeile, Hinweis aus AK-02.5 (per SQL: 24768 nur in Rendsburg) | ja |
| 7 | Klick auf „Filter zurücksetzen“ → `/`, 33 Zeilen, beide Felder leer, kein aktiver Filter | ja |
| 8 | Anmeldung demo1, Suche 25746, erste Halle → „Zeitfenster: Helmut-Lanzke-Halle (Heide)“, Datumslink 10.12., fünf Zeitfenster frei | ja |
| 9 | „Buchen“ bei Nr. 2 → Erfolgsmeldung; Datenbank `(1, 2026-12-10, Nutzer 1, Halle 7, Nr. 2)`; Nr. 2 „belegt“ | ja |
| 10 | „Meine Buchungen“ → „Stornieren“ → Dialog `confirm` bestätigt → Erfolgsmeldung; Datenbank leer | ja |

**Ergebnis:** 10 von 10 automatisierten Schritten wie erwartet. Schritt 11 (Bildschirmtastatur auf einem echten Smartphone) ist eine menschliche Prüfung und wurde nicht automatisiert.

**Beobachtung ohne Sollwert:** In der Smartphone-Emulation (390 × 844) mit der Suche nach 25746 meldete der Browser eine Layoutbreite von 396 Pixeln bei 396 Pixeln Seitenbreite, also eine leicht verbreiterte Darstellung. Für schmale Bildschirme gibt es keine Anforderung. Die Gestaltung bleibt dem vorgemerkten Issue zu professionellem und responsivem Webdesign vorbehalten (R71-06).

**Regression:** AT-04 (13/13, 3 Klicks), AT-05 (13/13 einschließlich Rückfrage) und AT-06 (8/8) liefen mit dem Stand von #73 erneut wie erwartet, jeweils mit eigener neuer Datenbank.

**Start der echten Anwendung:** Die Anwendung lief wie im README mit `flask --app hallenbuchung run` auf Port 5001 und einer neuen Datenbank im Scratchpad. Port 5000 blieb für einen anderen, lokal laufenden Server frei. Im Headless-Chrome wurden drei Suchen über das Formular ausgeführt: „25746“ (Status 200, 5 Hallen), „99999“ (Status 200, Hinweis ohne Treffer) und „25a46“ (Status 400, Hinweis auf ungültige Eingabe). Die Screenshots liegen im Scratchpad, nicht im Repository.

---

## AT-08 – Professionelles und responsives Webdesign (Issue #75)

| Angabe | Inhalt |
|---|---|
| Bezug | Issue #75; [Gestaltungskonzept](../design/gestaltungskonzept.md); R30-12, R30-13, R71-06; Regression REQ-01 bis REQ-05, NFR-02 |
| Automatisierte Entsprechung | TC-172 bis TC-185 ([testfaelle.md](testfaelle.md), Abschnitt 3.10) |
| Umgebung | Menschliche Ausführung 10.12.2026: Betriebssystem nicht dokumentiert · Browser Chrome (Version nicht dokumentiert) · Gerät/Bildschirmbreite: Desktop sowie Chrome-Gerätemodus 393 × 852 px · Python nicht dokumentiert · Stand laut Projektverantwortlichem: Branch `akzeptanztests-36`, Commit `4ac7169` |
| Vorbedingung | Anwendung wie im README gestartet, mit einer **eigenen, neuen Testdatenbank** über `HALLENBUCHUNG_DATENBANK` |
| Testdaten | Fiktives Demo-Konto demo1 (README); Hallen aus den Startdaten |

**Hinweis zu den Texten älterer Akzeptanztests:** Seit #75 duzt die Oberfläche. Wo AT-01 bis AT-07 noch „für Sie gebucht“, „Bitte geben Sie …“, „Für Ihre Suche …“ oder „Sie haben derzeit keine Buchungen.“ nennen, lautet die Meldung jetzt „für dich gebucht“, „Bitte gib …“, „Für deine Suche …“ bzw. „Du hast derzeit keine Buchungen. …“. Tabellen in AT-02, AT-06 und AT-07 sind jetzt Hallenkarten. Fachliches Verhalten und Schrittfolge sind unverändert.

| Schritt | Aktion | Erwartetes Ergebnis | Tatsächliches Ergebnis | Urteil |
|---|---|---|---|---|
| 1 | Startseite als Gast öffnen | Logo, Navigation „Sporthallen“ (aktuell) und „Anmelden“; Hinweisleiste zum Studienprojekt; ruhiges, einheitliches Erscheinungsbild | Design, Logo, Navigation und Hinweis zum Studienprojekt sichtbar | bestanden |
| 2 | Übersicht ansehen | Je Halle eine Karte mit Name, Stadt, PLZ, Adresse und „Zeitfenster anzeigen“; 30 Karten, kein Abzeichen „Demo-Halle“ (seit dem Abschlusskorrekturauftrag zu #75); Kennzahlen „30 reale Sporthallen“ und „6 Städte“; „30 Sporthallen gefunden“ | 30 reale Hallen als Karten, sechs Städte | bestanden |
| 3 | Stadt „Kiel“ wählen, „Filtern“ | Nur Kieler Hallen; Filterchip; Trefferzahl passt | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 4 | Stadt zurück auf „Alle Städte“, PLZ „25746“, „Filtern“ | Nur Hallen mit 25746 | Genau fünf Hallen mit 25746 | bestanden |
| 5 | PLZ „99999“ | „Für deine Suche wurden keine Sporthallen gefunden.“ als Leerzustand | Keine Treffer; verständlicher Hinweis | bestanden |
| 6 | PLZ „25a46“ | „Bitte gib eine gültige fünfstellige Postleitzahl ein.“; Feld rot umrandet; keine Hallen | Abgewandelt: „123“ statt „25a46“; verständliche Fehlermeldung; rote Umrandung zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 7 | Anmelden: erst falsches, dann richtiges Passwort | Neutrale Fehlermeldung; danach „Meine Buchungen“ und „Abmelden“ in der Navigation | Falsches Passwort abgelehnt; richtige Anmeldung erfolgreich | bestanden |
| 8 | Halle wählen, Datums-Chip eines anderen Tages | Gewählter Tag ist hervorgehoben | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 9 | Zeitfenster ansehen | „Frei“/„Belegt“ als Wort mit Symbol, farblich unterscheidbar; „Buchen“ nur bei freien | Gebuchtes Zeitfenster belegt ohne „Buchen“, übrige frei; Symbol und Farbe zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 10 | Freies Zeitfenster buchen, Klicks seit der Übersicht zählen | „Das Zeitfenster wurde für dich gebucht.“; höchstens 3 Klicks (NFR-02) | Buchung erfolgreich mit Bestätigung; Klickzahl nicht berichtet, Einhaltung von höchstens 3 Klicks bestätigt; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 11 | „Meine Buchungen“ | Buchungskarte mit Halle, Stadt, Datum, Zeitfenster | Buchung mit Halle, Datum und Uhrzeit | bestanden |
| 12 | „Stornieren“, Rückfrage abbrechen | Buchung bleibt | „Abbrechen“ funktioniert; Buchung bleibt | bestanden |
| 13 | „Stornieren“, Rückfrage bestätigen | Erfolgsmeldung; Leerzustand „Du hast derzeit keine Buchungen. …“ | Stornierung mit Bestätigung; Leerzustand zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 14 | `/gibt-es-nicht` aufrufen | Deutsche Seite „Seite nicht gefunden“ mit Navigation und Link zur Übersicht | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 15 | Auf einem Smartphone (oder Fensterbreite 320/390 px) alle Seiten ansehen | Kein waagerechtes Scrollen; Karten einspaltig; Texte lesbar; Knöpfe gut antippbar | Nur Chrome-Gerätemodus 393 × 852 px: Hallenkarten, Texte und Buttons korrekt; übrige Breiten nachträglich bestätigt; kein echtes Smartphone | bestanden |
| 16 | Auf einem Tablet (oder 768 px) ansehen | Zwei Spalten; nichts abgeschnitten | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht); Fensterbreite bzw. Gerätemodus, kein echtes Tablet | bestanden |
| 17 | Nur mit Tastatur bedienen (Tab, Enter) | Erst „Zum Inhalt springen“; Fokus immer sichtbar; Suche und Buchen ohne Maus möglich | Nicht menschlich geprüft: keine gesonderte Tastaturprüfung | offen |
| 18 | Hinweis prüfen | Auf jeder Seite oben die Hinweisleiste und unten der vollständige Hinweis | Hinweis auf der Startseite gesehen; nicht auf jeder Seite gesondert geprüft; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |

| Gesamturteil | Prüfer | Datum | Anmerkungen |
|---|---|---|---|
| bestanden (menschlich) für alle Browserschritte, keine Abweichung; nicht menschlich geprüft: Schritt 17 (gesonderte Tastaturprüfung) | Projektverantwortlicher (waleedamd786) | 10.12.2026 | Persönliche Ausführung im Browser, teilweise durch Bildschirmfotos belegt (nicht im Repository), übrige Browserschritte nachträglich persönlich bestätigt; Einträge von Claude Code nach den Angaben des Projektverantwortlichen übertragen |

### AT-08 – Automatisierter Browserlauf (KI, keine menschliche Prüfung)

| Angabe | Inhalt |
|---|---|
| Durchführung | Claude Code (Opus), während der Implementierung und als Wiederholung am 09.12.2026 auf dem Endstand; **Anwendungsdatum fest 10.12.2026** über `HEUTE` (Startskript aus AT-04, Port 5070; Port 5000 unberührt) |
| Browser und Werkzeug | Google Chrome 158.0.8127.108 headless (1440 × 900; für Schritte 15/16 Geräteemulation mit 390, 320 und 768 px Breite), gesteuert über das DevTools-Protokoll mit Skripten nur aus der Standardbibliothek, außerhalb des Repositorys; echte Mausklicks und Tastatureingaben; erwartete Werte direkt per SQL |
| Umgebung | Windows 10, Python 3.12.10 (`.venv`), Flask 3.1.3; zufälliger `HALLENBUCHUNG_SECRET_KEY`; neue, isolierte Datenbank im Scratchpad |
| Codestand | Branch `professionelles-webdesign`, Arbeitsstand vor dem Commit auf Basis `60c3b44` |

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | H1 „Deine Halle. Deine Trainingszeit.“; Navigation „Sporthallen“ (aktuell), „Anmelden“; Logo geladen; Hintergrund `rgb(245, 247, 246)` | ja |
| 2 | 33 Karten (SQL 33), Demo-Hallen 1–3 mit Abzeichen; „33 Sporthallen gefunden“; Kennzahlen „30 reale Sporthallen“, „6 Städte“; 3 Spalten bei 1440 px | ja |
| 3 | Kiel: IDs 13–18 wie SQL; Chip „Gefiltert nach Stadt: Kiel“; „6 Sporthallen gefunden“ | ja |
| 4 | `/?stadt=&plz=25746`: IDs 7–11 wie SQL; „5 Sporthallen gefunden“ | ja |
| 5 | „Für deine Suche wurden keine Sporthallen gefunden.“; „0 Sporthallen gefunden“ | ja |
| 6 | Status 400; Hinweis in Du-Form; Feld `aria-invalid="true"`, `aria-describedby="plz-fehler"`, Rand `rgb(161, 42, 42)` | ja |
| 7 | Neutrale Fehlermeldung; danach Navigation „Sporthallen“, „Meine Buchungen“, „Abmelden“ | ja |
| 8 | `/hallen/7/zeitfenster?datum=2026-12-10`; Chip „DO 10.12.“ markiert | ja |
| 9 | Zeitfenster 1–5 mit „Frei“/„Belegt“ und Symbol; Randfarben frei `rgb(23, 102, 63)`, belegt `rgb(161, 42, 42)` | ja |
| 10 | „Das Zeitfenster wurde für dich gebucht.“; Fenster 4 „Belegt“; Datenbank `(2, 7, 2026-12-10, 4)`; Klicks nach Anmeldung: „Zeitfenster anzeigen“, Datum 10.12., „Buchen“ = **3** | ja |
| 11 | Karte „Helmut-Lanzke-Halle (Heide)“, 10.12.2026, 20:00–21:00; „Meine Buchungen“ aktuell | ja |
| 12 | Dialog „Möchtest du diese Buchung wirklich stornieren?“ abgebrochen; keine Anfrage; Datenbank unverändert | ja |
| 13 | Bestätigt: `POST /buchungen/2/stornieren`; Erfolgsmeldung; Leerzustand in Du-Form | ja |
| 14 | Status 404; H1 „Seite nicht gefunden“; Link zur Übersicht | ja |
| 15 | 390 und 320 px: keine Befunde zu waagerechtem Überlauf; einspaltig | ja |
| 16 | 768 px: zwei Spalten; Dokument- und Seitenbreite 768 | ja |
| 17 | Fokusfolge Sprunglink → Logo → Navigation → „Anmelden“ → Stadt → PLZ; Fokusrahmen `solid 3px rgb(180, 83, 9)`; Suche nach 24118 per Enter → IDs 14, 15, 18 | ja |
| 18 | 10 von 10 Seiten mit Hinweisleiste und Fußhinweis | ja |

**Ergebnis:** 18 von 18 automatisierten Schritten wie erwartet, im Lauf vom 09.12.2026 auf dem Endstand.
- Die Bewertung „ruhig, einheitlich“ (Schritt 1) ist ein Urteil von Claude Code anhand der Bildschirmfotos, keine menschliche Abnahme.
- „Gut antippbar“ (Schritt 15) auf einem echten Gerät ist nicht geprüft.
- Bildschirmfotos liegen im Scratchpad, nicht im Repository.

**Responsive Messung:** Bei 320, 375, 390, 768, 1024, 1440 und 1920 px wurden zehn Seitenzustände gemessen; in keinem gab es waagerechtes Scrollen. Einzelheiten stehen im [Reviewprotokoll #75](reviewprotokoll-75.md), Abschnitt 4. Damit sind die Beobachtungen zu R71-06 in AT-06 (472 px bei 390 px) und AT-07 (396 px) erledigt.

**Regression am 09.12.2026 (Endstand, je eigene neue Datenbank):** Die Skripte von AT-01 bis AT-07 wurden nur an Selektoren und Wortlaute von #75 angepasst; die geprüften Eigenschaften sind dieselben.

| Lauf | Ergebnis | Bemerkung |
|---|---|---|
| AT-01 | 8/8 | |
| AT-02 | 1/8 | vorbestehend: Das Orakel erwartet den Datenstand vor #71/#73 (3 Hallen, URL ohne `plz`). Mit den Originalskripten auf `main` (`60c3b44`) identisch; fachlich durch AT-06/AT-07 abgedeckt |
| AT-03 | 9/10 | vorbestehend, gleiche Ursache (Schritt 1 erwartet 3 Hallenlinks); NFR-01 im Browser: Median 12,6 ms, Maximum 73,3 ms bei 1000 Buchungen |
| AT-04 | 13/13 | NFR-02: 3 Klicks |
| AT-05 | 13/13 | Meldung in Schritt 9 jetzt in Du-Form |
| AT-06 | 8/8 | Hinweis- und Kartentexte aus #75 |
| AT-07 | 10/10 | Hinweise in Du-Form |

## Abschlussläufe nach dem Entfernen der Demo-Hallen (Issue #75, 09.12.2026)

**Automatisierte Browserläufe (KI, keine menschliche Prüfung).** Claude Code (Opus) hat AT-01 bis AT-08 am 09.12.2026 erneut ausgeführt.

| Angabe | Inhalt |
|---|---|
| Browser | Google Chrome 158.0.8127.108 headless, gesteuert über das DevTools-Protokoll |
| Datenbank | je Lauf eine eigene, neue Datenbank im Scratchpad über `HALLENBUCHUNG_DATENBANK` |
| Server | Ports 5058, 5059 bzw. 5070; Port 5000 wurde nicht verwendet |
| Codestand | nicht committeter Arbeitsstand auf Branch `professionelles-webdesign`, Basis `c8af9b9` |

**Anlass:** Der Projektverantwortliche hat entschieden, die drei fiktiven Demo-Hallen aus den Startdaten zu entfernen. Außerdem sollten die bisher abweichenden Läufe AT-02 (1/8) und AT-03 (9/10) aufgeklärt werden; siehe die Regression am Ende von AT-08.

**Ursachenanalyse der abweichenden Schritte (Stand `c8af9b9`).** Keine Abweichung beruhte auf einem Fehler der Anwendung; alle Ursachen waren veraltete Orakel. Geprüft wurde gegen die Anforderungen und gegen die Daten per SQL, nicht gegen das beobachtete Verhalten.

| Test, Schritt | Bisherige Erwartung | Beobachtung | Ursache | Bewertung |
|---|---|---|---|---|
| AT-02, 2 | 3 Hallen (Demo-Hallen) | 33 Hallen | #71 hat 30 reale Hallen ergänzt (REQ-02.1 unverändert erfüllt) | veraltetes Orakel |
| AT-02, 3 und 5 | Adresse `/?stadt=Flensburg` bzw. `/?stadt=Heide` | `…&plz=` angehängt | Seit #73 sendet das Formular auch das leere PLZ-Feld; leer bedeutet laut REQ-02.4 kein PLZ-Filter | veraltetes Orakel |
| AT-02, 4 und 6 | Nur Demo-Hallen Nord/Süd bzw. West | zusätzlich die realen Hallen der Stadt | Datenstand seit #71; der Filter liefert genau die Hallen der Stadt (per SQL geprüft) | veraltetes Orakel |
| AT-02, 7 | 3 Hallen | 33 Hallen | wie Schritt 2 | veraltetes Orakel |
| AT-02, 8 | `/?stadt=Kiel` ohne Treffer | 6 Kieler Hallen | Seit #71 ist Kiel keine Stadt ohne Halle mehr; geprüft wird jetzt mit „Hamburg“ | veraltetes Orakel |
| AT-03, 1 | genau 3 Links „Zeitfenster anzeigen“ | 33 Links | Datenstand seit #71 | veraltetes Orakel |

**Angepasste Orakel:**
- Erwartete Hallen, Städte und Auswahloptionen werden aus der Testdatenbank per SQL bestimmt, nicht aus der Oberfläche übernommen.
- AT-02, Schritte 3 und 5: Die erwarteten Adressen enthalten `&plz=`.
- AT-02, Schritt 8: Es wird „Hamburg“ verwendet; zusätzlich werden Hinweistext, genannter Filter und der Link zum Zurücksetzen geprüft.
- AT-03 sowie die Skripte von AT-04 und AT-05 verwenden die realen Hallen 4 und 5 statt der Demo-Hallen 1 und 2.
- AT-06, AT-07 und AT-08 erwarten 30 statt 33 Hallen und keine Demo-Halle.
- Kein Schritt wurde gestrichen oder übersprungen, und keine Prüfung wurde gelockert. AT-02, Schritt 8 prüft jetzt mehr als vorher.

**AT-02 – Abschlusslauf:**

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Adresse `/`, keine Weiterleitung; Gaststatus mit Link „Anmelden“ | ja |
| 2 | 30 Karten wie per SQL (30), keine „Demo-Halle“; Auswahl „Alle Städte“; Optionen Alle Städte, Flensburg, Heide, Husum, Kiel, Neumünster, Rendsburg | ja |
| 3 | Adresse `/?stadt=Flensburg&plz=`; Auswahl bleibt „Flensburg“ | ja |
| 4 | Dreifeldhalle Altes Gymnasium, Eineinhalbfeldhalle Auguste-Viktoria-Schule, Dreifeldhalle Hannah-Arendt-Schule (alle Flensburg); Link „Filter zurücksetzen“ sichtbar | ja |
| 5 | Adresse `/?stadt=Heide&plz=`; Auswahl bleibt „Heide“ | ja |
| 6 | Die fünf Hallen in Heide | ja |
| 7 | Adresse `/`; Auswahl „Alle Städte“; 30 Hallen | ja |
| 8 | Adresse `/?stadt=Hamburg`; keine Hallenkarte; Hinweis „Keine Halle gefunden. Bitte eine andere Stadt wählen oder den Filter zurücksetzen.“; „Gefiltert nach Stadt: Hamburg“; Link „Filter zurücksetzen“ sichtbar | ja |

**AT-03 – Abschlusslauf:**

| Schritt | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| 1 | Gast; 30 Links, je Halle laut SQL genau einer | ja |
| 2 | Adresse `/hallen/4/zeitfenster`; Überschrift „Dreifeldhalle Altes Gymnasium“; Hinweis „Bitte ein Datum wählen.“ | ja |
| 3 | Adresse `…?datum=2026-12-10`; „Datum: 10.12.2026“; vorher 0 Buchungen | ja |
| 4 | Fünf Zeitfenster 17:00–18:00 bis 21:00–22:00, alle „frei“ | ja |
| 5 | Testbuchung Halle 4, 10.12.2026, Zeitfenster 2 in die isolierte Datenbank geschrieben | ja |
| 6 | 18:00–19:00 „belegt“ | ja |
| 7 | Die übrigen vier „frei“ | ja |
| 8 | Alle fünf „belegt“, keine Fehlermeldung | ja |
| 9 | Halle 5 am 10.12. und Halle 4 am 11.12.: jeweils alle fünf „frei“ | ja |
| 10 | Fünf Buchungen vor und nach drei weiteren Abrufen identisch | ja |

Zusätzlich geprüft: ungültiges Datum und unbekannte Halle ergeben die festgelegten Hinweise ohne Zeitfenster. NFR-01 im Browser bei 1000 Buchungen, gemessen von der Navigation bis `loadEventEnd`: Median 12,4 ms, Maximum 15,4 ms bei 10 Messungen.

**Alle Abschlussläufe:**

| Lauf | Ergebnis | Bemerkung |
|---|---|---|
| AT-01 | 8/8 | unverändert |
| AT-02 | 8/8 | Orakel angepasst (siehe oben) |
| AT-03 | 10/10 | Orakel angepasst; NFR-01 siehe oben |
| AT-04 | 13/13 | Halle 4; NFR-02: 3 Klicks („Zeitfenster anzeigen“, Datumslink, „Buchen“) |
| AT-05 | 13/13 | Halle 4; „Dreifeldhalle Altes Gymnasium (Flensburg)“ in „Meine Buchungen“ |
| AT-06 | 8/8 | 30 Zeilen; erste Zeile Dreifeldhalle Altes Gymnasium, 24937, Selckstraße 1 |
| AT-07 | 10/10 | 30 Zeilen wie per SQL; die IDs 1 bis 3 kommen nicht vor |
| AT-08 | 18/18 | 30 Karten, keine Demo-Halle; „30 Sporthallen gefunden“; Kennzahlen „30 reale Sporthallen“ und „6 Städte“ |

**Sichtprüfung:**
- Weitere Bildschirmfotos der Endfassung entstanden für Desktop (1440 px), Tablet (768 px) und Smartphone (390 px). Erfasst wurden Startseite, Stadtfilter, Postleitzahlsuche, Anmeldung, Zeitfenster und „Meine Buchungen“.
- Bei 320 bis 1920 px gab es auf 11 Seitenzuständen kein waagerechtes Scrollen.
- Die Bewertung der Bilder stammt von Claude Code und ist keine menschliche Abnahme. Die Bilder liegen im Scratchpad, nicht im Repository.

Die menschliche Ausführung von AT-01 bis AT-08, also die Tabellen mit „offen“, steht weiterhin aus.

## Läufe nach den letzten Abschlusskorrekturen (Issue #75, R75-09 und R75-11, 09.12.2026)

**Automatisierte Browserläufe (KI, keine menschliche Prüfung).** Claude Code (Opus) hat AT-01 bis AT-08 am 09.12.2026 auf dem Endstand erneut ausgeführt, jeweils mit eigener, neuer Datenbank. Browser, Server (Port 5070) und Vorgehen wie im vorigen Abschnitt; Codestand: nicht committeter Arbeitsstand auf Basis `98755f6`.

**Angepasste Orakel (Begründung):** Seit R75-11 lautet der Hinweis in Hinweisleiste und Fußbereich einheitlich: „Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“
- AT-06, Schritt 1, und AT-08, Schritt 18, erwarten diesen Wortlaut.
- AT-08, Schritt 18, prüft zusätzlich, dass der frühere Satz zu fiktiv gekennzeichneten Hallen fehlt. Das Orakel wird damit strenger.
- Für die menschliche Ausführung gilt bei AT-06, Schritt 1, und AT-08, Schritte 1 und 18, ebenfalls dieser Wortlaut. Die Vorgabetabellen oben bleiben als historischer Stand unverändert.

| Lauf | Ergebnis | Bemerkung |
|---|---|---|
| AT-01 | 8/8 | unverändert |
| AT-02 | 8/8 | 30 Karten wie per SQL, keine Demo-Halle |
| AT-03 | 10/10 | Halle 4 |
| AT-04 | 13/13 | NFR-02: 3 Klicks |
| AT-05 | 13/13 | Rückfrage und Stornieren |
| AT-06 | 8/8 | neuer Hinweistext |
| AT-07 | 10/10 | IDs 1 bis 3 kommen nicht vor |
| AT-08 | 18/18 | 10 von 10 Seiten mit dem neuen Hinweis in Hinweisleiste und Fußbereich |

In einem früheren Lauf derselben Sitzung, noch vor der Präzisierung des Hinweistexts, überschritt bei AT-02 nach 8 erfüllten Schritten nur das Beenden des Headless-Chrome die Wartezeit von 10 s. Der wiederholte Lauf bestand 8/8; beide Ausgaben liegen im Scratchpad.

**Zusätzlicher Browserlauf mit Altbestand (R75-09), 5/5:**

| Prüfung | Beobachtetes Ergebnis | Erwartung erfüllt |
|---|---|---|
| Start | Datenbank wie vor #75, demo1 mit je einer Buchung in Demo-Halle Nord und in Halle 4. Nach dem Start: 31 Hallen; Süd und West ohne Buchung entfernt, Nord bleibt | ja |
| Übersicht | 30 Karten, keine „Demo-Halle“, „30 Sporthallen gefunden“ | ja |
| Zeitfenster von Nord | „Diese Halle gibt es nicht.“, kein Buchen-Button | ja |
| „Meine Buchungen“ | Beide Buchungen sichtbar; Abzeichen „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ nur bei Nord; Hinweis genau zweimal | ja |
| Stornieren | Klick mit bestätigter Rückfrage; Bestätigung „storniert“; danach nur noch die Buchung in Halle 4 | ja |

Die Bildschirmfotos (Desktop, Smartphone) liegen im Scratchpad, nicht im Repository. Ihre Bewertung stammt von Claude Code. Die menschliche Ausführung von AT-01 bis AT-08 und ein eigener Lauf mit Altbestand stehen weiterhin aus.

## Läufe zu Issue #36 (Akzeptanztests abschließend durchführen, 10.12.2026)

**Automatisierte Browserläufe (KI, keine menschliche Prüfung).** Claude Code (Opus) hat AT-01 bis AT-08 und den Lauf mit Altbestand einmal auf dem aktuellen Stand ausgeführt. Die Skripte liegen seit #36 im Repository unter [`tests/akzeptanz/`](../../tests/akzeptanz/README.md); der Lauf erfolgte mit genau diesen Dateien.

| Angabe | Inhalt |
|---|---|
| Codestand | `46d2ec4` (Merge von #35), Branch `akzeptanztests-36`; Anwendungscode unverändert |
| Umgebung | Windows 10 Home 10.0.19045; Headless Chrome 158.0.8127.108; Python 3.12 der Projekt-`.venv` |
| Datum | Systemdatum 10.12.2026; Anwendungsdatum fest 10.12.2026 über `HEUTE` bei AT-04 bis AT-08 und Altbestand |
| Isolation | je Lauf eigene, neue SQLite-Datenbank und eigenes Chrome-Profil im Scratchpad; Ports 5057 bis 5070, nicht 5000 |
| Orakel | unverändert gegenüber den Läufen nach R75-09/R75-11 (vorheriger Abschnitt); keine Abschwächung |

| Lauf | Ergebnis | Beobachtung |
|---|---|---|
| AT-01 | 8/8 | neutrale Meldung bei falschem Passwort und unbekannter E-Mail; Session-Cookie `HttpOnly`, `SameSite=Lax`; ohne SECRET_KEY kein Start, keine Datenbank angelegt |
| AT-02 | 8/8 | 30 Karten wie per SQL, keine Demo-Halle; Stadtfilter mit sechs Städten |
| AT-03 | 10/10 | fünf Zeitfenster aus den Startdaten; NFR-01 im Browser mit 1000 Buchungen: Median 12,4 ms, Maximum 14,9 ms bis `loadEventEnd` |
| AT-04 | 13/13 | NFR-02: 3 Klicks; Doppelbuchung abgelehnt; vergangener Tag abgelehnt, heute und morgen buchbar |
| AT-05 | 13/13 | nur eigene Buchungen; Rückfrage; fremde Buchung: „Diese Buchung kann nicht storniert werden, …“; Smartphone-Breite ohne Überlauf |
| AT-06 | 8/8 | reale Hallen, aktueller Hinweistext |
| AT-07 | 10/10 | Postleitzahlsuche einschließlich ungültiger Eingaben, Kombination und Zurücksetzen |
| AT-08 | 18/18 | 3 Klicks; Tablet zwei Spalten; Fokusfolge beginnt mit „Zum Inhalt springen“, sichtbarer Fokusrahmen; Hinweis auf 10 von 10 Seiten |
| Altbestand (R75-09) | 5/5 | Demo-Halle Nord bleibt wegen ihrer Buchung, Süd und West entfernt; nicht in der Übersicht, nicht buchbar; Abzeichen unter „Meine Buchungen“; Stornieren möglich |

**Ergebnis:** 93 von 93 automatisierten Prüfschritten bestanden (AT-01 bis AT-08: 88/88; Altbestand: 5/5); keine Abweichung.

**Wiederholung nach den Reviewkorrekturen (R36-02, 10.12.2026):** Nach Zuverlässigkeitskorrekturen an den Skripten (explizite Prüfung statt `assert` im WebSocket-Handshake, Klammern im Orakel von AT-04 Schritt 9; Prüflogik und Sollwerte sonst unverändert) wurden alle neun Läufe erneut ausgeführt: wieder **93/93**, keine Abweichung. Der Abgleich mit der Aufgabenstellung „Akzeptanzkriterien aller Must-Anforderungen überprüfen“ steht im [Reviewprotokoll #36](reviewprotokoll-36.md), Abschnitt 1a. Abdeckung der Anforderungen und Befunde: [Reviewprotokoll #36](reviewprotokoll-36.md).

### Menschliche Akzeptanzprüfung (Projektverantwortlicher, 10.12.2026)

Am 10.12.2026 hat der Projektverantwortliche die browserbezogenen Schritte selbst im Browser (Chrome) ausgeführt. Grundlage war die [Anleitung für die menschlichen Akzeptanztests](anleitung-menschliche-akzeptanztests.md). Einen Teil der Ergebnisse hat er mit Bildschirmfotos belegt und diese ChatGPT zur Bestätigung vorgelegt. Die Bildschirmfotos liegen nicht im Repository. Claude Code hat seine Angaben nur in die Tabellen oben und in die Anleitung übertragen, selbst aber nichts geprüft.

Prüfdaten: Dreifeldhalle Altes Gymnasium am 11.12.2026. Gebucht wurde 17:00–18:00 statt der in den Tabellen genannten 18:00–19:00; beide gehören zur gleichen Äquivalenzklasse „freies Zeitfenster“.

| Bereich | Menschlich bestätigt (bestanden) |
|---|---|
| Startseite | Design, Logo, Navigation und Hinweis zum Studienprojekt sichtbar |
| Übersicht | 30 reale Hallen, sechs Städte |
| Stadtfilter | Heide: genau fünf Hallen; „Filter zurücksetzen“: wieder alle 30 Hallen |
| Postleitzahlsuche | 25746: genau fünf Hallen, kein Stadtfilter aktiv; 99999: keine Treffer, verständlicher Hinweis; „123“: verständliche Fehlermeldung |
| Anmeldung | Falsches Passwort wird abgelehnt; Anmeldung mit korrekten Daten gelingt; Abmelden und Wechsel zwischen beiden Demokonten gelingen |
| Zeitfenster | Fünf freie Zeitfenster in zeitlicher Reihenfolge |
| Buchen | 17:00–18:00 gebucht, mit Bestätigung; danach belegt und ohne Buchen-Button; die übrigen vier bleiben frei |
| Meine Buchungen | Eigene Buchung mit richtiger Halle, Datum und Uhrzeit; das zweite Konto sieht diese Buchung nicht in seiner Liste, das Zeitfenster aber als belegt |
| Stornieren | Rückfrage erscheint, „Abbrechen“ funktioniert; Stornierung mit Bestätigung; das Zeitfenster ist danach wieder frei und buchbar |
| Responsive Darstellung | Chrome-Gerätemodus 393 × 852 px: Hallenkarten, Texte und Buttons korrekt dargestellt |
| Altbestand (R75-09) | Persönlich durchgeführt und als erfolgreich bestätigt (Anleitung Nr. 37–40) |
| Abweichungen | keine |

**Ausdrücklich nicht menschlich geprüft (offen):**

- echte gleichzeitige HTTP-Buchungsanfragen (AT-04/7, AK-04.4, NFR-04; Nachweis nur automatisiert mit TC-93 und TC-94);
- manipulierte HTTP-Anfragen (AT-04/9, AT-05/9);
- echtes Smartphone oder Tablet (AT-05/12, AT-07/11, AT-08/15–16);
- Screenreader sowie die gesonderte Tastatur- und Zoomprüfung (AT-08/17);
- Start ohne SECRET_KEY (AT-01/8);
- menschliches Quellcode-Review.

**Nachträgliche Bestätigung (10.12.2026):** Der Projektverantwortliche bestätigt, die übrigen browserbezogenen Akzeptanzprüfungen ebenfalls persönlich durchgeführt zu haben, und zwar mit Erfolg. Er hat nur nicht jeden Einzelschritt gegenüber ChatGPT berichtet. Das betrifft:

- die Stadtfilter Flensburg, Kiel und Hamburg und den kombinierten Stadt- und PLZ-Filter;
- weitere Eingabevalidierungen und das Zurücksetzen der Filter;
- die Anmeldung mit unbekannter E-Mail-Adresse und das Neuladen;
- die Gastansicht, die 404-Seite und den Doppelbuchungsversuch im zweiten Browserfenster;
- Buchungsversuche für vergangene Tage und für heute;
- die übrigen Darstellungsschritte im Browser.

Diese Schritte sind als „bestanden“ eingetragen, mit dem Vermerk „nachträglich bestätigt (ohne Einzelbericht)“. Konkrete Einzelbeobachtungen oder Messwerte wurden dafür nicht ergänzt; die Klickzahl zu NFR-02 ist nicht berichtet.

**Weiterhin nicht menschlich geprüft:**

- Datenbankprüfungen (AT-03/5, 8, 10; AT-04/10);
- der direkte Aufruf der Buchungsadresse als Gast (AT-04/9);
- der Quellenabgleich AT-06/9 (nicht ausdrücklich bestätigt);
- die gesonderte Graustufen- und Zoomprüfung (Anleitung Nr. 29 und 30).

Die automatisierten Ergebnisse oben bleiben unverändert: 93/93 Browserschritte, 361 Tests, 100 % Anweisungs- und Zweigüberdeckung.

---

**KI-Nutzung:** Testentwurf AT-01 und automatisierter Browserlauf mit Claude Code (Opus) am 06.12.2026 nach dem freigegebenen Implementierungsplan zu #26. Testentwurf AT-02 und automatisierter Browserlauf mit Claude Code (Opus) am 06.12.2026 nach dem Arbeitsauftrag zu #27. Testentwurf AT-03 und automatisierter Browserlauf mit Claude Code (Opus) am 07.12.2026 nach dem Arbeitsauftrag zu #28. Testentwurf AT-04 und automatisierter Browserlauf mit Claude Code (Opus) am 07.12.2026 nach dem Arbeitsauftrag zu #29; Erweiterung um AK-04.5 bis AK-04.7 (REQ-04.4) und erneuter automatisierter Lauf am selben Tag ebenso. Testentwurf AT-05 und automatisierter Browserlauf mit getrennten Browser-Kontexten mit Claude Code (Opus) am 07.12.2026 nach dem Arbeitsauftrag zu #30; Erweiterung um die Rückfrage (Schritte 6a, 6b) und zweiter automatisierter Lauf am selben Tag nach dem Auftrag „Abschlusskorrekturen – Issue #30“. Testentwurf AT-06 und automatisierter Browserlauf mit Claude Code (Opus) am 07.12.2026 nach dem Implementierungsauftrag zu #71. Testentwurf AT-07, automatisierter Browserlauf und Regressionsläufe von AT-04 bis AT-06 mit Claude Code (Opus) am 07.12.2026 nach dem Implementierungsauftrag zu #73. Testentwurf AT-08, automatisierter Browserlauf und Regressionsläufe von AT-01 bis AT-07 mit Claude Code (Opus) am 09.12.2026 nach dem Implementierungsauftrag zu #75. Anpassung der Testvorgaben an die Startdaten ohne Demo-Hallen, Ursachenanalyse und Abschlussläufe AT-01 bis AT-08 mit Claude Code (Opus) am 09.12.2026 nach dem Abschlusskorrekturauftrag zu #75. Übernahme der Browser-Skripte nach `tests/akzeptanz/`, automatisierte Läufe zu #36 und die Anleitung für die menschlichen Akzeptanztests mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #36. Die menschliche Ausführung im Browser und die Eintragung ihrer Ergebnisse erfolgen durch den Projektverantwortlichen.
