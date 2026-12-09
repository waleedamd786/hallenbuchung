# Gestaltungskonzept – HallenBuchung (Issue #75)

> **Herkunft:** Dieses Konzept ist eine **Projektentscheidung des Projektverantwortlichen** im Auftrag zu Issue #75 („Professionelles und responsives Webdesign“). Es stammt **nicht** aus den Interviews I-01/I-02 und ist **keine Vorgabe der Lehrveranstaltung**. Es verändert keine Anforderung. REQ-01 bis REQ-05 und NFR-01 bis NFR-06 gelten unverändert; einzige textliche Anpassung ist die Du-Ansprache (R30-12, siehe Abschnitt 7).
>
> Erstellt am 07.12.2026, ergänzt am 09.12.2026. Umsetzung mit Claude Code (Opus); die Prüfung durch den Projektverantwortlichen steht aus.

## 1. Ziele und Grenzen

**Ziele:**
- HallenBuchung soll wie ein ruhiges, vertrauenswürdiges Buchungsportal wirken.
- Die Seiten sollen auf Smartphone (ab 320 px), Tablet und Desktop ohne waagerechtes Scrollen bedienbar sein (R71-06).
- Die Oberfläche soll durchgehend deutsch sein und mit „du“ ansprechen (R30-12).
- Für unbekannte Adressen gibt es eine eigene deutsche 404-Seite (R30-13).

**Feste Grenzen (aus dem Auftrag):**
- Keine Frameworks, kein CDN, keine Webfonts, keine fremden oder kostenpflichtigen Bilder.
- Alle Grafiken sind eigene SVG-Dateien bzw. Inline-SVG im Repository.
- Unverändert bleiben:
  - Datenmodell, Hallendaten, Buchungslogik, Berechtigungen, CSRF-Schutz, HTTP-Methoden und Formularfelder;
  - der Klickweg für NFR-02.
- Keine neue Fachfunktion. Die Datums-Schnellauswahl verwendet die bisherigen sieben Datumslinks, nur anders dargestellt.
- Die Rückfrage vor dem Stornieren bleibt ein Inline-Handler (R30-14, bewusst nicht verdeckt).

## 2. Farben und Kontraste

Die Farben sind als CSS-Variablen in [hallenbuchung.css](../../src/hallenbuchung/static/css/hallenbuchung.css), Abschnitt 1, festgelegt.

| Rolle | Variable | Wert |
|---|---|---|
| Primärfarbe (Kopf, Knöpfe, Überschriften) | `--farbe-primaer` | `#103c31` |
| Sekundärfarbe (Links, Akzente) | `--farbe-sekundaer` | `#287b60` |
| Seitenhintergrund | `--farbe-hintergrund` | `#f5f7f6` |
| Karten | `--farbe-karte` | `#ffffff` |
| Haupttext | `--farbe-text` | `#172b24` |
| Sekundärtext | `--farbe-text-zweit` | `#52665d` |
| Feldränder | `--farbe-linie-stark` | `#76897f` |
| Status „Frei“ (Text/Fläche) | `--farbe-frei` / `--farbe-frei-flaeche` | `#17663f` / `#e5f4eb` |
| Status „Belegt“ (Text/Fläche) | `--farbe-belegt` / `--farbe-belegt-flaeche` | `#a12a2a` / `#fbeaea` |
| Hinweisleiste (Text/Fläche) | `--farbe-warnung` / `--farbe-warnung-flaeche` | `#6b4300` / `#fff4d9` |
| Fokusrahmen | `--farbe-fokus` | `#b45309` |

**Berechnete Kontrastverhältnisse** (WCAG-Formel, per Skript berechnet am 07./09.12.2026; Schwellen: 4,5:1 für Text, 3:1 für Bedienelement-Ränder und Fokus):

| Kombination | Verhältnis |
|---|---|
| Haupttext auf Hintergrund / auf Karte | 13,87:1 / 14,92:1 |
| Sekundärtext auf Hintergrund / Karte / Fußzeile | 5,71:1 / 6,15:1 / 5,27:1 |
| Weiß auf Primärfarbe / auf Sekundärfarbe | 12,26:1 / 5,13:1 |
| Link (Sekundärfarbe) auf Hintergrund / Karte | 4,77:1 / 5,13:1 |
| „Frei“ auf grüner Fläche / „Belegt“ auf roter Fläche | 6,14:1 / 6,27:1 |
| Hinweisleiste | 7,91:1 |
| Filterchip | 10,41:1 |
| Texte im Einstiegsbereich (auf Primärfarbe) | 9,04:1 / 10,54:1 |
| Fokusrahmen auf Hintergrund / Karte | 5,02:1 / 4,67:1 |
| Feldrand auf Weiß | 3,71:1 (vorher 2,21:1, korrigiert, siehe Reviewprotokoll #75) |

**Status nie nur über Farbe:** „Frei“ und „Belegt“ stehen immer als Wort und mit eigenem Symbol (Haken bzw. Kreuz) da. Nur freie Zeitfenster haben für angemeldete Nutzer einen „Buchen“-Knopf.

## 3. Typografie

- Systemschriften: `"Segoe UI", system-ui, -apple-system, "Helvetica Neue", Roboto, Arial, sans-serif`. Es werden keine Webfonts geladen, also keine Fremdanfragen und keine Lizenzfragen.
- Überschriften skalieren mit `clamp()`, damit sie auf 320 px nicht umbrechen und auf großen Bildschirmen nicht verloren wirken.
- Zeitangaben sind in Tabellenziffern gesetzt (`font-variant-numeric: tabular-nums`), damit die Zeitfenster bündig untereinander stehen.

## 4. Logo und Grafiken

| Datei | Inhalt | Verwendung |
|---|---|---|
| `static/img/logo.svg` | Abgerundetes Quadrat mit Hallendach, Spielfeldlinien und einem Bestätigungspunkt | Kopfzeile (mit Alternativtext) und Favicon |
| `static/img/sporthalle.svg` | Stilisierte Halle mit Spielfeld, Ball und einer angedeuteten Zeitfensterkarte (neutrale Balken statt Uhrzeiten) | Einstiegsbereich der Startseite, dekorativ (`alt=""`) |
| `static/img/spielfeld.svg` | Neutrales Spielfeld | Kopfbild jeder Hallenkarte, dekorativ |
| `templates/_symbole.html` | Jinja-Makro `symbol(name)` mit Inline-SVG-Symbolen (Suche, Standort, Kalender, Uhr, Frei, Belegt, Info, Warnung u. a.) | Alle Seiten; immer `aria-hidden="true"`, die Bedeutung steht im Text daneben |

Bewusst keine Fotos realer Hallen: Rechte und Aktualität wären nicht gesichert, und ein Foto könnte eine Kooperation mit den Betreibern suggerieren, die es nicht gibt.

## 5. Komponenten und Seiten

| Komponente | CSS-Klassen | Zweck |
|---|---|---|
| Knöpfe | `.knopf`, `.knopf-zweit`, `.knopf-gefahr`, `.knopf-voll` | Primäraktion, Nebenaktion, Stornieren, volle Breite |
| Karten | `.karte`, `.hallenkarte`, `.buchungskarte`, `.suchkarte` | Gruppierte Inhalte mit Schatten und Radius |
| Hinweise | `.hinweis-erfolg`, `.hinweis-fehler`, `.hinweis-info` | Rückmeldungen mit Symbol und Rolle (`status`/`alert`) |
| Abzeichen | `.abzeichen` | z. B. „Demo-Halle“ für Hallen ohne Anschrift; seit R75-09 unter „Meine Buchungen“ „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ bei Altbuchungen. In den regulären Daten ist keins sichtbar |
| Leerzustand | `.leerzustand` | Keine Treffer, keine Buchungen |
| Zeitfenster | `.slot`, `.slot-frei`, `.slot-belegt`, `.status` | Zeitfensterliste mit Text und Symbol |

| Seite | Gestaltung |
|---|---|
| Startseite | Einstiegsbereich mit Überschrift „Deine Halle. Deine Trainingszeit.“ und Kennzahlen, die aus den Daten abgeleitet werden: Zahl der realen Hallen (mit PLZ) und Zahl der Städte. Darunter Suchkarte (Stadt, Postleitzahl, „Filtern“, „Filter zurücksetzen“), Trefferzahl, Filterchips, Hallenraster |
| Zeitfenster | Zurück-Link, Hallenname, Ort, Datumskarte mit sieben Tages-Chips, Liste der fünf Zeitfenster |
| Meine Buchungen | Buchungskarten (Halle, Stadt, Datum, Zeitfenster) mit „Stornieren“, Leerzustand mit Verweis zur Übersicht |
| Anmelden | Zentrierte Anmeldekarte; Hinweis, dass es keine Registrierung gibt |
| Fehlerseiten | Eigene 404-Seite (`nicht_gefunden.html`) und 500-Seite (`fehler.html`), jeweils mit Weg zurück zur Übersicht |

Alle Seiten haben dasselbe Grundgerüst (`base.html`):
- Sprunglink „Zum Inhalt springen“;
- Hinweisleiste zum Studienprojekt;
- Kopfzeile mit Logo, Navigation (`aria-current="page"`) und Anmeldestatus;
- Inhaltsbereich mit Flash-Meldungen;
- Fußzeile mit dem vollständigen Hinweis. Seit R75-11 steht in Hinweisleiste und Fußzeile derselbe Wortlaut: „Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“

## 6. Responsives Verhalten

Mobile-first. Es gibt zwei Umbruchpunkte:

| Breite | Verhalten |
|---|---|
| unter 40rem (640 px) | einspaltiges Hallenraster; Kopfzeile scrollt mit (nicht fixiert, damit auf kleinen Bildschirmen Platz für Inhalte bleibt, R75-01); Suchfelder untereinander |
| ab 40rem | zweispaltiges Raster; fixierte Kopfzeile; Suchfelder nebeneinander |
| ab 64rem (1024 px) | dreispaltiges Raster; Einstiegsgrafik neben dem Text |

Geprüft wurde mit Headless Chrome bei 320, 375, 390, 768, 1024, 1440 und 1920 px auf zehn Seitenzuständen: kein waagerechtes Scrollen (Reviewprotokoll #75, Abschnitt 4). Auf echten Geräten wurde nicht geprüft.

## 7. Sprache und Anrede

Die Anwendung duzt durchgehend: Überschriften, Hinweise, Fehlermeldungen und die Rückfrage vor dem Stornieren. Damit ist der Widerspruch aus R30-12 aufgelöst, wo die Rückfrage duzte, alles andere siezte. Die zwei Hinweise aus REQ-02.4/REQ-02.5 wurden in den Anforderungen mit Änderungsvermerk angepasst. Alle übrigen Texte waren nicht wörtlich spezifiziert.

## 8. Barrierearmut – Maßnahmen und Grenzen

**Umgesetzt:**
- `lang="de"`, genau eine `h1` je Seite, Sprunglink, sichtbarer Fokusrahmen (3 px, `#b45309`);
- Formularfelder mit `<label>`, `aria-invalid` und `aria-describedby` bei ungültiger PLZ;
- Rollen `status`/`alert` für Meldungen, `aria-current` in der Navigation;
- Alternativtext für das Logo, dekorative Grafiken mit leerem `alt` bzw. `aria-hidden`;
- Status als Text und Symbol, nie nur als Farbe;
- `prefers-reduced-motion` schaltet Übergänge ab; `forced-colors` erhält Rahmen und Fokus.

**Grenzen:** Es wurde **keine vollständige Barrierefreiheitsprüfung** (z. B. nach WCAG 2.2 AA oder BITV) durchgeführt. Es gab keinen Test mit Screenreader, Bildschirmlupe oder echten Nutzern. Die Aussagen beschränken sich auf die oben genannten Maßnahmen und die automatisierten Prüfungen in TC-185 und AT-08, Schritt 17.

## 9. Entscheidungen

| Nr. | Entscheidung | Begründung |
|---|---|---|
| G-1 | Ein zentrales Stylesheet ohne Framework | Auftrag; keine neue Abhängigkeit; nachvollziehbar und klein genug für ein Einzelprojekt |
| G-2 | Hallenkarten statt Tabelle | Die fünfspaltige Tabelle war auf Smartphones zu breit (R71-06); Karten brechen sauber um |
| G-3 | Kennzahlen aus den Daten, nicht fest im Template | Bei anderen Startdaten (vgl. NFR-06) bleiben die Zahlen korrekt; geprüft mit TC-178 |
| G-4 | Kopfzeile erst ab 40rem fixiert | Auf kleinen Bildschirmen nahm die fixierte Kopfzeile zu viel Höhe ein (R75-01) |
| G-5 | Eigene SVG-Grafiken statt Fotos | Keine Rechte- und Kooperationsfragen; geringe Dateigröße |
| G-6 | 404-Handler auf App-Ebene | Deutsche Seite auch für Adressen außerhalb des Blueprints (R30-13); die fachliche 404 „Halle nicht gefunden“ bleibt unverändert (TC-181) |
| G-7 | Einstiegsgrafik auch auf Smartphones laden (R75-08) | Vom Projektverantwortlichen am 09.12.2026 akzeptiert: 3,3 KB, keine Fremdanfrage, NFR-01 eingehalten |
| G-8 | Rückfrage vor dem Stornieren als JavaScript-Dialog (R75-07, R30-14) | Vom Projektverantwortlichen am 09.12.2026 als bekannte Einschränkung akzeptiert. Ohne JavaScript entfällt nur die Rückfrage; Anmeldung, CSRF-Token und Eigentümerprüfung prüft der Server unabhängig davon |
