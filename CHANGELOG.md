# Änderungsprotokoll

Diese Datei dokumentiert die Änderungen je Release von HallenBuchung.

## [Unreleased]

Keine Einträge.

## [v1.0] – in Vorbereitung

**Release:** Abschluss und Abgabe. Vorbereitet am 16.12.2026 (#45) auf dem Branch `release-v10-45`, Ausgangsstand `decbe4d`. Git-Tag `v1.0` und GitHub-Release sind noch nicht erstellt; beides folgt nach dem Merge auf `main` aus dem Merge-Commit. Release Notes (Entwurf): [docs/release-notes-v1.0.md](docs/release-notes-v1.0.md). Die folgenden Einträge standen bis zum 16.12.2026 unter „Unreleased“.

### Geändert

- Traceability-Matrix vervollständigt: Abschnitt 7 verknüpft jede Anforderung mit Ziel, Use Case, Architektur, Entwurf, Code (Klassen, Methoden, Funktionen), Testfällen, Akzeptanztests, Ergebnis mit Bezugsstand und einheitlichem Status; Rückwärtsprüfung; Anhang A ordnet alle 200 Testfälle ihrer Testfunktion zu; veraltete Statusangaben korrigiert. Reviewprotokoll `docs/testing/reviewprotokoll-40.md` (#40).
- Architektur: UC-09 (Postleitzahlsuche) im Anforderungsbezug der Komponenten „Web-Oberfläche“ und „Hallen“ ergänzt, mit Änderungsvermerk; keine Architekturänderung (R40-04, #40).
- Detailentwurf: Bezugsangaben in den Abschnitten 1, 2 und 5 auf UC-01 bis UC-09 ergänzt, mit Änderungsvermerk; Entwurfsinhalte unverändert (R40-10, #40).
- MoSCoW-Prioritäten vom Projektverantwortlichen validiert (R40-06, #40):
  - REQ-02.3 bis REQ-02.5 (Postleitzahlsuche) jetzt Could;
  - REQ-04.4 bleibt Must, mit ausdrücklicher Begründung;
  - NFR-01, NFR-03, NFR-04, NFR-05 Must und NFR-02, NFR-06 Should, mit Begründung nach Projektaufgabe P1, S. 2;
  - Vererbungsregel präzisiert;
  - Abmelden REQ-01 und reale Hallen REQ-02 zugeordnet.

  Aktualisiert: 04-1, 05-nfr, 04-2, 01-einleitung, Traceability, Testbericht, Testkonzept. IDs, Anforderungstexte und AK sind unverändert.
- 04-1, Abschnitt 5: Trennzeile der Tabelle „Übersicht der Querverweise“ auf sechs Spalten korrigiert (R40-11, #40).
- KI-Nutzung abschließend überprüft (#41). `docs/ki-nutzung.md` enthält jetzt:
  - Titel und Übersicht, Rollen und Lesart;
  - Arbeitsmodi von Claude Code (Plan-, manueller und Auto-Modus);
  - Statusnachtrag zu allen eigenen Prüfungen mit Stand 14.12.2026;
  - weitere ChatGPT-Nutzung ab 04.12.2026;
  - Abgleich mit den Vorgaben der Lehrveranstaltung;
  - die wiederhergestellten Einträge vom 28.11. bis 30.11.2026;
  - Nachträge zu Leitfaden und Retrospektiven;
  - einheitliche Gliederung.

  Das Promptprotokoll `docs/ki/prompts.md` enthält jetzt Originalauszüge der Aufträge an Claude Code (P-02 bis P-24). Platzhalter und veraltete Statusangaben sind in README, Promptprotokoll, `src/README.md` und `tests/README.md` aktualisiert.
- README auf den tatsächlichen Stand gebracht (#43):
  - umgesetzter Funktionsumfang einschließlich Postleitzahlsuche statt „Geplanter Funktionsumfang“;
  - neue Abschnitte Voraussetzungen, Installation, Konfiguration, Start, Bedienung, Tests und Qualitätsprüfungen sowie Einschränkungen;
  - Projektstand als aktueller Stand statt datierter Zwischenstände (D-03); Projektphase 5 ohne die entfallene Änderungsanforderung (D-04); Releasetabelle mit den Git-Tags und dem Pre-release v0.9 (D-01);
  - Dokumentationslinks nach Bereichen geordnet.
- CHANGELOG: Nachtrag zum Stand von v0.9 (Merge, Tag und Pre-release) und Abschnitt „Weitere geplante Releases“ aktualisiert (D-02, #43).
- Release Notes v0.9: datierter Nachtrag zu Merge, Tag, Pre-release und dem Stand der Folge-Issues #40 bis #45; der ursprüngliche Text bleibt erhalten (#43).
- Ordner-READMEs in `docs/`, `src/` und `tests/`: Überschriften wie „Geplante Inhalte“ und veraltete Statusangaben aus Issue #1 auf den Ist-Stand gebracht (D-05, #43).
- Abschließende Qualitätskontrolle (#44, Phase 2): `main` mit #42 und #43 integriert; README (Stand, abschließende Messung, Einschränkung zur CSRF-Fehlerseite, Projektstand), Release Notes v0.9 und Testbericht (datierte Nachträge), Testing- und Test-README sowie KI-Protokoll auf den integrierten Stand gebracht.
- Nachtrag vom 16.12.2026 (#45): Die vom Projektverantwortlichen bestätigte Durchführung der offenen menschlichen Prüfungen aus Reviewprotokoll #44, Abschnitt 4.7, ist in Reviewprotokoll #44, Testbericht, KI-Protokoll und README dokumentiert; README-Projektstand aktualisiert. Ergänzt: öffentliches Repository statt Lesezugriff für den Lehrenden, erfolgreicher CI-Lauf #136 auf `main`, Browser und Auflösung der manuellen Browserprüfungen, Status von #32 und #33.
- Reviewbefunde R37-01, R38-02, R39-01 und R40-01 mit den Originaltexten der Issues #37 bis #40 abgeglichen; datierte Nachträge in den Reviewprotokollen #37 bis #40 und #44, im Testbericht und im KI-Protokoll: R37-01, R38-02 und R40-01 behoben; R39-01 teilweise erfüllt, weil die Traceability erst nach dem Tag `v0.9` mit #40 aktualisiert wurde (#45).
- Traceability: datierte Ergänzung vom 16.12.2026 mit dem Abschlusslauf vom 15.12.2026 und den bestätigten menschlichen Prüfungen; Prüfung vor dem Release dokumentiert (#45).
- README: Releasetabelle (v1.0 in Vorbereitung), Projektstand, Repository-Link und Dokumentationslinks (#45).

### Hinzugefügt

- Persönliche Projektreflexion `docs/reflexion.md` mit KI-Transparenzhinweis; KI-Nutzung zu #42 in `docs/ki-nutzung.md` dokumentiert (#42).
- Vorbereitende Qualitätskontrolle (#44, Phase 1): Checkliste der Professorenvorgaben mit Status und offenen Maßnahmen, Stand der offenen Reviewbefunde und menschlichen Prüfungen, Dokumentationsprüfung aller Markdown-Dateien, Vorschlag zu R26-05 (deutsche CSRF-Fehlerseite, noch nicht umgesetzt) in `docs/testing/reviewprotokoll-44.md`, Abschnitt 2.
- Reviewprotokoll #44, Abschnitt 4 (Phase 2): Integration von `main`, Abschlusslauf vom 15.12.2026 (371/371, 490/490 Anweisungen, 66/66 Zweige, NFR-05 10/10), Status aller Kontrollpunkte und Reviewbefunde, Abdeckungsmatrix der Professorenvorgaben, noch erforderliche menschliche Prüfungen und Vorschlag zur Online-Bereitstellung (#44).
- Release Notes v1.0 (Entwurf) `docs/release-notes-v1.0.md` und Reviewprotokoll `docs/testing/reviewprotokoll-45.md` mit Traceability-Prüfung und Release-Bereitschaft (#45).

### Behoben

- `docs/ki-nutzung.md`: Die am 03.12.2026 (`ee99460`) versehentlich überschriebenen Einträge der Erstfassung sind aus der Git-Historie wiederhergestellt. Fehlerhafte Überschrift „- ## Sprint 3“ und als Fließtext gesetzte Abschnittstitel zu #34 bis #40 sind korrigiert (#41).
- Tabellendarstellung: unmaskierte senkrechte Striche in `|safe` in `reviewprotokoll-75.md` und `testfaelle.md` maskiert; Reviewprotokoll `docs/testing/reviewprotokoll-44.md` (R40-12, #44). Verweis auf die Behebung im Reviewprotokoll #40 nachgetragen.
- Abgelehnte CSRF-Prüfungen (fehlendes, ungültiges oder abgelaufenes Formular-Token) zeigen jetzt die deutsche Fehlerseite „Anfrage abgelehnt“ statt der englischen Standardseite „400 Bad Request“. Status 400 und CSRF-Schutz bleiben unverändert; neue Tests TC-210 bis TC-213 (R26-05, #44).

### Bekannte Einschränkungen und offene Prüfungen

- Lokaler Betrieb mit dem Flask-Entwicklungsserver; keine Online-Bereitstellung.
- Rückfrage vor dem Stornieren nur mit JavaScript (R30-14, R75-07); sonstige 400-Fehler mit englischer Standardseite (R44-04).
- Nicht durchgeführt bzw. nicht bestätigt: formale Inspektion, menschlicher Abgleich der Qualitätsszenarien, Entwurfsreview v0.3, menschliche Konsistenzprüfung der Traceability. Einzelergebnisse der bestätigten menschlichen Prüfungen vom 16.12.2026 sind nicht dokumentiert.
- R39-01: Die Traceability für v0.9 wurde erst nach dem Tag `v0.9` mit #40 aktualisiert (offengelegte Prozessabweichung).

## [v0.9] – 2026-12-11

**Release:** Implementierung und Tests. Vorbereitet am 11.12.2026 (#39); Git-Tag `v0.9` und GitHub-Release folgen nach dem Merge auf `main` aus dem Merge-Commit. Release Notes: [docs/release-notes-v0.9.md](docs/release-notes-v0.9.md).

**Nachtrag 14.12.2026 (#43, D-02):** Pull Request #39 wurde am 12.12.2026 gemergt (`665bc04`). Das Tag `v0.9` liegt auf diesem Merge-Commit. Das GitHub-Release „v0.9 – Implementierung und Tests“ ist als Pre-release veröffentlicht. Der übrige Text dieses Abschnitts gibt den Stand vom 11.12.2026 wieder.

### Hinzugefügt

- SQLite-Schema, Fachmodelle, fachliche Ausnahmen, abstrakte Repository-Schnittstellen und SQLite-Repositorys für die Datenzugriffsschicht (#25).
- Integrationstests TC-20, TC-21 und TC-23 bis TC-44 mit Testfalldokumentation in `docs/testing/testfaelle.md` (#25, #35).
- Review-Checkliste und KI-unterstütztes Reviewprotokoll in `docs/testing/` (#31, #35).
- `pyproject.toml` (Ruff mit 79/72 Zeichen, E501 und W505; pytest-Konfiguration), `requirements.txt` und `requirements-dev.txt` mit festen Versionen (#31).
- Anmeldung mit vorhandenen Testkonten (REQ-01): `create_app()` mit Konfiguration über Umgebungsvariablen, `AnmeldungService`, Routen `/anmelden` und `/abmelden`, vorläufige Startseite und Templates; CSRF-Schutz mit Flask-WTF; neutrale Fehlermeldung und Dummy-Hashprüfung gegen das Ermitteln registrierter Konten (#26).
- Abmelden als ergänzende Funktion ohne eigene Anforderung (#26).
- Unit-Tests TC-45 bis TC-50 und Integrationstests TC-51 bis TC-57 (#26); Akzeptanztest AT-01 in `docs/testing/akzeptanztests.md` (automatisierter Browserlauf in Headless Chrome 8/8 wie erwartet, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-26.md`; Abschnitt J (Web, Session, Formulare) in der Review-Checkliste.
- Hallenübersicht mit Stadtfilter (REQ-02): `HallenService` mit `hallen_anzeigen`, Startseite `/` mit allen Hallen (Name, Stadt), Stadtfilter über den GET-Parameter `stadt`, Zurücksetzen und Hinweis bei leerem Ergebnis; ohne Anmeldung nutzbar (#27).
- Unit-Tests TC-58 bis TC-61 und Integrationstests TC-62 bis TC-67 (#27); Akzeptanztest AT-02 (automatisierter Browserlauf in Headless Chrome 8/8 wie erwartet, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-27.md`.
- Zeitfenster mit Belegungsstatus (REQ-03): `HallenService.zeitfenster_anzeigen`, `ist_belegt` und `halle_anzeigen`; Route `/hallen/<id>/zeitfenster?datum=JJJJ-MM-TT` mit Status frei oder belegt, verständlichen Hinweisen bei unbekannter Halle oder ungültigem Datum und Link je Halle in der Übersicht; ohne Anmeldung nutzbar, rein lesend (#28).
- Unit-Tests TC-68 bis TC-72 und Integrationstests TC-73 bis TC-85 einschließlich NFR-06-Nachweis in der Anzeige (TC-84) und Zeitmessung NFR-01 bei 1.000 Buchungen (TC-85); Akzeptanztest AT-03 (automatisierter Browserlauf 10/10, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-28.md` mit Qualitätsnachweis NFR-01 (#28).
- Zeitfenster buchen (REQ-04): `BuchungService.buche` mit Prüfung von Halle, Zeitfenster und Belegung; Doppelbuchungen durch die UNIQUE-Regel auch bei gleichzeitigen Anfragen ausgeschlossen; Route `POST /hallen/<id>/zeitfenster/<nummer>/buchen` nur für Angemeldete, mit CSRF-Schutz, Nutzer-ID nur aus der Session und Post/Redirect/Get; Buchen-Button je freiem Zeitfenster, Bestätigung und Hinweise als Meldungen, allgemeine Fehlerseite bei technischen Fehlern (#29).
- Buchungsregel für vergangene Tage (REQ-04.4): Der BuchungService lehnt Buchungen für Tage vor dem aktuellen Kalenderdatum in Europe/Berlin vor jedem Datenbankzugriff ab, auch bei direkten HTTP-Anfragen; Hinweis „Vergangene Tage können nicht gebucht werden.“; heute und zukünftige Tage bleiben buchbar. Neu: `VergangenerTagError`, Datumsgeber `heute` mit Standard `heute_in_anwendungszeitzone`, Methode `BuchungService.heute()`, Konfigurationswert `HEUTE`; Prüfung der Zeitzonendaten beim Start (#29).
- Unit-Tests TC-99 bis TC-101 und TC-105 sowie Integrationstests TC-102 bis TC-104 zu REQ-04.4 (AK-04.5 bis AK-04.7); AT-04 um vergangene, heutige und morgige Buchung erweitert (automatisierter Browserlauf 13/13, menschliche Ausführung offen); Reviewbefunde R29-17 bis R29-31 (#29).
- Direkte Datumslinks für die nächsten sieben Tage auf der Zeitfensterseite, damit eine Buchung nach der Anmeldung mit 3 Klicks möglich ist (NFR-02, R29-02, #29).
- Unit-Tests TC-01 bis TC-08 (BuchungService, 100 % Zweigüberdeckung, NFR-05) und Integrationstests TC-22, TC-86 bis TC-98 einschließlich wiederholter Gleichzeitigkeitstests (NFR-04) und Buchen mit anderer Zeitfenstereinteilung (NFR-06); Akzeptanztest AT-04 (automatisierter Browserlauf 10/10 mit 3 Klicks, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-29.md` (#29).
- Eigene Buchungen anzeigen und stornieren (REQ-05): `BuchungService.eigene_buchungen` und `storniere` (atomares Löschen nur eigener Buchungen über `loesche_eigene`, `BuchungNichtVerfuegbarError` für fehlende und fremde Buchungen); Seite „Meine Buchungen“ unter `/buchungen` mit Halle, Datum, Zeitfenster und Button „Stornieren“, Hinweis bei leerer Liste; Menüpunkt nur für Angemeldete; Route `POST /buchungen/<id>/stornieren` mit CSRF-Schutz, Nutzer-ID nur aus der Session und Post/Redirect/Get; keine Stornierungsfrist (#30).
- Unit-Tests TC-09, TC-10, TC-106 bis TC-109 und Integrationstests TC-110 bis TC-124 einschließlich gleichzeitiger Stornierungen und NFR-06 in der Übersicht; Akzeptanztest AT-05 (automatisierter Browserlauf mit getrennten Browser-Kontexten 12/12, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-30.md` (#30).
- 30 reale Sporthallen in Flensburg, Heide, Husum, Kiel, Rendsburg und Neumünster mit Postleitzahl und Adresse in den Startdaten (feste IDs 4 bis 33); Quellenverzeichnis `docs/requirements/hallendaten-quellen.md`. Nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung; die Verteilung wurde mangels belegbarer Anschriften begründet angepasst (Flensburg 3, Heide 5, Husum 1, Kiel 6, Rendsburg 7, Neumünster 8) (#71).
- Hinweis auf jeder Seite: „Diese Anwendung ist ein Studienprojekt. Die Hallenstandorte sind real, die Verfügbarkeiten und Buchungen werden ausschließlich simuliert.“ sowie, dass keine Kooperation mit den Hallenbetreibern besteht (#71).
- Integrationstests TC-130 bis TC-145 (Startdaten, Eindeutigkeit, PLZ und Adresse, neue und bestehende Datenbank, Stadtfilter, Zeitfenster, Buchen und Stornieren realer Hallen, Hinweis, NFR-01 der Übersicht); Akzeptanztest AT-06 (automatisierter Browserlauf 8/8, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-71.md` (#71).
- Postleitzahlsuche in der Hallenübersicht (REQ-02.3 bis REQ-02.5, UC-09): Suchfeld „Postleitzahl“ mit Platzhalter „z. B. 25746“ und Ziffernblock auf Smartphones; exakte Suche nach genau fünf Ziffern als Zeichenkette (führende Nullen bleiben erhalten), Randleerzeichen werden entfernt, leeres Feld filtert nicht; kombinierbar mit dem Stadtfilter (UND); Hinweise „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“ (Status 400) und „Für Ihre Suche wurden keine Sporthallen gefunden.“; aktive Filter werden angezeigt, „Filter zurücksetzen“ hebt beide auf. Neu: `pruefe_postleitzahl`, `UngueltigePostleitzahlError`. Nachträgliche, vom Projektverantwortlichen freigegebene Erweiterung (#73).
- Unit-Tests TC-146 bis TC-153 und Integrationstests TC-154 bis TC-171 (Prüfregel, Repository mit echter SQLite-Datenbank, Übersicht, Kombination, Zurücksetzen, Buchen und Stornieren nach der Suche, NFR-01); Akzeptanztest AT-07 (automatisierter Browserlauf 10/10, menschliche Ausführung offen); Reviewprotokoll `docs/testing/reviewprotokoll-73.md` (#73).
- Professionelles und responsives Webdesign (#75), nach dem [Gestaltungskonzept](docs/design/gestaltungskonzept.md):
  - zentrales Stylesheet `static/css/hallenbuchung.css` ohne Framework, CDN oder Webfonts;
  - eigenes Logo (auch Favicon) und eigene SVG-Grafiken;
  - Symbol-Makro `_symbole.html`;
  - Einstiegsbereich mit Kennzahlen aus den Daten, Suchkarte, Trefferzahl und Filterchips; Hallenkarten statt Tabelle;
  - Datums-Chips; Zeitfenster mit Status als Text und Symbol; Buchungskarten; zentrierte Anmeldekarte;
  - Sprunglink, sichtbarer Fokus und Hinweisleiste auf jeder Seite;
  - Raster mit 1/2/3 Spalten ab 320 px ohne waagerechtes Scrollen.
- Eigene deutsche 404-Seite `nicht_gefunden.html` über einen App-weiten Fehlerhandler; der Status bleibt 404 (R30-13).
- Integrationstests TC-172 bis TC-185 (19 Ausführungen); Akzeptanztest AT-08 (automatisierter Browserlauf 18/18, menschliche Ausführung offen); Reviewprotokoll #75.
- Bereinigung bestehender Datenbanken: `initialisiere_datenbank()` entfernt die drei fiktiven Demo-Hallen, sofern keine Buchung auf sie verweist (`_entferne_demo_hallen`, #75).
- Integrationstests TC-186 bis TC-193 (12 Ausführungen) und Testhelfer `tests/integration/demo_hallen.py`; automatisierte Abschlussläufe AT-01 bis AT-08 ohne Abweichung (#75).
- Altbuchungen ehemaliger Demo-Hallen: Die Hallen erscheinen nicht mehr in der Übersicht und sind nicht mehr neu buchbar, auch nicht über direkte HTTP-Anfragen. Bestehende Buchungen bleiben unter „Meine Buchungen“ sichtbar, tragen das Abzeichen „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ und lassen sich stornieren. Neu: `Halle.ist_ehemalige_demo_halle`, `EHEMALIGE_DEMO_HALLEN`, `HallenService.halle_einer_buchung` (#75, R75-09).
- Unit-Tests TC-194 bis TC-197 und Integrationstests TC-198 bis TC-203 (26 Ausführungen); Testhallen `fuege_testhallen_ein` für Tests, die buchbare Hallen ohne Anschrift brauchen; automatisierte Abschlussläufe AT-01 bis AT-08 erneut ohne Abweichung (#75).
- Abschließende Prüfung der Unit-Tests: Bestandsaufnahme, Vollständigkeit je Fachbereich, Mutationsprobe; Unit-Test TC-204 (Dummy-Hash mit demselben Aufwand wie die Kontenhashes); Reviewprotokoll `docs/testing/reviewprotokoll-34.md` (#34).
- Abschließende Prüfung der Integrationstests: Bestandsaufnahme, Vollständigkeit je Bereich, bewusst begrenzte Mutationsprobe; Integrationstests TC-205 (Zurückrollen bei Fehlern), TC-206 (UNIQUE `email`, CHECK `nummer > 0`), TC-207 (Session-Cookie) und TC-208 (Session nach der Anmeldung), TC-209 (zeitliche Reihenfolge der Zeitfenster bei nicht chronologischen Nummern, Abschlusskorrektur); Reviewprotokoll `docs/testing/reviewprotokoll-35.md` (#35).
- Akzeptanztests abschließend: automatisierte Browserläufe AT-01 bis AT-08 (88/88) und Altbestand (5/5) ohne Abweichung; Browser-Skripte aus dem temporären Arbeitsordner nach `tests/akzeptanz/` übernommen (nur Standardbibliothek, keine pytest-Tests); Anleitung `docs/testing/anleitung-menschliche-akzeptanztests.md`; Reviewprotokoll `docs/testing/reviewprotokoll-36.md` (#36).
- Abschluss der Reviewbefunde zu #36: Abgleich mit der Aufgabenstellung „Akzeptanzkriterien aller Must-Anforderungen überprüfen“ (R36-05); Bewertung der erweiterten Ruff-Befunde der Browser-Skripte mit Zuverlässigkeitskorrekturen (R36-02); Browserläufe danach erneut 93/93 (#36).
- Abschließende Messung der Testabdeckung: 361/361 Tests bestanden, Anweisungen 485/485 und Zweige 66/66 = 100 % ohne Ausschlüsse; NFR-05 getrennt nur mit Unit-Tests 10/10 Zweige im BuchungService; Reviewprotokoll `docs/testing/reviewprotokoll-37.md` (#37).
- Automatische Prüfung von NFR-05 in GitHub Actions: eigener Schritt mit Unit-Test-Messung des BuchungService und Prüfskript `tests/qualitaet/pruefe_nfr05.py` (Zweigüberdeckung mindestens 80 %, Fehlschlag bei Unterschreitung oder ungültigen Messdaten); Folienabgleich im Reviewprotokoll #37 (#37).
- Testkonzept `docs/testing/testkonzept.md` (R34-07) und Testbericht `docs/testing/testbericht.md` mit Ergebnissen, Testabdeckung, Erfüllung von REQ-01 bis REQ-05, 21 AK und NFR-01 bis NFR-06, Grenzen der Qualitätssicherung (R37-04), Befunden und Qualitätsurteil; Reviewprotokoll `docs/testing/reviewprotokoll-38.md` (#38).
- Release Notes `docs/release-notes-v0.9.md` und Reviewprotokoll `docs/testing/reviewprotokoll-39.md` zur Release-Bereitschaft (#39).

### Geändert

- Quellcodedokumentation nach Review überarbeitet: Modulköpfe, Google-Docstrings, Blockkommentare, benannte Konstanten (#31).
- Datenbankregel für gültige Kalenderdaten ergänzt, einschließlich Untergrenze Jahr 0001 (S-30); Demo-Passwort-Hashes mit Werkzeug neu erzeugt und fiktive Testzugänge im README dokumentiert (#25).
- Coding-Standard erweitert (#31). Reichweite der Ruff-Prüfungen präzisiert (S-31): E501 prüft Python-Zeilen einschließlich Inline-Kommentaren auf höchstens 79 Zeichen, W505 Docstrings und eigenständige Kommentarzeilen auf höchstens 72 Zeichen. Die 72-Zeichen-Grenze wird für Inline-Kommentartext und SQL-Kommentare nicht automatisch geprüft; diese werden im Review manuell kontrolliert (Checkliste C1). Die Ruff-Konfiguration bleibt unverändert.
- Indirekte Abhängigkeiten in `requirements.txt` und `requirements-dev.txt` vollständig gepinnt (#31).
- GitHub Actions installiert die gepinnten Abhängigkeiten aus `requirements-dev.txt` und setzt kein `PYTHONPATH` mehr; der Pfad kommt aus `pyproject.toml` (#31).
- `.gitignore`: Ignore-Muster für SQLite-Begleitdateien (-journal, -wal, -shm) ergänzt.
- Traceability-Matrix um teilweise umgesetzte Code- und Testnachweise der Datenzugriffsschicht ergänzt; KI-Nutzung dokumentiert.
- `NutzerRepository` um `finde(nutzer_id)` erweitert, um den angemeldeten Nutzer aus der Session zu laden; Klassendiagramm im Detailentwurf entsprechend ergänzt (#26).
- `requirements.txt`: Flask-WTF 1.3.0 und WTForms 3.3.2 ergänzt (#26).
- Schlüssel des AnmeldungService in `app.extensions` nur noch an einer Stelle definiert (Befund R26-11, #26).
- Vorläufige Startseite durch die Hallenübersicht ersetzt; Blueprint von `anmeldung` in `web` umbenannt, Pfade unverändert (R27-01, #27).
- Detailentwurf: Umsetzungsschritt des HallenService für REQ-02 vermerkt, Klassendiagramm unverändert (R27-04, #27).
- HallenService-Konstruktor um Zeitfenster- und Buchungs-Repository vervollständigt; Klassendiagramm um `halle_anzeigen` ergänzt (R28-04); Tests zu #27 an Konstruktor und dritte Tabellenspalte angepasst, Orakel unverändert (R28-10, #28).
- `create_app` übergibt HallenService und BuchungService dieselben Repository-Instanzen; Detailentwurf um die Umsetzung von REQ-04 ergänzt, Diagramme unverändert (#29).
- `requirements.txt`: `tzdata==2026.6` für die Zeitzone Europe/Berlin ergänzt, freigegeben vom Projektverantwortlichen (R29-18, #29).
- Anforderungen, Use Cases und Detailentwurf um REQ-04.4 ergänzt: AK-04.5 bis AK-04.7, UC-04 Schritt 3 und Szenario 3a (bisherige Szenarien 3a/4a jetzt 4a/5a), Klassen- und Sequenzdiagramm mit Datumsgeber; Traceability mit Nachweisen (#29).
- Freigaben des Projektverantwortlichen vom 07.12.2026 dokumentiert: sieben Datumslinks (R29-02) und `HallenService.halle_anzeigen` (R28-04); NFR-04-Testzahlen nach historischem und aktuellem Stand getrennt und korrigiert (R29-32, #29).
- Datumslinks der Zeitfensterseite verwenden dasselbe Anwendungsdatum wie die Buchungsregel statt `date.today()`; bestehende Buchungstests geben das Anwendungsdatum fest vor, damit sie nicht vom Ausführungstag abhängen (R29-19, R29-20, #29).
- Hinweis der allgemeinen Fehlerseite nennt auch „Meine Buchungen“; Weiterleitung von Gästen zur Anmeldung in einer Hilfsfunktion gebündelt; veraltete Kommentare in `buchung_service.py`, `fehler.py` und `test_sqlite_repository.py` aktualisiert (R30-07, R30-08, #30).
- Befund S-17 (`__init__.py` mit `create_app()`) behoben; Traceability für REQ-01 und NFR-03, README und Testdokumentation aktualisiert (#26).
- Rückfrage „Möchtest du diese Buchung wirklich stornieren?“ vor dem Absenden des Stornieren-Formulars (`confirm()`, ohne neue Abhängigkeit); CSRF-Schutz und serverseitige Eigentümerprüfung unverändert (R30-09, #30).
- Übersicht „Meine Buchungen“: Zusammenführen der Anzeigedaten in der Route vom Projektverantwortlichen unter Bedingungen akzeptiert, Bedingungen geprüft (R30-04, #30).
- `Halle` um die optionalen Attribute `plz` und `adresse` erweitert; Tabelle `halle` um die Spalten `plz` (Text, genau fünf Ziffern) und `adresse` sowie einen eindeutigen Index auf Name und Stadt ergänzt. `initialisiere_datenbank` ergänzt die Spalten in bestehenden Datenbanken, ohne Hallen, Nutzer oder Buchungen zu verändern; wiederholte Initialisierung erzeugt keine Duplikate (#71).
- Hallenübersicht mit den Spalten „PLZ“ und „Adresse“; fiktive Demo-Hallen als solche gekennzeichnet (#71).
- Tests zu REQ-02 (TC-29, TC-30, TC-62 bis TC-67) arbeiten auf einer Testdatenbank nur mit den Demo-Hallen; TC-43 vergleicht mit dem vollständigen Bestand vor der erneuten Initialisierung (Orakel unverändert bzw. strenger, #71).
- `HalleRepository.liste` und `HallenService.hallen_anzeigen` um den optionalen Parameter `plz` erweitert; bisherige Aufrufe verhalten sich unverändert. `SqliteHalleRepository.liste` setzt den Filter aus festen SQL-Bausteinen mit gebundenen Parametern zusammen. Keine Schemaänderung (#73).
- Anforderungen um REQ-02.3 bis REQ-02.5 und AK-02.3 bis AK-02.7 ergänzt, Use Case UC-09, Klassendiagramm und Traceability aktualisiert; bestehende IDs unverändert. Testattrappen von `HalleRepository` an die erweiterte Signatur angepasst, Orakel unverändert (#73).
- Use-Case-Diagramm um UC-09 mit Assoziation zum Besucher und «extend» zu UC-02 ergänzt; bearbeitbare draw.io-Quelle `docs/requirements/use-cases.drawio` hinterlegt (R73-08). Nachuntersuchung der nicht erkannten Mutation M42 dokumentiert; kein zusätzlicher Test (R73-05, #73).
- Oberfläche durchgehend in Du-Form (R30-12), einschließlich der Meldungen beim Buchen, Stornieren, zur Anmeldung und zur Postleitzahlsuche (jetzt „Bitte gib eine gültige fünfstellige Postleitzahl ein.“ und „Für deine Suche wurden keine Sporthallen gefunden.“). REQ-02.4/02.5, AK-02.4/02.5 und UC-09 mit Änderungsvermerk angepasst, fachlich unverändert (#75).
- Hinweis zum Studienprojekt als Hinweisleiste oben und vollständig in der Fußzeile; Inhalt wie in #71 (#75).
- Zeitfensterseite mit dem Hallennamen im Seitentitel (#75).
- Bestandstests: Selektoren an die Karten- und Listenstruktur angepasst, Wortlaute an die Du-Form; Orakel gleich streng, kein Test entfernt (#75).
- Startdaten ohne die drei fiktiven Demo-Hallen; die Übersicht zeigt nur noch die 30 realen Hallen. Das ist eine nachträgliche Entscheidung des Projektverantwortlichen, die Anforderungen sind im Wortlaut unverändert (#75).
- Bestandstests legen Demo-Hallen bei Bedarf selbst in ihrer isolierten Datenbank an; die erwartete Hallenzahl ist jetzt 30 statt 33 (#75).
- Akzeptanztests AT-02 und AT-03: veraltete Orakel aus der Zeit vor #71/#73 nachvollziehbar an die aktuellen Daten angepasst, ohne Schritte zu streichen (#75).
- R75-07 (Rückfrage per JavaScript) als bekannte Einschränkung und R75-08 (Einstiegsgrafik auf Smartphones) vom Projektverantwortlichen akzeptiert (#75).

### Behoben

- Zu große Hallen-IDs oder Zeitfensternummern im Pfad (ab 2^63) führten in der Zeitfensteransicht und beim Buchen zu HTTP 500; sie werden jetzt mit 404 ohne technische Details abgelehnt. Vorbestehender Fehler aus #28/#29, gefunden und behoben in #30 (R30-03); Tests TC-125 bis TC-128, Rückfrage TC-129, AT-05 13/13.

### Bekannte Einschränkungen und Ausblick

- Studienprojekt: Die Hallen sind real, Verfügbarkeiten und Buchungen werden nur simuliert; keine Kooperation mit den Hallenbetreibern.
- Nur MVP-Umfang; kein Online-Deployment. Die Anwendung läuft lokal.
- Die Testergebnisse sind der historische Messstand aus #34 bis #37 (361/361 Tests, 93/93 Browserschritte, 100 % Anweisungs- und Zweigüberdeckung, NFR-05 10/10). Der Anwendungscode ist seitdem unverändert.
- Offen: menschliches Quellcode-Review und menschliche Sonderprüfungen, Darstellung der CSRF-Fehlerseite (R26-05, #44), Bestätigung der GitHub-Actions-Läufe (R38-01) und der Issue-Texte (R37-01, R38-02, R39-01), MoSCoW-Validierung (#40).
- Abschlussdokumentation, Reflexion und Abgabe folgen mit v1.0 (#40 bis #45).

## [v0.3] – 2026-12-03

**Release:** Detailentwurf. Veröffentlicht; siehe [Release v0.3](https://github.com/waleedamd786/hallenbuchung/releases/tag/v0.3).

### Hinzugefügt

- UML-Klassendiagramm mit zentralen Fachklassen, Schnittstellen, Attributen, Methoden und Beziehungen (#19).
- Sequenzdiagramm zu UC-04 (Zeitfenster buchen) einschließlich konkurrierender Buchungsanfragen (#20).
- Aktivitätsdiagramm zu UC-05 (Buchung stornieren) einschließlich Berechtigungsprüfung (#21).
- ER-Diagramm und relationales Datenmodell mit Primär- und Fremdschlüsseln sowie Eindeutigkeitsregel gegen Doppelbuchungen (#22).
- Entwurfsprinzipien und Repository-Muster dokumentiert (#23).

### Geändert

- Traceability-Matrix um Entwurfszuordnungen für REQ-01 bis REQ-05 und NFR-01 bis NFR-06 erweitert (#24).
- KI-Nutzung der Detailentwurfsphase dokumentiert.
- Architektur- und Anforderungsbezüge sowie geplante Qualitätsnachweise im Detailentwurf konkretisiert.

### Bekannte Einschränkungen und Ausblick

- Der Detailentwurf beschreibt die geplante Umsetzung; eine lauffähige Implementierung und technische Testnachweise liegen damit noch nicht vor.
- Der MVP mit fünf einstündigen Zeitfenstern von 17:00 bis 22:00 Uhr bleibt unverändert. Eine tatsächliche Änderungsanforderung wird gesondert behandelt; CR-01 ist weiterhin ein Planbeispiel.

## [v0.2] – 2026-12-03

**Release:** Softwarearchitektur. Siehe [Release v0.2](https://github.com/waleedamd786/hallenbuchung/releases/tag/v0.2).

### Hinzugefügt

- Schichtenarchitektur im Client-Server-Modell mit Python, Flask und SQLite dokumentiert.
- Gewählten Architekturstil mit einem unstrukturierten Monolithen und Microservices verglichen und den Trade-off begründet.
- UML-Komponentendiagramm mit fünf Komponenten, bereitgestellten und benötigten Schnittstellen erstellt.
- UML-Verteilungsdiagramm für Browser, Flask-Anwendung und SQLite-Datenbank erstellt.
- ADR-01: Schichtenarchitektur und abstrahierter Datenzugriff.
- ADR-02: SQLite mit Eindeutigkeitsregel für Halle, Datum und Zeitfenster.
- ADR-03: Zeitfenster als Daten statt fest im Programmcode.
- Architekturmaßnahmen für NFR-01 bis NFR-06 beschrieben.
- Qualitätsszenarien QS-01 bis QS-06 mit messbaren Reaktionsmaßen und Zuordnung zu Architekturmaßnahmen ergänzt.
- Retrospektive der Anforderungsphase dokumentiert.

### Geändert

- Architekturdokumentation um Diagramme und ADR-Verweise ergänzt.
- Traceability-Matrix um die Architekturzuordnungen für REQ-01 bis REQ-05 sowie NFR-01 bis NFR-06 erweitert.
- KI-Nutzung für die Architekturphase dokumentiert.
- Architekturreview und fachliche Freigabe der drei ADRs dokumentiert (#18).

### Bekannte Einschränkungen und Ausblick

- Die Architektur beschreibt eine geplante Demonstrationsanwendung, keinen nachgewiesenen Produktivbetrieb.
- Der MVP mit fünf festen Zeitfenstern à 60 Minuten (17:00 bis 22:00 Uhr) bleibt unverändert.
- Detailentwurf, Implementierung, Messungen und Testnachweise folgen in späteren Phasen. Insbesondere sind die geforderte Antwortzeit, Klickzahl, Zweigüberdeckung und das Verhalten bei konkurrierenden Buchungen noch nachzuweisen.

## [v0.1] – 2026-12-03

**Release:** Anforderungen und Projektorganisation. Siehe [Release v0.1](https://github.com/waleedamd786/hallenbuchung/releases/tag/v0.1) und Pull Request #58.

### Hinzugefügt

- GitHub-Repository, Projektboard, Labels, fünf Milestones und ursprünglichen Product Backlog mit 45 Issues eingerichtet (#1).
- Automatische Qualitätsprüfung mit GitHub Actions, Python 3.12, Ruff, pytest und Zweigüberdeckung eingerichtet (#2).
- Zwei anonymisierte Interviews einschließlich Member Checking und gemeinsamer Auswertung dokumentiert (#3).
- Produktvision und MVP-Abgrenzung erstellt (#4).
- Stakeholder und Nutzerrollen beschrieben (#5).
- Glossar mit zentralen Fachbegriffen erstellt (#6).
- Projektziele und grafischen Zielbaum dokumentiert (#7).
- Drei Epics, fünf User Stories und zugehörige Akzeptanzkriterien ausgearbeitet (#8).
- Funktionale Anforderungen REQ-01 bis REQ-08 mit MoSCoW-Priorisierung dokumentiert (#9).
- UML-Use-Case-Diagramm und acht Use-Case-Beschreibungen erstellt (#10).
- Sechs nichtfunktionale Anforderungen, Randbedingungen und Annahmen dokumentiert (#11).
- Traceability-Matrix mit Quellen, Zielen, Anforderungen, User Stories und Use Cases erstellt (#12).
- Dokumentation der KI-Nutzung ergänzt (#13).

### Geändert

- Interviewergebnisse und Projektentscheidungen mit dem MVP abgeglichen.
- Fünf feste Zeitfenster zu jeweils 60 Minuten zwischen 17:00 und 22:00 Uhr als Ausgangsstand beibehalten; der Interviewwunsch nach 90 Minuten bleibt als Erweiterungsbedarf dokumentiert.
- Querverweise zwischen den Anforderungsartefakten präzisiert.
- Geplante Qualitätsnachweise und den Umgang mit späteren Änderungen konkretisiert.

### Bekannte Einschränkungen und Ausblick

- v0.1 dokumentiert die Anforderungen; die vollständige Anwendung ist noch nicht implementiert.
- GitHub Actions meldete beim Einrichtungs-Pull-Request zwei erfolgreiche Prüfungen. Bei fehlenden Testdateien überspringt der Workflow die Testausführung. Daraus folgt noch kein Nachweis der funktionalen Anforderungen oder der geforderten Testabdeckung.
- Architektur-, Entwurfs-, Implementierungs- und Testnachweise werden in den folgenden Projektphasen ergänzt.

## Weitere geplante Releases

- v1.0 – Abschluss und Abgabe (in Vorbereitung, #45; Abgabe am 18.12.2026; Tag und GitHub-Release noch nicht erstellt)

v0.9 ist mit dem Tag `v0.9` vom 12.12.2026 als Pre-release veröffentlicht (siehe Nachtrag im Abschnitt v0.9).

Die Zieltermine stehen im [README](README.md).

---
**KI-Nutzung:** Grundentwurf mit ChatGPT (30.11.2026), aktualisiert mit ChatGPT (03.12.2026) zur Vorbereitung der Releases v0.1, v0.2 und v0.3 anhand der bisherigen Projektdokumentation und der berichteten GitHub-Schritte. Die Prüfung des tatsächlichen Repository-Stands und die Freigabe der Release-Einträge erfolgen durch den Projektverantwortlichen. Stand 05.12.2026: Die Releases v0.1, v0.2 und v0.3 sind veröffentlicht. Details: [KI-Protokoll](docs/ki-nutzung.md). Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #43: Nachtrag zu v0.9, Abschnitt „Weitere geplante Releases“ und Einträge unter Unreleased; frühere Fortschreibungen durch Claude Code sind im KI-Protokoll je Issue verzeichnet. Persönliche Prüfung ausstehend. Nachtrag für #44 (Phase 2) am 15.12.2026 mit Claude Code (Opus 5.5). Nachtrag für #45 am 16.12.2026 mit Claude Code (Opus 5.5). Abschnitt v1.0 am 16.12.2026 mit Claude Code (Opus 5.5) für #45 vorbereitet.
