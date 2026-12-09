# Automatisierte Tests

Dieser Ordner enthält die automatisierten Tests der Web-Anwendung HallenBuchung.

## Geplante Tests

- Unit-Tests: Prüfung einzelner Funktionen und der Buchungslogik.
- Integrationstests: Prüfung des Zusammenspiels von Web-Anwendung und SQLite-Datenbank.
- Fehler- und Grenzfälle: Prüfung ungültiger Eingaben, Doppelbuchungen und unberechtigter Zugriffe.

## Testwerkzeuge

Für die automatisierten Tests ist pytest vorgesehen. Die Testabdeckung soll mit pytest-cov ermittelt werden.

## Dokumentation

Testfälle, Akzeptanztests und Testergebnisse werden in [docs/testing](../docs/testing/) dokumentiert. Die Zuordnung zu den Anforderungen erfolgt in der [Traceability-Matrix](../docs/traceability.md).

## Aktueller Stand

Der Ordner wurde im Rahmen der Projekteinrichtung (Issue #1) vorbereitet. Stand 06.12.2026: `integration/` enthält die Integrationstests der Datenzugriffsschicht (TC-20, TC-21, TC-23 bis TC-44), der Anmeldung (TC-51 bis TC-57), der Hallenübersicht (TC-62 bis TC-67) der Zeitfensteransicht einschließlich NFR-06 und Zeitmessung NFR-01 (TC-73 bis TC-85) und des Buchens einschließlich Gleichzeitigkeit NFR-04 und NFR-06 (TC-22, TC-86 bis TC-98) über den Flask-Testclient; `unit/` enthält die Unit-Tests des AnmeldungService (TC-45 bis TC-50), des HallenService (TC-58 bis TC-61, TC-68 bis TC-72) und des BuchungService (TC-01 bis TC-08) mit Testattrappen. Stand 07.12.2026: Zu REQ-04.4 kommen die Unit-Tests TC-99 bis TC-101 und TC-105 sowie die Integrationstests TC-102 bis TC-104 hinzu. Stand 07.12.2026 (#30): `unit/test_buchungsverwaltung_service.py` enthält TC-09, TC-10 und TC-106 bis TC-109 (eigene Buchungen und Stornieren im BuchungService mit Testattrappen), `integration/test_buchungsverwaltung_routen.py` TC-110 bis TC-124 (Übersicht, Stornieren, Schutz fremder Buchungen, gleichzeitige Stornierungen, NFR-06) und TC-129 (Rückfrage vor dem Stornieren). Zu große Pfad-IDs (R30-03) prüfen TC-125 und TC-126 in `integration/test_zeitfenster_routen.py` sowie TC-127 und TC-128 in `integration/test_buchung_routen.py`. Stand 07.12.2026 (#71): `integration/test_reale_hallen.py` enthält TC-130 bis TC-145 zu den realen Hallenstandorten (Startdaten, Aktualisierung bestehender Datenbanken, Übersicht, Stadtfilter, Zeitfenster, Buchen, Stornieren, Hinweis, NFR-01). Die Tests zu REQ-02 in `test_hallen_routen.py` und `test_sqlite_repository.py` (TC-29, TC-30) arbeiten auf einer Testdatenbank nur mit den drei Demo-Hallen. Stand 07.12.2026 (#73): `unit/test_plz_suche_service.py` enthält TC-146 bis TC-153 (Prüfung der Postleitzahl und Filter im HallenService mit Testattrappen), `integration/test_plz_suche_routen.py` TC-154 bis TC-171 (Repository mit echter SQLite-Datenbank, Übersicht, Kombination mit dem Stadtfilter, Zurücksetzen, Buchen und Stornieren nach der Suche, NFR-01); eine Halle mit führender Null legen die Tests nur synthetisch in der Testdatenbank an. Alle Buchungstests geben das Anwendungsdatum fest vor (10.12.2026 über den Parameter `heute` bzw. die Konfiguration `HEUTE`) und hängen nicht von der Systemuhr ab. Ergebnisse stehen in [docs/testing/testfaelle.md](../docs/testing/testfaelle.md). Seit #75 prüft `integration/test_webdesign.py` (TC-172 bis TC-185) Stylesheet, lokale Grafiken, Navigation, Hallenkarten, Trefferzahl, Kennzahlen, Hinweis, 404-Seite, Status als Text und Symbol, Du-Ansprache, Formularsicherheit und Grundlagen der Barrierearmut. Seit dem Entfernen der Demo-Hallen (#75) prüft `integration/test_demo_hallen_entfernt.py` (TC-186 bis TC-193) neue und bestehende Datenbanken; Tests, die Demo-Hallen brauchen, legen sie über `integration/demo_hallen.py` in ihrer isolierten Datenbank an. Seit den letzten Abschlusskorrekturen zu #75 (R75-09, R75-11) prüfen TC-194 bis TC-197 in `unit/` und TC-198 bis TC-203 in `integration/test_demo_hallen_entfernt.py` Altbuchungen ehemaliger Demo-Hallen und den einheitlichen Hinweis. Tests, die gewöhnliche buchbare Hallen ohne Anschrift brauchen, legen über `fuege_testhallen_ein` „Testhallen“ an; die exakten Demo-Hallen dienen nur noch als Altbestand. Insgesamt 354 Ausführungen.
