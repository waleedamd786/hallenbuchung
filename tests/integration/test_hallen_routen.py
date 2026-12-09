"""Integrationstests der Hallenübersicht über den Flask-Testclient.

Jeder Test erzeugt die Anwendung mit ``create_app`` und einer eigenen
temporären SQLite-Datenbank (pytest ``tmp_path``) mit drei fiktiven
Testhallen: Nord und Süd in Flensburg, West in Heide. Die Fixture
legt sie nur in der Testdatenbank an (``fuege_testhallen_ein``); die
exakten Demo-Hallen erscheinen seit R75-09 nicht mehr in der
Übersicht. Die 30 realen Hallen aus #71 entfernt die
Fixture aus der Testdatenbank, damit diese Tests das
Verhalten von REQ-02 mit einem kleinen, festen Datenbestand prüfen
und nicht von den realen Startdaten abhängen. Die realen Hallen
prüft ``test_reale_hallen.py``. Die
Testorakel stammen aus REQ-02, AK-02.1/AK-02.2 (04-1), UC-02 und
UC-08 (Besucher ohne Anmeldung, Alternativszenario 3a) und den
Startdaten, nicht aus dem Verhalten des Codes.
Testfall-IDs und Ergebnisse: ``docs/testing/testfaelle.md``.

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-02.1, REQ-02.2; US-02; UC-02, UC-08; AK-02.1, AK-02.2;
Issue #27
Überarbeitet: 07.12.2026, Issue #28: Muster der Tabellenzeile an die
zusätzliche Spalte mit dem Zeitfenster-Link angepasst; Prüfungen
unverändert.
Überarbeitet: 07.12.2026, Issue #71: Testdatenbank auf die drei
Demo-Hallen beschränkt (siehe oben); Testorakel unverändert.
Überarbeitet: 07.12.2026, Issue #75: Muster auf die Hallenkarten der
gestalteten Übersicht umgestellt; Testorakel unverändert.
Überarbeitet: 09.12.2026, Issue #75: Demo-Hallen nicht mehr aus den
Startdaten; seit R75-09 statt der Demo-Hallen gleichartige
Testhallen über ``fuege_testhallen_ein`` (nur andere Namen);
Testorakel sonst unverändert.
KI-Unterstützung: Claude Code (Opus) bei Testentwurf und
Implementierung nach dem Arbeitsauftrag zu #27. Prüfung durch den
Projektverantwortlichen steht aus.
"""

import re
from http import HTTPStatus
from pathlib import Path

import pytest
from demo_hallen import fuege_testhallen_ein
from flask import Flask
from flask.testing import FlaskClient

from hallenbuchung import create_app
from hallenbuchung.repositories.datenbank import verbindung
from hallenbuchung.routes import SESSION_NUTZER_ID

TEST_SECRET_KEY = "nur-fuer-tests"

# IDs der fiktiven Testhallen (dieselben IDs wie die früheren
# Demo-Hallen aus Entwurf §5.2).
TESTHALLEN_IDS = (1, 2, 3)

# Erwartete Zeilen der Testhallen (Name, Stadt).
NORD = ("Testhalle Nord", "Flensburg")
SUED = ("Testhalle Süd", "Flensburg")
WEST = ("Testhalle West", "Heide")

# Die ersten beiden Zellen einer Hallenzeile; seit #28 folgt eine
# dritte Zelle mit dem Link zu den Zeitfenstern.
# Name und Stadt einer Hallenkarte der Übersicht (#75).
TABELLENZEILE = re.compile(
    r'<h3 class="hallenkarte-name">(.*?)</h3>\s*'
    r'<dl class="hallenkarte-daten">\s*<div><dt>Stadt</dt><dd>(.*?)</dd>'
)
GEWAEHLTE_OPTION = re.compile(r'<option value="([^"]*)" selected>')
HINWEIS_LEER = 'id="keine-hallen"'
LINK_ZURUECKSETZEN = 'id="filter-zuruecksetzen"'


@pytest.fixture
def app(tmp_path: Path) -> Flask:
    """Erzeuge die Anwendung mit den drei Testhallen als Bestand.

    Die realen Hallen aus #71 werden nach der Initialisierung aus der
    isolierten Testdatenbank entfernt (siehe Modulkommentar).
    """
    app = create_app(
        {
            "SECRET_KEY": TEST_SECRET_KEY,
            "DATENBANK": str(tmp_path / "hallenbuchung.db"),
        }
    )
    fuege_testhallen_ein(app.config["DATENBANK"])
    with verbindung(app.config["DATENBANK"]) as conn:
        conn.execute(
            "DELETE FROM halle WHERE id NOT IN (?, ?, ?)", TESTHALLEN_IDS
        )
    return app


@pytest.fixture
def client(app: Flask) -> FlaskClient:
    """Liefere einen Testclient mit eigener Cookie-Session."""
    return app.test_client()


def _seite(client: FlaskClient, pfad: str) -> str:
    """Rufe eine Seite ab, prüfe Status 200 und liefere das HTML."""
    antwort = client.get(pfad)
    assert antwort.status_code == HTTPStatus.OK
    return antwort.get_data(as_text=True)


def _hallen(html: str) -> list[tuple[str, str]]:
    """Lies die angezeigten Hallen als (Name, Stadt) aus den Karten."""
    return TABELLENZEILE.findall(html)


def test_tc62_uebersicht_fuer_gaeste(client: FlaskClient) -> None:
    """TC-62 (REQ-02.1, AK-02.1, UC-02): Gast ohne Anmeldung.

    Erwartet: 200 ohne Weiterleitung zur Anmeldung; alle drei Hallen
    mit Name und Stadt; beide Städte sind im Filter wählbar.
    """
    html = _seite(client, "/")

    assert _hallen(html) == [NORD, SUED, WEST]
    assert '<option value="Flensburg"' in html
    assert '<option value="Heide"' in html
    assert GEWAEHLTE_OPTION.findall(html) == []
    assert LINK_ZURUECKSETZEN not in html
    assert HINWEIS_LEER not in html


def test_tc63_uebersicht_fuer_angemeldete(client: FlaskClient) -> None:
    """TC-63 (REQ-02.1, UC-02 Akteur Nutzer): angemeldeter Nutzer.

    Erwartet: dieselbe Hallenliste; der Anmeldestatus bleibt sichtbar.
    """
    with client.session_transaction() as sitzung:
        sitzung[SESSION_NUTZER_ID] = 1

    html = _seite(client, "/")

    assert _hallen(html) == [NORD, SUED, WEST]
    assert "Angemeldet als demo1@example.test" in html


@pytest.mark.parametrize(
    ("stadt", "erwartet"),
    [("Flensburg", [NORD, SUED]), ("Heide", [WEST])],
    ids=["mehrere_treffer", "ein_treffer"],
)
def test_tc64_stadtfilter_mit_treffern(
    client: FlaskClient, stadt: str, erwartet: list[tuple[str, str]]
) -> None:
    """TC-64 (REQ-02.2, AK-02.2, UC-08): Filter per GET-Parameter.

    Erwartet: nur Hallen der gewählten Stadt; die Stadt bleibt im
    Auswahlfeld gewählt; ein Link setzt den Filter zurück.
    """
    html = _seite(client, f"/?stadt={stadt}")

    assert _hallen(html) == erwartet
    assert GEWAEHLTE_OPTION.findall(html) == [stadt]
    assert LINK_ZURUECKSETZEN in html


def test_tc65_stadtfilter_ohne_treffer(client: FlaskClient) -> None:
    """TC-65 (REQ-02.2, UC-08 Alternativszenario 3a): keine Halle.

    Erwartet: 200; keine Hallenzeile, verständlicher Hinweis auf das
    leere Ergebnis, der gewählte Filter wird genannt und kann
    zurückgesetzt werden.
    """
    html = _seite(client, "/?stadt=Kiel")

    assert _hallen(html) == []
    assert HINWEIS_LEER in html
    assert "Gefiltert nach Stadt: Kiel" in html
    assert LINK_ZURUECKSETZEN in html


@pytest.mark.parametrize(
    "pfad", ["/", "/?stadt=", "/?stadt=+++"], ids=["ohne", "leer", "leerz"]
)
def test_tc66_filter_zurueckgesetzt(client: FlaskClient, pfad: str) -> None:
    """TC-66 (UC-08, Entscheidung zu #27): Filter zurückgesetzt.

    Erwartet: ohne Parameter, mit leerem Parameter (Auswahl „Alle
    Städte“) oder nur Leerzeichen erscheinen alle Hallen.
    """
    html = _seite(client, pfad)

    assert _hallen(html) == [NORD, SUED, WEST]
    assert LINK_ZURUECKSETZEN not in html


def test_tc67_filterwert_wird_maskiert(client: FlaskClient) -> None:
    """TC-67 (Checkliste J5): HTML im Filterwert wird nicht ausgeführt.

    Erwartet: Der Wert erscheint nur maskiert, nie als HTML-Element.
    """
    html = _seite(client, "/?stadt=<script>x</script>")

    assert "<script>x</script>" not in html
    assert "&lt;script&gt;x&lt;/script&gt;" in html
    assert _hallen(html) == []
