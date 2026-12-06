# Quellcode – HallenBuchung

In diesem Ordner entsteht der Python-Quellcode der Web-Anwendung HallenBuchung.

## Geplante Inhalte

- Flask-Web-Anwendung mit Ansichten und Routen
- Anwendungslogik für Hallensuche, Zeitfenster und Buchungen
- Datenbankzugriff auf SQLite
- HTML-Vorlagen und statische Dateien

Die genaue Struktur wird im Rahmen der Architektur und des Detailentwurfs festgelegt.

## Status

Stand 06.12.2026: Umgesetzt sind die Datenzugriffsschicht (`hallenbuchung/models.py`, `fehler.py`, `schema.sql`, `repositories/`, #25) und die Anmeldung (`hallenbuchung/__init__.py` mit `create_app()`, `services/`, `routes.py`, `templates/`, #26) sowie die Hallenübersicht mit Stadtfilter (`services/hallen_service.py`, Startseite in `routes.py` und `templates/start.html`, #27) und die Zeitfensteransicht mit Belegungsstatus (`HallenService`, Route `/hallen/<id>/zeitfenster`, `templates/zeitfenster.html`, #28). Buchungsfunktionen folgen. Die automatisierten Tests liegen im Ordner `tests/` im Hauptverzeichnis.
