"""Modul routes: HTTP-Routen für Hallen, Zeitfenster und Anmeldung.

Die Routen verarbeiten Formulare, Session und Weiterleitungen und
delegieren die fachliche Arbeit an AnmeldungService und HallenService.
Sie enthalten kein SQL (ADR-01). Den CSRF-Schutz aller POST-Anfragen
übernimmt ``CSRFProtect`` zentral (siehe ``create_app``).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01.1, REQ-01.2; UC-01; AK-01.1, AK-01.2; NFR-03;
ADR-01; Entwurf §2.1, §2.2; Issue #26
Überarbeitet: 06.12.2026, Issue #27: Hallenübersicht mit Stadtfilter
als Startseite (REQ-02.1, REQ-02.2; UC-02, UC-08; AK-02.1, AK-02.2);
Blueprint von "anmeldung" in "web" umbenannt, weil er nun mehr als
die Anmeldung umfasst.
Überarbeitet: 07.12.2026, Issue #28: Zeitfensteransicht mit
Belegungsstatus je Halle und Datum (REQ-03.1, REQ-03.2; UC-03;
AK-03.1, AK-03.2; NFR-01).
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan (#26) und den Arbeitsaufträgen
(#27, #28). Prüfung durch den Projektverantwortlichen steht aus.
"""

from datetime import date
from http import HTTPStatus

from flask import (
    Blueprint,
    current_app,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.wrappers import Response

from hallenbuchung.fehler import UngueltigeAuswahlError
from hallenbuchung.models import Halle
from hallenbuchung.services.anmeldung_service import AnmeldungService
from hallenbuchung.services.hallen_service import HallenService

bp = Blueprint("web", __name__)

# Schlüssel, unter denen create_app die Services in app.extensions
# ablegt. Sie stehen hier, weil das Paket dieses Modul importiert und
# ein Rückimport aus dem Paket zirkulär wäre.
ANMELDUNG_SERVICE = "anmeldung_service"
HALLEN_SERVICE = "hallen_service"

# Name des GET-Parameters für den Stadtfilter (UC-08). GET, weil der
# Filter nichts ändert und die gefilterte Ansicht verlinkbar bleibt.
PARAMETER_STADT = "stadt"

# GET-Parameter für den Tag der Zeitfensteransicht (UC-03). Erwartet
# wird das Format JJJJ-MM-TT, das Datumsfelder im Browser senden.
PARAMETER_DATUM = "datum"

MELDUNG_UNBEKANNTE_HALLE = "Diese Halle gibt es nicht."
MELDUNG_UNGUELTIGES_DATUM = (
    "Ungültiges Datum. Bitte ein Datum im Format JJJJ-MM-TT wählen."
)

# Session-Schlüssel der einzigen gespeicherten Identitätsangabe.
SESSION_NUTZER_ID = "nutzer_id"

# Eine Meldung für jeden Fehlschlag, damit nicht erkennbar ist, ob die
# E-Mail-Adresse existiert (AK-01.2, Entscheidung zu #26).
MELDUNG_UNGUELTIG = "E-Mail-Adresse oder Passwort ist nicht korrekt."


def _anmeldung_service() -> AnmeldungService:
    """Liefere den in ``create_app`` erzeugten AnmeldungService."""
    return current_app.extensions[ANMELDUNG_SERVICE]


def _hallen_service() -> HallenService:
    """Liefere den in ``create_app`` erzeugten HallenService."""
    return current_app.extensions[HALLEN_SERVICE]


def _staedte(hallen: list[Halle]) -> list[str]:
    """Liefere die Städte der Hallen alphabetisch und ohne Doppel."""
    return sorted({halle.stadt for halle in hallen})


def _datum_aus_text(text: str) -> date | None:
    """Wandle eine Datumsangabe JJJJ-MM-TT in ein Datum um.

    Args:
        text: Wert des GET-Parameters ``datum``.

    Returns:
        Das Datum oder ``None``, wenn der Text kein gültiger
        Kalendertag in genau diesem Format ist.
    """
    try:
        datum = date.fromisoformat(text)
    except ValueError:
        return None
    # fromisoformat akzeptiert seit Python 3.11 auch Formen wie
    # "20261210" oder "2026-W50-4". Zugelassen ist nur die
    # kanonische Schreibweise, die auch die Datenbank speichert.
    if datum.isoformat() != text:
        return None
    return datum


def _zeitfensterseite(
    status: HTTPStatus, **werte: object
) -> tuple[str, int]:
    """Rendere die Zeitfensterseite mit dem passenden HTTP-Status."""
    return render_template("zeitfenster.html", **werte), status


@bp.before_app_request
def lade_angemeldeten_nutzer() -> None:
    """Lade den Nutzer zur Session in ``g.nutzer``.

    ``g.nutzer`` ist ``None`` für Gäste. Verweist die Session auf ein
    nicht mehr vorhandenes Konto, wird sie vollständig geleert.
    """
    g.nutzer = None
    nutzer_id = session.get(SESSION_NUTZER_ID)
    if nutzer_id is None:
        return
    g.nutzer = _anmeldung_service().angemeldeter_nutzer(nutzer_id)
    if g.nutzer is None:
        session.clear()


@bp.get("/")
def start() -> str:
    """Zeige die Hallenübersicht mit Stadtfilter (UC-02, UC-08).

    Frei zugänglich für Gäste und angemeldete Nutzer. Der optionale
    GET-Parameter ``stadt`` grenzt die Liste auf eine Stadt ein.

    Returns:
        Die Startseite mit den angezeigten Hallen, den wählbaren
        Städten und dem aktiven Filter.
    """
    stadt = request.args.get(PARAMETER_STADT, "").strip()
    service = _hallen_service()
    # Die Auswahlliste entsteht aus allen Hallen, damit sie auch bei
    # aktivem Filter jede Stadt anbietet und keine Stadt fest im
    # Template steht.
    alle_hallen = service.hallen_anzeigen(None)
    hallen = service.hallen_anzeigen(stadt) if stadt else alle_hallen
    return render_template(
        "start.html",
        hallen=hallen,
        staedte=_staedte(alle_hallen),
        stadt=stadt,
    )


@bp.get("/hallen/<int:halle_id>/zeitfenster")
def zeitfenster(halle_id: int) -> tuple[str, int]:
    """Zeige die Zeitfenster einer Halle mit Belegungsstatus (UC-03).

    Frei zugänglich für Gäste und angemeldete Nutzer und rein
    lesend: Es wird keine Buchung angelegt oder verändert. Ohne
    Datum erscheint nur die Datumsauswahl.

    Args:
        halle_id: ID der gewählten Halle aus dem Pfad.

    Returns:
        Die Seite und den HTTP-Status: 200 bei gültiger Auswahl
        oder fehlendem Datum, 400 bei ungültigem Datum, 404 bei
        unbekannter Halle.
    """
    service = _hallen_service()
    try:
        halle = service.halle_anzeigen(halle_id)
    except UngueltigeAuswahlError:
        return _zeitfensterseite(
            HTTPStatus.NOT_FOUND, fehler=MELDUNG_UNBEKANNTE_HALLE
        )
    datum_text = request.args.get(PARAMETER_DATUM, "").strip()
    if not datum_text:
        return _zeitfensterseite(HTTPStatus.OK, halle=halle)
    datum = _datum_aus_text(datum_text)
    if datum is None:
        return _zeitfensterseite(
            HTTPStatus.BAD_REQUEST,
            halle=halle,
            fehler=MELDUNG_UNGUELTIGES_DATUM,
        )
    # Entwurf §2.1: Der Service liefert Zeitfenster und Status
    # getrennt, die Route kombiniert beides für die Darstellung.
    eintraege = [
        (fenster, service.ist_belegt(halle.id, datum, fenster.nummer))
        for fenster in service.zeitfenster_anzeigen(halle.id, datum)
    ]
    return _zeitfensterseite(
        HTTPStatus.OK, halle=halle, datum=datum, eintraege=eintraege
    )


@bp.get("/anmelden")
def anmeldeformular() -> str | Response:
    """Zeige das Anmeldeformular; Angemeldete gehen zur Startseite."""
    if g.nutzer is not None:
        return redirect(url_for("web.start"))
    return render_template("anmelden.html")


@bp.post("/anmelden")
def anmelden() -> str | Response:
    """Prüfe die Zugangsdaten und melde den Nutzer an.

    Nebenwirkung bei Erfolg: Die Session wird geleert und enthält
    danach als einzige Identitätsangabe die Nutzer-ID.

    Returns:
        Bei Erfolg eine Weiterleitung zur Startseite, sonst das
        Formular mit neutraler Fehlermeldung.
    """
    email = request.form.get("email", "")
    nutzer = _anmeldung_service().anmelden(
        email, request.form.get("passwort", "")
    )
    if nutzer is None:
        return render_template(
            "anmelden.html", fehler=MELDUNG_UNGUELTIG, email=email
        )
    # Vorherige Session-Inhalte des Gastes werden nicht übernommen.
    # Das Ziel ist fest die Startseite: Ein frei übergebener
    # "next"-Parameter würde offene Weiterleitungen ermöglichen.
    session.clear()
    session[SESSION_NUTZER_ID] = nutzer.id
    return redirect(url_for("web.start"))


@bp.post("/abmelden")
def abmelden() -> Response:
    """Melde den Nutzer ab, indem die gesamte Session geleert wird."""
    session.clear()
    return redirect(url_for("web.start"))
