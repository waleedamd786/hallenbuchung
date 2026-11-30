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

Der Ordner wurde im Rahmen der Projekteinrichtung (Issue #1) vorbereitet. Die automatisierten Tests werden im weiteren Projektverlauf erstellt und ausgeführt. Es liegen hier noch keine Testergebnisse vor.
