"""Modul routes: HTTP-Routen für Startseite, Anmeldung und Abmeldung.

Die Routen verarbeiten Formulare, Session und Weiterleitungen und
delegieren die fachliche Prüfung an den AnmeldungService. Sie
enthalten kein SQL (ADR-01). Den CSRF-Schutz aller POST-Anfragen
übernimmt ``CSRFProtect`` zentral (siehe ``create_app``).

Autor: waleedamd786 (Projektverantwortlicher)
Erstellt: 06.12.2026
Bezug: REQ-01.1, REQ-01.2; UC-01; AK-01.1, AK-01.2; NFR-03;
ADR-01; Entwurf §2.1, §2.2; Issue #26
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan. Prüfung durch den
Projektverantwortlichen steht aus.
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

from hallenbuchung.services.anmeldung_service import AnmeldungService

bp = Blueprint("anmeldung", __name__)

# Schlüssel, unter dem create_app den Service in app.extensions
# ablegt. Er steht hier, weil das Paket dieses Modul importiert und
# ein Rückimport aus dem Paket zirkulär wäre.
ANMELDUNG_SERVICE = "anmeldung_service"

# Session-Schlüssel der einzigen gespeicherten Identitätsangabe.
SESSION_NUTZER_ID = "nutzer_id"

# Eine Meldung für jeden Fehlschlag, damit nicht erkennbar ist, ob die
# E-Mail-Adresse existiert (AK-01.2, Entscheidung zu #26).
MELDUNG_UNGUELTIG = "E-Mail-Adresse oder Passwort ist nicht korrekt."


def _anmeldung_service() -> AnmeldungService:
    """Liefere den in ``create_app`` erzeugten AnmeldungService."""
    return current_app.extensions[ANMELDUNG_SERVICE]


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
    """Zeige die vorläufige Startseite bis zur Hallenübersicht (#27)."""
    return render_template("start.html")


@bp.get("/anmelden")
def anmeldeformular() -> str | Response:
    """Zeige das Anmeldeformular; Angemeldete gehen zur Startseite."""
    if g.nutzer is not None:
        return redirect(url_for("anmeldung.start"))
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
    return redirect(url_for("anmeldung.start"))


@bp.post("/abmelden")
def abmelden() -> Response:
    """Melde den Nutzer ab, indem die gesamte Session geleert wird."""
    session.clear()
    return redirect(url_for("anmeldung.start"))
