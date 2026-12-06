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

---

**KI-Nutzung:** Testentwurf AT-01 und automatisierter Browserlauf mit Claude Code (Opus) am 06.12.2026 nach dem freigegebenen Implementierungsplan zu #26. Die menschliche Ausführung im Browser und die Eintragung ihrer Ergebnisse erfolgen durch den Projektverantwortlichen.
