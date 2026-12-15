# Quellcode – HallenBuchung

Dieser Ordner enthält den Python-Quellcode der Web-Anwendung HallenBuchung im Paket `hallenbuchung`.

## Inhalte

Die Struktur folgt der Schichtenarchitektur nach ADR-01 und dem [Detailentwurf](../docs/design/entwurf.md):

- `hallenbuchung/__init__.py`: App-Factory `create_app()` mit Konfiguration, CSRF-Schutz und Zusammenbau der Schichten
- `hallenbuchung/routes.py`, `templates/`, `static/`: Routen, HTML-Vorlagen, Stylesheet und Grafiken
- `hallenbuchung/services/`: Anwendungslogik für Anmeldung, Hallen, Zeitfenster und Buchungen
- `hallenbuchung/repositories/`: abstrakte Repository-Schnittstellen, SQLite-Repositorys und Datenbankinitialisierung
- `hallenbuchung/models.py`, `fehler.py`, `schema.sql`: Fachmodelle, fachliche Ausnahmen, Datenbankschema und Startdaten

## Status

Alle fünf funktionalen Must-Anforderungen REQ-01 bis REQ-05 sowie die Erweiterungen #71, #73 und #75 sind umgesetzt (Release v0.9). Der Anwendungscode ist seit `46d2ec4` unverändert. Die folgenden datierten Angaben geben den jeweiligen Zwischenstand wieder.

Stand 06.12.2026: Umgesetzt sind die Datenzugriffsschicht (`hallenbuchung/models.py`, `fehler.py`, `schema.sql`, `repositories/`, #25) und die Anmeldung (`hallenbuchung/__init__.py` mit `create_app()`, `services/`, `routes.py`, `templates/`, #26) sowie die Hallenübersicht mit Stadtfilter (`services/hallen_service.py`, Startseite in `routes.py` und `templates/start.html`, #27) und die Zeitfensteransicht mit Belegungsstatus (`HallenService`, Route `/hallen/<id>/zeitfenster`, `templates/zeitfenster.html`, #28). Stand 07.12.2026: Buchen ist umgesetzt (`services/buchung_service.py`, POST-Route `/hallen/<id>/zeitfenster/<nummer>/buchen` in `routes.py`, Buchen-Buttons und Datumslinks in `templates/zeitfenster.html`, Meldungen in `templates/base.html`, `templates/fehler.html`, #29). Vergangene Tage lehnt der BuchungService ab; Anwendungszeitzone, Datumsgeber und Zeitzonenprüfung liegen in `services/buchung_service.py`, die fachliche Ausnahme `VergangenerTagError` in `fehler.py` (REQ-04.4, #29). Eigene Buchungen und Stornieren sind umgesetzt (`BuchungService.eigene_buchungen` und `storniere`, Routen `/buchungen` und `/buchungen/<id>/stornieren` in `routes.py`, `templates/meine_buchungen.html`, Menüpunkt in `templates/base.html`, REQ-05, #30). Seit #71 haben Hallen Postleitzahl und Adresse (`models.py`, `schema.sql` mit 30 realen Hallen, Aktualisierung bestehender Datenbanken in `repositories/datenbank.py`, Anzeige in `templates/start.html`); `templates/base.html` zeigt den Hinweis auf das Studienprojekt. Seit #73 filtert die Hallenübersicht auch nach Postleitzahl (`pruefe_postleitzahl` und `hallen_anzeigen(stadt, plz)` in `services/hallen_service.py`, `UngueltigePostleitzahlError` in `fehler.py`, `liste(stadt, plz)` in `repositories/`, Suchfeld in `templates/start.html`). Die automatisierten Tests liegen im Ordner `tests/` im Hauptverzeichnis. Seit #75 gibt es ein einheitliches, responsives Erscheinungsbild: statische Dateien in `hallenbuchung/static/` (Stylesheet, Logo, SVG-Grafiken), Symbol-Makro `templates/_symbole.html` und deutsche 404-Seite `templates/nicht_gefunden.html` mit Fehlerhandler in `routes.py`.

---
**KI-Nutzung:** Die Statusabsätze dieser Datei hat Claude Code (Opus 5.5) bei #26 bis #30, #71, #73 und #75 fortgeschrieben; dieser Vermerk wurde am 14.12.2026 für #41 ergänzt. Die Herkunft der ursprünglichen Fassung (Issue #1) ist nicht einzeln dokumentiert. Überarbeitung mit Claude Code (Opus 5.5) am 14.12.2026 für #43 (D-05): Abschnitt „Inhalte“ und aktueller Status. Persönliche Prüfung durch den Projektverantwortlichen: ausstehend. Details: [KI-Protokoll](../docs/ki-nutzung.md).
