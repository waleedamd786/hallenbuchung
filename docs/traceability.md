# Traceability-Matrix – HallenBuchung

**Status:** Die Zuordnungen bis zum Detailentwurf sind mit den Releases v0.1, v0.2 und v0.3 (Issues #19 bis #24) veröffentlicht. Die Entwurfsspalte enthält Verweise für alle fünf Must-Anforderungen und sechs NFRs. **Ergänzung 05.12.2026 (Issues #25, #31, #35):** Für die Datenzugriffsschicht sind Code und Integrationstests eingetragen und als *teilweise* gekennzeichnet; Services, Routen und Oberfläche sind noch nicht implementiert. NFR-01, NFR-02 und NFR-05 bleiben offen. **Ergänzung 06.12.2026:** REQ-01 (#26) und REQ-02 (#27) sind mit Code und Tests eingetragen; REQ-03 bis REQ-05 folgen. **Ergänzung 07.12.2026:** REQ-03 (#28) mit Code und Tests eingetragen; NFR-01 unter dokumentierten Bedingungen nachgewiesen, NFR-06 in der Anzeige ergänzt. **Ergänzung 07.12.2026 (#29):** REQ-04 mit BuchungService, Route und Tests eingetragen; NFR-02, NFR-04, NFR-05 und NFR-06 (Buchen) mit Nachweisen ergänzt; REQ-05 folgt mit #30. **Änderung 07.12.2026 (#29):** Nach ausdrücklicher fachlicher Entscheidung des Projektverantwortlichen vom 07.12.2026 (keine Interviewaussage) ist REQ-04.4 mit AK-04.5 bis AK-04.7 ergänzt: Buchungen für vergangene Kalendertage in der Anwendungszeitzone Europe/Berlin werden serverseitig abgelehnt, auch bei direkten HTTP-Anfragen; heute und zukünftige Tage bleiben buchbar. **Umsetzung 07.12.2026 (#29):** REQ-04.4 ist im BuchungService mit Datumsgeber in Europe/Berlin umgesetzt; AK-04.5 bis AK-04.7 sind automatisiert nachgewiesen (TC-99 bis TC-105, 171/171 bestanden, und automatisierter Browserlauf AT-04 13/13). Die menschliche Prüfung steht aus. **Ergänzung 07.12.2026 (#30):** REQ-05 mit `BuchungService.eigene_buchungen` und `storniere`, den Routen `GET /buchungen` und `POST /buchungen/<id>/stornieren` sowie Tests eingetragen; AK-05.1 bis AK-05.3 automatisiert nachgewiesen (TC-09, TC-10, TC-106 bis TC-124; 206/206 bestanden; automatisierter Browserlauf AT-05 12/12); NFR-05 und NFR-06 ergänzt. Die menschliche Prüfung steht aus.

**Ergänzung 07.12.2026 (#71, nachträgliche Erweiterung):** Reale Hallenstandorte bei REQ-02 eingetragen: 30 reale Sporthallen mit PLZ und Adresse in den Startdaten, Aktualisierung bestehender Datenbanken, Anzeige in der Übersicht und Hinweis auf das Studienprojekt. Die Erweiterung ist vom Projektverantwortlichen freigegeben und stammt nicht aus den Interviews oder einer Vorgabe der Lehrveranstaltung; REQ-01 bis REQ-05 bleiben unverändert. Nachweise TC-130 bis TC-145 und AT-06 (automatisiert 8/8); NFR-01 zusätzlich für die Übersicht mit 33 Hallen (TC-145). Die menschliche Prüfung steht aus.

**Ergänzung 07.12.2026 (#73, nachträgliche Erweiterung):** Postleitzahlsuche bei REQ-02 eingetragen: REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7 und UC-09 (exakte fünfstellige PLZ, kombinierbar mit dem Stadtfilter, serverseitige Prüfung, feste Hinweise). Die Erweiterung ist vom Projektverantwortlichen freigegeben und stammt nicht aus den Interviews oder einer Vorgabe der Lehrveranstaltung; REQ-02.1, REQ-02.2, AK-02.1 und AK-02.2 bleiben unverändert. Nachweise TC-146 bis TC-171 und AT-07 (automatisiert 10/10); NFR-01 zusätzlich für die PLZ-Suche (TC-171). Die menschliche Prüfung steht aus.

**Ergänzung 09.12.2026 (#75, Gestaltung):** Professionelles und responsives Webdesign nach dem [Gestaltungskonzept](design/gestaltungskonzept.md). Das ist eine Projektentscheidung des Projektverantwortlichen und keine neue Anforderung. Die offenen Befunde R30-12 (Du-Ansprache; Wortlaut von REQ-02.4/02.5, AK-02.4/02.5 und UC-09 mit Änderungsvermerk angepasst), R30-13 (deutsche 404-Seite) und R71-06 (schmale Bildschirme) sind erledigt. Nachweise: TC-172 bis TC-185 und AT-08 (automatisiert 18/18); Regression AT-01, AT-04 bis AT-07 bestanden; NFR-02 weiterhin 3 Klicks, NFR-05 10/10 Zweige. Details im [Reviewprotokoll #75](testing/reviewprotokoll-75.md). Die menschliche Prüfung steht aus.

**Ergänzung 09.12.2026 (#75, Entfernen der Demo-Hallen):** Der Projektverantwortliche hat nachträglich und ausdrücklich entschieden, die drei fiktiven Demo-Hallen aus den regulären Startdaten zu entfernen; die Anforderungen bleiben im Wortlaut unverändert. Code: `schema.sql` und `_entferne_demo_hallen` in [datenbank.py](../src/hallenbuchung/repositories/datenbank.py). Tests: TC-186 bis TC-193 in [test_demo_hallen_entfernt.py](../tests/integration/test_demo_hallen_entfernt.py) ([Testfälle](testing/testfaelle.md), Abschnitt 3.11). Automatisierte Abschlussläufe AT-01 bis AT-08 alle ohne Abweichung; für AT-02 und AT-03 wurden veraltete Orakel nachvollziehbar angepasst. R75-07 und R75-08 sind akzeptiert, R75-09 und R75-11 offen ([Reviewprotokoll #75](testing/reviewprotokoll-75.md), Abschnitt 8). Die menschliche Prüfung steht aus.

**Ergänzung 09.12.2026 (#75, letzte Abschlusskorrekturen):** Nach Entscheidung des Projektverantwortlichen erscheinen ehemalige Demo-Hallen nicht mehr in der Übersicht (REQ-02.1 bis REQ-02.3) und sind nicht mehr neu buchbar, auch nicht über direkte HTTP-Anfragen (REQ-04.1). Bestehende Buchungen bleiben sichtbar, gekennzeichnet und stornierbar (REQ-05.1 bis REQ-05.3). Auf jeder Seite steht ein einheitlicher Hinweis zum Studienprojekt (R75-11). Code: `Halle.ist_ehemalige_demo_halle` und `EHEMALIGE_DEMO_HALLEN` in [models.py](../src/hallenbuchung/models.py), `hallen_anzeigen`, `halle_anzeigen` und `halle_einer_buchung` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py), `buche` in [buchung_service.py](../src/hallenbuchung/services/buchung_service.py), `_buchungszeilen` in [routes.py](../src/hallenbuchung/routes.py), `meine_buchungen.html`, `base.html`. Tests: TC-194 und TC-195 in [test_buchung_service.py](../tests/unit/test_buchung_service.py), TC-196 und TC-197 in [test_hallen_service.py](../tests/unit/test_hallen_service.py), TC-198 bis TC-203 in [test_demo_hallen_entfernt.py](../tests/integration/test_demo_hallen_entfernt.py) ([Testfälle](testing/testfaelle.md), Abschnitt 3.12). R75-09 und R75-11 sind behoben, R75-10 ist als dokumentierter Befund akzeptiert ([Reviewprotokoll #75](testing/reviewprotokoll-75.md), Abschnitt 9). Die menschliche Prüfung steht aus.

**Ergänzung 09.12.2026 (#34, Unit-Tests):** Die Unit-Tests wurden abschließend geprüft ([Reviewprotokoll #34](testing/reviewprotokoll-34.md)): 46 Testfunktionen mit 110 Ausführungen in `tests/unit/`. Neu ist TC-204 zu REQ-01.2/AK-01.2 und NFR-03 in [test_anmeldung_service.py](../tests/unit/test_anmeldung_service.py): Der Dummy-Hash hat denselben Aufwand wie die Kontenhashes der Startdaten ([Testfälle](testing/testfaelle.md), Abschnitt 3.13). NFR-05 bleibt mit 10/10 Zweigen erfüllt. Die menschliche Prüfung steht aus.

**Ergänzung 10.12.2026 (#35, Integrationstests):** Die Integrationstests wurden abschließend geprüft ([Reviewprotokoll #35](testing/reviewprotokoll-35.md)): 153 Testfunktionen mit 250 Ausführungen in `tests/integration/`. Neu sind TC-205 (atomare Schreibvorgänge, ADR-02) und TC-206 (UNIQUE `email`, CHECK `nummer > 0`) in [test_sqlite_repository.py](../tests/integration/test_sqlite_repository.py) sowie TC-207 (Session-Cookie `HttpOnly`, `SameSite=Lax`) und TC-208 (keine Gastdaten nach der Anmeldung) zu REQ-01 und NFR-03 in [test_anmeldung_routen.py](../tests/integration/test_anmeldung_routen.py) ([Testfälle](testing/testfaelle.md), Abschnitt 3.14). Abschlusskorrektur: TC-209 in [test_sqlite_repository.py](../tests/integration/test_sqlite_repository.py) prüft die zeitliche Reihenfolge der Zeitfenster bei nicht chronologischen Nummern (Schnittstelle `ZeitfensterRepository.liste`, NFR-06); damit 154 Testfunktionen mit 251 Ausführungen. NFR-05 bleibt mit 10/10 Zweigen erfüllt. Die menschliche Prüfung steht aus.

**Ergänzung 10.12.2026 (#38, Testbericht):** [Testkonzept](testing/testkonzept.md) (R34-07 erledigt) und [Testbericht](testing/testbericht.md) erstellt ([Reviewprotokoll #38](testing/reviewprotokoll-38.md)). Der Testbericht bewertet REQ-01 bis REQ-05, alle 21 AK und NFR-01 bis NFR-06 mit Nachweis und Status (Abschnitt 6): alle erfüllt, 19 von 21 AK zusätzlich menschlich geprüft, AK-04.4 und AK-05.3 nur automatisiert. Grenzen der Testabdeckung (R37-04) in Abschnitt 9. Offen: CI-Status-Bestätigung (R38-01), Issue-Texte (R37-01, R38-02), menschliches Quellcode-Review, Darstellung bei R26-05 (#44), MoSCoW (#40).

**Ergänzung 10.12.2026 (#37, Testabdeckung):** Abschließende Messung auf Commit `1698681` ([Reviewprotokoll #37](testing/reviewprotokoll-37.md), [Testfälle](testing/testfaelle.md), Abschnitt 4). 361/361 Tests bestanden; Anweisungen 485/485 und Zweige 66/66 = 100 %, ohne Ausschlüsse. NFR-05, getrennt nur mit Unit-Tests gemessen: `buchung_service.py` 10/10 Zweige = 100 % (Soll mindestens 80 %), **erfüllt**. Abschlusskorrekturen: Folienabgleich mit `06-2-blackbox-whitebox.pdf` (C0/C1, Folien 35–38 und 50; eingesehen von ChatGPT; R37-02). NFR-05 wird seit #37 in GitHub Actions automatisch geprüft: getrennte Unit-Test-Messung und [pruefe_nfr05.py](../tests/qualitaet/pruefe_nfr05.py), das allein die Zweigüberdeckung des BuchungService bewertet (R37-03). Offen sind die Bestätigung des Issue-Texts (R37-01) und die Grenzen der Testabdeckung im Testbericht #38 (R37-04).

**Ergänzung 10.12.2026 (#36, Akzeptanztests):** Alle Akzeptanzkriterien AK-01.1 bis AK-05.3 und die freigegebenen Erweiterungen (#71, #73, #75 einschließlich R75-09/R75-11) sind Akzeptanztests zugeordnet ([Reviewprotokoll #36](testing/reviewprotokoll-36.md), Abschnitt 1); AK-04.4 ist begründet automatisiert (TC-93, TC-94). Automatisierte Browserläufe AT-01 bis AT-08 (88/88) und Altbestand (5/5) am 10.12.2026 mit den Skripten in [tests/akzeptanz/](../tests/akzeptanz/README.md) ([Akzeptanztests](testing/akzeptanztests.md)). Menschliche Ausführung am 10.12.2026 durch den Projektverantwortlichen: alle browserbezogenen Schritte bestanden, ohne Abweichung. Ein Teil ist mit Bildschirmfotos belegt, der Rest nachträglich persönlich bestätigt ([Anleitung](testing/anleitung-menschliche-akzeptanztests.md); Zuordnung je AK im [Reviewprotokoll #36](testing/reviewprotokoll-36.md), Abschnitt 1a). Menschlich bestanden sind AK-01.1 bis AK-04.3 und AK-04.5 bis AK-05.2, AK-04.3 und AK-04.5 nur für die Oberfläche, dazu NFR-02 (höchstens 3 Klicks, Klickzahl nicht berichtet) und der Altbestand. Nicht menschlich geprüft und nur automatisiert nachgewiesen: AK-04.4, AK-05.3, direkte und manipulierte HTTP-Anfragen, Datenbankprüfungen, echte Geräte, Screenreader, Tastatur, Graustufen und Zoom, Start ohne SECRET_KEY. Ein menschliches Quellcode-Review fand nicht statt.

**Ergänzung 07.12.2026 (#30, Abschlusskorrekturen):** Rückfrage vor dem Stornieren (R30-09, TC-129, AT-05 Schritte 6a/6b) bei REQ-05 eingetragen; vorbestehender HTTP-500-Fehler bei zu großen Pfad-IDs der Routen aus #28/#29 behoben (R30-03, TC-125 bis TC-128); R30-04 unter Bedingungen akzeptiert. 216/216 bestanden, automatisierter Browserlauf AT-05 13/13. Die menschliche Prüfung steht aus.

**Abschlussprüfung 13.12.2026 (#40):** Die Matrix wurde in beide Richtungen auf Vollständigkeit geprüft und in [Abschnitt 7](#7-abschlussstand-der-traceability-40) zusammengeführt: Anforderungen, Ziele und Use Cases, Architektur und Entwurf, Code mit Klassen, Methoden und Funktionen, Testfälle je Akzeptanzkriterium und Teilanforderung, NFR-Nachweise, Rückwärtsprüfung. [Anhang A](#anhang-a--testfälle-testfunktionen-und-anforderungsbezug) ordnet alle 200 Testfälle ihrer Testfunktion zu. Veraltete Statusangaben in den Abschnitten 2 und 3 („menschliche Ausführung offen“, „teilweise“) sind nach dem Stand von #36 bis #38 korrigiert. Die übrigen Ergänzungen oben bleiben als Verlauf erhalten. Prüfung und Befunde: [Reviewprotokoll #40](testing/reviewprotokoll-40.md).

**Ergänzung 14.12.2026 (#44, R26-05):** Deutsche Fehlerseite bei abgelehnter CSRF-Prüfung (Handler `anfrage_abgelehnt`, Vorlage `anfrage_abgelehnt.html`) als Querschnitt in Abschnitt 7.5 eingetragen; TC-210 bis TC-213 (Datei I-CS) in Abschnitt 7.7, 7.9 und Anhang A. Anforderungen und AK sind unverändert ([Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 3).

**Ergänzung 16.12.2026 (#45, Release v1.0):** Die Matrix wurde vor dem Release erneut geprüft ([Reviewprotokoll #45](testing/reviewprotokoll-45.md), Abschnitt 3; KI-Prüfung): alle 24 REQ-IDs, NFR-01 bis NFR-06, UC-01 bis UC-09, 21 AK und QS-01 bis QS-06 zugeordnet; 204 Testfall-IDs je genau einer Testfunktion (46 Unit, 158 Integration); alle Code-Bezeichner aus 7.4 und 7.5 im Quellcode vorhanden. Aktueller Messstand (Lauf vom 15.12.2026 auf `ab7bb7a`, Code bis `decbe4d` unverändert): 371 / 371 Ausführungen (110 Unit, 261 Integration), Anweisungen 490 / 490, Zweige 66 / 66, NFR-05 10 / 10; CI-Lauf #136 auf `main` für `decbe4d` erfolgreich. Nach Bestätigung des Projektverantwortlichen vom 16.12.2026 hat er die menschlichen Prüfungen aus [Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 4.7, durchgeführt, darunter die Sonderprüfungen aus #36 und ein Quellcode-Review mindestens der kritischen Stellen; Einzelergebnisse sind nicht dokumentiert. Die Abschnitte 7.1 und 7.2 bleiben als Stand vom 13.12.2026 erhalten. Eine menschliche Prüfung dieser Matrix ist weiterhin nicht bestätigt.

## 1. Zweck

Die Traceability-Matrix dokumentiert die Beziehungen zwischen Quellen, Zielen, Anforderungen, User Stories, Use Cases und den späteren technischen Artefakten. Dadurch lassen sich Anforderungen und ihre Auswirkungen bei Änderungen nachvollziehen.

## 2. Funktionale Anforderungen

| Ziel | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-2 | P; I-01-A8, I-02-A8 (Kontoanmeldung akzeptiert); Testkonten: MVP-Entscheidung | REQ-01 | US-01 | UC-01 | [Architektur](architecture/architektur.md) (Anmeldung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (AnmeldungService, NutzerRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (nutzer) | umgesetzt (#26): AnmeldungService in [anmeldung_service.py](../src/hallenbuchung/services/anmeldung_service.py); Routen `/anmelden` und `/abmelden` (Abmelden als Ergänzung ohne eigene Anforderung) in [routes.py](../src/hallenbuchung/routes.py); `create_app()` mit CSRF-Schutz in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); Templates in [templates/](../src/hallenbuchung/templates/); NutzerRepository einschließlich `finde` in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py); Demo-Konten in [schema.sql](../src/hallenbuchung/schema.sql) | nachgewiesen (Stand #40, Abschnitt 7): automatisiert TC-36 bis TC-38 (Repository), TC-45 bis TC-57 (Service, Flask-Testclient) und TC-204 (Aufwand der Dummy-Prüfung, #34) ([Testfälle](testing/testfaelle.md)); AK-01.1 zunächst nur für den Anmeldestatus, seit #29 auch für den Zugriff auf das Buchen (TC-22, TC-87); Akzeptanztest [AT-01](testing/akzeptanztests.md): automatisierter Browserlauf 8/8, menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6) |
| Z-1 | P; I-01-A3, I-01-A4, I-02-A4 (allgemeiner Informationsbedarf); Stadtfilter: MVP-Entscheidung; Postleitzahlsuche: nachträgliche Erweiterung (#73) | REQ-02 | US-02 | UC-02, UC-08, UC-09 | [Architektur](architecture/architektur.md) (Hallen); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService, HalleRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (halle) | umgesetzt (#27): HallenService mit `hallen_anzeigen` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py); Hallenübersicht mit Stadtfilter (GET-Parameter `stadt`) als Startseite `/` in [routes.py](../src/hallenbuchung/routes.py) und [start.html](../src/hallenbuchung/templates/start.html); Zusammenbau in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); HalleRepository und SqliteHalleRepository unverändert in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py) | automatisiert: TC-29 bis TC-31 (Repository), TC-58 bis TC-61 (Service mit Testattrappe), TC-62 bis TC-67 (Flask-Testclient) ([Testfälle](testing/testfaelle.md)); Akzeptanztest [AT-02](testing/akzeptanztests.md): automatisierter Browserlauf 8/8, menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6). Nachträgliche Erweiterung #71 (reale Hallenstandorte, vom Projektverantwortlichen freigegeben, keine Interviewaussage): Code `Halle.plz`/`adresse` in [models.py](../src/hallenbuchung/models.py), Spalten, Index und 30 reale Hallen in [schema.sql](../src/hallenbuchung/schema.sql), Aktualisierung bestehender Datenbanken in [datenbank.py](../src/hallenbuchung/repositories/datenbank.py), [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py), Anzeige in [start.html](../src/hallenbuchung/templates/start.html), Hinweis in [base.html](../src/hallenbuchung/templates/base.html); Quellen in [hallendaten-quellen.md](requirements/hallendaten-quellen.md); Tests TC-130 bis TC-145 in [test_reale_hallen.py](../tests/integration/test_reale_hallen.py) ([Testfälle](testing/testfaelle.md), Abschnitt 3.8); automatisierter Browserlauf [AT-06](testing/akzeptanztests.md) 8/8, menschliche Ausführung bestätigt am 10.12.2026 (#36), Quellenabgleich AT-06 Schritt 9 nicht menschlich geprüft ([Reviewprotokoll #71](testing/reviewprotokoll-71.md)). Nachträgliche Erweiterung #73 (Postleitzahlsuche, REQ-02.3 bis REQ-02.5, UC-09, vom Projektverantwortlichen freigegeben, keine Interviewaussage): `pruefe_postleitzahl` und `hallen_anzeigen(stadt, plz)` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py), `UngueltigePostleitzahlError` in [fehler.py](../src/hallenbuchung/fehler.py), `liste(stadt, plz)` in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py), Route `start` in [routes.py](../src/hallenbuchung/routes.py), Suchfeld in [start.html](../src/hallenbuchung/templates/start.html); Tests TC-146 bis TC-153 in [test_plz_suche_service.py](../tests/unit/test_plz_suche_service.py) und TC-154 bis TC-171 in [test_plz_suche_routen.py](../tests/integration/test_plz_suche_routen.py) ([Testfälle](testing/testfaelle.md), Abschnitt 3.9); automatisierter Browserlauf [AT-07](testing/akzeptanztests.md) 10/10, menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6) ([Reviewprotokoll #73](testing/reviewprotokoll-73.md)); Startdaten ohne Demo-Hallen (#75): TC-186 bis TC-193 in [test_demo_hallen_entfernt.py](../tests/integration/test_demo_hallen_entfernt.py), Abschlussläufe AT-02 8/8 und AT-03 10/10, menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6) |
| Z-1 | P; I-01-A4, I-01-A7, I-02-A6, I-02-A7 (Verfügbarkeit und feste Zeitfenster); Dauer und Uhrzeiten: MVP-Entscheidung | REQ-03 | US-03 | UC-03 | [Architektur](architecture/architektur.md) (Hallen); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService, ZeitfensterRepository, BuchungRepository); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [Qualitätsnachweise](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#28): HallenService mit `zeitfenster_anzeigen`, `ist_belegt` und `halle_anzeigen` in [hallen_service.py](../src/hallenbuchung/services/hallen_service.py); Route `GET /hallen/<id>/zeitfenster?datum=JJJJ-MM-TT` in [routes.py](../src/hallenbuchung/routes.py); [zeitfenster.html](../src/hallenbuchung/templates/zeitfenster.html) und Link in [start.html](../src/hallenbuchung/templates/start.html); Zusammenbau in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); ZeitfensterRepository, BuchungRepository (`ist_belegt`) und HalleRepository (`finde`) unverändert in [schnittstellen.py](../src/hallenbuchung/repositories/schnittstellen.py) und [sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py); ADR-01 bis ADR-03 | automatisiert: TC-20, TC-32 bis TC-35 (Repository), TC-68 bis TC-72 (Service mit Testattrappen), TC-73 bis TC-85 (Flask-Testclient; AK-03.1: TC-73, AK-03.2: TC-74) ([Testfälle](testing/testfaelle.md)); Akzeptanztest [AT-03](testing/akzeptanztests.md): automatisierter Browserlauf 10/10, menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6) |
| Z-2, Z-2.1, Z-3, Z-3.1 | P; I-01-A2, I-01-A3, I-01-A4, I-02-A2, I-02-A6 (Buchungsbedarf); Doppelbuchungsschutz: MVP-Entscheidung; Ausschluss vergangener Tage (REQ-04.4): Entscheidung des Projektverantwortlichen vom 07.12.2026, keine Interviewaussage | REQ-04 (REQ-04.1 bis REQ-04.4) | US-04 | UC-04, UC-07 | [Architektur](architecture/architektur.md) (Buchung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (BuchungService); [Sequenzdiagramm UC-04](design/entwurf.md#3-sd-zeitfenster-buchen-uc-04); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [Qualitätsnachweise](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#29): `BuchungService.buche` in [buchung_service.py](../src/hallenbuchung/services/buchung_service.py) (REQ-04.1, REQ-04.2); Route `POST /hallen/<id>/zeitfenster/<nummer>/buchen` mit Anmeldeprüfung, CSRF-Schutz und Post/Redirect/Get in [routes.py](../src/hallenbuchung/routes.py) (REQ-04.3); Buchen-Buttons und Datums-Schnellauswahl in [zeitfenster.html](../src/hallenbuchung/templates/zeitfenster.html), Meldungen in [base.html](../src/hallenbuchung/templates/base.html), allgemeiner Fehlerhinweis in [fehler.html](../src/hallenbuchung/templates/fehler.html); Zusammenbau in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); `speichere` mit UNIQUE-Regel unverändert ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py), [schema.sql](../src/hallenbuchung/schema.sql)); ADR-01 bis ADR-03. REQ-04.4 umgesetzt (#29): Datumsprüfung als erste Prüfung in `BuchungService.buche` mit Datumsgeber `heute_in_anwendungszeitzone` (Europe/Berlin) in [buchung_service.py](../src/hallenbuchung/services/buchung_service.py); `VergangenerTagError` in [fehler.py](../src/hallenbuchung/fehler.py); Hinweis und Datumslinks aus `BuchungService.heute()` in [routes.py](../src/hallenbuchung/routes.py); Zeitzonenprüfung beim Start und Konfiguration `HEUTE` in [\_\_init\_\_.py](../src/hallenbuchung/__init__.py); `tzdata` in [requirements.txt](../requirements.txt); Entwurf §2.1, §2.2, §3 | automatisiert: TC-20, TC-21, TC-23 bis TC-28 (Repository), TC-01 bis TC-08 (Service mit Testattrappen), TC-22 und TC-86 bis TC-98 (Flask-Testclient; AK-04.1: TC-22, AK-04.2: TC-86, AK-04.3: TC-87, AK-04.4: TC-93, TC-94) ([Testfälle](testing/testfaelle.md)); Akzeptanztest [AT-04](testing/akzeptanztests.md): automatisierter Browserlauf 13/13 (mit REQ-04.4), menschliche Ausführung bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6). REQ-04.4 nachgewiesen (automatisiert, Anwendungsdatum fest 10.12.2026): AK-04.5: TC-99, TC-103 (Oberfläche und direkte Anfrage), AT-04 Schritte 11 und 12; AK-04.6: TC-100, TC-104, AT-04 Schritt 4; AK-04.7: TC-100, TC-104, AT-04 Schritt 13; Datumsgeber Europe/Berlin: TC-101; Zeitzonendaten: TC-102, TC-105; Datumslinks: TC-98 ([Testfälle](testing/testfaelle.md), Abschnitt 3.5; [Reviewprotokoll #29](testing/reviewprotokoll-29.md), Abschnitt 7) |
| Z-2 | P; MVP-Entscheidung; I-02-A6 nur indirekter Bezug zu kurzfristigen Ausfällen | REQ-05 | US-05 | UC-05, UC-06 | [Architektur](architecture/architektur.md) (Buchung); [Komponenten](architecture/komponenten.drawio.svg); [ADR-01](architecture/adr/ADR-01-schichten.md) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (BuchungService, BuchungRepository); [Aktivitätsdiagramm UC-05](design/entwurf.md#4-aktivitätsdiagramm--buchung-stornieren-uc-05); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) | umgesetzt (#30): `liste_fuer_nutzer`, `loesche_eigene` mit Eigentümerprüfung im selben `DELETE` ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)); `eigene_buchungen`, `storniere` ([buchung_service.py](../src/hallenbuchung/services/buchung_service.py)); Routen `meine_buchungen` und `stornieren` (POST, CSRF, Nutzer-ID nur aus der Session) in [routes.py](../src/hallenbuchung/routes.py); Übersicht [meine_buchungen.html](../src/hallenbuchung/templates/meine_buchungen.html), Menüpunkt in [base.html](../src/hallenbuchung/templates/base.html) | nachgewiesen: TC-39 bis TC-42 (Repository), TC-09, TC-10, TC-106 bis TC-109 (Service), TC-110 bis TC-124 (Flask-Testclient; AK-05.1: TC-110 bis TC-112; AK-05.2: TC-114, TC-115; AK-05.3: TC-113, TC-116 bis TC-120; gleichzeitige Stornierungen TC-122) ([Testfälle](testing/testfaelle.md), Abschnitt 3.6); Rückfrage vor dem Stornieren TC-129 (R30-09); automatisierter Browserlauf [AT-05](testing/akzeptanztests.md) 12/12, nach den Abschlusskorrekturen 13/13 einschließlich Abbrechen und Bestätigen der Rückfrage ([Reviewprotokoll #30](testing/reviewprotokoll-30.md)); menschliche Ausführung von AT-05 bestätigt am 10.12.2026 (#36; Einschränkungen in Abschnitt 7.6) |

Alle fünf Must-Anforderungen tragen mittelbar zum Oberziel Z-0 bei. Z-3.2 bleibt eine alternative Lösung außerhalb des MVP. UC-07 (Verfügbarkeit prüfen) und UC-08 (Stadtfilter anwenden) konkretisieren die bestehenden Anforderungen und sind keine zusätzlichen Kernfunktionen.

### Akzeptanzkriterien und Abhängigkeiten

| Anforderung | Vorhandene Akzeptanzkriterien | Fachlicher Zusammenhang |
|---|---|---|
| REQ-01 | AK-01.1, AK-01.2 | Anmeldung als Voraussetzung für geschützte Buchungsfunktionen |
| REQ-02 | AK-02.1 bis AK-02.7 | Hallenauswahl für REQ-03 und REQ-04. AK-02.3 bis AK-02.7 prüfen REQ-02.3 bis REQ-02.5 (Postleitzahlsuche, #73). Nachgewiesen: AK-02.3 TC-146, TC-149, TC-154, TC-158, TC-164, TC-165; AK-02.4 TC-148, TC-151, TC-161; AK-02.5 TC-150, TC-160; AK-02.6 TC-152, TC-155, TC-166, TC-167; AK-02.7 TC-169 |
| REQ-03 | AK-03.1, AK-03.2 | Anzeige der Verfügbarkeit; Grundlage für REQ-04 |
| REQ-04 | AK-04.1 bis AK-04.7 | Gültige Anmeldung (REQ-01), Halle und Zeitfenster (REQ-02/03); verändert die Verfügbarkeit. AK-04.1 bis AK-04.4 prüfen REQ-04.1 bis REQ-04.3; AK-04.5 bis AK-04.7 prüfen REQ-04.4 mit festem Szenariodatum (heute = 10.12.2026 in Europe/Berlin): vergangener Tag abgelehnt mit Hinweis „Vergangene Tage können nicht gebucht werden.“ und ohne Speicherung, auch bei direkter Anfrage (AK-04.5); heute (AK-04.6) und morgen (AK-04.7) buchbar. Nachgewiesen: AK-04.1 TC-22; AK-04.2 TC-86; AK-04.3 TC-87; AK-04.4 TC-93, TC-94; AK-04.5 TC-99, TC-103; AK-04.6 und AK-04.7 TC-100, TC-104 |
| REQ-05 | AK-05.1 bis AK-05.3 | Anmeldung (REQ-01) und bestehende Buchung (REQ-04); Stornierung gibt das Zeitfenster für REQ-03/04 wieder frei |

Akzeptanzkriterien sind Prüfbedingungen und keine bereits ausgeführten Tests. Ausgeführte Testfälle mit IDs und Ergebnissen stehen in [testfaelle.md](testing/testfaelle.md); Akzeptanztests in [akzeptanztests.md](testing/akzeptanztests.md).

## 3. Nichtfunktionale Anforderungen

Die sechs NFRs stammen aus dem Gesamtplan vom 28.11.2026 und sind in [05-nfr.md](requirements/05-nfr.md) festgelegt. Die folgenden fachlichen Zuordnungen beziehen sich auf die betroffenen Funktionen; querschnittliche Qualitätsanforderungen benötigen keine eigene User Story.

| Ziel / Bezug | Quelle | Anforderung | User Story | Use Case | Architektur | Entwurf | Code | Test |
|---|---|---|---|---|---|---|---|---|
| Z-1 | P | NFR-01 – Zeitverhalten | US-03 | UC-03 | [ADR-02](architecture/adr/ADR-02-sqlite.md); [Architektur](architecture/architektur.md) (Abschnitt 6); [Verteilung](architecture/verteilung.drawio.svg); [QS-01](architecture/qualitaetsszenarien.md#qs-01--zeitverhalten) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (HallenService); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell); [QS-01 / Messung](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#28): Zeitfensteransicht über HallenService und indexgestützte Belegungsprüfung ([routes.py](../src/hallenbuchung/routes.py), [hallen_service.py](../src/hallenbuchung/services/hallen_service.py)); keine Optimierung nötig | nachgewiesen unter dokumentierten Bedingungen: TC-85 (1.000 Buchungen, 20 Messungen über den Flask-Testclient, Maximum 2,99 ms) und informative Browsermessung im AT-03-Lauf (Maximum 10,3 ms) ([Reviewprotokoll #28](testing/reviewprotokoll-28.md), Abschnitt 4); nach #71 zusätzlich die Hallenübersicht mit 33 Hallen: TC-145 (20 Messungen, Maximum 1,19 ms; [Reviewprotokoll #71](testing/reviewprotokoll-71.md)) |
| Z-2.1 | P | NFR-02 – Bedienbarkeit | US-04 | UC-04 | [Architektur](architecture/architektur.md) (Abschnitt 6, Web-Oberfläche); [QS-02](architecture/qualitaetsszenarien.md#qs-02--bedienbarkeit) | [QS-02 / UI-Entwurf](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt (#29): Buchen-Button je freiem Zeitfenster ohne Bestätigungsseite und direkte Datumslinks (`SCHNELLAUSWAHL_TAGE`) in [zeitfenster.html](../src/hallenbuchung/templates/zeitfenster.html) und [routes.py](../src/hallenbuchung/routes.py) | nachgewiesen im automatisierten Browserlauf AT-04: 3 Mausklicks ab der Hallenübersicht nach der Anmeldung (Halle, Datum, Buchen), Datumsauswahl mitgezählt ([Reviewprotokoll #29](testing/reviewprotokoll-29.md), Abschnitt 4); TC-97, TC-98 prüfen die Bedienelemente; nach REQ-04.4 erneut 3 Klicks im Lauf mit festem Anwendungsdatum (Reviewprotokoll #29, Abschnitt 7.3), Datumslinks aus derselben Datumsquelle wie die Buchungsregel; sieben Datumslinks vom Projektverantwortlichen am 07.12.2026 freigegeben (R29-02); menschlich bestätigt am 10.12.2026: höchstens 3 Klicks, Klickzahl nicht berichtet (#36) |
| Z-2 (unterstützend) | P | NFR-03 – Sicherheit | US-01 | UC-01 | [Architektur](architecture/architektur.md) (Abschnitt 6, Passwort-Hashing); [QS-03](architecture/qualitaetsszenarien.md#qs-03--sicherheit) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (AnmeldungService); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (passwort_hash); [QS-03](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt: Werkzeug-Hashes der Demo-Konten in [schema.sql](../src/hallenbuchung/schema.sql); Hashvergleich mit `check_password_hash` und Dummy-Hashprüfung in [anmeldung_service.py](../src/hallenbuchung/services/anmeldung_service.py) (#26) | TC-36, TC-37 (gespeicherte Hashes), TC-45 bis TC-49 und TC-53 (Anmeldung, kein Hash in Antworten) ([Testfälle](testing/testfaelle.md)); AT-01 automatisiert 8/8, menschlich bestätigt am 10.12.2026 (#36; Datenbankprüfung der Hashes nur automatisiert) |
| Z-3, Z-3.1 | P | NFR-04 – Korrektheit | US-04 | UC-04, UC-07 | [ADR-02](architecture/adr/ADR-02-sqlite.md); [Architektur](architecture/architektur.md) (Abschnitt 6, Doppelbuchungsschutz); [QS-04](architecture/qualitaetsszenarien.md#qs-04--korrektheit) | [Sequenzdiagramm UC-04](design/entwurf.md#3-sd-zeitfenster-buchen-uc-04); [Datenmodell](design/entwurf.md#5-er-diagramm-und-datenmodell) (UNIQUE); [QS-04](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt: UNIQUE-Regel in [schema.sql](../src/hallenbuchung/schema.sql), atomares `speichere` ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)); Vorprüfung und Weitergabe des Konflikts in [buchung_service.py](../src/hallenbuchung/services/buchung_service.py) (#29) | nachgewiesen: TC-21, TC-23 (Repository), TC-06 (Service), TC-93 (zwei Nutzer über HTTP, Barrier, 30 Wiederholungen) und TC-94 (Wettlauf nach der Vorprüfung, 30 Wiederholungen): je genau eine Buchung; auf dem Code von `351bf8a` je 210 Versuchspaare in sieben Läufen ([Testfälle](testing/testfaelle.md), [Reviewprotokoll #29](testing/reviewprotokoll-29.md), Abschnitt 4) |
| Querschnitt (Buchungslogik) | P | NFR-05 – Testbarkeit | – | – | [ADR-01](architecture/adr/ADR-01-schichten.md); [Architektur](architecture/architektur.md) (Abschnitt 2 und 6); [QS-05](architecture/qualitaetsszenarien.md#qs-05--testbarkeit) | [Klassendiagramm](design/entwurf.md#2-klassendiagramm--zentrale-klassen) (Repository-Schnittstellen); [Entwurfsprinzipien](design/entwurf.md#6-entwurfsprinzipien-und-entwurfsmuster); [QS-05](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt: BuchungService hängt nur von abstrakten Repositorys ab ([buchung_service.py](../src/hallenbuchung/services/buchung_service.py), #29) | nachgewiesen: TC-01 bis TC-08 mit Testattrappen ergeben allein 6 / 6 Zweige = 100 % in `buchung_service.py` (Ziel mindestens 80 %); nach REQ-04.4 ergeben die Unit-Tests TC-01 bis TC-08, TC-99 bis TC-101 und TC-105 allein 8 / 8 Zweige = 100 %; nach REQ-05 ergeben die Unit-Tests einschließlich TC-09, TC-10 und TC-106 bis TC-109 allein 10 / 10 Zweige = 100 %; abschließende Messung zu #37 am 10.12.2026 bestätigt 10 / 10 Zweige = 100 % allein durch die Unit-Tests; seit #37 automatische Prüfung in GitHub Actions ([pruefe_nfr05.py](../tests/qualitaet/pruefe_nfr05.py)) ([Testfälle](testing/testfaelle.md), Abschnitt 4; [Reviewprotokoll #37](testing/reviewprotokoll-37.md)) |
| Querschnitt (Zeitfenstermodell) | P | NFR-06 – Änderbarkeit | US-03, US-04 (betroffen) | UC-03, UC-04 (betroffen) | [ADR-03](architecture/adr/ADR-03-zeitfenster.md); [Architektur](architecture/architektur.md) (Abschnitt 6); [QS-06](architecture/qualitaetsszenarien.md#qs-06--änderbarkeit) | [Datenmodell und Startdaten](design/entwurf.md#5-er-diagramm-und-datenmodell); [Entwurfsprinzipien](design/entwurf.md#6-entwurfsprinzipien-und-entwurfsmuster); [QS-06](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) | umgesetzt: datengetriebenes SqliteZeitfensterRepository ([sqlite_repository.py](../src/hallenbuchung/repositories/sqlite_repository.py)), Startdaten in [schema.sql](../src/hallenbuchung/schema.sql) | nachgewiesen (nur automatisiert): TC-44 mit alternativen Startdaten auf Repository-Ebene, TC-84 in der Zeitfensteransicht, TC-03/TC-04 (Service), TC-95 (Buchen über die Route) und TC-124 (Buchungsübersicht und Stornieren, #30) mit vier Zeitfenstern à 90 Minuten ohne Codeänderung ([Testfälle](testing/testfaelle.md)) |

### Vorgesehene Qualitätsnachweise

| NFR | Geplante Überprüfung |
|---|---|
| NFR-01 | Anzeige der freien Zeitfenster innerhalb von höchstens 1 Sekunde; Messbedingungen im Testentwurf festlegen. |
| NFR-02 | Höchstens 3 Klicks für eine Buchung nach der Anmeldung; Ausgangspunkt und Zählweise im UI-/Testentwurf festlegen. |
| NFR-03 | Überprüfen, dass Passwörter ausschließlich als Hash gespeichert werden. |
| NFR-04 | Gleichzeitige Buchungsversuche für dasselbe freie Zeitfenster prüfen: genau eine erfolgreiche Buchung; Bezug zu REQ-04.2 und AK-04.4. |
| NFR-05 | Mindestens 80 % Zweigüberdeckung im BuchungService anhand des Testberichts nachweisen. Nachgewiesen im [Testbericht](testing/testbericht.md), Abschnitt 5 (10 / 10 Zweige = 100 %). |
| NFR-06 | Neue Zeitfenstereinteilung durch geänderte Startdaten und angepasste Tests ohne Änderung an Klassen oder Methoden nachweisen. |

Die Architekturentscheidungen und die ergänzenden [Qualitätsszenarien](architecture/qualitaetsszenarien.md) sind in der Architekturspalte verknüpft. Die Qualitätsszenarien sind mit Release v0.2 veröffentlicht. Die Verweise dokumentieren geplante Architekturmaßnahmen, keine bereits erreichte Qualität. Die Entwurfsverweise sind ergänzt. Code- und Testverweise wurden mit #25 bis #38 schrittweise eingetragen und mit #40 in Abschnitt 7 zusammengeführt und vervollständigt. NFR-04 konkretisiert die bereits vorhandene funktionale Korrektheitsregel; NFR-05 ist zugleich ein Qualitätssicherungsziel. Die IDs bleiben gemäß Gesamtplan erhalten. Die MoSCoW-Prioritäten der NFRs sind seit dem 13.12.2026 mit Begründung in [05-nfr](requirements/05-nfr.md), Abschnitt 5, festgelegt (R40-06); bis dahin war keine gesonderte Priorisierung vorgesehen.

## 4. MVP-Abgrenzung

| ID | Anforderung | Priorität | Begründung |
|---|---|---|---|
| REQ-06 | Registrierung neuer Nutzer | Won't | Vorhandene Testkonten genügen für den geplanten Funktionsnachweis. |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter | Won't | Hallen werden als Startdaten bereitgestellt. |
| REQ-08 | Bezahlung, E-Mail und Kartenansicht | Won't | Außerhalb des begrenzten Projektumfangs. |
| REQ-02.3 bis REQ-02.5 | Postleitzahlsuche (#73) | Could | Optional, nicht Teil des ursprünglichen MVP. Implementiert und getestet; der Stadtfilter genügt für die vollständige Hallenauswahl (R40-06, 13.12.2026). |

Für REQ-06 bis REQ-08 sind in dieser Projektversion keine Implementierungs- oder Testzuordnungen vorgesehen.

Der MVP-Ausgangsstand umfasst fünf feste Zeitfenster von je 60 Minuten zwischen 17:00 und 22:00 Uhr. Beide Interviewpartner nannten 90 Minuten als gewünschte Nutzungsdauer (I-01-A5, I-02-A5). Dieser Wunsch bleibt ein dokumentierter Erweiterungsbedarf und ändert den aktuellen Ausgangsstand nicht. Eine frühere 90-Minuten-Variante ist kein verbindlicher Bestandteil dieser Matrix. Weitere Interviewwünsche werden in der Erhebung dokumentiert, ohne sie als verbindliche MVP-Anforderungen auszugeben.

## 5. Quellen und Verweise

- [Detailentwurf v0.3](design/entwurf.md) mit vier Diagrammen und Entwurfsprinzipien.
- [Qualitätsszenarien](architecture/qualitaetsszenarien.md).

- [Softwarearchitektur](architecture/architektur.md)
- [UML-Komponentendiagramm](architecture/komponenten.drawio.svg) und [UML-Verteilungsdiagramm](architecture/verteilung.drawio.svg)
- [ADR-01](architecture/adr/ADR-01-schichten.md), [ADR-02](architecture/adr/ADR-02-sqlite.md), [ADR-03](architecture/adr/ADR-03-zeitfenster.md)

- **P:** HallenBuchung-Gesamtplan vom 28.11.2026 (aktuelle Fassung mit sechs NFRs).
- [Produktvision](requirements/01-einleitung.md)
- [Stakeholderanalyse](requirements/02-stakeholder.md)
- [Ziele und Zielbaum](requirements/03-ziele.md)
- [Epics, User Stories und funktionale Anforderungen](requirements/04-1-epics-user-stories.md)
- [Use Cases und Diagramm](requirements/04-2-use-cases.md)
- [Nichtfunktionale Anforderungen und Randbedingungen](requirements/05-nfr.md)
- [Interview I-01](requirements/erhebung/interview-01.md)
- [Interview I-02](requirements/erhebung/interview-02.md)
- [Gemeinsame Interviewauswertung](requirements/erhebung/auswertung.md)

I-01-A… und I-02-A… bezeichnen die jeweiligen dokumentierten Interviewantworten. Eine bestätigte Interviewaussage ist nicht automatisch eine freigegebene Systemanforderung. Insbesondere Testkonten, Stadtfilter, die konkrete Zeitfenstereinteilung, Doppelbuchungsschutz und die Verwaltung eigener Buchungen sind MVP-Ausgestaltungen.

## 6. Pflege der Matrix

- **v0.1:** Ziele, Quellen, Anforderungen, User Stories und Use Cases zuordnen und auf Konsistenz prüfen.
- **v0.2:** Architekturartefakte und Architekturentscheidungen verknüpfen.
- **v0.3:** Entwurfsartefakte verknüpfen.
- **v0.9:** Implementierung und Testfälle zuordnen.
- **v1.0:** Vollständigkeit und Konsistenz prüfen; Traceability mit #40 am 13.12.2026 geprüft (Abschnitt 7); abschließende QS in #44.

`offen` bezeichnet eine erst in einer späteren Projektphase zu konkretisierende Zuordnung. `–` bedeutet, dass für den betreffenden Bezug keine eigene Zuordnung erforderlich ist. Bei Änderungen werden alle betroffenen Verweise aktualisiert. Die Prüfung der Architekturzuordnungen wurde vom Projektverantwortlichen am 03.12.2026 bestätigt. Die ADRs stehen auf „Akzeptiert“. Die Entwurfszuordnungen sind mit Release v0.3 veröffentlicht.

## 7. Abschlussstand der Traceability (#40)

**Stand 13.12.2026, Softwarestand `665bc04` (Release v0.9).** Dieser Abschnitt führt die Zuordnungen aus den Abschnitten 2 bis 4 zusammen, ohne sie zu ersetzen. Er verknüpft je Anforderung durchgehend Ziel, Use Case, Qualitätsszenario, Architektur, Entwurf, Code, Testfälle, Akzeptanztests, Ergebnis und Status. Die Abschnitte 2 und 3 bleiben als Verlauf der Implementierung erhalten. Bei Abweichungen in den Statusangaben gilt dieser Abschnitt.

Prüfung und Befunde: [Reviewprotokoll #40](testing/reviewprotokoll-40.md).

**Automatisch geprüft:**
- Jede Testfall-ID kommt in [testfaelle.md](testing/testfaelle.md) und als Testfunktion vor (Anhang A).
- Jeder in diesem Abschnitt genannte Code-Bezeichner existiert in `src/`.
- Alle relativen Links und Anker sind gültig.

**KI-gestützte Dokumentenprüfung:** alle übrigen Zuordnungen. Eine menschliche Prüfung dieses Abschnitts steht aus.

### 7.1 Statusbegriffe

| Status | Bedeutung |
|---|---|
| implementiert | Code vorhanden und einer Anforderung zugeordnet |
| automatisiert bestanden | Unit-, Integrationstests oder automatisierte Browserläufe bestanden |
| menschlich bestätigt | Der Projektverantwortliche hat die Browserschritte am 10.12.2026 selbst ausgeführt ([Reviewprotokoll #36](testing/reviewprotokoll-36.md), Abschnitt 1a) |
| menschlich teilweise bestätigt | Nur ein Teil ist menschlich geprüft (z. B. nur die Oberfläche); der Rest ist nur automatisiert nachgewiesen |
| nur automatisiert nachgewiesen | Es gibt keine menschliche Prüfung |
| nicht geprüft | Weder automatisiert noch menschlich geprüft |
| offen | Zuordnung oder Nachweis fehlt bzw. ist nicht eindeutig |
| nicht umgesetzt (Won't) | Nach MoSCoW bewusst nicht Teil dieser Projektversion |

**Allgemeine Einschränkung:** Ein automatisierter Test ersetzt keine menschliche Prüfung. 100 % Überdeckung bedeutet keine Fehlerfreiheit ([Testbericht](testing/testbericht.md), Abschnitt 9). Nicht durchgeführt wurden folgende Sonderprüfungen; sie erscheinen nirgends als bestanden:
- menschliche Prüfung echter Gleichzeitigkeit;
- manipulierte oder direkte HTTP-Anfragen;
- Datenbankprüfungen;
- Start ohne `SECRET_KEY`;
- echte Mobilgeräte, Screenreader, Tastatur, Graustufen und Zoom;
- menschliches Quellcode-Review.

**Nachtrag 16.12.2026 (#45):** Die Sonderprüfungen und das Quellcode-Review mindestens der kritischen Stellen hat der Projektverantwortliche nach seiner Bestätigung vom 16.12.2026 durchgeführt (Ergänzung oben). Formale Inspektion und menschliche Prüfung dieser Matrix sind weiterhin nicht bestätigt.

### 7.2 Testergebnisse und ihre Bezugsstände

Die Zahlen sind historische, dokumentierte Ergebnisse und werden nicht zusammengerechnet. Der Anwendungscode unter `src/` ist seit `46d2ec4` unverändert ([Reviewprotokoll #39](testing/reviewprotokoll-39.md), Abschnitt 2).

| Ergebnis | Wert | Bezugsstand | Quelle |
|---|---|---|---|
| Unit-Tests | 46 Testfunktionen, 110 Ausführungen, bestanden | Lauf zu #37 auf `1698681` | [Reviewprotokoll #34](testing/reviewprotokoll-34.md), [#37](testing/reviewprotokoll-37.md) |
| Integrationstests | 154 Testfunktionen, 251 Ausführungen, bestanden | Lauf zu #37 auf `1698681` | [Reviewprotokoll #35](testing/reviewprotokoll-35.md), [#37](testing/reviewprotokoll-37.md) |
| pytest gesamt | 361 / 361 bestanden | `1698681` | Reviewprotokoll #37 |
| Automatisierte Browserprüfschritte | 93 / 93 (AT-01 bis AT-08 und Altbestand) | Anwendungscode `46d2ec4`, 10.12.2026 | [Reviewprotokoll #36](testing/reviewprotokoll-36.md), Abschnitt 2 |
| Akzeptanzkriterien | 21 / 21 automatisiert; 19 / 21 zusätzlich menschlich, AK-04.3 und AK-04.5 nur auf Oberflächenebene | 10.12.2026 | [Testbericht](testing/testbericht.md), Abschnitt 6.2 |
| Anweisungsüberdeckung | 485 / 485 = 100 % | `1698681` | Reviewprotokoll #37 |
| Zweigüberdeckung | 66 / 66 = 100 % | `1698681` | Reviewprotokoll #37 |
| NFR-05 (nur Unit-Tests, `buchung_service.py`) | 10 / 10 Zweige = 100 % | `1698681`; seit #37 in jedem CI-Lauf geprüft | Reviewprotokoll #37 |
| Prüffälle der NFR-05-CI-Prüfmechanik | 16 / 16 | #37 | Reviewprotokoll #37, Abschnitt 9.2 |
| Ruff | 0 Befunde | `1698681` | Reviewprotokoll #37 |

**Nachtrag 16.12.2026 (#45):** Aktueller Messstand vom 15.12.2026: 371 / 371, Anweisungen 490 / 490, Zweige 66 / 66, NFR-05 10 / 10, Ruff ohne Befund ([Reviewprotokoll #44](testing/reviewprotokoll-44.md), Abschnitt 4.2). Die Tabelle oben bleibt als Stand vom 10.12.2026 erhalten.

### 7.3 Anforderungen, Ziele und Use Cases

Quellen: [04-1](requirements/04-1-epics-user-stories.md) (Abschnitte 3 bis 5), [04-2](requirements/04-2-use-cases.md) (Abschnitt 3), [05-nfr](requirements/05-nfr.md), [03-ziele](requirements/03-ziele.md), [Qualitätsszenarien](architecture/qualitaetsszenarien.md).

| ID | Beschreibung (gekürzt) | Priorität | Ziel | User Story / Use Case | Akzeptanzkriterien | Status |
|---|---|---|---|---|---|---|
| REQ-01 | Anmeldung mit vorhandenem Testkonto (01.1); ungültige Zugangsdaten ablehnen mit Hinweis (01.2) | Must | Z-2 | US-01; UC-01 | AK-01.1, AK-01.2 | implementiert; automatisiert bestanden; menschlich bestätigt (Start ohne `SECRET_KEY` nicht geprüft) |
| REQ-02 | Hallen mit Name und Stadt anzeigen (02.1), nach Stadt filtern (02.2); Postleitzahlsuche (02.3 bis 02.5, #73) | Must; REQ-02.3 bis 02.5 Could | Z-1 | US-02; UC-02, UC-08, UC-09 | AK-02.1 bis AK-02.7 | implementiert; automatisiert bestanden; menschlich bestätigt |
| REQ-03 | Fünf Zeitfenster je Halle und Datum anzeigen (03.1) mit Status frei oder belegt (03.2) | Must | Z-1 | US-03; UC-03 | AK-03.1, AK-03.2 | implementiert; automatisiert bestanden; menschlich bestätigt (Datenbankschritte nur automatisiert) |
| REQ-04 | Freies Zeitfenster buchen (04.1); Doppelbuchungen ablehnen, auch gleichzeitig (04.2); Gäste ablehnen (04.3); vergangene Tage ablehnen (04.4) | Must | Z-2, Z-2.1, Z-3, Z-3.1 | US-04; UC-04, UC-07 | AK-04.1 bis AK-04.7 | implementiert; automatisiert bestanden; menschlich teilweise bestätigt (AK-04.3 und AK-04.5 nur Oberfläche, AK-04.4 nur automatisiert) |
| REQ-05 | Eigene Buchungen anzeigen (05.1), stornieren (05.2), fremde ablehnen (05.3) | Must | Z-2 | US-05; UC-05, UC-06 | AK-05.1 bis AK-05.3 | implementiert; automatisiert bestanden; menschlich teilweise bestätigt (AK-05.3 nur automatisiert) |
| REQ-06 | Registrierung neuer Nutzer | Won't | – | – | – | nicht umgesetzt (Won't) |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter | Won't | – | – | – | nicht umgesetzt (Won't) |
| REQ-08 | Bezahlung, E-Mail und Kartenansicht | Won't | – | – | – | nicht umgesetzt (Won't) |
| NFR-01 | Freie Zeitfenster in höchstens 1 s anzeigen | Must | Z-1 | US-03; UC-03; [QS-01](architecture/qualitaetsszenarien.md#qs-01--zeitverhalten) | – | automatisiert bestanden unter dokumentierten Bedingungen; nicht menschlich gemessen |
| NFR-02 | Buchung nach der Anmeldung mit höchstens 3 Klicks | Should | Z-2.1 | US-04; UC-04; [QS-02](architecture/qualitaetsszenarien.md#qs-02--bedienbarkeit) | – | automatisiert bestanden (3 Klicks); menschlich bestätigt (höchstens 3, Zahl nicht berichtet) |
| NFR-03 | Passwörter nur als Hash | Must | Z-2 (unterstützend) | US-01; UC-01; [QS-03](architecture/qualitaetsszenarien.md#qs-03--sicherheit) | – | nur automatisiert nachgewiesen |
| NFR-04 | Genau eine Buchung bei gleichzeitigen Anfragen | Must | Z-3, Z-3.1 | US-04; UC-04, UC-07; [QS-04](architecture/qualitaetsszenarien.md#qs-04--korrektheit) | AK-04.4 | nur automatisiert nachgewiesen |
| NFR-05 | Mindestens 80 % Zweigüberdeckung im BuchungService | Must | Querschnitt | [QS-05](architecture/qualitaetsszenarien.md#qs-05--testbarkeit) | – | automatisiert bestanden (10 / 10), in CI abgesichert |
| NFR-06 | Neue Zeitfenstereinteilung ohne Änderung von Klassen oder Methoden | Should | Querschnitt | US-03, US-04; UC-03, UC-04; [QS-06](architecture/qualitaetsszenarien.md#qs-06--änderbarkeit) | – | nur automatisiert nachgewiesen (alternative Test-Startdaten) |

**Prioritäten (validiert am 13.12.2026, R40-06):** Der Projektverantwortliche hat die MoSCoW-Prioritäten nach der Projektaufgabe P1, S. 2 (Priorisierung und Begründung je Anforderung) festgelegt.
- REQ-01 bis REQ-05 sind Must, einschließlich REQ-04.4 mit eigener Begründung.
- REQ-02.3 bis REQ-02.5 sind Could: optional und nicht Teil des ursprünglichen MVP.
- REQ-06 bis REQ-08 sind Won't.
- Bei den NFRs sind NFR-01, NFR-03, NFR-04 und NFR-05 Must, NFR-02 und NFR-06 Should.

Begründungen: [04-1](requirements/04-1-epics-user-stories.md), Abschnitt 4, und [05-nfr](requirements/05-nfr.md), Abschnitt 5. Funktionale Should-Anforderungen gibt es nicht. Die Could-Kandidaten K-02 und K-03 bleiben ohne REQ-ID in der [Interviewauswertung](requirements/erhebung/auswertung.md).

**Ergänzungen ohne eigene Anforderungs-ID:** Sie sind vom Projektverantwortlichen freigegeben und unter den betroffenen Anforderungen geführt:
- Abmelden (#26);
- reale Hallenstandorte (#71, unter REQ-02);
- Webdesign und deutsche 404-Seite (#75, Querschnitt);
- Entfernen der Demo-Hallen und Altbuchungen (#75, R75-09 und R75-11, unter REQ-02, REQ-04 und REQ-05).

### 7.4 Architektur- und Entwurfszuordnung

Architekturkomponenten nach [architektur.md](architecture/architektur.md), Abschnitt 4. Entwurf nach [entwurf.md](design/entwurf.md).

| ID | Architekturkomponente | ADR | Qualitätsmaßnahme ([architektur.md](architecture/architektur.md), Abschnitt 6) | Entwurf |
|---|---|---|---|---|
| REQ-01 | Web-Oberfläche → Anmeldung (AnmeldungService) → Datenzugriff (NutzerRepository) | [ADR-01](architecture/adr/ADR-01-schichten.md) | Passwort-Hashing (NFR-03) | [§2](design/entwurf.md#2-klassendiagramm--zentrale-klassen) Klassendiagramm (AnmeldungService, NutzerRepository einschließlich `finde`), [§2.1](design/entwurf.md#21-fachobjekte-und-schnittstellen), [§5](design/entwurf.md#5-er-diagramm-und-datenmodell) Tabelle `nutzer` |
| REQ-02 (UC-02, UC-08, UC-09) | Web-Oberfläche → Hallen (HallenService) → Datenzugriff (HalleRepository) | ADR-01, [ADR-02](architecture/adr/ADR-02-sqlite.md) | – | §2 (HallenService, HalleRepository, `liste(stadt, plz)`), §5 Tabelle `halle`, [§5.2](design/entwurf.md#52-startdaten-und-änderbarkeit) Startdaten |
| REQ-03 | Web-Oberfläche → Hallen (HallenService) → Datenzugriff (ZeitfensterRepository, BuchungRepository) | ADR-01, ADR-02, [ADR-03](architecture/adr/ADR-03-zeitfenster.md) | gezielte Belegungsabfrage (NFR-01), Zeitfenster als Daten (NFR-06) | §2 (HallenService, ZeitfensterRepository), §5 und §5.2 |
| REQ-04 | Web-Oberfläche → Buchung (BuchungService) → Datenzugriff (BuchungRepository) | ADR-01, ADR-02, ADR-03 | [Schutz vor Doppelbuchungen](architecture/architektur.md#schutz-vor-doppelbuchungen) (UNIQUE und Transaktion), kurzer Buchungsablauf (NFR-02) | §2 und §2.2 (BuchungService, Datumsgeber Europe/Berlin), [§3](design/entwurf.md#3-sd-zeitfenster-buchen-uc-04) Sequenzdiagramm UC-04, [§5.1](design/entwurf.md#51-relationales-schema-entwurf) UNIQUE |
| REQ-05 | Web-Oberfläche → Buchung (BuchungService) → Datenzugriff (BuchungRepository) | ADR-01 | Nutzeridentität nur aus der Session | §2 (`eigene_buchungen`, `storniere`, `liste_fuer_nutzer`, `loesche_eigene`), [§4](design/entwurf.md#4-aktivitätsdiagramm--buchung-stornieren-uc-05) Aktivitätsdiagramm UC-05 |
| REQ-06 bis REQ-08 | – | – | – | – (Won't) |
| NFR-01 | Hallen, Datenzugriff | ADR-02 | lokale SQLite-Abfrage nach Halle und Datum | [§7](design/entwurf.md#7-geplante-qualitätsnachweise-und-ui-entwurf) QS-01 |
| NFR-02 | Web-Oberfläche | – | keine Bestätigungsseite, Datumslinks | §7 QS-02 und UI-Entwurf |
| NFR-03 | Anmeldung, Datenzugriff | – | `generate_password_hash` und `check_password_hash` | §2 (AnmeldungService), §5 (`passwort_hash`), §7 QS-03 |
| NFR-04 | Buchung, Datenzugriff | ADR-02 | UNIQUE und Transaktion | §3, §5.1, §7 QS-04 |
| NFR-05 | Buchung (Abhängigkeit nur von Schnittstellen) | ADR-01 | Schichten und Repository-Schnittstellen | §2, [§6](design/entwurf.md#6-entwurfsprinzipien-und-entwurfsmuster), §7 QS-05 |
| NFR-06 | Hallen, Buchung, Datenzugriff | ADR-03 | Zeitfenster als Daten | §5.2, §6, §7 QS-06 |

**UC-09 (Postleitzahlsuche, #73):** Seit dem 13.12.2026 steht UC-09 im Anforderungsbezug der Komponenten „Web-Oberfläche“ und „Hallen“ in [architektur.md](architecture/architektur.md), Abschnitt 4, mit Änderungsvermerk (R40-04 behoben). Die Suche nutzt die vorhandenen Komponenten:
- Web-Oberfläche: `start`, `PARAMETER_PLZ`, `start.html`;
- Hallen: `pruefe_postleitzahl`, `HallenService.hallen_anzeigen`;
- Datenzugriff: `HalleRepository.liste`, `SqliteHalleRepository.liste`.

Die Architektur bleibt unverändert, ohne neue Komponente oder Schnittstelle. Die Zuordnung stimmt mit Abschnitt 7.3 (REQ-02: UC-02, UC-08, UC-09) und 7.5 (REQ-02.3 bis 02.5) überein.

### 7.5 Implementierungszuordnung

Alle Pfade liegen unter `src/hallenbuchung/`. Die Bezeichner sind gegen den Quellcode geprüft (Abschnitt 7 Einleitung).

| ID | Routen und Templates ([routes.py](../src/hallenbuchung/routes.py), [templates/](../src/hallenbuchung/templates/)) | Services ([services/](../src/hallenbuchung/services/)) | Datenzugriff und Daten ([repositories/](../src/hallenbuchung/repositories/), [schema.sql](../src/hallenbuchung/schema.sql), [models.py](../src/hallenbuchung/models.py), [fehler.py](../src/hallenbuchung/fehler.py)) |
|---|---|---|---|
| REQ-01.1 | `anmeldeformular`, `anmelden`, `lade_angemeldeten_nutzer`, `SESSION_NUTZER_ID`; `anmelden.html`, `base.html`; Ergänzung `abmelden` | `AnmeldungService.anmelden`, `AnmeldungService.angemeldeter_nutzer` | `NutzerRepository.finde_nach_email`, `NutzerRepository.finde`, `SqliteNutzerRepository`, `Nutzer`; Demo-Konten in `schema.sql` |
| REQ-01.2 | `anmelden` mit `MELDUNG_UNGUELTIG`; `anmelden.html` | `AnmeldungService.anmelden`, `_dummy_hash` | `NutzerRepository.finde_nach_email` |
| REQ-02.1 | `start`, `_anzahl_reale_hallen`; `start.html`, Hinweis in `base.html` | `HallenService.hallen_anzeigen` | `HalleRepository.liste`, `SqliteHalleRepository.liste`, `Halle`, `HALLE_SPALTEN`; 30 Hallen in `schema.sql`; `_ergaenze_hallenspalten`, `_entferne_demo_hallen`, `EHEMALIGE_DEMO_HALLEN`, `Halle.ist_ehemalige_demo_halle` (#71, #75) |
| REQ-02.2 | `start`, `_staedte`, `PARAMETER_STADT`; `start.html` | `HallenService.hallen_anzeigen` | `HalleRepository.liste` |
| REQ-02.3 bis 02.5 | `start`, `PARAMETER_PLZ`, `MELDUNG_UNGUELTIGE_PLZ`, `MELDUNG_KEINE_TREFFER`; `start.html` | `pruefe_postleitzahl`, `POSTLEITZAHL_MUSTER`, `HallenService.hallen_anzeigen` | `SqliteHalleRepository.liste`, `UngueltigePostleitzahlError` |
| REQ-03.1 | `zeitfenster`, `_zeitfensterseite`, `_datum_aus_text`, `PARAMETER_DATUM`, `MELDUNG_UNBEKANNTE_HALLE`, `MELDUNG_UNGUELTIGES_DATUM`; `zeitfenster.html` | `HallenService.zeitfenster_anzeigen`, `HallenService.halle_anzeigen` | `ZeitfensterRepository.liste`, `SqliteZeitfensterRepository`, `Zeitfenster`; Zeitfenster-Startdaten in `schema.sql` |
| REQ-03.2 | `zeitfenster`; `zeitfenster.html` | `HallenService.ist_belegt` | `BuchungRepository.ist_belegt` |
| REQ-04.1 | `buchen`, `_zur_zeitfensterseite`, `MELDUNG_GEBUCHT`, `MELDUNG_UNGUELTIGE_AUSWAHL`; Buchen-Button in `zeitfenster.html` | `BuchungService.buche` | `BuchungRepository.speichere`, `Buchung`, `UngueltigeAuswahlError` |
| REQ-04.2 | `buchen`, `MELDUNG_BELEGT` | `BuchungService.buche` (Vorprüfung) | `SqliteBuchungRepository.speichere`, UNIQUE in `schema.sql`, `ZeitfensterBelegtError`, `verbindung`, `SPERR_WARTEZEIT_SEKUNDEN` |
| REQ-04.3 | `buchen` nur per POST, `_zur_anmeldung`, `MELDUNG_ANMELDUNG_ERFORDERLICH`; CSRF in `create_app` | – | – |
| REQ-04.4 | `buchen`, `MELDUNG_VERGANGENER_TAG`, `_schnellauswahl`, `SCHNELLAUSWAHL_TAGE` | `BuchungService.buche`, `BuchungService.heute`, `heute_in_anwendungszeitzone`, `anwendungszeitzone`, `ANWENDUNGSZEITZONE` | `VergangenerTagError` |
| REQ-05.1 | `meine_buchungen`, `_buchungszeilen`, `MELDUNG_ANMELDUNG_VERWALTUNG`; `meine_buchungen.html`, Menüpunkt in `base.html` | `BuchungService.eigene_buchungen`, `HallenService.halle_einer_buchung` | `BuchungRepository.liste_fuer_nutzer` |
| REQ-05.2 | `stornieren`, `RUECKFRAGE_STORNIEREN`, `MELDUNG_STORNIERT`; `meine_buchungen.html` | `BuchungService.storniere` | `BuchungRepository.loesche_eigene` |
| REQ-05.3 | `stornieren` (Nutzer-ID nur aus `SESSION_NUTZER_ID`), `MELDUNG_NICHT_VERFUEGBAR` | `BuchungService.storniere` | `SqliteBuchungRepository.loesche_eigene` (Eigentümer im selben `DELETE`), `BuchungNichtVerfuegbarError` |
| NFR-01 | `zeitfenster` | `HallenService.zeitfenster_anzeigen` | `SqliteBuchungRepository.ist_belegt` über den UNIQUE-Index in `schema.sql` |
| NFR-02 | `SCHNELLAUSWAHL_TAGE`, `_schnellauswahl`; Buchen-Button ohne Bestätigungsseite in `zeitfenster.html` | – | – |
| NFR-03 | – | `_dummy_hash`, `HASH_VERFAHREN`, `AnmeldungService.anmelden` | Werkzeug-Hashes in `schema.sql` |
| NFR-04 | `buchen` | `BuchungService.buche` | `SqliteBuchungRepository.speichere`, UNIQUE in `schema.sql`, `ZeitfensterBelegtError` |
| NFR-05 | – | `BuchungService` (Konstruktor nur mit Schnittstellen und Datumsgeber) | `NutzerRepository`, `HalleRepository`, `ZeitfensterRepository`, `BuchungRepository`; Prüfung: [pruefe_nfr05.py](../tests/qualitaet/pruefe_nfr05.py), [ci.yml](../.github/workflows/ci.yml) |
| NFR-06 | `zeitfenster` | `HallenService.zeitfenster_anzeigen`, `BuchungService.buche` | `SqliteZeitfensterRepository`, Zeitfenster-Startdaten in `schema.sql` |

**Querschnitt ohne einzelne Anforderung**, mit begründetem Zweck:
- `create_app` und `initialisiere_datenbank`: Konfiguration, `SECRET_KEY`, CSRF-Schutz, Zusammenbau der Schichten (ADR-01).
- `interner_fehler` und `fehler.html`: neutrale Fehlerseite.
- `nicht_gefunden` und `nicht_gefunden.html`: deutsche 404-Seite (R30-13, #75).
- `anfrage_abgelehnt` und `anfrage_abgelehnt.html`: deutsche Seite bei abgelehnter CSRF-Prüfung, Status 400 (R26-05, #44).
- `GROESSTE_ID` und `ID_IM_PFAD`: zu große IDs ergeben 404 statt 500 (R30-03).
- `KATEGORIE_ERFOLG` und `KATEGORIE_FEHLER`: Meldungsarten.
- `_anmeldung_service`, `_hallen_service`, `_buchung_service` sowie `ANMELDUNG_SERVICE`, `HALLEN_SERVICE`, `BUCHUNG_SERVICE`: Zugriff der Routen auf die Services.
- `_symbole.html`, `static/css` und `static/img`: Gestaltung (#75, Projektentscheidung, keine Anforderung).
- `SCHEMA_DATEI`, `HALLE_NEUE_SPALTEN`, `UMGEBUNG_SECRET_KEY`, `UMGEBUNG_DATENBANK`, `DATENBANK_DATEINAME`: Konfiguration und Initialisierung.

Ohne Anforderungsbezug oder Zweck ist keine Komponente.

### 7.6 Testnachweise je Akzeptanzkriterium

Kürzel der Testdateien:

| Unit (`tests/unit/`) | Integration (`tests/integration/`) |
|---|---|
| U-AN [test_anmeldung_service.py](../tests/unit/test_anmeldung_service.py) | I-RP [test_sqlite_repository.py](../tests/integration/test_sqlite_repository.py) |
| U-BS [test_buchung_service.py](../tests/unit/test_buchung_service.py) | I-AN [test_anmeldung_routen.py](../tests/integration/test_anmeldung_routen.py) |
| U-BV [test_buchungsverwaltung_service.py](../tests/unit/test_buchungsverwaltung_service.py) | I-HR [test_hallen_routen.py](../tests/integration/test_hallen_routen.py) |
| U-HS [test_hallen_service.py](../tests/unit/test_hallen_service.py) | I-ZF [test_zeitfenster_routen.py](../tests/integration/test_zeitfenster_routen.py) |
| U-PL [test_plz_suche_service.py](../tests/unit/test_plz_suche_service.py) | I-BR [test_buchung_routen.py](../tests/integration/test_buchung_routen.py) |
| | I-BV [test_buchungsverwaltung_routen.py](../tests/integration/test_buchungsverwaltung_routen.py) |
| | I-RH [test_reale_hallen.py](../tests/integration/test_reale_hallen.py) |
| | I-PL [test_plz_suche_routen.py](../tests/integration/test_plz_suche_routen.py) |
| | I-WD [test_webdesign.py](../tests/integration/test_webdesign.py) |
| | I-DH [test_demo_hallen_entfernt.py](../tests/integration/test_demo_hallen_entfernt.py) |
| | I-CS [test_csrf_fehlerseite.py](../tests/integration/test_csrf_fehlerseite.py) |

Die Testfunktion zu jeder ID steht in Anhang A. Akzeptanztests stehen in [akzeptanztests.md](testing/akzeptanztests.md), die Skripte in [tests/akzeptanz/](../tests/akzeptanz/README.md); die Angabe „AT-04/11“ bedeutet AT-04, Schritt 11. Die Zuordnung der AK übernimmt den [Testbericht](testing/testbericht.md), Abschnitt 6.2.

| AK | Unit | Integration | Akzeptanztest (automatisiert bestanden) | Menschlich | Status |
|---|---|---|---|---|---|
| AK-01.1 | TC-45 (U-AN) | TC-36 (I-RP), TC-52 (I-AN), TC-22, TC-87 (I-BR) | AT-01/4–5, AT-04/1–4 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-01.2 | TC-46, TC-204 (U-AN) | TC-37 (I-RP), TC-53 (I-AN) | AT-01/2–3 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.1 | TC-58 (U-HS) | TC-29 (I-RP), TC-62 (I-HR), TC-140 (I-RH) | AT-02/2 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.2 | TC-59 (U-HS) | TC-30 (I-RP), TC-64 (I-HR), TC-139 (I-RH), TC-168 (I-PL) | AT-02/3–6 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.3 | TC-146, TC-149 (U-PL) | TC-154, TC-158, TC-164, TC-165 (I-PL) | AT-07/2 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.4 | TC-148, TC-151 (U-PL) | TC-161 (I-PL) | AT-07/4 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.5 | TC-150 (U-PL) | TC-160 (I-PL) | AT-07/3 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.6 | TC-152 (U-PL) | TC-155, TC-166, TC-167 (I-PL) | AT-07/5–6 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-02.7 | – | TC-169 (I-PL) | AT-07/7, AT-02/7 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-03.1 | – | TC-32 (I-RP), TC-73 (I-ZF) | AT-03/4 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-03.2 | TC-70 (U-HS) | TC-74 (I-ZF) | AT-03/6–7 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-04.1 | TC-01 (U-BS) | TC-22 (I-BR), TC-142 (I-RH) | AT-04/4 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-04.2 | TC-05 (U-BS) | TC-86 (I-BR) | AT-04/7 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-04.3 | – | TC-87, TC-89 (I-BR) | AT-04/8–9 | nur Oberfläche; direkter Aufruf nicht | automatisiert bestanden, menschlich teilweise bestätigt |
| AK-04.4 | – | TC-23 (I-RP), TC-93, TC-94 (I-BR), je 30 parallele Versuche | im Browser nicht nachstellbar (R36-04) | nicht geprüft | nur automatisiert nachgewiesen |
| AK-04.5 | TC-99 (U-BS) | TC-103 (I-BR) | AT-04/11 | nur Oberfläche; direkte Anfrage nicht | automatisiert bestanden, menschlich teilweise bestätigt |
| AK-04.6 | TC-100 (U-BS) | TC-104 (I-BR) | AT-04/12 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-04.7 | TC-100 (U-BS) | TC-104 (I-BR) | AT-04/13 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-05.1 | TC-106 (U-BV) | TC-39 (I-RP), TC-110, TC-111 (I-BV) | AT-05/4–5 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-05.2 | TC-09 (U-BV) | TC-40 (I-RP), TC-114, TC-115 (I-BV), TC-143 (I-RH) | AT-05/6b–8 | bestätigt | automatisiert bestanden, menschlich bestätigt |
| AK-05.3 | TC-10 (U-BV) | TC-41 (I-RP), TC-116 (I-BV) | AT-05/9–10 | nicht geprüft (manipulierte Anfrage) | nur automatisiert nachgewiesen |

Summe: 21 / 21 AK automatisiert bestanden, 17 menschlich bestätigt, 2 menschlich teilweise bestätigt (AK-04.3, AK-04.5), 2 nur automatisiert (AK-04.4, AK-05.3). Daraus ergeben sich die „19 / 21 menschlich“ aus Abschnitt 7.2.

### 7.7 Testnachweise je Teilanforderung

Abgeleitet aus der Bezugsspalte von [testfaelle.md](testing/testfaelle.md). Aufgeführt sind die Testfälle, die die Teilanforderung ausdrücklich nennen. Alle sind bestanden (Bezugsstand Abschnitt 7.2).

| Teilanforderung | Testfälle | Akzeptanztest |
|---|---|---|
| REQ-01.1 | TC-36, TC-45, TC-52 | AT-01 |
| REQ-01.2 | TC-37, TC-38, TC-46, TC-47, TC-53, TC-204 | AT-01 |
| REQ-01 (allgemein, Sicherheit) | TC-48 bis TC-51, TC-54 bis TC-57, TC-174, TC-193, TC-207, TC-208, TC-210 bis TC-212 | AT-01 |
| REQ-02.1 | TC-29, TC-58, TC-62, TC-63, TC-132, TC-140, TC-153, TC-175, TC-186, TC-192, TC-196, TC-198 | AT-02, AT-06 |
| REQ-02.2 | TC-30, TC-59, TC-60, TC-64, TC-65, TC-66, TC-139, TC-153, TC-168, TC-192, TC-198 | AT-02 |
| REQ-02.3 | TC-149, TC-150, TC-152, TC-154, TC-155, TC-158, TC-159, TC-166, TC-167, TC-169, TC-176, TC-192, TC-198 | AT-07 |
| REQ-02.4 | TC-146, TC-147, TC-148, TC-151, TC-156, TC-161 bis TC-165, TC-177 | AT-07 |
| REQ-02.5 | TC-160, TC-167 | AT-07 |
| REQ-02 (allgemein, #71) | TC-31, TC-61, TC-67, TC-130 bis TC-138, TC-144, TC-157, TC-187, TC-189, TC-190 | AT-06 |
| REQ-03.1 | TC-32, TC-68, TC-73, TC-141 | AT-03 |
| REQ-03.2 | TC-70, TC-74 bis TC-77, TC-182 | AT-03 |
| REQ-03 (allgemein) | TC-33, TC-34, TC-35, TC-69, TC-71, TC-72, TC-78 bis TC-83, TC-125, TC-126, TC-170, TC-181 | AT-03 |
| REQ-04.1 | TC-01, TC-03, TC-20, TC-22, TC-24, TC-28, TC-97, TC-115, TC-142, TC-191, TC-194, TC-199, TC-202 | AT-04 |
| REQ-04.2 | TC-05, TC-06, TC-08, TC-21, TC-23, TC-86, TC-92, TC-93, TC-94 | AT-04 |
| REQ-04.3 | TC-87, TC-90, TC-97 | AT-04 |
| REQ-04.4 | TC-98 bis TC-105 | AT-04 |
| REQ-04 (allgemein) | TC-02, TC-07, TC-25, TC-26, TC-27, TC-88, TC-89, TC-91, TC-96, TC-127, TC-128, TC-182, TC-195, TC-205, TC-210 bis TC-212 | AT-04 |
| REQ-05.1 | TC-39, TC-106, TC-110, TC-111, TC-112, TC-123, TC-143, TC-188, TC-196, TC-200 | AT-05 |
| REQ-05.2 | TC-09, TC-40, TC-109, TC-114, TC-115, TC-122, TC-129, TC-143, TC-188, TC-201 | AT-05 |
| REQ-05.3 | TC-10, TC-41, TC-42, TC-107, TC-113, TC-116, TC-117, TC-118, TC-120, TC-200 | AT-05 |
| REQ-05 (allgemein) | TC-108, TC-119, TC-121, TC-170, TC-174, TC-193, TC-197, TC-210 bis TC-212 | AT-05 |

**Zuordnung der Zeilen „allgemein“:** Diese Testfälle nennen keine Teilanforderung. Sie verweisen auf Entwurf, ADR, Use Case, Checkliste, Entscheidung oder Erweiterung und sind über den Abschnitt in [testfaelle.md](testing/testfaelle.md) bzw. ihren Prüfgegenstand zugeordnet (Abschnitt 7.9).

### 7.8 Nachweise der nichtfunktionalen Anforderungen

| NFR | Testfälle (Datei) | Weitere Nachweise | Ergebnis | Menschlich | Status |
|---|---|---|---|---|---|
| NFR-01 | TC-85 (I-ZF), TC-145 (I-RH), TC-171 (I-PL) | AT-03-Messung | Zeitfensteransicht mit 1.000 Buchungen: Testclient Maximum 2,99 ms, Browser Maximum 14,9 ms; lokal, ein Nutzer | nicht gemessen | automatisiert bestanden unter dokumentierten Bedingungen; keine Last mit mehreren Nutzern |
| NFR-02 | TC-97, TC-98 (I-BR): Bedienelemente | AT-04/4, AT-08/10 | 3 Klicks ab der Hallenübersicht nach der Anmeldung: „Zeitfenster anzeigen“, Datumslink, „Buchen“ | höchstens 3 bestätigt, Zahl nicht berichtet | automatisiert bestanden, menschlich bestätigt |
| NFR-03 | TC-46, TC-204 (U-AN); TC-36, TC-37 (I-RP); TC-53 (I-AN); TC-184 (I-WD) | – | nur Werkzeug-Hashes gespeichert; kein Hash in Antworten; Dummy-Hash mit gleichem Aufwand | nicht geprüft (Datenbankprüfung) | nur automatisiert nachgewiesen |
| NFR-04 | TC-06 (U-BS); TC-21, TC-23 (I-RP); TC-93, TC-94 (I-BR); TC-122 (I-BV, gleichzeitiges Stornieren) | – | je Wiederholung genau eine Buchung (30 Wiederholungen je Test) | nicht geprüft | nur automatisiert nachgewiesen |
| NFR-05 | alle Unit-Tests von `buchung_service.py` (U-BS, U-BV), u. a. TC-01 bis TC-10, TC-99 bis TC-101, TC-105 bis TC-109, TC-194 | [pruefe_nfr05.py](../tests/qualitaet/pruefe_nfr05.py) in [ci.yml](../.github/workflows/ci.yml) | 10 / 10 Zweige = 100 % (Soll mindestens 80 %) | – | automatisiert bestanden; CI-Läufe nicht von der KI einsehbar (R38-01) |
| NFR-06 | TC-03, TC-04 (U-BS); TC-44, TC-209 (I-RP); TC-84 (I-ZF); TC-95 (I-BR); TC-124 (I-BV); TC-178 (I-WD); TC-192 (I-DH) | – | alternative Test-Startdaten (u. a. vier Zeitfenster à 90 Minuten): Anzeige, Buchen und Stornieren ohne Änderung an Klassen oder Methoden; Kennzahlen und Reihenfolge aus den Daten (TC-178, TC-209) | nicht geprüft | nur automatisiert nachgewiesen |

### 7.9 Rückwärtsprüfung

**Testfälle → Anforderungen**, automatisch geprüft (Anhang A):
- Alle 204 Testfall-IDs (TC-01 bis TC-10, TC-20 bis TC-213) kommen sowohl in [testfaelle.md](testing/testfaelle.md) als auch genau in einer Testfunktion vor. Zusammen sind es 46 Unit- und 158 Integrationstestfunktionen (Stand 14.12.2026, #44; bei #40: 200 IDs bis TC-209 und 154 Integrationstestfunktionen).
- Es gibt keine Testfunktion ohne Testfall-ID und keine dokumentierte ID ohne Testfunktion.
- 140 Testfälle (bei #40: 136) nennen in der Bezugsspalte eine REQ-, AK- oder NFR-ID.
- Die übrigen 64 nennen stattdessen einen Use Case, einen Entwurfsabschnitt, ein ADR, eine Entscheidung, eine Checkliste oder eine Erweiterung. Sie sind dem folgenden begründeten Prüfziel zugeordnet:

| Prüfziel | Testfälle | Zugeordnete Anforderung |
|---|---|---|
| Datenmodell und Integrität (Entwurf §2.1, §5.1, §5.2; ADR-02) | TC-25, TC-26, TC-27, TC-34, TC-35, TC-43, TC-205, TC-206 | REQ-02 bis REQ-05 (Datenintegrität), NFR-04 |
| Entscheidungen zur Anmeldung, Session, CSRF und SECRET_KEY (#26, Checkliste J) | TC-48, TC-49, TC-50, TC-51, TC-54, TC-55, TC-56, TC-57, TC-207, TC-208 | REQ-01, NFR-03 |
| Hallenübersicht: Grenzwerte, Escaping, Entwurf (#27, #73) | TC-61, TC-66, TC-67, TC-157 | REQ-02 |
| Zeitfenster: Vorbedingungen und Grenzfälle (UC-03, ADR-03) | TC-69, TC-71, TC-72, TC-79 bis TC-83, TC-125, TC-126 | REQ-03, NFR-06 |
| Buchen: Entwurf, CSRF, nur POST, Vorbedingungen (UC-04) | TC-02, TC-07, TC-88, TC-89, TC-91, TC-96, TC-127, TC-128 | REQ-04 |
| Stornieren: Entwurf, CSRF | TC-108, TC-119, TC-121 | REQ-05 |
| Reale Hallen (#71) | TC-130, TC-131, TC-133 bis TC-138, TC-144 | REQ-02 (Erweiterung #71) |
| Webdesign (#75, R30-12, R30-13) | TC-172, TC-173, TC-179, TC-180, TC-183, TC-185 | Querschnitt (Gestaltung, keine Anforderung) |
| Entfernen der Demo-Hallen und Altbuchungen (#75, R75-09, R75-11) | TC-187, TC-189, TC-190, TC-195, TC-197, TC-203 | REQ-02, REQ-04, REQ-05 |

Viele dieser Testfälle stehen außerdem in Abschnitt 7.7 in der Zeile „allgemein“ der betroffenen Anforderung.

Einen Testfall ohne nachvollziehbaren Anforderungsbezug oder begründetes Prüfziel gibt es nicht. Die sechs Webdesign-Testfälle prüfen eine Projektentscheidung, keine Anforderung (R40-05).

**Anforderungen → Tests:** Jede Must-Anforderung, jede Teilanforderung REQ-01.1 bis REQ-05.3, jedes der 21 AK und jede NFR hat mindestens einen bestandenen Testnachweis. REQ-06 bis REQ-08 haben als Won't bewusst keinen.

**Code → Anforderungen:** Jede Datei unter `src/hallenbuchung/` ist in Abschnitt 7.5 einer Anforderung oder einem begründeten Querschnittszweck zugeordnet.

## Anhang A – Testfälle, Testfunktionen und Anforderungsbezug

Automatisch erzeugt am 13.12.2026 (#40) aus [testfaelle.md](testing/testfaelle.md) (Bezugsspalte, erste Nennung) und den Docstrings der Testfunktionen in `tests/unit/` und `tests/integration/`. Dateikürzel wie in Abschnitt 7.6. Alle 200 Testfälle sind laut [testfaelle.md](testing/testfaelle.md) bestanden (Bezugsstand Abschnitt 7.2). Nachtrag 14.12.2026 (#44): TC-210 bis TC-213 nach derselben Regel ergänzt; bestanden im Lauf zu R26-05 ([testfaelle.md](testing/testfaelle.md), Abschnitt 4).

| Testfall | Datei | Testfunktion | Bezug laut testfaelle.md |
|---|---|---|---|
| TC-01 | U-BS | `test_tc01_freies_zeitfenster_buchen` | REQ-04.1, AK-04.1, UC-04, UC-07 |
| TC-02 | U-BS | `test_tc02_unbekannte_halle` | UC-04 Vorbedingung, Entwurf §2.1 |
| TC-03 | U-BS | `test_tc03_grenzwerte_gueltiger_nummern` | REQ-04.1, ADR-03, NFR-06 |
| TC-04 | U-BS | `test_tc04_ungueltige_nummer` | UC-04 Vorbedingung, ADR-03, NFR-06 |
| TC-05 | U-BS | `test_tc05_bereits_belegt` | REQ-04.2, AK-04.2, UC-04 4a |
| TC-06 | U-BS | `test_tc06_unique_konflikt_beim_speichern` | REQ-04.2, AK-04.4, NFR-04, UC-04 5a |
| TC-07 | U-BS | `test_tc07_technischer_fehler_bleibt_getrennt` | Entwurf §2.1, §3 |
| TC-08 | U-BS | `test_tc08_belegung_gilt_nur_fuer_die_kombination` | REQ-04.2, ADR-02 |
| TC-09 | U-BV | `test_tc09_eigene_buchung_stornieren` | REQ-05.2, AK-05.2, UC-05 |
| TC-10 | U-BV | `test_tc10_fremde_buchung_nicht_stornierbar` | REQ-05.3, AK-05.3, UC-05 3a |
| TC-20 | I-RP | `test_tc20_repository_speichert` | REQ-04.1, AK-04.1 |
| TC-21 | I-RP | `test_tc21_unique_verhindert_doppelbuchung` | REQ-04.2, AK-04.2, NFR-04, ADR-02 |
| TC-22 | I-BR | `test_tc22_freies_zeitfenster_buchen` | REQ-04.1, AK-04.1, UC-04 |
| TC-23 | I-RP | `test_tc23_gleichzeitige_schreibvorgaenge` | REQ-04.2, NFR-04, AK-04.4 (Repository-Ebene) |
| TC-24 | I-RP | `test_tc24_unique_nur_fuer_vollstaendige_kombination` | REQ-04.1, Entwurf §5.1 |
| TC-25 | I-RP | `test_tc25_speichern_mit_id_abgelehnt` | Entwurf §2.1 (Whitebox) |
| TC-26 | I-RP | `test_tc26_fremdschluessel_verhindern_ungueltige_bezuege` | ADR-02, Entwurf §5.1 |
| TC-27 | I-RP | `test_tc27_ungueltige_kalenderdaten_abgewiesen` | Entwurf §5.1 (ISO-Datum), S-30 |
| TC-28 | I-RP | `test_tc28_gueltige_grenzdaten_speicherbar` | REQ-04.1, Entwurf §5.1 |
| TC-29 | I-RP | `test_tc29_hallen_ungefiltert` | REQ-02.1, AK-02.1, Entwurf §5.2 |
| TC-30 | I-RP | `test_tc30_stadtfilter` | REQ-02.2, AK-02.2 |
| TC-31 | I-RP | `test_tc31_halle_finden` | REQ-02, Entwurf §2 |
| TC-32 | I-RP | `test_tc32_fuenf_zeitfenster_von_17_bis_22_uhr` | REQ-03.1, AK-03.1, ADR-03, Entwurf §5.2 |
| TC-33 | I-RP | `test_tc33_zeitfenster_finden_grenzwerte` | REQ-03, Entwurf §5.2 |
| TC-34 | I-RP | `test_tc34_startdaten_ueberschneidungsfrei` | Entwurf §5.1, S-25 |
| TC-35 | I-RP | `test_tc35_ungueltige_zeitfenster_abgewiesen` | Entwurf §5.1 |
| TC-36 | I-RP | `test_tc36_hash_bestaetigt_korrektes_passwort` | REQ-01.1, AK-01.1, NFR-03 |
| TC-37 | I-RP | `test_tc37_hash_lehnt_falsches_passwort_ab` | REQ-01.2, AK-01.2, NFR-03 |
| TC-38 | I-RP | `test_tc38_unbekanntes_konto` | REQ-01.2 |
| TC-39 | I-RP | `test_tc39_nur_eigene_buchungen_sortiert` | REQ-05.1, AK-05.1 |
| TC-40 | I-RP | `test_tc40_eigene_buchung_loeschen` | REQ-05.2, AK-05.2 |
| TC-41 | I-RP | `test_tc41_fremde_buchung_nicht_loeschbar` | REQ-05.3, AK-05.3 |
| TC-42 | I-RP | `test_tc42_fehlende_buchung_nicht_loeschbar` | REQ-05.3, Entwurf §4 |
| TC-43 | I-RP | `test_tc43_initialisierung_erhaelt_buchungen` | Entwurf §5.2 |
| TC-44 | I-RP | `test_tc44_alternative_startdaten_ohne_codeaenderung` | NFR-06, QS-06, ADR-03 |
| TC-45 | U-AN | `test_tc45_gueltige_zugangsdaten` | REQ-01.1, AK-01.1 |
| TC-46 | U-AN | `test_tc46_falsches_passwort` | REQ-01.2, AK-01.2, NFR-03 |
| TC-47 | U-AN | `test_tc47_kein_konto_mit_dummy_pruefung` | REQ-01.2, Entscheidung 4 |
| TC-48 | U-AN | `test_tc48_email_wird_normalisiert` | Entscheidung 3 |
| TC-49 | U-AN | `test_tc49_passwort_wird_nicht_normalisiert` | Entscheidung 3 (Grenzfall) |
| TC-50 | U-AN | `test_tc50_angemeldeter_nutzer` | Entwurf §2.1, Erweiterung #26 |
| TC-51 | I-AN | `test_tc51_anmeldeformular_fuer_gaeste` | UC-01 Schritt 1 |
| TC-52 | I-AN | `test_tc52_gueltige_anmeldung` | REQ-01.1, AK-01.1 (teilweise) |
| TC-53 | I-AN | `test_tc53_abgelehnte_anmeldung` | REQ-01.2, AK-01.2, Entscheidung 4, NFR-03 |
| TC-54 | I-AN | `test_tc54_csrf_und_methode` | CSRF (Entscheidung 1), HTTP-Methode |
| TC-55 | I-AN | `test_tc55_abmelden` | Abmelden (Entscheidung 2) |
| TC-56 | I-AN | `test_tc56_unbekannte_nutzer_id_wird_bereinigt` | Entwurf §2.1, Erweiterung #26 |
| TC-57 | I-AN | `test_tc57_ohne_secret_key_kein_start` | Entscheidung 5 |
| TC-58 | U-HS | `test_tc58_alle_hallen_ohne_filter` | REQ-02.1, AK-02.1 |
| TC-59 | U-HS | `test_tc59_filter_wird_weitergegeben` | REQ-02.2, AK-02.2 |
| TC-60 | U-HS | `test_tc60_leeres_ergebnis` | REQ-02.2, UC-08 3a |
| TC-61 | U-HS | `test_tc61_leere_stadtangabe_ist_kein_filter` | Entscheidung zu #27 (R27-05), Grenzwerte |
| TC-62 | I-HR | `test_tc62_uebersicht_fuer_gaeste` | REQ-02.1, AK-02.1, UC-02 |
| TC-63 | I-HR | `test_tc63_uebersicht_fuer_angemeldete` | REQ-02.1, UC-02 (Akteur Nutzer) |
| TC-64 | I-HR | `test_tc64_stadtfilter_mit_treffern` | REQ-02.2, AK-02.2, UC-08 |
| TC-65 | I-HR | `test_tc65_stadtfilter_ohne_treffer` | REQ-02.2, UC-02/UC-08 3a |
| TC-66 | I-HR | `test_tc66_filter_zurueckgesetzt` | UC-08, Entscheidung zu #27 |
| TC-67 | I-HR | `test_tc67_filterwert_wird_maskiert` | Checkliste J5 |
| TC-68 | U-HS | `test_tc68_zeitfenster_aus_dem_repository` | REQ-03.1, ADR-03 |
| TC-69 | U-HS | `test_tc69_unbekannte_halle` | UC-03 Vorbedingung |
| TC-70 | U-HS | `test_tc70_belegungsstatus` | REQ-03.2, AK-03.2 |
| TC-71 | U-HS | `test_tc71_halle_anzeigen` | UC-03 Schritt 1, Erweiterung #28 (R28-04, freigegeben 07.12.2026) |
| TC-72 | U-HS | `test_tc72_keine_zeitfenster_hinterlegt` | ADR-03, Grenzfall |
| TC-73 | I-ZF | `test_tc73_alle_zeitfenster_frei` | REQ-03.1, AK-03.1, UC-03 |
| TC-74 | I-ZF | `test_tc74_ein_zeitfenster_belegt` | REQ-03.2, AK-03.2 |
| TC-75 | I-ZF | `test_tc75_mehrere_zeitfenster_belegt` | REQ-03.2 |
| TC-76 | I-ZF | `test_tc76_alle_zeitfenster_belegt` | REQ-03.2, UC-03 3a |
| TC-77 | I-ZF | `test_tc77_belegung_gilt_nur_fuer_halle_und_tag` | REQ-03.2, Entwurf §5.1 |
| TC-78 | I-ZF | `test_tc78_ansicht_fuer_angemeldete` | REQ-03, UC-03 (Akteur Nutzer) |
| TC-79 | I-ZF | `test_tc79_unbekannte_halle` | UC-03 Vorbedingung |
| TC-80 | I-ZF | `test_tc80_ungueltiges_datum` | UC-03 Vorbedingung, R28-07, J5 |
| TC-81 | I-ZF | `test_tc81_ohne_datum_nur_auswahl` | UC-03 Schritt 1 |
| TC-82 | I-ZF | `test_tc82_anzeige_veraendert_keine_buchung` | UC-03 Nachbedingung |
| TC-83 | I-ZF | `test_tc83_link_aus_der_hallenuebersicht` | UC-03 Schritt 1 |
| TC-84 | I-ZF | `test_tc84_alternative_zeitfenster_ohne_codeaenderung` | NFR-06, QS-06, ADR-03 |
| TC-85 | I-ZF | `test_tc85_nfr01_anzeige_bei_1000_buchungen` | NFR-01, QS-01, ADR-02 |
| TC-86 | I-BR | `test_tc86_zweite_buchung_abgelehnt` | REQ-04.2, AK-04.2, UC-04 4a |
| TC-87 | I-BR | `test_tc87_gast_kann_nicht_buchen` | REQ-04.3, AK-04.3, UC-04 2a |
| TC-88 | I-BR | `test_tc88_buchen_ohne_csrf_token` | CSRF, Checkliste J1 |
| TC-89 | I-BR | `test_tc89_buchen_per_get_nicht_erlaubt` | Arbeitsauftrag #29 (kein GET) |
| TC-90 | I-BR | `test_tc90_formular_nutzer_id_wird_ignoriert` | REQ-04.3, Entwurf §2.1 |
| TC-91 | I-BR | `test_tc91_ungueltige_auswahl` | UC-04 Vorbedingung |
| TC-92 | I-BR | `test_tc92_belegung_gilt_nur_fuer_die_kombination` | REQ-04.2, ADR-02 |
| TC-93 | I-BR | `test_tc93_gleichzeitige_buchungen_ueber_http` | REQ-04.2, AK-04.4, NFR-04, UC-04 5a |
| TC-94 | I-BR | `test_tc94_wettlauf_nach_vorpruefung` | REQ-04.2, AK-04.4, NFR-04, ADR-02 |
| TC-95 | I-BR | `test_tc95_alternative_zeitfenster_buchen` | NFR-06, QS-06, ADR-03 |
| TC-96 | I-BR | `test_tc96_technischer_fehler_allgemeiner_hinweis` | Entwurf §2.1, §3 |
| TC-97 | I-BR | `test_tc97_buchen_button_nur_fuer_angemeldete_und_freie` | REQ-04.1, REQ-04.3, UC-04 Auslöser |
| TC-98 | I-BR | `test_tc98_datums_schnellauswahl` | NFR-02, QS-02, REQ-04.4, Entwurf §2.2, §7 |
| TC-99 | U-BS | `test_tc99_vergangener_tag_abgelehnt` | REQ-04.4, AK-04.5, UC-04 3a |
| TC-100 | U-BS | `test_tc100_heute_und_morgen_buchbar` | REQ-04.4, AK-04.6, AK-04.7 |
| TC-101 | U-BS | `test_tc101_standard_datumsgeber_europe_berlin` | REQ-04.4, Entwurf §2.2 |
| TC-102 | I-BR | `test_tc102_fehlende_zeitzonendaten_beim_start` | REQ-04.4, Entwurf §2.2 |
| TC-103 | I-BR | `test_tc103_vergangener_tag_oberflaeche_und_direkt` | REQ-04.4, AK-04.5, UC-04 3a |
| TC-104 | I-BR | `test_tc104_heute_und_morgen_buchbar` | REQ-04.4, AK-04.6, AK-04.7, UC-04 |
| TC-105 | U-BS | `test_tc105_fehlende_zeitzonendaten_verstaendlich` | REQ-04.4, Entwurf §2.2 |
| TC-106 | U-BV | `test_tc106_eigene_buchungen_anzeigen` | REQ-05.1, AK-05.1, UC-06 3a |
| TC-107 | U-BV | `test_tc107_fehlende_buchung_nicht_stornierbar` | REQ-05.3, UC-05 3b |
| TC-108 | U-BV | `test_tc108_technischer_fehler_wird_weitergegeben` | Entwurf §2.1, §4 |
| TC-109 | U-BV | `test_tc109_vergangene_eigene_buchung_ohne_frist_stornierbar` | REQ-05.2, Entwurf §4 |
| TC-110 | I-BV | `test_tc110_nur_eigene_buchungen_sichtbar` | REQ-05.1, AK-05.1, UC-06 |
| TC-111 | I-BV | `test_tc111_mehrere_eigene_buchungen_sortiert` | REQ-05.1, AK-05.1 |
| TC-112 | I-BV | `test_tc112_leere_buchungsuebersicht` | REQ-05.1, UC-06 3a |
| TC-113 | I-BV | `test_tc113_gast_wird_abgewiesen` | REQ-05.3, UC-05 2a, UC-06 2a |
| TC-114 | I-BV | `test_tc114_eigene_buchung_stornieren` | REQ-05.2, AK-05.2, UC-05 |
| TC-115 | I-BV | `test_tc115_nach_stornierung_wieder_buchbar` | REQ-05.2, AK-05.2, REQ-04.1 |
| TC-116 | I-BV | `test_tc116_fremde_buchung_nicht_stornierbar` | REQ-05.3, AK-05.3, UC-05 3a, UC-06 2b |
| TC-117 | I-BV | `test_tc117_fehlende_buchung_neutral_abgelehnt` | REQ-05.3, UC-05 3b |
| TC-118 | I-BV | `test_tc118_ungueltige_buchungs_id` | REQ-05.3, Entwurf §2.1 |
| TC-119 | I-BV | `test_tc119_stornieren_ohne_gueltiges_csrf_token` | CSRF, Entwurf §2.1 |
| TC-120 | I-BV | `test_tc120_stornieren_per_get_nicht_erlaubt` | REQ-05.3, UC-06 2b |
| TC-121 | I-BV | `test_tc121_technischer_fehler_allgemeiner_hinweis` | Entwurf §2.1, §4 |
| TC-122 | I-BV | `test_tc122_gleichzeitige_stornierungen` | REQ-05.2, Entwurf §4 |
| TC-123 | I-BV | `test_tc123_menuepunkt_nur_fuer_angemeldete` | REQ-05.1, UC-06 Auslöser |
| TC-124 | I-BV | `test_tc124_alternative_zeitfenster_in_uebersicht` | NFR-06, QS-06, ADR-03 |
| TC-125 | I-ZF | `test_tc125_zu_grosse_hallen_id` | UC-03 Vorbedingung, R30-03 |
| TC-126 | I-ZF | `test_tc126_groesste_zulaessige_hallen_id` | UC-03 Vorbedingung, R30-03 |
| TC-127 | I-BR | `test_tc127_zu_grosse_id_beim_buchen` | UC-04 Vorbedingung, R30-03 |
| TC-128 | I-BR | `test_tc128_groesste_zulaessige_id_beim_buchen` | UC-04 Vorbedingung, R30-03 |
| TC-129 | I-BV | `test_tc129_rueckfrage_vor_dem_stornieren` | REQ-05.2, UC-05, R30-09 |
| TC-130 | I-RH | `test_tc130_dreissig_reale_hallen` | #71, Entwurf §5.2 |
| TC-131 | I-RH | `test_tc131_eindeutige_halleneintraege` | #71, Entwurf §5.1 |
| TC-132 | I-RH | `test_tc132_vollstaendige_adressdaten` | #71, REQ-02.1 |
| TC-133 | I-RH | `test_tc133_gueltige_postleitzahlen` | #71 |
| TC-134 | I-RH | `test_tc134_ungueltige_postleitzahl_abgewiesen` | #71, Entwurf §5.1 |
| TC-135 | I-RH | `test_tc135_neue_datenbank_initialisiert` | #71 |
| TC-136 | I-RH | `test_tc136_bestehende_datenbank_aktualisiert` | #71 |
| TC-137 | I-RH | `test_tc137_wiederholte_initialisierung_ohne_duplikate` | #71, Entwurf §5.2 |
| TC-138 | I-RH | `test_tc138_buchungen_bleiben_erhalten` | #71 |
| TC-139 | I-RH | `test_tc139_stadtfilter_neue_staedte` | REQ-02.2, AK-02.2, #71 |
| TC-140 | I-RH | `test_tc140_uebersicht_mit_anschrift` | REQ-02.1, AK-02.1, #71 |
| TC-141 | I-RH | `test_tc141_zeitfenster_neuer_hallen` | REQ-03.1, ADR-03, #71 |
| TC-142 | I-RH | `test_tc142_reale_halle_buchen` | REQ-04.1, AK-04.1, #71 |
| TC-143 | I-RH | `test_tc143_reale_halle_stornieren` | REQ-05.1, REQ-05.2, AK-05.2, #71 |
| TC-144 | I-RH | `test_tc144_hinweis_studienprojekt` | #71 |
| TC-145 | I-RH | `test_tc145_nfr01_uebersicht_mit_allen_hallen` | NFR-01, QS-01, #71 |
| TC-146 | U-PL | `test_tc146_gueltige_postleitzahl` | REQ-02.4, AK-02.3 |
| TC-147 | U-PL | `test_tc147_leere_postleitzahl_ist_kein_filter` | REQ-02.4, AK-02.3 |
| TC-148 | U-PL | `test_tc148_ungueltige_postleitzahl` | REQ-02.4, AK-02.4 |
| TC-149 | U-PL | `test_tc149_plz_mit_mehreren_treffern` | REQ-02.3, AK-02.3 |
| TC-150 | U-PL | `test_tc150_plz_mit_einem_und_ohne_treffer` | REQ-02.3, AK-02.3, AK-02.5 |
| TC-151 | U-PL | `test_tc151_ungueltige_plz_fragt_repository_nicht_ab` | REQ-02.4, AK-02.4, ADR-01 |
| TC-152 | U-PL | `test_tc152_stadt_und_plz_gemeinsam` | REQ-02.3, AK-02.6 |
| TC-153 | U-PL | `test_tc153_ohne_plz_wie_bisher` | REQ-02.1, REQ-02.2, AK-02.3 |
| TC-154 | I-PL | `test_tc154_repository_exakte_postleitzahl` | REQ-02.3, AK-02.3 |
| TC-155 | I-PL | `test_tc155_repository_stadt_und_plz` | REQ-02.3, AK-02.6 |
| TC-156 | I-PL | `test_tc156_repository_fuehrende_null` | REQ-02.4, AK-02.3 |
| TC-157 | I-PL | `test_tc157_repository_parameterbindung` | Entwurf §2.1 |
| TC-158 | I-PL | `test_tc158_plz_suche_mehrere_treffer` | REQ-02.3, AK-02.3, AK-02.7 |
| TC-159 | I-PL | `test_tc159_plz_suche_ein_treffer` | REQ-02.3, AK-02.3 |
| TC-160 | I-PL | `test_tc160_gueltige_plz_ohne_treffer` | REQ-02.5, AK-02.5 |
| TC-161 | I-PL | `test_tc161_ungueltige_plz` | REQ-02.4, AK-02.4 |
| TC-162 | I-PL | `test_tc162_eingabe_wird_maskiert` | REQ-02.4, Entwurf §2.1 |
| TC-163 | I-PL | `test_tc163_fuehrende_null_in_der_uebersicht` | REQ-02.4, AK-02.3 |
| TC-164 | I-PL | `test_tc164_randleerzeichen` | REQ-02.4, AK-02.3 |
| TC-165 | I-PL | `test_tc165_leeres_feld_ohne_filter` | REQ-02.4, AK-02.3 |
| TC-166 | I-PL | `test_tc166_stadt_und_plz_mit_treffern` | REQ-02.3, AK-02.6 |
| TC-167 | I-PL | `test_tc167_stadt_und_plz_ohne_treffer` | REQ-02.3, REQ-02.5, AK-02.6 |
| TC-168 | I-PL | `test_tc168_stadtfilter_unveraendert` | REQ-02.2, AK-02.2 (Regression) |
| TC-169 | I-PL | `test_tc169_filter_zuruecksetzen` | REQ-02.3, AK-02.7 |
| TC-170 | I-PL | `test_tc170_buchen_und_stornieren_nach_suche` | REQ-03 bis REQ-05 (Regression) |
| TC-171 | I-PL | `test_tc171_nfr01_plz_suche` | NFR-01, QS-01 |
| TC-172 | I-WD | `test_tc172_stylesheet_eingebunden` | #75, Gestaltungskonzept §2 |
| TC-173 | I-WD | `test_tc173_grafiken_lokal_und_ohne_externe_ressourcen` | #75 (keine Fremdressourcen) |
| TC-174 | I-WD | `test_tc174_navigation_nach_anmeldestatus` | REQ-01, REQ-05, #75 |
| TC-175 | I-WD | `test_tc175_hallenkarten_vollstaendig` | REQ-02.1, #71, #75 |
| TC-176 | I-WD | `test_tc176_trefferzahl` | REQ-02, REQ-02.3, #75 |
| TC-177 | I-WD | `test_tc177_trefferzahl_fehlt_bei_ungueltiger_plz` | REQ-02.4, AK-02.4 |
| TC-178 | I-WD | `test_tc178_kennzahlen_aus_den_daten` | #75, NFR-06 |
| TC-179 | I-WD | `test_tc179_hinweis_auch_auf_fehlerseiten` | #71, #75 |
| TC-180 | I-WD | `test_tc180_deutsche_404_seite` | R30-13 |
| TC-181 | I-WD | `test_tc181_andere_fehlerarten_unveraendert` | REQ-03, #26, #30 |
| TC-182 | I-WD | `test_tc182_status_als_text_und_symbol` | REQ-03.2, REQ-04, #75 |
| TC-183 | I-WD | `test_tc183_du_ansprache_in_allen_texten` | R30-12 |
| TC-184 | I-WD | `test_tc184_formulare_behalten_sicherheitsmerkmale` | CLAUDE.md (CSRF, Session), NFR-03 |
| TC-185 | I-WD | `test_tc185_grundlagen_der_barrierearmut` | #75, Gestaltungskonzept §8 |
| TC-186 | I-DH | `test_tc186_neue_datenbank_nur_reale_hallen` | REQ-02.1, Entwurf §5.2 |
| TC-187 | I-DH | `test_tc187_bestehende_datenbank_ohne_buchungen` | Auftrag, Entwurf §5.2 |
| TC-188 | I-DH | `test_tc188_gebuchte_demo_halle_bleibt_verwaltbar` | REQ-05.1, REQ-05.2, Auftrag |
| TC-189 | I-DH | `test_tc189_wiederholte_initialisierung` | Entwurf §5.2 |
| TC-190 | I-DH | `test_tc190_nur_exakte_demo_hallen_entfernt` | Auftrag (kein Datenverlust) |
| TC-191 | I-DH | `test_tc191_demo_halle_nicht_buchbar` | REQ-04.1, Auftrag |
| TC-192 | I-DH | `test_tc192_uebersicht_mit_dreissig_hallen` | REQ-02.1 bis REQ-02.3, AK-02.7, NFR-06 |
| TC-193 | I-DH | `test_tc193_ablauf_mit_realer_halle` | REQ-01 bis REQ-05 |
| TC-194 | U-BS | `test_tc194_ehemalige_demo_halle_nicht_buchbar` | R75-09, REQ-04.1, NFR-05 |
| TC-195 | U-BS | `test_tc195_aehnliche_halle_bleibt_buchbar` | R75-09 (Grenzfälle) |
| TC-196 | U-HS | `test_tc196_ehemalige_demo_hallen_im_service` | R75-09, REQ-02.1, REQ-05.1 |
| TC-197 | U-HS | `test_tc197_kennzeichnung_ehemaliger_demo_hallen` | R75-09 |
| TC-198 | I-DH | `test_tc198_altbestand_nicht_in_uebersicht` | R75-09, REQ-02.1 bis REQ-02.3 |
| TC-199 | I-DH | `test_tc199_ehemalige_demo_halle_direkt_abgelehnt` | R75-09, REQ-04.1 |
| TC-200 | I-DH | `test_tc200_altbuchung_angezeigt_und_gekennzeichnet` | R75-09, R75-11, REQ-05.1, REQ-05.3 |
| TC-201 | I-DH | `test_tc201_altbuchung_stornieren` | R75-09, REQ-05.2 |
| TC-202 | I-DH | `test_tc202_reale_und_sonstige_hallen_buchbar` | R75-09, REQ-04.1 |
| TC-203 | I-DH | `test_tc203_einheitlicher_studienprojekthinweis` | R75-11 |
| TC-204 | U-AN | `test_tc204_dummy_hash_mit_aufwand_der_konten` | REQ-01.2, AK-01.2, Entscheidung 4 zu #26 |
| TC-205 | I-RP | `test_tc205_fehler_rollt_transaktion_zurueck` | Entwurf §3, ADR-02 (atomare Schreibvorgänge) |
| TC-206 | I-RP | `test_tc206_weitere_datenbankregeln` | Entwurf §5.1 (`schema.sql`) |
| TC-207 | I-AN | `test_tc207_session_cookie_attribute` | Entscheidung zu #26, Checkliste J2, AT-01 |
| TC-208 | I-AN | `test_tc208_keine_gastdaten_nach_anmeldung` | Entwurf §2.1, Checkliste J2 |
| TC-209 | I-RP | `test_tc209_zeitfenster_in_zeitlicher_reihenfolge` | Schnittstelle `ZeitfensterRepository.liste` („in zeitlicher Reihenfolge“), NFR-06, R35-05 |
| TC-210 | I-CS | `test_tc210_ohne_token_deutsche_fehlerseite` | R26-05, Checkliste J1, REQ-01, REQ-04, REQ-05 |
| TC-211 | I-CS | `test_tc211_ungueltiges_token_deutsche_fehlerseite` | R26-05, Checkliste J1, REQ-01, REQ-04, REQ-05 |
| TC-212 | I-CS | `test_tc212_gueltiges_token_unveraendert` | R26-05, REQ-01, REQ-04, REQ-05 (Regression) |
| TC-213 | I-CS | `test_tc213_plz_pruefung_unveraendert` | REQ-02.4, AK-02.4, R26-05 (Abgrenzung) |

---

**KI-Nutzung:** Erstellung und Überarbeitung der Matrix mit ChatGPT anhand des Gesamtplans, der dokumentierten Interviews und der vorhandenen Anforderungsartefakte. Die fachlichen NFR-Bezüge und die vorgesehenen Prüfungen wurden als nachvollziehbare Zuordnungsvorschläge ergänzt. Am 03.12.2026 ergänzte ChatGPT die Architekturspalte auf Grundlage von architektur.md und ADR-01 bis ADR-03. Die fachliche Prüfung und Freigabe wurden vom Projektverantwortlichen am 03.12.2026 bestätigt. ChatGPT unterstützte bei der Statusaktualisierung. ChatGPT ergänzte am 03.12.2026 die sechs Szenarioverweise; die Ergänzung ist noch fachlich zu prüfen. Am 03.12.2026 unterstützte ChatGPT die Zuordnung der elf Anforderungen zum Detailentwurf. Die fachliche Prüfung der neuen Zuordnungen erfolgt im Entwurfsreview (#24). Am 06.12.2026 trug Claude Code (Opus) die Code- und Testnachweise zu REQ-01 (#26) und REQ-02 (#27) ein, am 07.12.2026 zu REQ-03, NFR-01 und NFR-06 (#28); deren Prüfung durch den Projektverantwortlichen steht aus. Am 13.12.2026 führte Claude Code (Opus) für #40 die Abschlussprüfung durch: Abschnitt 7 mit skriptgestützter Prüfung der Testfall-IDs, Code-Bezeichner und Links, Anhang A automatisch erzeugt, veraltete Statusangaben korrigiert; eine menschliche Prüfung steht aus. Details: [KI-Nutzung](ki-nutzung.md).
