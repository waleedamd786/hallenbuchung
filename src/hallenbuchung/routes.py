"""Modul routes: HTTP-Routen für Hallen, Zeitfenster und Buchungen.

Die Routen verarbeiten Formulare, Session und Weiterleitungen und
delegieren die fachliche Arbeit an AnmeldungService, HallenService
und BuchungService.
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
Überarbeitet: 07.12.2026, Issue #29: Buchen per POST mit
Post/Redirect/Get, Datums-Schnellauswahl und allgemeine Fehlerseite
(REQ-04.1 bis REQ-04.3; UC-04, UC-07; AK-04.1 bis AK-04.4; NFR-02,
NFR-04).
Überarbeitet: 07.12.2026, Issue #29: Hinweis für vergangene Tage
(REQ-04.4; UC-04 3a; AK-04.5); Datumslinks aus dem Datumsgeber des
BuchungService statt aus ``date.today()``.
Überarbeitet: 07.12.2026, Issue #30: Übersicht „Meine Buchungen“ und
Stornieren per POST (REQ-05.1 bis REQ-05.3; UC-05, UC-06; AK-05.1
bis AK-05.3; Entwurf §4).
Überarbeitet: 07.12.2026, Issue #30 (Abschlusskorrekturen):
Obergrenze für jede ID im Pfad, behebt den vorbestehenden HTTP-500
der Routen aus #28/#29 (R30-03); Rückfrage vor dem Stornieren
(R30-09).
Überarbeitet: 07.12.2026, Issue #73: Postleitzahlsuche in der
Hallenübersicht, kombinierbar mit dem Stadtfilter (REQ-02.3 bis
REQ-02.5; UC-09; AK-02.3 bis AK-02.7; nachträgliche, vom
Projektverantwortlichen freigegebene Erweiterung).
Überarbeitet: 07.12.2026, Issue #75: Du-Ansprache in allen Hinweisen
(R30-12), deutsche Fehlerseite für 404 (R30-13) und Kennzahl der
realen Hallen für die gestaltete Startseite; Fachlogik unverändert.
Überarbeitet: 09.12.2026, Issue #75 (R75-09): „Meine Buchungen“
benennt Hallen über ``halle_einer_buchung``, damit Altbuchungen
ehemaliger Demo-Hallen sichtbar und stornierbar bleiben.
Überarbeitet: 14.12.2026, Issue #44 (R26-05): deutsche Fehlerseite
für abgelehnte CSRF-Prüfungen; Status 400 und CSRF-Schutz
unverändert.
KI-Unterstützung: Claude Code (Opus) bei der Implementierung nach dem
freigegebenen Implementierungsplan (#26) und den Arbeitsaufträgen
(#27 bis #30, #73, #75, #44). Prüfung durch den
Projektverantwortlichen steht aus.
"""

from datetime import date, timedelta
from http import HTTPStatus

from flask import (
    Blueprint,
    current_app,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_wtf.csrf import CSRFError
from werkzeug.wrappers import Response

from hallenbuchung.fehler import (
    BuchungNichtVerfuegbarError,
    UngueltigeAuswahlError,
    UngueltigePostleitzahlError,
    VergangenerTagError,
    ZeitfensterBelegtError,
)
from hallenbuchung.models import Buchung, Halle, Zeitfenster
from hallenbuchung.services.anmeldung_service import AnmeldungService
from hallenbuchung.services.buchung_service import BuchungService
from hallenbuchung.services.hallen_service import HallenService

bp = Blueprint("web", __name__)

# Schlüssel, unter denen create_app die Services in app.extensions
# ablegt. Sie stehen hier, weil das Paket dieses Modul importiert und
# ein Rückimport aus dem Paket zirkulär wäre.
ANMELDUNG_SERVICE = "anmeldung_service"
HALLEN_SERVICE = "hallen_service"
BUCHUNG_SERVICE = "buchung_service"

# Anzahl der Tage ab heute, die die Zeitfensterseite als direkte
# Datumslinks anbietet. Ein Link ist ein Klick; der Weg über das
# Datumsfeld bräuchte mindestens drei (öffnen, Tag, Anzeigen) und
# verfehlte NFR-02. Andere Tage bleiben über das Datumsfeld wählbar.
SCHNELLAUSWAHL_TAGE = 7

# Kategorien der Flash-Meldungen; die Vorlage leitet daraus die
# ARIA-Rolle ab (Erfolg als Status, Fehler als Alarm).
KATEGORIE_ERFOLG = "erfolg"
KATEGORIE_FEHLER = "fehler"

# Anrede durchgehend „du“ (R30-12, Entscheidung zu #75).
MELDUNG_GEBUCHT = "Das Zeitfenster wurde für dich gebucht."
MELDUNG_BELEGT = (
    "Das Zeitfenster ist bereits belegt. Bitte wähle ein anderes "
    "freies Zeitfenster."
)
MELDUNG_ANMELDUNG_ERFORDERLICH = "Zum Buchen bitte zuerst anmelden."
MELDUNG_UNGUELTIGE_AUSWAHL = (
    "Die gewählte Halle oder das Zeitfenster gibt es nicht."
)
# Wortlaut verbindlich festgelegt in AK-04.5 und UC-04 3a.
MELDUNG_VERGANGENER_TAG = "Vergangene Tage können nicht gebucht werden."

MELDUNG_STORNIERT = (
    "Die Buchung wurde storniert. Das Zeitfenster ist wieder frei."
)
# Ein Wortlaut für fehlende und fremde Buchungen, damit niemand
# erkennt, ob eine fremde Buchungs-ID existiert (REQ-05.3).
MELDUNG_NICHT_VERFUEGBAR = (
    "Diese Buchung kann nicht storniert werden, weil es sie nicht "
    "mehr gibt oder sie nicht zu deinem Konto gehört."
)
MELDUNG_ANMELDUNG_VERWALTUNG = (
    "Bitte zuerst anmelden, um deine Buchungen zu verwalten."
)

# Größter Wert, den SQLite als INTEGER speichern kann (64 Bit mit
# Vorzeichen). Größere IDs aus dem Pfad lehnt schon die Route mit 404
# ab; sqlite3 würde sonst einen OverflowError (HTTP 500) statt
# "nicht gefunden" melden (R30-02, R30-03). Der Konverter gilt für
# jede ID im Pfad: Halle, Zeitfenster-Nummer und Buchung.
GROESSTE_ID = 2**63 - 1
ID_IM_PFAD = f"int(max={GROESSTE_ID})"

# Rückfrage vor dem Stornieren (R30-09, Wortlaut vom
# Projektverantwortlichen vorgegeben). Sie schützt nur vor
# versehentlichen Klicks und ist keine Sicherheitsgrenze: Der Server
# prüft CSRF-Token und Eigentum unabhängig davon.
RUECKFRAGE_STORNIEREN = "Möchtest du diese Buchung wirklich stornieren?"

# Name des GET-Parameters für den Stadtfilter (UC-08). GET, weil der
# Filter nichts ändert und die gefilterte Ansicht verlinkbar bleibt.
PARAMETER_STADT = "stadt"

# GET-Parameter der Postleitzahlsuche (UC-09), aus demselben Grund wie
# der Stadtfilter per GET. Die Wortlaute sind in AK-02.4 und AK-02.5
# verbindlich festgelegt (seit #75 in Du-Ansprache, R30-12).
PARAMETER_PLZ = "plz"
MELDUNG_UNGUELTIGE_PLZ = (
    "Bitte gib eine gültige fünfstellige Postleitzahl ein."
)
MELDUNG_KEINE_TREFFER = "Für deine Suche wurden keine Sporthallen gefunden."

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


def _buchung_service() -> BuchungService:
    """Liefere den in ``create_app`` erzeugten BuchungService."""
    return current_app.extensions[BUCHUNG_SERVICE]


def _schnellauswahl() -> list[date]:
    """Liefere die Tage für die direkten Datumslinks ab heute.

    „Heute“ stammt vom Datumsgeber des BuchungService (Europe/Berlin),
    damit kein Link auf einen Tag zeigt, den die Buchungsregel als
    vergangen ablehnt (REQ-04.4, Entwurf §2.2).
    """
    heute = _buchung_service().heute()
    return [
        heute + timedelta(days=abstand)
        for abstand in range(SCHNELLAUSWAHL_TAGE)
    ]


def _zur_anmeldung(meldung: str) -> Response:
    """Leite Gäste mit einem Hinweis zum Anmeldeformular (303)."""
    flash(meldung, KATEGORIE_FEHLER)
    return redirect(
        url_for("web.anmeldeformular"), code=HTTPStatus.SEE_OTHER
    )


def _buchungszeilen(
    buchungen: list[Buchung],
) -> list[tuple[Buchung, Halle, Zeitfenster]]:
    """Ergänze jede Buchung um Halle und Zeitfenster für die Anzeige.

    Eine Buchung enthält nur IDs (Entwurf §2.1). Name, Stadt und
    Uhrzeiten liefert der HallenService; die Route kombiniert sie
    wie in der Zeitfensteransicht für die Darstellung.

    Args:
        buchungen: Eigene Buchungen aus dem BuchungService.

    Returns:
        Je Buchung ein Tupel (Buchung, Halle, Zeitfenster) in der
        Reihenfolge der Eingabe.
    """
    if not buchungen:
        return []
    service = _hallen_service()
    # Nicht hallen_anzeigen: Die Übersicht lässt ehemalige
    # Demo-Hallen weg, ihre Altbuchungen müssen aber sichtbar und
    # stornierbar bleiben (R75-09).
    hallen = {
        halle_id: service.halle_einer_buchung(halle_id)
        for halle_id in {buchung.halle_id for buchung in buchungen}
    }
    # Die Zeitfenster gelten für alle Hallen und Tage gleich (Tabelle
    # zeitfenster ohne Hallenbezug, ADR-03); deshalb genügt ein
    # Aufruf mit einer beliebigen eigenen Buchung.
    erste = buchungen[0]
    fenster = {
        eintrag.nummer: eintrag
        for eintrag in service.zeitfenster_anzeigen(
            erste.halle_id, erste.datum
        )
    }
    return [
        (buchung, hallen[buchung.halle_id],
         fenster[buchung.zeitfenster_nummer])
        for buchung in buchungen
    ]


def _staedte(hallen: list[Halle]) -> list[str]:
    """Liefere die Städte der Hallen alphabetisch und ohne Doppel."""
    return sorted({halle.stadt for halle in hallen})


def _anzahl_reale_hallen(hallen: list[Halle]) -> int:
    """Zähle die realen Hallen für die Kennzahl der Startseite.

    Real sind die Hallen mit Postleitzahl; die fiktiven Demo-Hallen
    haben keine Anschrift (#71). So entsteht die Zahl aus den Daten
    statt aus einem festen Wert im Template (#75).
    """
    return sum(1 for halle in hallen if halle.plz)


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


def _zur_zeitfensterseite(halle_id: int, datum: date | None) -> Response:
    """Leite nach einem Buchungsversuch zur Zeitfensteransicht.

    Der Status 303 sorgt dafür, dass der Browser die Seite mit GET
    lädt; ein Neuladen wiederholt so nie die Buchung (PRG-Muster).
    """
    ziel = url_for(
        "web.zeitfenster",
        halle_id=halle_id,
        datum=datum.isoformat() if datum else None,
    )
    return redirect(ziel, code=HTTPStatus.SEE_OTHER)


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
def start() -> tuple[str, int]:
    """Zeige die Hallenübersicht mit Stadt- und PLZ-Filter.

    Frei zugänglich für Gäste und angemeldete Nutzer (UC-02). Die
    optionalen GET-Parameter ``stadt`` (UC-08) und ``plz`` (UC-09)
    grenzen die Liste ein; sind beide gesetzt, gelten beide.

    Returns:
        Die Startseite mit den angezeigten Hallen, den wählbaren
        Städten und den aktiven Filtern, dazu Status 200. Bei einer
        ungültigen Postleitzahl Status 400 mit Hinweis und ohne
        Hallenliste (AK-02.4).
    """
    stadt = request.args.get(PARAMETER_STADT, "").strip()
    # Randleerzeichen entfernt die Route nur für die Anzeige im
    # Suchfeld; geprüft wird die Eingabe im HallenService.
    plz = request.args.get(PARAMETER_PLZ, "").strip()
    service = _hallen_service()
    # Die Auswahlliste entsteht aus allen Hallen, damit sie auch bei
    # aktivem Filter jede Stadt anbietet und keine Stadt fest im
    # Template steht.
    alle_hallen = service.hallen_anzeigen(None)
    werte = {
        "staedte": _staedte(alle_hallen),
        "anzahl_reale_hallen": _anzahl_reale_hallen(alle_hallen),
        "stadt": stadt,
        "plz": plz,
    }
    try:
        hallen = service.hallen_anzeigen(stadt, plz)
    except UngueltigePostleitzahlError:
        return render_template(
            "start.html",
            hallen=[],
            plz_fehler=MELDUNG_UNGUELTIGE_PLZ,
            **werte,
        ), HTTPStatus.BAD_REQUEST
    return render_template(
        "start.html",
        hallen=hallen,
        keine_treffer=MELDUNG_KEINE_TREFFER,
        **werte,
    ), HTTPStatus.OK


@bp.get(f"/hallen/<{ID_IM_PFAD}:halle_id>/zeitfenster")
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
        unbekannter Halle. IDs über ``GROESSTE_ID`` lehnt schon
        der Pfadkonverter mit 404 ab.
    """
    service = _hallen_service()
    try:
        halle = service.halle_anzeigen(halle_id)
    except UngueltigeAuswahlError:
        return _zeitfensterseite(
            HTTPStatus.NOT_FOUND, fehler=MELDUNG_UNBEKANNTE_HALLE
        )
    schnellauswahl = _schnellauswahl()
    datum_text = request.args.get(PARAMETER_DATUM, "").strip()
    if not datum_text:
        return _zeitfensterseite(
            HTTPStatus.OK, halle=halle, schnellauswahl=schnellauswahl
        )
    datum = _datum_aus_text(datum_text)
    if datum is None:
        return _zeitfensterseite(
            HTTPStatus.BAD_REQUEST,
            halle=halle,
            schnellauswahl=schnellauswahl,
            fehler=MELDUNG_UNGUELTIGES_DATUM,
        )
    # Entwurf §2.1: Der Service liefert Zeitfenster und Status
    # getrennt, die Route kombiniert beides für die Darstellung.
    eintraege = [
        (fenster, service.ist_belegt(halle.id, datum, fenster.nummer))
        for fenster in service.zeitfenster_anzeigen(halle.id, datum)
    ]
    return _zeitfensterseite(
        HTTPStatus.OK,
        halle=halle,
        schnellauswahl=schnellauswahl,
        datum=datum,
        eintraege=eintraege,
    )


@bp.post(
    f"/hallen/<{ID_IM_PFAD}:halle_id>/zeitfenster"
    f"/<{ID_IM_PFAD}:nummer>/buchen"
)
def buchen(halle_id: int, nummer: int) -> Response:
    """Buche ein Zeitfenster für den angemeldeten Nutzer (UC-04).

    Nur per POST mit gültigem CSRF-Token erreichbar. Die Nutzer-ID
    stammt ausschließlich aus der geprüften Session (``g.nutzer``);
    ein Formularfeld ``nutzer_id`` wird nie gelesen (REQ-04.3).
    Ob der Tag vergangen ist, entscheidet der BuchungService
    (REQ-04.4); die Route übersetzt nur dessen Fehler in den
    Hinweis. Nebenwirkung bei Erfolg: eine neue Buchung in der
    Datenbank.

    Args:
        halle_id: ID der Halle aus dem Pfad.
        nummer: Nummer des Zeitfensters aus dem Pfad.

    Returns:
        Eine Weiterleitung (303): für Gäste zur Anmeldung, sonst zur
        Zeitfensteransicht mit Bestätigung oder Hinweis und dem
        aktuellen Belegungsstatus. IDs über ``GROESSTE_ID`` lehnt
        schon der Pfadkonverter mit 404 ab.
    """
    if g.nutzer is None:
        # UC-04, 2a: ablehnen, keine Buchung; Anmeldung separat.
        return _zur_anmeldung(MELDUNG_ANMELDUNG_ERFORDERLICH)
    datum = _datum_aus_text(request.form.get(PARAMETER_DATUM, "").strip())
    if datum is None:
        flash(MELDUNG_UNGUELTIGES_DATUM, KATEGORIE_FEHLER)
        return _zur_zeitfensterseite(halle_id, None)
    try:
        _buchung_service().buche(g.nutzer.id, halle_id, datum, nummer)
    # VergangenerTagError ist eine UngueltigeAuswahlError und muss
    # deshalb zuerst stehen, sonst erschiene der allgemeine Hinweis.
    except VergangenerTagError:
        flash(MELDUNG_VERGANGENER_TAG, KATEGORIE_FEHLER)
    except UngueltigeAuswahlError:
        flash(MELDUNG_UNGUELTIGE_AUSWAHL, KATEGORIE_FEHLER)
    except ZeitfensterBelegtError:
        flash(MELDUNG_BELEGT, KATEGORIE_FEHLER)
    else:
        flash(MELDUNG_GEBUCHT, KATEGORIE_ERFOLG)
    return _zur_zeitfensterseite(halle_id, datum)


@bp.get("/buchungen")
def meine_buchungen() -> str | Response:
    """Zeige die eigenen Buchungen des angemeldeten Nutzers (UC-06).

    Die Nutzer-ID stammt ausschließlich aus der geprüften Session;
    es gibt keinen Parameter, über den fremde Buchungen abgefragt
    werden könnten (REQ-05.3).

    Returns:
        Die Übersicht mit Halle, Datum und Zeitfenster je Buchung
        oder einem Hinweis bei leerer Liste; für Gäste eine
        Weiterleitung (303) zur Anmeldung (UC-06 2a).
    """
    if g.nutzer is None:
        return _zur_anmeldung(MELDUNG_ANMELDUNG_VERWALTUNG)
    buchungen = _buchung_service().eigene_buchungen(g.nutzer.id)
    return render_template(
        "meine_buchungen.html",
        zeilen=_buchungszeilen(buchungen),
        rueckfrage=RUECKFRAGE_STORNIEREN,
    )


@bp.post(f"/buchungen/<{ID_IM_PFAD}:buchung_id>/stornieren")
def stornieren(buchung_id: int) -> Response:
    """Storniere eine eigene Buchung des angemeldeten Nutzers (UC-05).

    Nur per POST mit gültigem CSRF-Token erreichbar. Ob die Buchung
    dem Nutzer gehört, prüft das Repository beim Löschen; die
    Nutzer-ID stammt nur aus der Session, ein Formularfeld
    ``nutzer_id`` wird nie gelesen (REQ-05.3). Nebenwirkung bei
    Erfolg: Die Buchung ist gelöscht, das Zeitfenster wieder frei.

    Args:
        buchung_id: ID der Buchung aus dem Pfad.

    Returns:
        Eine Weiterleitung (303): für Gäste zur Anmeldung (UC-05
        2a), sonst zur Übersicht mit Bestätigung oder dem
        neutralen Hinweis für fehlende und fremde Buchungen.
    """
    if g.nutzer is None:
        return _zur_anmeldung(MELDUNG_ANMELDUNG_VERWALTUNG)
    try:
        _buchung_service().storniere(buchung_id, g.nutzer.id)
    except BuchungNichtVerfuegbarError:
        flash(MELDUNG_NICHT_VERFUEGBAR, KATEGORIE_FEHLER)
    else:
        flash(MELDUNG_STORNIERT, KATEGORIE_ERFOLG)
    # PRG-Muster: Neuladen der Übersicht wiederholt nichts.
    return redirect(
        url_for("web.meine_buchungen"), code=HTTPStatus.SEE_OTHER
    )


@bp.app_errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def interner_fehler(_fehler: Exception) -> tuple[str, int]:
    """Zeige bei technischen Fehlern nur einen allgemeinen Hinweis.

    Technische Datenbankfehler werden nicht als Belegung gemeldet
    und ihre Details nicht an den Browser gegeben (Entwurf §2.1,
    §3). Die Ausnahme protokolliert Flask selbst.
    """
    return (
        render_template("fehler.html"),
        HTTPStatus.INTERNAL_SERVER_ERROR,
    )


@bp.app_errorhandler(HTTPStatus.NOT_FOUND)
def nicht_gefunden(_fehler: Exception) -> tuple[str, int]:
    """Zeige für unbekannte Adressen eine deutsche Fehlerseite (R30-13).

    Gilt für Adressen ohne Route und für IDs, die der Pfadkonverter
    ablehnt. Die Zeitfensteransicht einer unbekannten Halle liefert
    ihre 404-Antwort selbst und bleibt davon unberührt. Der Status
    bleibt 404; technische Details werden nicht ausgegeben.
    """
    return (
        render_template("nicht_gefunden.html"),
        HTTPStatus.NOT_FOUND,
    )


@bp.app_errorhandler(CSRFError)
def anfrage_abgelehnt(_fehler: CSRFError) -> tuple[str, int]:
    """Zeige bei abgelehnter CSRF-Prüfung eine deutsche Seite (R26-05).

    ``CSRFProtect`` hat die Anfrage zu diesem Zeitpunkt bereits vor
    jeder Route abgelehnt; dieser Handler ändert nur die Darstellung.
    Der Status bleibt 400, der Grund aus ``_fehler`` wird bewusst
    nicht ausgegeben. Andere 400-Antworten, etwa der PLZ-Prüfung,
    sind keine ``CSRFError`` und bleiben unberührt.

    Returns:
        Die gerenderte Fehlerseite und ``HTTPStatus.BAD_REQUEST``.
    """
    # CSRFProtect prüft vor lade_angemeldeten_nutzer; ohne diesen
    # Aufruf zeigte die Seite angemeldeten Nutzern die Gastnavigation.
    lade_angemeldeten_nutzer()
    return (
        render_template("anfrage_abgelehnt.html"),
        HTTPStatus.BAD_REQUEST,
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
