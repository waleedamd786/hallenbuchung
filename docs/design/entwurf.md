# Detailentwurf – HallenBuchung (v0.3)

**Status:** Entwurf zur fachlichen Prüfung, 03.12.2026. Grundlage: Anforderungen v0.1 und Architektur v0.2 einschließlich QS-01 bis QS-06. Die Modelle beschreiben die geplante Implementierung; sie sind kein Nachweis bereits lauffähiger Software.

## 1. Grundlagen und Abgrenzung

- [Funktionale Anforderungen](../requirements/04-1-epics-user-stories.md): REQ-01 bis REQ-05 (Must).
- [Use Cases](../requirements/04-2-use-cases.md): UC-01 bis UC-09.
- [Nichtfunktionale Anforderungen](../requirements/05-nfr.md) und [Qualitätsszenarien](../architecture/qualitaetsszenarien.md).
- [Softwarearchitektur](../architecture/architektur.md), [ADR-01](../architecture/adr/ADR-01-schichten.md), [ADR-02](../architecture/adr/ADR-02-sqlite.md), [ADR-03](../architecture/adr/ADR-03-zeitfenster.md).

**Änderungsvermerk 13.12.2026 (#40, R40-10):** Die Bezugsangaben in Abschnitt 1, 2 und 5 lauteten bisher „UC-01 bis UC-08“. UC-09 „Nach Postleitzahl suchen“ (#73) ist im Entwurf seit dem 07.12.2026 inhaltlich enthalten:
- Abschnitt 2: `HallenService.hallen_anzeigen(stadt, plz)`, `HalleRepository.liste(stadt, plz)`, `Halle.plz`;
- Abschnitt 2.1: Postleitzahlsuche;
- Abschnitt 5: Spalte `halle.plz`;
- Abschnitt 8: REQ-02 / UC-09.

Nur die Bezugsangaben wurden deshalb auf „UC-01 bis UC-09“ ergänzt, wie in [architektur.md](../architecture/architektur.md), Abschnitt 4 (R40-04). Entwurfsinhalte, Diagramme und Datenmodell sind unverändert. Die Ergänzung erfolgte mit Claude Code (Opus); die Prüfung durch den Projektverantwortlichen steht aus.

Der geschichtete Monolith verwendet Python, Flask, Jinja und SQLite. Es gibt weiterhin fünf Zeitfenster à 60 Minuten von 17 bis 22 Uhr. Registrierung, Hallenverwaltung, Zahlung, E-Mail und Kartenansicht bleiben außerhalb des MVP. Eine andere Zeitfenstereinteilung wird nur als separater Änderbarkeitsnachweis betrachtet, sofern keine fachliche Änderung beschlossen wird.

**REQ-04.4 (Ergänzung 07.12.2026):** Vergangene Kalendertage dürfen nicht gebucht werden; heute und zukünftige Tage bleiben buchbar. Maßgeblich ist allein das Kalenderdatum in der Anwendungszeitzone `Europe/Berlin`; bereits vergangene Uhrzeiten am heutigen Tag sind kein Ablehnungsgrund. Die Prüfung erfolgt serverseitig und gilt auch für direkte HTTP-Anfragen. Die Regel beruht auf einer Entscheidung des Projektverantwortlichen, nicht auf einem Interview. Entwurf: §2 (Datumsgeber), §2.1, §2.2, §3 und §7.

## 2. Klassendiagramm – zentrale Klassen

**Bezug:** REQ-01 bis REQ-05, UC-01 bis UC-09; insbesondere ADR-01 und NFR-05. Die Fachklassen sind als unveränderliche Python-Datenklassen (`dataclass(frozen=True)`) vorgesehen. Attribute sind mit Sichtbarkeit und Typ angegeben; `+` bedeutet öffentlich, `-` privat (in Python durch einen führenden Unterstrich gekennzeichnet). Fachliche Beziehungen sind als Assoziationen dargestellt, SQL-Fremdschlüssel stehen im ER-Diagramm.

```mermaid
classDiagram
    direction TB
    class Nutzer {
        +id : int
        +email : str
        +passwort_hash : str
    }
    class Halle {
        +id : int
        +name : str
        +stadt : str
        +plz : Optional~str~
        +adresse : Optional~str~
    }
    class Zeitfenster {
        +nummer : int
        +beginn : time
        +ende : time
    }
    class Buchung {
        +id : Optional~int~
        +datum : date
    }
    class AnmeldungService {
        -_nutzer_repository : NutzerRepository
        +anmelden(email: str, passwort: str) Optional~Nutzer~
        +angemeldeter_nutzer(nutzer_id: int) Optional~Nutzer~
    }
    class HallenService {
        -_halle_repository : HalleRepository
        -_zeitfenster_repository : ZeitfensterRepository
        -_buchung_repository : BuchungRepository
        +hallen_anzeigen(stadt: Optional~str~, plz: Optional~str~ = None) list~Halle~
        +halle_anzeigen(halle_id: int) Halle
        +zeitfenster_anzeigen(halle_id: int, datum: date) list~Zeitfenster~
        +ist_belegt(halle_id: int, datum: date, nummer: int) bool
    }
    class BuchungService {
        -_halle_repository : HalleRepository
        -_zeitfenster_repository : ZeitfensterRepository
        -_repository : BuchungRepository
        -_heute : Datumsgeber
        +heute() date
        +buche(nutzer_id: int, halle_id: int, datum: date, nummer: int) Buchung
        +eigene_buchungen(nutzer_id: int) list~Buchung~
        +storniere(buchung_id: int, nutzer_id: int) None
    }
    class NutzerRepository {
        <<abstract>>
        +finde_nach_email(email: str) Optional~Nutzer~
        +finde(nutzer_id: int) Optional~Nutzer~
    }
    class HalleRepository {
        <<abstract>>
        +liste(stadt: Optional~str~ = None, plz: Optional~str~ = None) list~Halle~
        +finde(halle_id: int) Optional~Halle~
    }
    class ZeitfensterRepository {
        <<abstract>>
        +liste() list~Zeitfenster~
        +finde(nummer: int) Optional~Zeitfenster~
    }
    class BuchungRepository {
        <<abstract>>
        +ist_belegt(halle_id: int, datum: date, nummer: int) bool
        +speichere(buchung: Buchung) Buchung
        +liste_fuer_nutzer(nutzer_id: int) list~Buchung~
        +loesche_eigene(buchung_id: int, nutzer_id: int) bool
    }
    class SqliteNutzerRepository {
        -_db_pfad : str
    }
    class SqliteHalleRepository {
        -_db_pfad : str
    }
    class SqliteZeitfensterRepository {
        -_db_pfad : str
    }
    class SqliteBuchungRepository {
        -_db_pfad : str
    }
    Nutzer "1" -- "0..*" Buchung : nutzer
    Halle "1" -- "0..*" Buchung : halle
    Zeitfenster "1" -- "0..*" Buchung : zeitfenster
    AnmeldungService --> NutzerRepository
    HallenService --> HalleRepository
    HallenService --> ZeitfensterRepository
    HallenService --> BuchungRepository
    BuchungService --> HalleRepository
    BuchungService --> ZeitfensterRepository
    BuchungService --> BuchungRepository
    SqliteNutzerRepository --|> NutzerRepository
    SqliteHalleRepository --|> HalleRepository
    SqliteZeitfensterRepository --|> ZeitfensterRepository
    SqliteBuchungRepository --|> BuchungRepository
    note for BuchungService "Datumsgeber liefert das Kalenderdatum in Europe/Berlin, in Tests ersetzbar"
```

### 2.1 Fachobjekte und Schnittstellen

- `Buchung` enthält die Beziehungen `nutzer`, `halle` und `zeitfenster` zu den jeweiligen Fachobjekten bzw. deren eindeutiger Identität. Im Python-Entwurf wird für `nutzer` die verifizierte Identität `nutzer_id` übergeben; ein vollständiges Nutzerobjekt einschließlich Passwort-Hash ist für die Buchungsverarbeitung nicht nötig. Für die Persistenz werden die IDs der Beziehungen verwendet. Eine neue Buchung hat zunächst `id=None`; nach dem Einfügen liefert `speichere` ein neues unveränderliches Objekt mit vergebener ID. Die Beziehungen werden in der unveränderlichen Python-Datenklasse `Buchung` durch die fachlichen Identitäten `nutzer_id: int`, `halle_id: int` und `zeitfenster_nummer: int` repräsentiert. Die UML-Assoziationen zeigen dieselben Beziehungen; im ER-Diagramm stehen die zugehörigen Fremdschlüssel.
- `Optional[T]` bezeichnet einen Wert vom Typ T oder `None`. Die Repository-Klassen sind abstrakte Basisklassen (`ABC`, `abstractmethod`); die SQLite-Klassen implementieren deren Operationen. Die öffentliche Methodensignatur bleibt in der Implementierung gleich.
- **Postleitzahlsuche (REQ-02.3 bis REQ-02.5, #73):** `HallenService.hallen_anzeigen(stadt, plz=None)` prüft die Postleitzahl mit der Modulfunktion `pruefe_postleitzahl` in `services/hallen_service.py`. Sie entfernt Randleerzeichen und nimmt nur genau fünf ASCII-Ziffern an (regulärer Ausdruck `[0-9]{5}` mit `fullmatch`). Ein leerer Wert bedeutet „kein Filter“; jede andere Eingabe löst `UngueltigePostleitzahlError` aus, bevor ein Repository abgefragt wird. `HalleRepository.liste(stadt=None, plz=None)` verknüpft beide Filter mit UND und vergleicht exakt; Hallen ohne Postleitzahl passen nie zu einem Postleitzahlfilter. Die Postleitzahl bleibt auf allen Schichten eine Zeichenkette. Die Route übersetzt die Ausnahme in den Hinweis aus AK-02.4 mit Status 400 und ohne Hallenliste.
- `HallenService.zeitfenster_anzeigen` liest die hinterlegten Zeitfenster; `ist_belegt` ermittelt den Status je Halle, Datum und Nummer. Die Route kombiniert beides für die Darstellung. Eine bloße Anzeige begründet noch kein exklusives Buchungsrecht.
- `AnmeldungService.anmelden` sucht ein vorhandenes Konto und vergleicht den Hash mit `check_password_hash`. Bei Erfolg speichert die Route ausschließlich die Nutzer-ID in der geprüften Flask-Session; bei Misserfolg bleibt die Person Gast. Der Hash wird nicht an die HTML-Oberfläche übergeben.
- `BuchungService.buche` erhält die Nutzer-ID ausschließlich aus einer gültigen Session (nie aus einer frei übermittelten Formular-Nutzer-ID), prüft Halle, Zeitfenster und Datum und delegiert die Persistenz an `BuchungRepository`. Die Route prüft die Anmeldung vor dem Service-Aufruf.
- **Datumsprüfung in `buche` (REQ-04.4):** Als erste fachliche Prüfung bezieht der Service das aktuelle Kalenderdatum über seinen Datumsgeber (`self._heute()`, Kalenderdatum in `Europe/Berlin`). Liegt das Buchungsdatum davor, lehnt er die Buchung mit `VergangenerTagError` ab; Halle, Zeitfenster und Belegung werden dann nicht mehr abgefragt, und `speichere` wird nicht aufgerufen. Nur bei heute oder einem späteren Tag folgen unverändert die Prüfung von Halle und Zeitfenster (`finde`), die Vorprüfung `ist_belegt` (UC-07) und die atomare Speicherung mit UNIQUE-Regel. Verglichen werden nur Kalenderdaten; die Uhrzeit eines Zeitfensters spielt keine Rolle.
- **Datumsgeber:** `Datumsgeber` ist ein Typalias für `Callable[[], date]`, keine eigene Klasse. Der Konstruktor erhält ihn als optionalen vierten Parameter `heute` mit dem Standardwert `heute_in_anwendungszeitzone`; diese Funktion liefert `datetime.now(ZoneInfo("Europe/Berlin")).date()`. Tests übergeben stattdessen eine Funktion mit festem Datum, z. B. `lambda: date(2026, 12, 10)`, und sind damit unabhängig von der Systemuhr. `heute()` macht dasselbe Datum für die Route verfügbar (§2.2). Die bestehenden drei Konstruktorparameter und die Signatur von `buche` bleiben unverändert.
- **Verantwortung:** Die Route prüft Anmeldung (Session) und Form der Eingaben (kanonisches ISO-Datum, Ganzzahlen im Pfad) und übersetzt fachliche Fehler in Hinweise. Die Datumsregel selbst liegt ausschließlich im Service; HTML-Eingaben wie ein Datumsfeld oder ausgeblendete Schaltflächen sind keine Absicherung, weil direkte POST-Anfragen sie umgehen. Das Repository kennt die Regel nicht; es speichert und sichert nur die Eindeutigkeit.
- `BuchungService.eigene_buchungen` liest nur Datensätze der angemeldeten Person. `storniere` löscht nur eine Buchung mit passender Nutzer-ID. Bei `False` von `loesche_eigene` wird der Vorgang ohne Datenänderung abgelehnt.
- Vorgesehene fachliche Fehler: `ZeitfensterBelegtError` bei Buchungskonflikt, `UngueltigeAuswahlError` bei ungültigen Eingaben, `VergangenerTagError` bei einem Buchungsdatum vor dem aktuellen Kalenderdatum (REQ-04.4; als Unterklasse von `UngueltigeAuswahlError` vorgesehen, damit die Route den genauen Hinweis „Vergangene Tage können nicht gebucht werden.“ zeigen kann) und `BuchungNichtVerfuegbarError` bei fehlender oder fremder Buchung. Technische Datenbankfehler werden getrennt behandelt; keine vertraulichen internen Details an den Browser ausgeben.

### 2.2 Zuordnung zu den geplanten Modulen

| Modul / Ordner (unter `src/hallenbuchung/`) | Verantwortung |
|---|---|
| `models.py` | Nutzer, Halle, Zeitfenster, Buchung |
| `services/` | AnmeldungService, HallenService, BuchungService |
| `repositories/` | Vier abstrakte Repository-Klassen und ihre SQLite-Implementierungen |
| `routes.py`, `templates/` | HTTP-Anfragen, Session, Formulare, Hallenliste, Zeitfenster, Bestätigungen, eigene Buchungen |
| `schema.sql` | Tabellen, Schlüssel, Integritätsregeln |
| `__init__.py` | `create_app()`; Konfiguration und Zusammenbau der konkreten Repositorys und Services einschließlich des Datumsgebers |

Die Datenzugriffsschicht wird in `repositories/schnittstellen.py` (abstrakte Klassen), `repositories/sqlite_repository.py` (SQLite-Implementierungen) und `repositories/datenbank.py` (Verbindungen und Initialisierung) konkretisiert. Fachliche Ausnahmen liegen in `fehler.py`. Die Service-Dateinamen werden bei der jeweiligen Implementierung festgelegt. Es gibt keine direkte SQL-Abhängigkeit in den Services oder Routen.

**Zentrale Datumsquelle (REQ-04.4, NFR-02):** Die Konstante für die Anwendungszeitzone `Europe/Berlin`, der Typalias `Datumsgeber` und die Standardfunktion `heute_in_anwendungszeitzone()` liegen in `services/buchung_service.py`; ein zusätzliches Modul oder eine zusätzliche Klasse ist nicht nötig. `create_app()` übergibt dem BuchungService als Datumsgeber den optionalen Konfigurationswert `HEUTE`, sonst die Standardfunktion. Tests setzen `HEUTE` über `test_config`, z. B. `{"HEUTE": lambda: date(2026, 12, 10)}`; damit wird auch in Integrationstests kein Modul per Monkeypatch verändert. Die Zeitfensterroute erzeugt ihre sieben Datumslinks (`SCHNELLAUSWAHL_TAGE`) aus `BuchungService.heute()` statt aus `date.today()`. Datumsregel und Datumslinks beruhen so auf derselben Quelle und derselben Zeitzone; ein Abweichen, etwa ein Link auf einen Tag, den der Service als vergangen ablehnt, ist ausgeschlossen. Die Schichten nach ADR-01 bleiben unverändert: Routen fragen nur den Service, der Service hängt weiter nur von abstrakten Repositorys und dem Datumsgeber ab, und konkrete Abhängigkeiten werden nur in `create_app()` gewählt.

**Zeitzonendaten:** `zoneinfo` aus der Standardbibliothek benötigt eine Zeitzonendatenbank. Unter Linux, also auch in der CI, ist sie vom Betriebssystem vorhanden; unter Windows fehlt sie. Eine lokale Prüfung am 07.12.2026 ergab in der `.venv` `ZoneInfoNotFoundError` für `Europe/Berlin`. Für reproduzierbares Verhalten ist deshalb das Paket `tzdata` mit fester Version in `requirements.txt` vorgesehen. Die Aufnahme dieser Abhängigkeit hat der Projektverantwortliche am 07.12.2026 freigegeben (`tzdata==2026.6`). Fehlende Zeitzonendaten erkennt `create_app()` beim Start, vor der Initialisierung der Datenbank, und bricht mit einer verständlichen Meldung ab. Ein fester UTC-Versatz ist keine Alternative, weil er die Sommerzeit nicht abbildet.

## 3. sd Zeitfenster buchen (UC-04)

**Bezug:** REQ-04.1 bis REQ-04.4, UC-04 und UC-07, AK-04.1 bis AK-04.7; ADR-01, ADR-02, NFR-04 / QS-04.

```mermaid
sequenceDiagram
    actor U as Nutzer
    participant R as :Route buchen()
    participant S as :BuchungService
    participant D as :Datumsgeber
    participant H as :HalleRepository
    participant Z as :ZeitfensterRepository
    participant B as :BuchungRepository
    U->>R: Freies Zeitfenster wählen und buchen
    R->>R: Session und Eingaben prüfen
    alt Keine gültige Anmeldung
        R-->>U: Anmeldung erforderlich
    else Gültige Anmeldung
        R->>S: buche(nutzer_id, halle_id, datum, nummer)
        S->>D: heute()
        D-->>S: Kalenderdatum in Europe/Berlin
        alt Buchungsdatum vor heute
            S-->>R: VergangenerTagError
            R-->>U: „Vergangene Tage können nicht gebucht werden.“
        else Heute oder späterer Tag
            S->>H: finde(halle_id)
            H-->>S: Halle oder None
            S->>Z: finde(nummer)
            Z-->>S: Zeitfenster oder None
            alt Ungültige Auswahl
                S-->>R: UngueltigeAuswahlError
                R-->>U: Verständlicher Hinweis
            else Gültige Auswahl
                S->>B: ist_belegt(halle_id, datum, nummer)
                B-->>S: true oder false
                alt Bereits belegt
                    S-->>R: ZeitfensterBelegtError
                    R-->>U: Hinweis, anderes Zeitfenster wählen
                else Noch frei
                    S->>B: speichere(buchung)
                    B->>B: INSERT und Transaktion mit UNIQUE
                    alt Speicherung erfolgreich
                        B-->>S: Gespeicherte Buchung
                        S-->>R: Buchung
                        R-->>U: Bestätigung und aktualisierte Belegung
                    else Gleichzeitige Buchung, UNIQUE-Konflikt
                        B->>B: Fehlgeschlagenen Schreibvorgang zurückrollen
                        B-->>S: ZeitfensterBelegtError
                        S-->>R: ZeitfensterBelegtError
                        R-->>U: Hinweis, anderes Zeitfenster wählen
                    else Anderer Datenbankfehler
                        B-->>S: Technischer Fehler
                        S-->>R: Technischer Fehler
                        R-->>U: Allgemeiner Fehlerhinweis
                    end
                end
            end
        end
    end
```

Die Schritte entsprechen dem Hauptszenario von UC-04: Anmeldung (Schritt 2, sonst 2a), Datumsprüfung (Schritt 3, sonst 3a), Verfügbarkeitsprüfung über UC-07 (Schritt 4, sonst 4a) und eindeutige Speicherung (Schritt 5, bei gleichzeitigen Anfragen 5a). Die Datumsprüfung steht vor allen Repository-Zugriffen: Ein vergangener Tag wird abgelehnt, ohne dass Verfügbarkeit geprüft oder etwas gespeichert wird. Sie liegt im Service und gilt deshalb gleichermaßen für Formulare der Oberfläche und für direkt übermittelte POST-Anfragen. Die Prüfung der Eingabeform in der Route (kanonisches Datum, sonst Hinweis ohne Service-Aufruf) ist im Diagramm in „Session und Eingaben prüfen“ zusammengefasst.

Die Vorprüfung allein reicht nicht aus. `speichere` verwendet einen kurzen atomaren Schreibvorgang mit UNIQUE-Regel. SQLite-Schreibsperren werden mit einer begrenzten Wartezeit und ggf. einer gezielten Wiederholung bei vorübergehender Sperre behandelt. Bei endgültigem technischem Fehler darf keine erfolgreiche Buchung gemeldet werden. Das konkrete Verhalten bei zwei gleichzeitig gestarteten gültigen Buchungsanfragen wird später mit getrennten Datenbankverbindungen getestet. Eine abgelehnte Anfrage darf keine andere Buchung überschreiben oder löschen.

## 4. Aktivitätsdiagramm – Buchung stornieren (UC-05)

**Bezug:** REQ-05.2 und REQ-05.3, UC-05, AK-05.2 und AK-05.3; Z-2, ADR-01 und ADR-02. Die Anmeldung und Berechtigungsprüfung erfolgen serverseitig.

```mermaid
flowchart TD
    A([Start]) --> B[Eigene Buchungsübersicht oder Stornierungsanfrage]
    B --> C[Buchung zur Stornierung auswählen]
    C --> D{Gültige Anmeldung?}
    D -- Nein --> E[Anmeldung erforderlich anzeigen]
    D -- Ja --> F[BuchungService.storniere aufrufen]
    F --> G[Repository: eigene Buchung atomar löschen]
    G --> H{Ergebnis des Löschvorgangs?}
    H -- Eine eigene Buchung gelöscht --> I[Buchungsübersicht und Verfügbarkeit aktualisieren]
    H -- Keine passende eigene Buchung --> J[Zugriff ablehnen oder nicht verfügbar anzeigen]
    H -- Technischer Fehler --> K[Allgemeinen Fehlerhinweis anzeigen]
    I --> L[Stornierung bestätigen]
    L --> M([Ende])
    E --> M
    J --> M
    K --> M
```

`loesche_eigene` führt ein `DELETE` mit den Bedingungen `id = ? AND nutzer_id = ?` in einer Transaktion aus. Nur wenn genau eine passende Zeile gelöscht und die Transaktion abgeschlossen wurde, ist die Stornierung erfolgreich. Ist die Buchung fremd oder fehlt sie, wird nichts geändert. Dadurch werden Prüfung und Löschung nicht durch einen getrennten, ungeschützten Schreibvorgang voneinander entkoppelt. Eine zusätzliche Frist wie „nur vor Beginn stornierbar“ ist nicht in REQ-05 festgelegt und wird deshalb nicht neu eingeführt.

## 5. ER-Diagramm und Datenmodell

**Bezug:** REQ-01 bis REQ-05, UC-01 bis UC-09; ADR-02, ADR-03, NFR-01, NFR-03, NFR-04 und NFR-06.

```mermaid
erDiagram
    NUTZER ||--o{ BUCHUNG : besitzt
    HALLE ||--o{ BUCHUNG : betrifft
    ZEITFENSTER ||--o{ BUCHUNG : bezeichnet
    NUTZER {
        int id PK
        string email UK
        string passwort_hash
    }
    HALLE {
        int id PK
        string name
        string stadt
        string plz
        string adresse
    }
    ZEITFENSTER {
        int nummer PK
        string beginn
        string ende
    }
    BUCHUNG {
        int id PK
        int nutzer_id FK
        int halle_id FK
        string datum
        int zeitfenster_nummer FK
    }
```

### 5.1 Relationales Schema (Entwurf)

| Tabelle | Felder und SQL-Typen | Regeln |
|---|---|---|
| `nutzer` | `id INTEGER`, `email TEXT`, `passwort_hash TEXT` | PK `id`; UNIQUE `email`; E-Mail und Hash NOT NULL |
| `halle` | `id INTEGER`, `name TEXT`, `stadt TEXT`, `plz TEXT`, `adresse TEXT` | PK `id`; Name und Stadt NOT NULL; UNIQUE (`name`, `stadt`) als Index `halle_name_stadt`; `plz` leer oder genau fünf Ziffern (Text, keine Zahl); `adresse` leer oder nicht nur Leerzeichen; `plz` und `adresse` sind nur bei den fiktiven Demo-Hallen leer (#71) |
| `zeitfenster` | `nummer INTEGER`, `beginn TEXT`, `ende TEXT` | PK `nummer`; Zeiten NOT NULL; gültige Uhrzeiten `HH:MM`, Beginn vor Ende; Startdaten dürfen sich nicht überschneiden |
| `buchung` | `id INTEGER`, `nutzer_id INTEGER`, `halle_id INTEGER`, `datum TEXT`, `zeitfenster_nummer INTEGER` | PK `id`; drei NOT-NULL-Fremdschlüssel; Datum NOT NULL; zusammengesetztes UNIQUE wie unten |

**Zentrale Integritätsregel aus ADR-02:**

```sql
UNIQUE (halle_id, datum, zeitfenster_nummer)
```

Die drei Fremdschlüssel referenzieren `nutzer(id)`, `halle(id)` und `zeitfenster(nummer)`. SQLite-Fremdschlüssel werden pro Verbindung mit `PRAGMA foreign_keys = ON` aktiviert. Datum und Uhrzeit werden in Python als `date` und `time` verwendet und kanonisch als ISO-Datum `YYYY-MM-DD` bzw. `HH:MM` gespeichert. SQL-Anweisungen verwenden gebundene Parameter. Buchungs-ID und Fremdschlüssel sind Ganzzahlen; keine Speicherung von Klartextpasswörtern. Die UNIQUE-Regel betrifft die Kombination, nicht die einzelnen Spalten. Ein Slot darf somit an verschiedenen Tagen oder in verschiedenen Hallen jeweils einmal gebucht werden.

### 5.2 Startdaten und Änderbarkeit

Vorgesehen sind drei Hallen in zwei Städten, zwei vorhandene Testkonten mit Passwort-Hashes und fünf Zeitfenster. Seit Issue #71 kommen 30 reale Hallen mit Postleitzahl und Adresse hinzu (feste IDs 4 bis 33, sechs Städte; Quellen in [hallendaten-quellen.md](../requirements/hallendaten-quellen.md)). Die drei Demo-Hallen behalten IDs, Namen und Städte und haben keine Anschrift.

**Aktualisierung bestehender Datenbanken (#71):** `initialisiere_datenbank()` ergänzt in einer Tabelle `halle` von vor #71 zuerst die fehlenden Spalten `plz` und `adresse` per `ALTER TABLE … ADD COLUMN` mit denselben Regeln wie in `schema.sql` (Konstante `HALLE_NEUE_SPALTEN` in `repositories/datenbank.py`) und führt danach das unveränderte idempotente Schema-Skript aus. Dieses legt den eindeutigen Index an und fügt die realen Hallen mit `ON CONFLICT(id) DO NOTHING` ein. Vorhandene Hallen, Nutzer, Zeitfenster und Buchungen werden weder gelöscht noch verändert; wiederholtes Ausführen erzeugt keine Duplikate. Eine spätere Korrektur einer realen Halle in `schema.sql` erreicht bestehende Datenbanken deshalb nicht automatisch; sie bräuchte eine eigene, freigegebene Aktualisierung.

**Entfernen der Demo-Hallen (09.12.2026, Abschlusskorrektur zu #75):** Auf Entscheidung des Projektverantwortlichen enthalten die Startdaten nur noch die 30 realen Hallen. Der erste Satz dieses Abschnitts und der Satz zu den Demo-Hallen beschreiben den Stand bis dahin.
- `schema.sql` fügt die Demo-Hallen nicht mehr ein. Die IDs 1 bis 3 werden nicht neu vergeben, damit eine alte Buchung nie einer anderen Halle zugeordnet wird.
- `initialisiere_datenbank()` ruft nach dem Schema-Skript die private Funktion `_entferne_demo_hallen()` auf (Konstante bis R75-09 `DEMO_HALLEN` in `repositories/datenbank.py`, seitdem `EHEMALIGE_DEMO_HALLEN` in `models.py`). In derselben Transaktion löscht sie eine Halle nur, wenn ID, Name und Stadt genau einer Demo-Halle entsprechen, PLZ und Adresse leer sind und **keine Buchung** auf sie verweist. Die Anweisung ist parametrisiert.
- Bestehende Datenbanken ohne Buchungen für Demo-Hallen verlieren die drei Demo-Hallen beim nächsten Start. Hat eine Demo-Halle Buchungen, bleiben Halle und Buchungen erhalten: Die Buchung erscheint unter „Meine Buchungen“ und lässt sich stornieren. Bei einem späteren Start ohne Buchung wird die Halle entfernt. Es geht keine Buchung verloren.
- Grenze (R75-09) im ersten Schritt: Bis dahin blieb eine solche Halle in der Übersicht sichtbar und buchbar. Seit der Korrektur unten ist das behoben.
- Unverändert bleiben Tabellenschema, Klassen, Methodensignaturen, Services, Routen und Templates. Die Kennzeichnung „Demo-Halle“ bleibt für solche Altbestände im Template.
- Tests in isolierten Datenbanken legen Demo-Hallen bei Bedarf selbst an (`tests/integration/demo_hallen.py`). Nachweise: TC-186 bis TC-193, Mutationen M65 bis M71 ([Reviewprotokoll #75](../testing/reviewprotokoll-75.md), Abschnitt 8).

**Ehemalige Demo-Hallen (09.12.2026, R75-09, vom Projektverantwortlichen freigegebene Korrektur der Geschäftslogik):**
- **Modell:** `EHEMALIGE_DEMO_HALLEN` und die Eigenschaft `Halle.ist_ehemalige_demo_halle` in `models.py`. Sie ist wahr, wenn ID, Name und Stadt genau einer früheren Demo-Halle entsprechen und PLZ und Adresse fehlen; das ist dasselbe Kriterium wie bei der Bereinigung. `datenbank.py` verwendet dieselbe Konstante, damit das Kriterium nur an einer Stelle steht.
- **HallenService:**
  - `hallen_anzeigen` lässt ehemalige Demo-Hallen weg. Damit gilt der Ausschluss für Übersicht, Stadtfilter, Postleitzahlsuche, Trefferzahl und Kennzahlen.
  - `halle_anzeigen` lehnt sie mit `UngueltigeAuswahlError` ab; die Zeitfensteransicht antwortet deshalb mit 404.
  - Neu ist `halle_einer_buchung(halle_id) -> Halle`. Die Methode liefert jede vorhandene Halle, also auch eine ehemalige Demo-Halle, für die Anzeige bestehender Buchungen. `zeitfenster_anzeigen` prüft nur noch die Existenz der Halle über diese Methode.
  - Die bestehenden Signaturen bleiben unverändert. Eine neue Methode ist nötig, weil „Meine Buchungen“ Altbuchungen benennen muss, die die Übersicht nicht mehr enthält.
- **BuchungService:** `buche` lehnt eine ehemalige Demo-Halle wie eine unbekannte Halle mit `UngueltigeAuswahlError` ab. Das geschieht vor Belegungsprüfung und Speichern, gilt also auch für direkte POST-Anfragen. `eigene_buchungen` und `storniere` sind unverändert.
- **Route und Template:** `_buchungszeilen` benennt Hallen über `halle_einer_buchung`. `meine_buchungen.html` zeigt bei Altbuchungen das Abzeichen „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“.
- **Unverändert:** Tabellenschema, Repositorys, Abhängigkeiten, reale Hallendaten und Hallen-IDs. Es wird keine Buchung gelöscht oder einer anderen Halle zugeordnet.
- **Tests:** Bestandstests, die bisher die exakten Demo-Hallen als gewöhnliche Testhallen nutzten, legen jetzt gleichartige „Testhallen“ an: gleiche IDs und Städte, andere Namen (`fuege_testhallen_ein`). Nachweise: TC-194 bis TC-203 ([Reviewprotokoll #75](../testing/reviewprotokoll-75.md), Abschnitt 9).

Zeitfenster der Startdaten:

| Nummer | Beginn | Ende |
|---|---|---|
| 1 | 17:00 | 18:00 |
| 2 | 18:00 | 19:00 |
| 3 | 19:00 | 20:00 |
| 4 | 20:00 | 21:00 |
| 5 | 21:00 | 22:00 |

Die UI liest die Anzahl und Zeiten aus der Tabelle. Für NFR-06 / QS-06 ist eine separate Testdatenbank mit alternativen gültigen Startdaten vorgesehen. Die bestehende Zeitfenstereinteilung wird nicht stillschweigend geändert; reale bestehende Buchungen dürfen bei einer späteren Umstellung nicht unbemerkt andere Uhrzeiten erhalten. Die konkrete Migration wäre Teil einer tatsächlich freigegebenen Änderungsanforderung.

## 6. Entwurfsprinzipien und Entwurfsmuster

| Prinzip | Konkrete Umsetzung | Bezug |
|---|---|---|
| Hohe Kohäsion | AnmeldungService, HallenService und BuchungService bündeln jeweils zusammengehörige Aufgaben. | REQ-01 bis REQ-05 |
| Lose Kopplung / Dependency Inversion (DIP) | Services verwenden abstrakte Repository-Klassen; konkrete SQLite-Repositorys werden über `create_app()` eingebunden. | ADR-01, NFR-05 |
| Information Hiding | Datenbankpfad und Repository-Abhängigkeiten bleiben intern; SQL und Transaktionsdetails liegen in Repositorys. | ADR-01, ADR-02 |
| Separation of Concerns | Routen verarbeiten HTTP und Session; Services treffen fachliche Entscheidungen; Repositorys speichern Daten. | ADR-01 |
| DRY | Die Konfliktregel liegt zentral in der Buchungslogik und wird durch die Datenbank abgesichert; Zeitfenster werden aus einer gemeinsamen Datenquelle gelesen. | ADR-02, ADR-03 |

**Repository-Muster:** Repositorys bieten der Geschäftslogik fachlich benannte Operationen zum Laden und Speichern, ohne die konkrete Datenbanktechnologie offenzulegen. Die abstrakten Klassen ermöglichen austauschbare Implementierungen und Testattrappen, während die SQLite-Implementierungen die Persistenz und Integritätsregeln kapseln.

## 7. Geplante Qualitätsnachweise und UI-Entwurf

| Qualitätsbezug | Konkretisierung für Implementierung und Test |
|---|---|
| NFR-01 / QS-01 | Anzeige der Belegung nach gültiger Hallen- und Datumsauswahl im Browser messen (bis vollständige Anzeige, höchstens 1 Sekunde). Testumgebung und Datenbestand dokumentieren. |
| NFR-02 / QS-02 | Vorgesehener kurzer Ablauf: Nach Anmeldung Hallenübersicht öffnen lassen; Halle auswählen, Datum mit einer direkten Auswahl ändern falls nötig, Buchungsbutton am freien Slot betätigen. Datumsauswahl und Zahl aller nötigen Klicks müssen im späteren UI praktisch geprüft werden; keine zusätzliche Bestätigungsseite. Eine Datumsauswahl, die weitere Klicks benötigt, darf nicht aus der Messung herausgerechnet werden. Das 3-Klick-Ziel ist mit #29 im automatisierten Browserlauf AT-04 nachgewiesen (Halle, Datumslink, Buchen); die menschliche Zählung steht aus. |
| NFR-03 / QS-03 | Testkonten mit Werkzeug-Hashes anlegen; gespeicherte Werte und Anmeldeverhalten prüfen. Keine echten Zugangsdaten veröffentlichen. |
| NFR-04 / QS-04 | TC-21: UNIQUE-Regel in SQLite prüfen; AK-04.4: zwei gleichzeitig eintreffende gültige Anfragen für dasselbe freie Zeitfenster; genau eine erfolgreiche Buchung. |
| NFR-05 / QS-05 | Unit-Tests mit Repository-Testattrappen; Zweigüberdeckung im BuchungService separat auswerten, Ziel mindestens 80 %. |
| NFR-06 / QS-06 | Alternative Startdaten laden und Tests anpassen, ohne Änderung an Klassen oder Methoden; Anzeige, Validierung und Buchung prüfen. |
| REQ-04.4 / AK-04.5 bis AK-04.7 | Vergangene Tage ablehnen, heute und spätere Tage zulassen; Anwendungsdatum in Tests über den Datumsgeber fest vorgeben (siehe unten). Die sieben Datumslinks beginnen beim selben Anwendungsdatum. |

**Geplante Prüfung von REQ-04.4.** Alle Daten beziehen sich auf die Anwendungszeitzone `Europe/Berlin`. Das Anwendungsdatum wird in jedem Test über den Datumsgeber vorgegeben (Unit-Tests: Konstruktorparameter `heute`; Integrationstests: `test_config["HEUTE"]`), nicht über die tatsächliche Systemuhr:

| Szenario | Vorgegebenes Datum | Buchungsdatum | Erwartung |
|---|---|---|---|
| AK-04.5 | 10.12.2026 | 09.12.2026 | Ablehnung mit „Vergangene Tage können nicht gebucht werden.“; keine Buchung gespeichert, bestehende Buchungen unverändert |
| AK-04.6 | 10.12.2026 | 10.12.2026 | Erlaubt: genau eine Buchung, Bestätigung, Zeitfenster belegt |
| AK-04.7 | 10.12.2026 | 11.12.2026 | Erlaubt: genau eine Buchung, Bestätigung, Zeitfenster belegt |

- **Service-Ebene (Unit-Test mit Testattrappen):** Bei einem vergangenen Tag wird `VergangenerTagError` ausgelöst, und weder `ist_belegt` noch `speichere` der Repository-Attrappe werden aufgerufen. Heute und morgen führen zur Speicherung. Die zusätzliche Verzweigung zählt zur Zweigüberdeckung des BuchungService (NFR-05).
- **Direkte HTTP-Anfragen (Integrationstest mit Flask-Testclient, CSRF aktiv, temporärer SQLite-Datenbank):** Angemeldeter Nutzer sendet einen gültigen POST mit `datum=2026-12-09` direkt an die Buchungsroute, ohne vorher die Zeitfensterseite zu nutzen. Erwartet: Weiterleitung mit dem genauen Hinweis.
- **Keine Speicherung:** Nach der Ablehnung ist die Zahl der Buchungen in der Datenbank unverändert; eine vorher angelegte Buchung besteht unverändert weiter.
- **Datumslinks:** Bei vorgegebenem Datum 10.12.2026 zeigt die Zeitfensterseite genau die Tage 10.12. bis 16.12.2026; der erste Link ist das Anwendungsdatum.
- **Bestehende Tests:** Buchungstests mit festen Daten müssen ebenfalls ein festes Anwendungsdatum vorgeben. Sonst würden sie nach Ablauf dieser Daten von der Systemuhr abhängig und fehlschlagen.

Umgesetzt mit TC-99 bis TC-105 und den AT-04-Schritten 11 bis 13; Ergebnisse in [testfaelle.md](../testing/testfaelle.md), Abschnitt 3.5, und im [Reviewprotokoll #29](../testing/reviewprotokoll-29.md), Abschnitt 7.

## 8. Querverweise und Entwurfsreview

Die [Traceability-Matrix](../traceability.md) wird um die Entwurfszuordnungen ergänzt. Die folgende Übersicht ist die Grundlage:

| Anforderung | Entwurfsbezug |
|---|---|
| REQ-01 / UC-01 | Abschnitt 2 (AnmeldungService, NutzerRepository); Abschnitt 5 (nutzer); Abschnitt 7 (QS-03) |
| REQ-02 / UC-02, UC-08, UC-09 | Abschnitt 2 (HallenService, HalleRepository), §2.1 (Postleitzahlsuche, #73); Abschnitt 5 (halle) |
| REQ-03 / UC-03 | Abschnitt 2 (HallenService, ZeitfensterRepository, BuchungRepository); Abschnitt 5; Abschnitt 7 |
| REQ-04 (REQ-04.1 bis REQ-04.4) / UC-04, UC-07; AK-04.1 bis AK-04.7 | Abschnitt 1 (REQ-04.4); Abschnitt 2 (BuchungService mit Datumsgeber); Abschnitt 2.1 und 2.2 (Datumsprüfung, zentrale Datumsquelle); Abschnitt 3 (Sequenzdiagramm einschließlich Datumsprüfung); Abschnitt 5; Abschnitt 7 (AK-04.5 bis AK-04.7) |
| REQ-05 / UC-05, UC-06 | Abschnitte 2, 4 und 5 |

Vor Release v0.3 prüfen: Mermaid-Darstellung aller vier Diagramme in GitHub; Typen, Sichtbarkeiten und Multiplizitäten; Übereinstimmung der Operationen und Datenbeziehungen; fachliche Fehlerfälle und Querverweise; Übereinstimmung mit v0.1 und v0.2; KI-Dokumentation. Keine technischen Testergebnisse vorwegnehmen.

## Quellen

- Offizielle Projektaufgabe Software Engineering WS 2026/27, Kai Petersen, S. 3, Artefakt 3.
- HallenBuchung-Gesamtplan, 28.11.2026, S. 13–15 (Detailentwurf).
- Verlinkte Anforderungs- und Architekturdokumentation des Projekts.

---

**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 beim Entwurf der Klassen, vier Mermaid-Diagramme, Datenregeln und Entwurfsprinzipien auf Grundlage des Gesamtplans sowie der vorhandenen REQs, UCs, NFRs und ADRs. Prompt sinngemäß: Mit v0.3 fortfahren und einen konsistenten, implementierbaren Detailentwurf erstellen. Gegenüber dem Beispiel des Gesamtplans wurden die Schnittstellen für Anmeldung, Hallen und Buchungsverwaltung konkretisiert, der konkurrierende Buchungsfall ergänzt und die nicht vereinbarte Stornierungsfrist weggelassen. Eigene fachliche Prüfung, Kontrolle der Mermaid-Darstellung und Freigabe stehen noch aus. Details: [KI-Nutzungsdokumentation](../ki-nutzung.md).


**Konkretisierung für v0.9:** ChatGPT unterstützte die Festlegung der Buchungsidentitäten und Repository-Dateinamen für den ersten Implementierungsschritt. Die UML-Assoziationen, öffentlichen Operationen und Anforderungen bleiben unverändert.

**Erweiterung für REQ-01 (Issue #26, 06.12.2026, vom Projektverantwortlichen freigegeben):** Die Session speichert nur die Nutzer-ID (§2.1). Um daraus den angemeldeten Nutzer zu laden und ungültige IDs zu erkennen, wurden `NutzerRepository.finde(nutzer_id)` (analog zu `HalleRepository.finde`) und `AnmeldungService.angemeldeter_nutzer(nutzer_id)` ergänzt. Bestehende Signaturen bleiben unverändert. Der Service liegt in `services/anmeldung_service.py`. `anmelden` normalisiert die E-Mail-Adresse (Leerzeichen am Rand, Kleinschreibung) und prüft bei unbekannter oder leerer Adresse einen Dummy-Hash, damit die Antwortzeit kein Konto verrät. Abmelden ist eine ergänzende Funktion ohne eigene Anforderung. Umsetzung mit Claude Code (Opus); Prüfung durch den Projektverantwortlichen steht aus.

**Umsetzungsschritt für REQ-02 (Issue #27, 06.12.2026):** Der HallenService liegt in `services/hallen_service.py`. `hallen_anzeigen(stadt)` entspricht der Signatur im Klassendiagramm; eine leere oder nur aus Leerzeichen bestehende Stadtangabe bedeutet „kein Filter“, Randleerzeichen werden entfernt. Der Konstruktor erhält vorerst nur das `HalleRepository`; `ZeitfensterRepository`, `BuchungRepository`, `zeitfenster_anzeigen` und `ist_belegt` kommen mit REQ-03 (#28) hinzu, sodass kein ungenutzter Konstruktorparameter entsteht. Die wählbaren Städte bildet die Route aus `hallen_anzeigen(None)`; es gibt dafür keine zusätzliche Methode und kein zusätzliches SQL. Das Klassendiagramm bleibt unverändert und beschreibt den Zielzustand nach #28. Die Routen liegen im Flask-Blueprint `web` (vorher `anmeldung`), da er neben der Anmeldung nun auch die Hallenübersicht enthält; Pfade bleiben unverändert. Beide Entscheidungen (schrittweise Erweiterung des Konstruktors, R27-04; Umbenennung des Blueprints, R27-01) hat der Projektverantwortliche am 06.12.2026 freigegeben. Umsetzung mit Claude Code (Opus); die Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Umsetzung REQ-03 (Issue #28, 07.12.2026):** Der Konstruktor des HallenService ist nun vollständig wie im Klassendiagramm (`HalleRepository`, `ZeitfensterRepository`, `BuchungRepository`). `zeitfenster_anzeigen(halle_id, datum)` prüft die Halle und liefert alle Zeitfenster aus der Tabelle `zeitfenster` (ADR-03); `ist_belegt` delegiert an `BuchungRepository.ist_belegt`, das den Index der UNIQUE-Regel nutzt (ADR-02). Die Route `GET /hallen/<halle_id>/zeitfenster?datum=JJJJ-MM-TT` im Blueprint `web` kombiniert beides für die Darstellung (§2.1); sie akzeptiert nur die kanonische Datumsform und antwortet bei unbekannter Halle mit 404, bei ungültigem Datum mit 400. **Erweiterung:** `halle_anzeigen(halle_id) -> Halle` liefert Name und Stadt der gewählten Halle und löst bei unbekannter ID `UngueltigeAuswahlError` aus; sie ist im Klassendiagramm ergänzt. Bestehende Signaturen bleiben unverändert. Umsetzung mit Claude Code (Opus). Die Erweiterung `halle_anzeigen` hat der Projektverantwortliche am 07.12.2026 freigegeben (R28-04); die Quellcodeprüfung durch ihn steht aus.

**Umsetzung REQ-04 (Issue #29, 07.12.2026):** Der BuchungService liegt in `services/buchung_service.py`; Konstruktor (`HalleRepository`, `ZeitfensterRepository`, `BuchungRepository` als `_repository`) und `buche(nutzer_id, halle_id, datum, nummer) -> Buchung` entsprechen dem Klassendiagramm, der Ablauf dem Sequenzdiagramm in §3: `finde` für Halle und Zeitfenster (sonst `UngueltigeAuswahlError`), `ist_belegt` als Vorprüfung (sonst `ZeitfensterBelegtError`), dann `speichere`; einen UNIQUE-Konflikt meldet bereits das Repository als `ZeitfensterBelegtError`, technische Fehler (`sqlite3.Error`) gibt der Service unverändert weiter. `eigene_buchungen` und `storniere` folgen mit REQ-05 (#30). Die Route `buchen()` ist `POST /hallen/<halle_id>/zeitfenster/<nummer>/buchen` mit Formularfeld `datum` und CSRF-Token; die Nutzer-ID stammt nur aus `g.nutzer` (Session). Gäste werden mit Hinweis zur Anmeldung geleitet (UC-04 2a); Erfolg, Konflikt und ungültige Eingaben führen per 303 zurück zur Zeitfensteransicht mit Meldung und aktueller Belegung (Post/Redirect/Get, keine Bestätigungsseite). Technische Fehler zeigen eine allgemeine Fehlerseite ohne interne Details. `create_app` übergibt HallenService und BuchungService dieselben Repository-Instanzen. Für NFR-02 bietet die Zeitfensterseite neben dem Datumsfeld sieben direkte Datumslinks ab heute (§7, „direkte Auswahl“); damit sind ab der Hallenübersicht 3 Klicks nötig. Die Diagramme in §2 und §3 bleiben unverändert. Abstimmungen: Die sieben Datumslinks (heute und die nächsten sechs Tage; weitere Tage über das Datumsfeld; keine Buchungsbeschränkung) hat der Projektverantwortliche am 07.12.2026 freigegeben (R29-02); die Regel für vergangene Tage (R29-04) ist mit REQ-04.4 entschieden, siehe [Reviewprotokoll #29](../testing/reviewprotokoll-29.md). Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Ergänzung REQ-04.4 (Issue #29, 07.12.2026):** Die Regel für vergangene Buchungstage beruht auf einer Entscheidung des Projektverantwortlichen vom 07.12.2026, nicht auf einem Interview. Damit ist die offene Abstimmung R29-04 fachlich entschieden. Angepasst wurden §1, das Klassendiagramm in §2 (Attribut `_heute`, Methode `heute()`, Hinweis zum Datumsgeber), §2.1, §2.2, das Sequenzdiagramm in §3 (Datumsprüfung vor allen Repository-Zugriffen), §7 und §8. Die Aussage im vorigen Absatz, die Diagramme in §2 und §3 blieben unverändert, beschreibt den Stand von Commit `a5e6306`. Erweiterungen gegenüber dem bisherigen Entwurf: optionaler Konstruktorparameter `heute`, Methode `heute()`, Ausnahme `VergangenerTagError` und Konfigurationswert `HEUTE`. Entwurfsänderung mit Claude Code (Opus). Die Prüfung dieses Entwurfs durch den Projektverantwortlichen steht aus.

**Umsetzung REQ-04.4 (Issue #29, 07.12.2026):** Die Erweiterungen und `tzdata==2026.6` hat der Projektverantwortliche am 07.12.2026 freigegeben. Umgesetzt wie in §2.1, §2.2 und §3 beschrieben: `ANWENDUNGSZEITZONE`, `Datumsgeber`, `anwendungszeitzone()` und `heute_in_anwendungszeitzone()` in `services/buchung_service.py`; zusätzlich prüft `create_app()` die Zeitzone beim Start; `routes._heute()` ist entfallen. Die Diagramme in §2 und §3 entsprechen der Umsetzung. Automatisierte Nachweise siehe §7; Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Umsetzung REQ-05 (Issue #30, 07.12.2026):** `BuchungService.eigene_buchungen(nutzer_id) -> list[Buchung]` delegiert an `BuchungRepository.liste_fuer_nutzer`. `storniere(buchung_id, nutzer_id) -> None` ruft ohne vorheriges Laden `loesche_eigene` auf und löst bei `False` `BuchungNichtVerfuegbarError` aus (§2.1). Fehlende und fremde Buchungen werden so gleich behandelt; technische Fehler (`sqlite3.Error`) gibt der Service unverändert weiter. Signaturen, Klassendiagramm und Aktivitätsdiagramm (§4) bleiben unverändert; die Umsetzung folgt dessen Ablauf: Anmeldung prüfen, `storniere`, atomares `DELETE … WHERE id = ? AND nutzer_id = ?`, drei Ausgänge. Es gibt keine Stornierungsfrist (§4); die Datumsregel aus REQ-04.4 gilt nur für neue Buchungen. Routen: `GET /buchungen` (Übersicht „Meine Buchungen“, Menüpunkt nur für Angemeldete) und `POST /buchungen/<buchung_id>/stornieren` mit CSRF-Token und Post/Redirect/Get; die Nutzer-ID stammt nur aus der Session. Pfad-IDs über 2^63 - 1 (größter SQLite-INTEGER) lehnt die Route mit 404 ab (R30-02); nach Freigabe des Projektverantwortlichen gilt dieselbe Obergrenze über den gemeinsamen Pfadkonverter `ID_IM_PFAD` auch für `halle_id` und `nummer` der Routen aus #28/#29 und behebt dort einen vorbestehenden HTTP-500-Fehler (R30-03). Vor dem Absenden des Stornieren-Formulars fragt der Browser per `confirm()` „Möchtest du diese Buchung wirklich stornieren?“ (R30-09, freigegebene Bedienbarkeitsverbesserung); Abbrechen sendet nichts, Bestätigen sendet die unveränderte POST-Anfrage. Die Rückfrage ist keine Sicherheitsgrenze: CSRF-Prüfung, Session-Nutzer-ID und Eigentümerprüfung bleiben unverändert. Für die Anzeige kombiniert die Route wie in #28 vorhandene Methoden des HallenService (`hallen_anzeigen(None)`, `zeitfenster_anzeigen`); eine neue Service-Methode entsteht nicht (R30-04). Der Projektverantwortliche hat das am 07.12.2026 unter der Bedingung akzeptiert, dass die Route nur Anzeigedaten zusammenführt: kein SQL, keine Geschäftslogik, keine Umgehung der Services, ADR-01 eingehalten; die Prüfung dieser Bedingungen steht im Reviewprotokoll, Abschnitt 2a. Nachweise: TC-09, TC-10, TC-106 bis TC-129 und AT-05, siehe [Reviewprotokoll #30](../testing/reviewprotokoll-30.md). Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Nachträgliche Erweiterung: reale Hallenstandorte (Issue #71, 07.12.2026, vom Projektverantwortlichen freigegeben):**

- **Datenmodell:** `Halle` erhält die optionalen Attribute `plz: str | None` und `adresse: str | None` mit Standardwert `None`. Bestehende Aufrufe mit drei Argumenten bleiben gültig. Die Postleitzahl ist Text, damit führende Nullen und die feste Länge erhalten bleiben.
- **Schema, Startdaten und Aktualisierung:** Tabelle, Index und Startdaten stehen in §5.1 und §5.2.
- **Repository:** `SqliteHalleRepository` liest die beiden Spalten über die gemeinsame Spaltenliste `HALLE_SPALTEN` mit.
- **Unverändert:** Schnittstellen, Services, Routen, Methodensignaturen und die fünf Zeitfenster. Stadtfilter, Zeitfensteransicht, Buchen und Stornieren gelten ohne Codeänderung auch für die neuen Hallen.
- **Oberfläche:**
  - Die Hallenübersicht hat zusätzlich die Spalten „PLZ“ und „Adresse“.
  - Bei Demo-Hallen steht „–“ und „fiktive Demo-Halle ohne Anschrift“ (seit dem Entfernen der Demo-Hallen am 09.12.2026 nur noch bei Altbeständen, §5.2).
  - `base.html` zeigt auf jeder Seite den Hinweis, dass die Anwendung ein Studienprojekt ist. Die Hallenstandorte sind real, Verfügbarkeiten und Buchungen werden ausschließlich simuliert, und es besteht keine Kooperation mit den Betreibern.
- **Nicht umgesetzt:** Suche nach Postleitzahl oder Umkreis, Karten, externe Dienste und umfassende Gestaltung.
- **Nachweise:** TC-130 bis TC-145 und AT-06, siehe [Reviewprotokoll #71](../testing/reviewprotokoll-71.md).

Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Nachträgliche Erweiterung: Postleitzahlsuche (Issue #73, 07.12.2026, vom Projektverantwortlichen freigegeben):**

- **Anforderungen:** REQ-02.3 bis REQ-02.5, AK-02.3 bis AK-02.7, UC-09. Der Ausschluss „Suche nach Postleitzahl“ im Abschnitt zu #71 galt nur für #71.
- **Schnittstellen, kompatibel erweitert:** `HalleRepository.liste(stadt=None, plz=None)` und `HallenService.hallen_anzeigen(stadt, plz=None)`. Bisherige Aufrufe ohne Postleitzahl verhalten sich unverändert. Neu sind die Funktion `pruefe_postleitzahl` und die Ausnahme `UngueltigePostleitzahlError` in `fehler.py`. Das Klassendiagramm in §2 ist angepasst.
- **Verantwortung:** Die fachliche Prüfung liegt im HallenService, nicht in der Route und nicht im Template. Das Suchfeld hat bewusst kein `pattern` und kein `maxlength`, damit jede ungültige Eingabe denselben deutschen Hinweis vom Server erhält. `SqliteHalleRepository.liste` setzt die WHERE-Klausel nur aus festen Textbausteinen zusammen; Stadt und Postleitzahl gehen ausschließlich als gebundene Parameter an SQLite. Datenmodell und Schema bleiben unverändert (vorhandene Spalte `plz`), eine Migration ist nicht nötig.
- **Route und Oberfläche:** `GET /?stadt=…&plz=…`. Ungültige Eingabe: Status 400, Hinweis, keine Hallenliste. Gültige Eingabe ohne Treffer: Status 200 mit „Für Ihre Suche wurden keine Sporthallen gefunden.“ (seit #75: „Für deine Suche …“). Das Suchfeld behält den Wert, aktive Filter werden genannt, „Filter zurücksetzen“ hebt beide Filter auf. Eingabefeld mit `inputmode="numeric"` und `autocomplete="postal-code"`. Ohne Postleitzahl bleibt der bisherige Hinweis für eine leere Stadtliste.
- **Nicht umgesetzt:** Umkreissuche, Standortbestimmung, Karten, externe Dienste, bundesweite Suche, weitere Hallen und umfassende Gestaltung.
- **Nachweise:** TC-146 bis TC-171 und AT-07, siehe [Reviewprotokoll #73](../testing/reviewprotokoll-73.md).

Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Nachträgliche Gestaltung: professionelles und responsives Webdesign (Issue #75, 07.–09.12.2026, vom Projektverantwortlichen beauftragt):**

- **Grundlage:** [Gestaltungskonzept](gestaltungskonzept.md). Es ist eine Projektentscheidung, keine Interview- oder Lehrveranstaltungsvorgabe. Anforderungen und Klickweg (NFR-02) bleiben unverändert; die Hinweise aus REQ-02.4/02.5 sprechen die Nutzer jetzt mit „du“ an (R30-12).
- **Statische Dateien:** Flask-Standardordner `src/hallenbuchung/static/`, eingebunden mit `url_for('static', …)`:
  - `css/hallenbuchung.css`: ein Stylesheet, kein Framework, keine Webfonts;
  - `img/logo.svg`, `img/sporthalle.svg` und `img/spielfeld.svg`: eigene SVG-Grafiken.
- **Templates:**
  - `base.html` bildet das Grundgerüst: Sprunglink, Hinweisleiste, Kopfzeile mit Navigation und Anmeldestatus, Inhaltsbereich mit Meldungen, Fußzeile.
  - Neu ist `_symbole.html` (Jinja-Makro `symbol(name)` für Inline-SVG-Symbole, immer `aria-hidden`).
  - Neu ist `nicht_gefunden.html` (deutsche 404-Seite).
  - Übersicht, Zeitfenster und Meine Buchungen zeigen Karten bzw. Listen statt Tabellen (R71-06).
  - Formulare, Felder, HTTP-Methoden und CSRF-Token sind unverändert.
- **Routen (`routes.py`), ohne neue Schnittstellen:**
  - Die Meldungskonstanten stehen in Du-Form.
  - Die private Hilfsfunktion `_anzahl_reale_hallen(hallen) -> int` zählt die bereits geladenen Hallen mit PLZ für die Kennzahl der Startseite. Es gibt keine zusätzliche Datenbankabfrage, und es wird keine feste Zahl ins Template geschrieben (NFR-06).
  - Neuer Fehlerhandler `nicht_gefunden` über `app_errorhandler(404)` (R30-13). Die fachliche 404-Antwort der Zeitfensterroute für eine unbekannte Halle bleibt unverändert.
- **Hinweistext aus #71:** Die Hinweisleiste und die Fußzeile in `base.html` lauten jetzt: „Diese Anwendung ist ein Studienprojekt. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“ Die Fußzeile ergänzt: „Die Hallenstandorte sind real, ausgenommen die als fiktiv gekennzeichneten Hallen ohne Anschrift.“ **Seit 09.12.2026 (R75-11)** lauten Hinweisleiste und Fußzeile einheitlich: „Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“ Der Satz zu fiktiven Hallen ist entfallen.
- **Unverändert:** Datenmodell, Repositorys, Services, Methodensignaturen, Berechtigungsprüfung, Abhängigkeiten.
- **Nachweise:** TC-172 bis TC-185 und AT-08, siehe [Reviewprotokoll #75](../testing/reviewprotokoll-75.md).

Umsetzung mit Claude Code (Opus); Quellcodeprüfung durch den Projektverantwortlichen steht aus.

**Ergänzung 14.12.2026 (#44, R26-05):** Neuer Fehlerhandler `anfrage_abgelehnt` über `app_errorhandler(CSRFError)` mit der Vorlage `anfrage_abgelehnt.html`. Er ändert nur die Darstellung abgelehnter CSRF-Prüfungen (deutsche Seite statt der englischen Standardseite); der Status bleibt 400. Weil die CSRF-Prüfung vor `lade_angemeldeten_nutzer` läuft, lädt der Handler den angemeldeten Nutzer für die Navigation nach. CSRF-Konfiguration, Schnittstellen und Datenmodell sind unverändert. Nachweise: TC-210 bis TC-213, [Reviewprotokoll #44](../testing/reviewprotokoll-44.md), Abschnitt 3. Umsetzung mit Claude Code (Opus 5.5); Quellcodeprüfung durch den Projektverantwortlichen steht aus.
