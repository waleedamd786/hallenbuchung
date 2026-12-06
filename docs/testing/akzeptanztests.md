# Akzeptanztests – HallenBuchung

**Stand:** 06.12.2026. Diese Datei beschreibt manuelle Akzeptanztests im Browser. Sie ergänzen die automatisierten Testfälle in [testfaelle.md](testfaelle.md) um die Sicht der Nutzerin bzw. des Nutzers. Erwartete Ergebnisse stammen aus den Akzeptanzkriterien ([04-1](../requirements/04-1-epics-user-stories.md)), den Use Cases ([04-2](../requirements/04-2-use-cases.md)) und den dokumentierten Entscheidungen des Projektverantwortlichen.

**Regel:** Tatsächliche Ergebnisse, Urteil, Prüfer und Datum trägt ausschließlich die Person ein, die den Test im Browser selbst ausgeführt hat. Solange dort „offen“ steht, ist der Test nicht durchgeführt.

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

**Hinweise:**
- Browser entfernen beim Feldtyp `email` umgebende Leerzeichen meist selbst. Die serverseitige Normalisierung von Leerzeichen ist deshalb automatisiert mit TC-48 nachgewiesen.
- AT-01 zählt keine Klicks. Der Nachweis zu NFR-02 (höchstens 3 Klicks bis zur Buchung) folgt mit #29.
- Der Teil von AK-01.1 „darf die Buchungsfunktionen aufrufen“ wird erst mit #29 prüfbar.

---

**KI-Nutzung:** Testentwurf AT-01 mit Claude Code (Opus) am 06.12.2026 nach dem freigegebenen Implementierungsplan zu #26. Die Ausführung im Browser und die Eintragung der Ergebnisse erfolgen durch den Projektverantwortlichen.
