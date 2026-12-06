"""Modul routes: HTTP-Routen für Hallenübersicht und Anmeldung.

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
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan (#26) und dem Arbeitsauftrag
(#27). Prüfung durch den Projektverantwortlichen steht aus.
"""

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
