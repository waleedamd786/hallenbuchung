# Coding-Standard – HallenBuchung

- Python 3.12 oder neuer; Namenskonventionen nach PEP 8: Klassen `CamelCase`, Methoden, Funktionen und Variablen `snake_case`.
- Typannotationen für öffentliche Funktionen und Methoden; Docstrings für Module, Klassen und öffentliche Funktionen. Modul-Docstrings nennen die betroffenen REQ-/ADR-IDs und KI-Unterstützung. Kommentare erläutern Gründe statt offensichtlicher Anweisungen.
- Keine fest kodierte Zeitfensteranzahl in der Geschäftslogik. Konfiguration und Startdaten getrennt von fachlichen Regeln.
- Routen verwenden Services, Services verwenden abstrakte Repositorys; SQL und Transaktionsdetails bleiben im Datenzugriff. SQL-Parameter werden gebunden. Passwörter werden nur gehasht gespeichert, keine produktiven Geheimnisse im Repository.
- Qualitätssicherung: `ruff check .` und `pytest` gemäß vorhandener CI-Konfiguration; bei neuen Funktionen geeignete Tests im selben Pull Request. Testdatenbanken sind von der Anwendungsdatenbank getrennt. Abweichungen zwischen Entwurf und Code nachvollziehbar dokumentieren.

**KI-Nutzung:** ChatGPT unterstützte die Formulierung anhand des Gesamtplans. Fachliche Prüfung durch den Projektverantwortlichen.
