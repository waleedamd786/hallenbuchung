"""Modul hallenbuchung: Paket und Flask-App-Factory.

``create_app`` liest die Konfiguration, initialisiert die Datenbank,
aktiviert den CSRF-Schutz und baut die konkreten SQLite-Repositorys
und Services zusammen. Nur hier werden konkrete Klassen gewählt;
Services sehen ausschließlich abstrakte Repositorys (ADR-01,
Entwurf §2.2 und §6, Dependency Inversion).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01; NFR-03; ADR-01; Entwurf §2.2; Befund S-17; Issue #26
Überarbeitet: 06.12.2026, Issue #27: HallenService mit
SqliteHalleRepository zusammengebaut (REQ-02; UC-02, UC-08).
Überarbeitet: 07.12.2026, Issue #28: HallenService erhält zusätzlich
Zeitfenster- und Buchungs-Repository (REQ-03; UC-03; ADR-03).
Überarbeitet: 07.12.2026, Issue #29: BuchungService ergänzt; beide
Services teilen sich dieselben Repository-Instanzen (REQ-04; UC-04).
Überarbeitet: 07.12.2026, Issue #29: Zeitzonendaten beim Start prüfen
und Datumsgeber ``HEUTE`` an den BuchungService übergeben (REQ-04.4).
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan (#26) und den Arbeitsaufträgen
(#27, #28, #29). Prüfung durch den Projektverantwortlichen steht aus.
"""

import os
from collections.abc import Mapping
from typing import Any

from flask import Flask
from flask_wtf.csrf import CSRFProtect

from hallenbuchung.repositories.datenbank import initialisiere_datenbank
from hallenbuchung.repositories.sqlite_repository import (
    SqliteBuchungRepository,
    SqliteHalleRepository,
    SqliteNutzerRepository,
    SqliteZeitfensterRepository,
)
from hallenbuchung.routes import (
    ANMELDUNG_SERVICE,
    BUCHUNG_SERVICE,
    HALLEN_SERVICE,
)
from hallenbuchung.routes import bp as routen
from hallenbuchung.services.anmeldung_service import AnmeldungService
from hallenbuchung.services.buchung_service import (
    BuchungService,
    anwendungszeitzone,
    heute_in_anwendungszeitzone,
)
from hallenbuchung.services.hallen_service import HallenService

# Namen der Umgebungsvariablen für die lokale Konfiguration.
UMGEBUNG_SECRET_KEY = "HALLENBUCHUNG_SECRET_KEY"
UMGEBUNG_DATENBANK = "HALLENBUCHUNG_DATENBANK"

DATENBANK_DATEINAME = "hallenbuchung.db"


def create_app(test_config: Mapping[str, Any] | None = None) -> Flask:
    """Erzeuge und konfiguriere die Flask-Anwendung.

    Args:
        test_config: Optionale Konfiguration, die Werte aus der
            Umgebung überschreibt, z. B. ``SECRET_KEY`` und
            ``DATENBANK`` in Tests. ``HEUTE`` ersetzt den
            Datumsgeber (Funktion ohne Parameter, die ein ``date``
            liefert), damit Tests ein festes Datum vorgeben.

    Returns:
        Die konfigurierte Anwendung.

    Raises:
        RuntimeError: Wenn kein ``SECRET_KEY`` gesetzt ist oder die
            Zeitzonendaten für Europe/Berlin fehlen. Dann wird
            weder ein Verzeichnis noch eine Datenbank angelegt.
        sqlite3.Error: Wenn die Datenbank nicht initialisiert
            werden kann.
    """
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get(UMGEBUNG_SECRET_KEY),
        DATENBANK=os.environ.get(
            UMGEBUNG_DATENBANK,
            os.path.join(app.instance_path, DATENBANK_DATEINAME),
        ),
        # Das Session-Cookie wird bei Anfragen von fremden Seiten
        # nicht mitgesendet; ergänzt den CSRF-Schutz.
        SESSION_COOKIE_SAMESITE="Lax",
        HEUTE=heute_in_anwendungszeitzone,
    )
    if test_config is not None:
        app.config.from_mapping(test_config)

    # Der Schlüssel wird vor jedem Seiteneffekt geprüft: Ohne ihn
    # wären Session und CSRF-Token nicht sicher signiert. Ein fest
    # eingetragener oder bei jedem Start zufälliger Ersatzschlüssel
    # ist bewusst nicht vorgesehen (Entscheidung zu #26).
    if not app.config["SECRET_KEY"]:
        raise RuntimeError(
            "Kein SECRET_KEY gesetzt. Bitte die Umgebungsvariable "
            f"{UMGEBUNG_SECRET_KEY} setzen."
        )
    # Fehlende Zeitzonendaten sollen beim Start auffallen, nicht
    # erst beim ersten Seitenaufruf mit Datumsbezug (REQ-04.4).
    anwendungszeitzone()

    initialisiere_datenbank(app.config["DATENBANK"])
    CSRFProtect(app)

    datenbank = app.config["DATENBANK"]
    app.extensions[ANMELDUNG_SERVICE] = AnmeldungService(
        SqliteNutzerRepository(datenbank)
    )
    # Die Repositorys halten nur den Datenbankpfad und öffnen je
    # Aufruf eine eigene Verbindung; deshalb können beide Services
    # dieselben Instanzen nutzen.
    halle_repository = SqliteHalleRepository(datenbank)
    zeitfenster_repository = SqliteZeitfensterRepository(datenbank)
    buchung_repository = SqliteBuchungRepository(datenbank)
    app.extensions[HALLEN_SERVICE] = HallenService(
        halle_repository, zeitfenster_repository, buchung_repository
    )
    app.extensions[BUCHUNG_SERVICE] = BuchungService(
        halle_repository,
        zeitfenster_repository,
        buchung_repository,
        app.config["HEUTE"],
    )
    app.register_blueprint(routen)
    return app
