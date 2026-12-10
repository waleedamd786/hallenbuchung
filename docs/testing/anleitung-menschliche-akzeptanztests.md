# Anleitung – menschliche Akzeptanztests (Issue #36)

Diese Anleitung führt den Projektverantwortlichen in **einem zusammenhängenden Ablauf** durch alle Akzeptanztests AT-01 bis AT-08 und den Lauf mit Altbestand. Sie ersetzt die Tabellen in [akzeptanztests.md](akzeptanztests.md) nicht, sondern ordnet deren Schritte so, dass nichts doppelt bedient werden muss. Jeder Schritt nennt den Bezug (AT-Schritt, AK, NFR).

> **Wichtig:** Die Spalten „Beobachtet“ und „Urteil“ enthalten nur, was der Projektverantwortliche selbst gesehen hat. Am 10.12.2026 hat er die browserbezogenen Schritte persönlich im Browser (Chrome) ausgeführt, teilweise mit Bildschirmfotos belegt, und die nicht einzeln berichteten Schritte nachträglich als erfolgreich bestätigt („nachträglich bestätigt (ohne Einzelbericht)“); Claude Code hat seine Angaben nur übertragen. „offen (nicht durchgeführt)“ heißt: nicht ausgeführt oder nicht berichtet. „offen (nicht menschlich geprüft)“ heißt: ausdrücklich nicht von Hand geprüft. „teilweise bestanden“ heißt: Der ausgeführte Teil entsprach dem Erwarteten, der Rest wurde nicht gesondert geprüft. Die automatisierten Browserläufe von Claude Code stehen getrennt davon im Abschnitt „Läufe zu Issue #36“ in [akzeptanztests.md](akzeptanztests.md).

**Zeitbedarf:** etwa 45 bis 60 Minuten, mit echtem Smartphone und Tablet etwa 15 Minuten mehr.

## 0. Vorbereitung (PowerShell, im Projektordner)

Die Tests nutzen eine **eigene, neue Datenbank** im Temp-Ordner. Die reguläre Datenbank unter `instance/` und ein bereits laufender Server auf Port 5000 bleiben unberührt; die Testanwendung läuft auf Port 5001.

```powershell
git switch akzeptanztests-36      # bzw. main nach dem Merge
git log --oneline -1               # Commit-Hash für die Dokumentation notieren
.\.venv\Scripts\python.exe --version
$env:HALLENBUCHUNG_SECRET_KEY = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))")
$env:HALLENBUCHUNG_DATENBANK = "$env:TEMP\hallenbuchung-at36\hallenbuchung.db"
Remove-Item -Recurse -Force "$env:TEMP\hallenbuchung-at36" -ErrorAction SilentlyContinue
.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001
```

Danach `http://127.0.0.1:5001/` im Browser öffnen. Das PowerShell-Fenster bleibt offen (Server läuft); beendet wird mit `Strg+C`.

**Demo-Zugangsdaten** (fiktiv, aus dem README):

| Konto | E-Mail | Passwort |
|---|---|---|
| demo1 | `demo1@example.test` | `Demo1-Passwort!` |
| demo2 | `demo2@example.test` | `Demo2-Passwort!` |

**Zwei Fenster:** Fenster A = normales Browserfenster (demo1), Fenster B = privates Fenster (demo2). Beide haben getrennte Sessions.

**Umgebung notieren:** Betriebssystem, Browser mit Version (z. B. `chrome://version`), Python-Version, Commit-Hash, Datum. Diese Angaben gehören in jede AT-Tabelle (Zeile „Umgebung“).

## 1. Ablauf am Desktop

| Nr. | Aktion | Erwartetes Ergebnis | Bezug | Beobachtet | Urteil |
|---|---|---|---|---|---|
| 1 | Fenster A: Startseite als Gast öffnen | Logo, Navigation „Sporthallen“ und „Anmelden“; Hinweisleiste oben und vollständiger Hinweis unten: „Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“ | AT-08/1, AT-08/18, AT-06/1 | Logo, Navigation und Hinweis zum Studienprojekt sichtbar | bestanden |
| 2 | Übersicht ansehen | 30 Hallenkarten mit Name, Stadt, PLZ, Adresse und „Zeitfenster anzeigen“; „30 Sporthallen gefunden“; Kennzahlen „30 reale Sporthallen“, „6 Städte“; keine „Demo-Halle“ | AT-02/1, AT-06/2, AT-08/2, AK-02.1 | 30 reale Hallen, sechs Städte | bestanden |
| 3 | Stadt „Kiel“, „Filtern“ | Nur Kieler Hallen; Filterchip; Trefferzahl passt | AT-02, AT-08/3, AK-02.2 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 4 | Stadt „Alle Städte“, PLZ „ 25746 “ (mit Leerzeichen), „Filtern“ | Nur Hallen mit 25746; Suchfeld zeigt 25746 | AT-07/2, AK-02.3 | Genau fünf Hallen, kein Stadtfilter aktiv | bestanden |
| 5 | PLZ „99999“ | „Für deine Suche wurden keine Sporthallen gefunden.“ | AT-07/3, AK-02.5 | Keine Treffer, verständlicher Hinweis | bestanden |
| 6 | Nacheinander „2574“, „257466“, „25a46“ | Jeweils „Bitte gib eine gültige fünfstellige Postleitzahl ein.“; keine Hallen, keine Fehlerseite | AT-07/4, AK-02.4 | Nur „123“ geprüft: verständliche Fehlermeldung; die drei genannten Eingaben nachträglich als erfolgreich bestätigt | bestanden |
| 7 | Stadt „Kiel“ + PLZ „24118“, danach Stadt „Heide“ + „24768“ | Erst nur Kieler Hallen mit 24118; dann Leerzustand wie Nr. 5 | AT-07/5–6, AK-02.6 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 8 | „Filter zurücksetzen“ | Alle 30 Hallen, kein Filter aktiv | AT-07/7, AK-02.7 | Nach dem Stadtfilter Heide: wieder alle 30 Hallen; nach Nr. 7 nachträglich als erfolgreich bestätigt | bestanden |
| 9 | Als Gast bei „Dreifeldhalle Altes Gymnasium“ „Zeitfenster anzeigen“, ersten Datumslink | Fünf Zeitfenster 17–22 Uhr aus den Startdaten, alle „Frei“ mit Symbol; **kein** „Buchen“; Hinweis „Zum Buchen bitte anmelden.“ | AT-03, AK-03.1, AK-04.3 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 10 | Adresse `http://127.0.0.1:5001/hallen/4/zeitfenster/5/buchen` direkt aufrufen | „Method Not Allowed“, keine Buchung | AT-04/9, AK-04.3 | Manipulierte bzw. direkte HTTP-Anfrage nicht menschlich geprüft | offen (nicht menschlich geprüft) |
| 11 | `http://127.0.0.1:5001/gibt-es-nicht` aufrufen | Deutsche Seite „Seite nicht gefunden“ mit Navigation | AT-08/14 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 12 | „Anmelden“: demo1 mit falschem Passwort | Neutrale Meldung, weiterhin Gast | AT-01/2, AK-01.2 | Falsches Passwort abgelehnt | bestanden |
| 13 | Unbekannte E-Mail `niemand@example.test` | Dieselbe neutrale Meldung | AT-01/3 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 14 | `  Demo1@Example.test ` mit richtigem Passwort | Hallenübersicht; „Angemeldet als demo1@example.test“; „Meine Buchungen“, „Abmelden“ | AT-01/4, AK-01.1 | Anmeldung erfolgreich; Schreibweise mit Leerzeichen und Großbuchstaben zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 15 | F5 (Neu laden) | Weiterhin angemeldet | AT-01/5 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 16 | **Ab jetzt Klicks zählen:** „Zeitfenster anzeigen“ (Dreifeldhalle Altes Gymnasium) → zweiter Datumslink (morgen) → bei 18:00–19:00 „Buchen“ | Meldung „Das Zeitfenster wurde für dich gebucht.“; 18:00–19:00 „Belegt“ ohne Button. **Klickzahl notieren (Soll ≤ 3)** | AT-04/2–4, AT-04/13, AK-04.1, AK-04.7, NFR-02 | Abgewandelt: 11.12.2026, 17:00–18:00 gebucht; Bestätigung; belegt ohne Button; Klickzahl nicht berichtet, Einhaltung von höchstens 3 Klicks bestätigt; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 17 | F5 | Keine erneute Meldung, keine zweite Buchung | AT-04/5 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 18 | Erster Datumslink (heute), ein freies Zeitfenster buchen | Bestätigung; Zeitfenster „Belegt“ | AT-04/12, AK-04.6 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 19 | Im Datumsfeld den gestrigen Tag wählen, „Anzeigen“, bei 18:00–19:00 „Buchen“ | Meldung „Vergangene Tage können nicht gebucht werden.“; 18:00–19:00 bleibt „Frei“; keine neue Buchung unter „Meine Buchungen“ | AT-04/11, AK-04.5 (Oberfläche) | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht) | bestanden |
| 20 | Fenster B (privat): demo2 anmelden, dieselbe Halle, morgen | 18:00–19:00 „Belegt“ ohne Button | AT-04/6, AK-03.2 | Zweites Konto sieht 17:00–18:00 als belegt | bestanden |
| 21 | **Konkurrenzsituation:** Fenster A und B zeigen denselben Tag. In A 19:00–20:00 buchen. Danach in B (Seite **nicht** neu laden) bei 19:00–20:00 „Buchen“ | B: „Das Zeitfenster ist bereits belegt. Bitte wähle ein anderes freies Zeitfenster.“; 19:00–20:00 „Belegt“; A behält die Buchung | AT-04/7, AK-04.2, Näherung an AK-04.4 | Nachträglich vom Projektverantwortlichen als persönlich durchgeführt und erfolgreich bestätigt (ohne Einzelbericht); echte gleichzeitige HTTP-Anfragen (AK-04.4) davon unberührt | bestanden |
| 22 | Fenster A: „Meine Buchungen“ | Nur Buchungen von demo1 mit Halle, Stadt, Datum, Zeitfenster; keine von demo2 | AT-05, AK-05.1, AT-08/11 | Eigene Buchung mit richtiger Halle, Datum und Uhrzeit | bestanden |
| 23 | Fenster B: ein Zeitfenster buchen, „Meine Buchungen“ öffnen | Nur die Buchung von demo2 | AT-05, AK-05.1 | Zweites Konto sieht die Buchung des ersten nicht; eigene Buchung von demo2 nicht angelegt; übrige Teile nachträglich als erfolgreich bestätigt | bestanden |
| 24 | **Fremde Buchung stornieren:** In Fenster A unter „Meine Buchungen“ mit `F12` das Formular „Stornieren“ untersuchen und die Buchungsnummer im Attribut `action` (`/buchungen/<Nr>/stornieren`) durch die Nummer der Buchung von demo2 ersetzen (die Nummer zeigt Fenster B in seinem Formular); dann in A „Stornieren“ und bestätigen | „Diese Buchung kann nicht storniert werden, weil es sie nicht mehr gibt oder sie nicht zu deinem Konto gehört.“; die Buchung von demo2 bleibt in B (nach F5) sichtbar | AT-05, AK-05.3 | Manipulierte HTTP-Anfrage nicht menschlich geprüft | offen (nicht menschlich geprüft) |
| 25 | Fenster A: „Stornieren“, Rückfrage **abbrechen** | Buchung bleibt | AT-05, AT-08/12 | Rückfrage erscheint; „Abbrechen“ lässt die Buchung bestehen | bestanden |
| 26 | „Stornieren“, Rückfrage **bestätigen** | „Die Buchung wurde storniert. Das Zeitfenster ist wieder frei.“; Buchung fehlt; das Zeitfenster ist in der Zeitfensteransicht wieder „Frei“ | AT-05, AK-05.2, AT-08/13 | Stornierung mit Bestätigung; Zeitfenster wieder frei und buchbar | bestanden |
| 27 | Fenster A: „Abmelden“, danach Zurück-Taste und F5 | Gaststatus, auch nach Zurück und Neuladen | AT-01/6–7 | Abmelden und Kontowechsel erfolgreich; Zurück-Taste und F5 zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |

## 2. Darstellung, Tastatur und Barrierearmut

| Nr. | Aktion | Erwartetes Ergebnis | Bezug | Beobachtet | Urteil |
|---|---|---|---|---|---|
| 28 | Nur mit Tastatur (Tab, Umschalt+Tab, Enter): Seite laden, Tab drücken, eine PLZ-Suche und als demo1 eine Buchung ausführen | Zuerst „Zum Inhalt springen“; Fokus immer deutlich sichtbar; alles ohne Maus bedienbar | AT-08/17 | Keine gesonderte Tastaturprüfung | offen (nicht menschlich geprüft) |
| 29 | Status ohne Farbe beurteilen (z. B. Graustufen in den Windows-Farbfiltern oder Ausdruck) | „Frei“/„Belegt“ als Wort und Symbol erkennbar | AT-08/9 | Gesonderte Graustufenprüfung nicht ausdrücklich bestätigt | offen (nicht menschlich geprüft) |
| 30 | Browser-Zoom 200 % | Inhalte lesbar, nichts abgeschnitten | AT-08 (ergänzend) | Keine gesonderte Zoomprüfung | offen (nicht menschlich geprüft) |
| 31 | Gerätemodus der Entwicklerwerkzeuge (`F12`, `Strg+Umschalt+M`): 320 px, 390 px, 768 px | Kein waagerechtes Scrollen; 320/390 px einspaltig, 768 px zwei Spalten | AT-08/15–16 | Nur 393 × 852 px mit Einzelbericht: Hallenkarten, Texte und Buttons korrekt; 320, 390 und 768 px nachträglich als erfolgreich bestätigt | bestanden |
| 32 | **Echtes Smartphone** (falls vorhanden, siehe unten): Übersicht, PLZ-Feld antippen, eine Buchung | Ziffernblock beim PLZ-Feld; Knöpfe gut antippbar; kein waagerechtes Scrollen | AT-07/11, AT-08/15 | Kein echtes Smartphone | offen (nicht menschlich geprüft) |
| 33 | **Echtes Tablet** (falls vorhanden) | Zwei Spalten, nichts abgeschnitten | AT-08/16 | Kein echtes Tablet | offen (nicht menschlich geprüft) |
| 34 | **Persönliche visuelle Abnahme:** Gesamteindruck aller Seiten (Übersicht, Zeitfenster, Meine Buchungen, Anmelden, 404) | Ruhiges, einheitliches, professionelles Erscheinungsbild; keine Platzhalter, Tippfehler oder Darstellungsfehler | AT-08/1 | Design, Logo und Navigation in Ordnung, keine Fehler gefunden; 404-Seite zunächst nicht einzeln berichtet, nachträglich als erfolgreich bestätigt | bestanden |
| 35 | Optional: Screenreader (Windows-Sprachausgabe `Strg+Win+Enter`) auf Übersicht und Zeitfensterseite | Überschriften, Formularfelder und Status werden verständlich vorgelesen | R75 (bisher nicht geprüft) | Kein Screenreader | offen (nicht menschlich geprüft) |

**Echte Geräte im eigenen WLAN (nur bei Bedarf):** Der Server muss dann im lokalen Netz erreichbar sein. Nur in einem vertrauenswürdigen privaten Netz und nur für die Dauer des Tests:

```powershell
.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001 --host 0.0.0.0
ipconfig    # IPv4-Adresse des PCs, z. B. 192.168.178.20
```

Auf dem Gerät `http://<IPv4-Adresse>:5001/` öffnen. Fragt die Windows-Firewall nach, nur „Private Netzwerke“ erlauben. Nach dem Test den Server mit `Strg+C` beenden und ohne `--host` neu starten. Ist kein Gerät verfügbar, in Nr. 32/33 „nicht verfügbar“ eintragen; der Gerätemodus (Nr. 31) ist dann nur ein Ersatz.

## 3. Start ohne SECRET_KEY (AT-01, Schritt 8)

Server mit `Strg+C` beenden, dann in **derselben** PowerShell:

```powershell
Remove-Item Env:HALLENBUCHUNG_SECRET_KEY
$env:HALLENBUCHUNG_DATENBANK = "$env:TEMP\hallenbuchung-at36-ohne-key\hallenbuchung.db"
.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001
Test-Path "$env:TEMP\hallenbuchung-at36-ohne-key"
```

| Nr. | Erwartetes Ergebnis | Bezug | Beobachtet | Urteil |
|---|---|---|---|---|
| 36 | Kein Start; verständliche Meldung „Kein SECRET_KEY gesetzt …“; `Test-Path` liefert `False` (keine Datenbank angelegt) | AT-01/8 | Start ohne SECRET_KEY nicht menschlich geprüft | offen (nicht menschlich geprüft) |

## 4. Altbestand mit ehemaliger Demo-Buchung (R75-09)

Legt eine **eigene** Datenbank wie vor #75 an: 30 reale Hallen, drei Demo-Hallen, eine Buchung von demo1 in „Demo-Halle Nord“ (in 7 Tagen) und eine in Halle 4.

```powershell
$env:HALLENBUCHUNG_SECRET_KEY = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))")
$env:HALLENBUCHUNG_DATENBANK = "$env:TEMP\hallenbuchung-at36-alt\hallenbuchung.db"
Remove-Item -Recurse -Force "$env:TEMP\hallenbuchung-at36-alt" -ErrorAction SilentlyContinue
$env:PYTHONPATH = "src"
@'
import os, sqlite3
from datetime import date, timedelta
from hallenbuchung.repositories.datenbank import initialisiere_datenbank
pfad = os.environ["HALLENBUCHUNG_DATENBANK"]
os.makedirs(os.path.dirname(pfad), exist_ok=True)
initialisiere_datenbank(pfad)
tag = (date.today() + timedelta(days=7)).isoformat()
con = sqlite3.connect(pfad)
con.executemany("INSERT INTO halle (id, name, stadt) VALUES (?, ?, ?)",
                [(1, "Demo-Halle Nord", "Flensburg"), (2, "Demo-Halle Süd", "Flensburg"),
                 (3, "Demo-Halle West", "Heide")])
con.executemany("INSERT INTO buchung (nutzer_id, halle_id, datum, zeitfenster_nummer) "
                "VALUES (?, ?, ?, ?)", [(1, 1, tag, 2), (1, 4, tag, 3)])
con.commit(); con.close()
print("Altbestand angelegt:", pfad, "Buchungstag", tag)
'@ | .\.venv\Scripts\python.exe -
.\.venv\Scripts\flask.exe --app hallenbuchung run --port 5001
```

| Nr. | Aktion | Erwartetes Ergebnis | Bezug | Beobachtet | Urteil |
|---|---|---|---|---|---|
| 37 | Übersicht öffnen | 30 Karten, keine „Demo-Halle“ | R75-09 | Altbestand persönlich durchgeführt; als Gesamtprüfung erfolgreich bestätigt | bestanden |
| 38 | `http://127.0.0.1:5001/hallen/1/zeitfenster` aufrufen | „Diese Halle gibt es nicht.“, kein „Buchen“ | R75-09 | Altbestand persönlich durchgeführt; als Gesamtprüfung erfolgreich bestätigt | bestanden |
| 39 | Als demo1 anmelden, „Meine Buchungen“ | Beide Buchungen; nur bei Nord das Abzeichen „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ | R75-09, AK-05.1 | Altbestand persönlich durchgeführt; als Gesamtprüfung erfolgreich bestätigt | bestanden |
| 40 | Buchung in Nord stornieren (Rückfrage bestätigen) | Bestätigung; nur noch die Buchung in Halle 4 | R75-09, AK-05.2 | Altbestand persönlich durchgeführt; als Gesamtprüfung erfolgreich bestätigt | bestanden |

## 5. Nicht manuell geprüfte Teile

- **Echte Gleichzeitigkeit (AK-04.4, NFR-04):** Zwei Klicks in exakt derselben Millisekunde lassen sich von Hand nicht verlässlich erzeugen. Nr. 21 prüft nur die Näherung. Der Nachweis liegt bei TC-93 und TC-94 (je 30 echte parallele Versuche, genau eine Buchung).
- **Direkt übermittelte Anfrage für einen vergangenen Tag (AK-04.5, zweiter Teil):** automatisiert mit TC-103 und AT-04 (Browserlauf). Optional von Hand: in Nr. 18 vor dem Klick auf „Buchen“ mit `F12` im versteckten Feld `datum` das gestrige Datum eintragen; erwartet wird der Hinweis zu vergangenen Tagen und keine Buchung.
- **Antwortzeit NFR-01:** automatisiert mit TC-85, TC-145 und TC-171; subjektiv bei jedem Schritt beobachten („Seite erscheint ohne merkliche Wartezeit“).

## 6. Ergebnisse dokumentieren

1. Während des Ablaufs in die Spalten „Beobachtet“ und „Urteil“ dieser Datei eintragen: **bestanden**, **nicht bestanden** (mit kurzer Beschreibung der Abweichung) oder **nicht durchgeführt / nicht verfügbar** (mit Grund).
2. Danach in [akzeptanztests.md](akzeptanztests.md) je AT die Zeile „Umgebung“ und die Tabelle „Gesamturteil | Prüfer | Datum | Anmerkungen“ ausfüllen; bei AT-04 und AT-08 zusätzlich die Klickzahl aus Nr. 16.
3. Bei einer Abweichung: Bildschirmfoto anfertigen, Schritt-Nr. und erwartetes/beobachtetes Ergebnis notieren, als Issue oder Befund im Reviewprotokoll #36 erfassen. Nicht nachträglich das erwartete Ergebnis an die Beobachtung anpassen.
4. In [reviewprotokoll-36.md](reviewprotokoll-36.md) die Spalte „Menschliche Prüfung“ ausfüllen.
5. Testdaten löschen: `Remove-Item -Recurse -Force "$env:TEMP\hallenbuchung-at36*"`.

---

**KI-Nutzung:** Anleitung erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #36. Die Erwartungswerte stammen aus [akzeptanztests.md](akzeptanztests.md), den Akzeptanzkriterien und den Entscheidungen zu #75. Am 10.12.2026 hat der Projektverantwortliche die browserbezogenen Schritte der Anleitung selbst ausgeführt; seine Ergebnisse hat Claude Code nach seinen Angaben eingetragen. Eine gesonderte menschliche Durchsicht der Anleitung als Dokument ist nicht dokumentiert.
