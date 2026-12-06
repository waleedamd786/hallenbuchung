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

Der Ordner wurde im Rahmen der Projekteinrichtung (Issue #1) vorbereitet. Stand 06.12.2026: `integration/` enthält die Integrationstests der Datenzugriffsschicht (TC-20, TC-21, TC-23 bis TC-44) und der Anmeldung über den Flask-Testclient (TC-51 bis TC-57); `unit/` enthält die Unit-Tests des AnmeldungService mit Testattrappe (TC-45 bis TC-50). Ergebnisse stehen in [docs/testing/testfaelle.md](../docs/testing/testfaelle.md).
