# Coding-Standard – HallenBuchung

**Stand:** 04.12.2026 (Issue #31). Grundlage: Vorlesung Kai Petersen, Kapitel 5, insbesondere Folien 32–37 (Kommentare) und 39–45 (Verständlichkeit), PEP 8, PEP 257 sowie das Professorenfeedback vom 04.12.2026 (Schwerpunkt Kommentare, Docstrings, Quellcodedokumentation, Code-Reviews, statische und dynamische QS).

## 1. Sprache, Namen und Typen

- Python 3.12 (CI: aktuelle 3.12.x-Version; lokal geprüft mit 3.12.10); Formatierung nach PEP 8, Docstrings nach PEP 257.
- Klassen `PascalCase`, Funktionen, Methoden und Variablen `snake_case`, Konstanten `UPPER_CASE` (z. B. `SPERR_WARTEZEIT_SEKUNDEN`). Private Attribute und Hilfsfunktionen beginnen mit `_`.
- Deutschsprachige Fachbezeichner aus Anforderungen und Entwurf konsistent weiterverwenden (`Halle`, `Zeitfenster`, `buche`, `loesche_eigene`). Umlaute in Bezeichnern werden umschrieben (`ae`, `oe`, `ue`).
- Beschreibende Namen, keine unklaren Abkürzungen, keine magischen Zahlen: Werte mit Bedeutung erhalten eine benannte Konstante mit Begründungskommentar.
- Typannotationen an allen öffentlichen Funktionen, Methoden und Konstruktoren; `T | None` statt `Optional[T]`.

## 2. Zeilenlänge (Folie 39)

- Code höchstens **79 Zeichen** pro Zeile, Kommentare und Docstrings höchstens **72 Zeichen**.
- Automatische Prüfung über `pyproject.toml` (Ruff):
  - `E501` mit `line-length = 79`: jede Python-Zeile, also Code einschließlich eines Inline-Kommentars am Zeilenende;
  - `W505` mit `max-doc-length = 72`: Docstrings und **eigenständige** Kommentarzeilen (Zeilen, die nur aus einem Kommentar bestehen).
- Grenzen der automatischen Prüfung, im Review manuell zu kontrollieren (Checkliste C1):
  - **Inline-Kommentare am Zeilenende** prüft Ruff nur über die Gesamtzeile (≤ 79). Längere Begründungen gehören als eigenständiger Kommentar über die betreffende Zeile; dann greift W505.
  - **SQL-Dateien** (`schema.sql`) prüft Ruff nicht; Kommentare dort ebenfalls ≤ 72 Zeichen.
- Ausnahmen nur mit Begründung direkt am Ort. Beispiel: Die Passwort-Hashes in `schema.sql` sind unteilbare Werte und bleiben einzeilig.

## 3. Die vier Kommentararten (Folien 32–37)

1. **Modulkommentar** (als Modul-Docstring bzw. `--`-Kopf in SQL) am Dateianfang mit:
   - Modulname, Zweck und Verantwortung des Moduls;
   - `Autor:` Projektverantwortlicher (`waleedamd786`);
   - `Erstellt:` tatsächliches Erstellungsdatum laut Git-Historie, bei Überarbeitung zusätzlich `Überarbeitet:` mit Datum und Anlass;
   - `Bezug:` zugehörige REQ-, NFR-, ADR-IDs und Issues;
   - `KI-Unterstützung:` Werkzeug und Art der tatsächlichen Unterstützung sowie Prüfstatus. Unbekannte Angaben werden nicht erfunden.
2. **Docstrings** für Module, Klassen, Konstruktoren, öffentliche Funktionen und Methoden, auch abstrakte Schnittstellen. Einheitlich **Google-Stil**:
   - erste Zeile: kurze Zusammenfassung im Imperativ oder als Aussage, endet mit Punkt;
   - danach bei Bedarf Abschnitte `Args:`, `Returns:`, `Yields:`, `Raises:` sowie `Attributes:` bei Datenklassen;
   - Vorbedingungen und Nebenwirkungen nennen, wenn sie wesentlich sind (z. B. `id=None` vor dem Speichern, Transaktionsverhalten);
   - einfache private Hilfsfunktionen: ein einzeiliger Docstring genügt.
3. **Blockkommentare** vor komplexeren Abschnitten: Kontext, Begründung, Annahmen (z. B. warum die UNIQUE-Regel zusätzlich zur Verfügbarkeitsprüfung nötig ist).
4. **Inline-Kommentare** nur bei nicht intuitiven Operationen.

Kommentare erklären das **Warum**, nicht das Offensichtliche. Keine künstliche Kommentarmenge. Bei jeder Codeänderung werden betroffene Kommentare aktualisiert.

Beispiel (Google-Stil):

```python
def speichere(self, buchung: Buchung) -> Buchung:
    """Füge eine neue Buchung in einer Transaktion ein.

    Args:
        buchung: Neue Buchung mit ``id=None``.

    Returns:
        Eine neue Buchung mit der von SQLite vergebenen ID.

    Raises:
        ZeitfensterBelegtError: Wenn die UNIQUE-Regel verletzt ist.
    """
```

## 4. Verständlichkeit und Code Smells (Folien 39–45)

- Kurze, kohäsive Funktionen mit einer klaren Verantwortung; keine Wiederholungen, keine unnötige Komplexität.
- Kleine Duplikationen, die nur durch eine nicht entworfene Basisklasse vermieden werden könnten, bleiben zugunsten der Entwurfstreue bestehen (z. B. identische Konstruktoren der SQLite-Repositorys).
- Veraltete Kommentare und auskommentierter Code sind zu entfernen.

## 5. Architektur und Datenzugriff

- Routen verwenden Services, Services verwenden abstrakte Repositorys (ADR-01). SQL und Transaktionsdetails bleiben in `repositories/`.
- SQL-Parameter werden immer gebunden. Fremdschlüssel werden pro Verbindung aktiviert. Die UNIQUE-Regel (halle_id, datum, zeitfenster_nummer) und atomare Schreibvorgänge bleiben erhalten (ADR-02).
- Keine fest kodierte Zeitfensteranzahl in der Geschäftslogik; Konfiguration und Startdaten bleiben getrennt von fachlichen Regeln (ADR-03).
- Passwörter nur als Werkzeug-Hash. Im Repository stehen nur ausdrücklich fiktive Demo-Zugangsdaten, keine produktiven Geheimnisse.
- Fachliche Fehler (`fehler.py`) werden von technischen Datenbankfehlern (`sqlite3.Error`) unterschieden.

## 6. Qualitätssicherung

- Abhängigkeiten mit festen Versionen in `requirements.txt` (Laufzeit) und `requirements-dev.txt` (Werkzeuge); lokale Installation in `.venv`.
- Vor jeder Freigabe: `python -m ruff check .` und `python -m pytest --cov=hallenbuchung --cov-branch`, identisch zur CI.
- Statische QS mit der [Review-Checkliste](testing/review-checkliste.md); Befunde mit Datei, Zeile, Befund, Schweregrad und Korrektur protokollieren. Ein grüner Linter ersetzt kein Review. KI-Review und menschliche Prüfung werden getrennt ausgewiesen.
- Bei neuen Funktionen geeignete Tests im selben Pull Request; Testfälle mit ID, Anforderungsbezug und Orakel aus der Spezifikation in [testfaelle.md](testing/testfaelle.md). Testdatenbanken sind von der Anwendungsdatenbank getrennt.
- Abweichungen zwischen Entwurf und Code werden nachvollziehbar dokumentiert.

---

**KI-Nutzung:** Erstfassung mit ChatGPT anhand des Gesamtplans. Am 04.12.2026 von Claude Code (Opus) nach einem KI-unterstützten Review erweitert (Modulkopf, Google-Docstrings, Kommentararten, Zeilenlänge, Ruff-Konfiguration, QS-Ablauf). Fachliche Prüfung und Freigabe durch den Projektverantwortlichen stehen aus.
