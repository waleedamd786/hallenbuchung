# Review-Checkliste – statische Qualitätssicherung

**Stand:** 05.12.2026 (Issues #31, #35). Grundlage: [Coding-Standard](../coding-standard.md), Vorlesung Kapitel 5 (Folien 32–37, 39–45), CLAUDE.md, [Detailentwurf](../design/entwurf.md), ADR-01 bis ADR-03.

Diese Datei ist eine **leere, wiederverwendbare Vorlage** mit 36 Prüfpunkten (A1 bis I3). Ausgefüllte Bewertungen stehen im jeweiligen Reviewprotokoll, z. B. [reviewprotokoll-25-31.md](reviewprotokoll-25-31.md). Die Checkliste wird für jedes Feature vor der Freigabe angewendet. Jeder Punkt erhält ein Urteil (erfüllt / nicht erfüllt / nicht anwendbar) und bei Abweichung eine Befund-ID im zugehörigen Reviewprotokoll. Es wird angegeben, ob die Prüfung KI-unterstützt oder durch den Projektverantwortlichen erfolgte.

## A. Verständlichkeit

- [ ] A1 Jede Funktion hat eine klar erkennbare, einzelne Verantwortung und ist kurz.
- [ ] A2 Ablauf ohne Kommentar nachvollziehbar; keine unnötige Verschachtelung oder Komplexität.
- [ ] A3 Keine magischen Zahlen oder Zeichenketten; benannte Konstanten mit Begründung.

## B. Kommentararten und Docstrings

- [ ] B1 Modulkommentar mit Modulname, Zweck/Verantwortung, Autor, tatsächlichem Erstellungsdatum, REQ/NFR/ADR-Bezug, KI-Unterstützung.
- [ ] B2 Docstrings (Google-Stil) für Klassen, Konstruktoren, öffentliche Funktionen und Methoden, auch abstrakte Schnittstellen.
- [ ] B3 `Args`, `Returns`, `Yields`, `Raises` vollständig und korrekt; Vorbedingungen und Nebenwirkungen genannt.
- [ ] B4 Blockkommentare begründen Entscheidungen, Annahmen, Transaktionen und Integritätsregeln.
- [ ] B5 Inline-Kommentare nur bei nicht intuitiven Operationen; sie erklären das Warum.
- [ ] B6 Keine veralteten, falschen oder redundanten Kommentare.

## C. Coding-Standard und Namenskonventionen

- [ ] C1 PEP 8 / PEP 257; Python-Codezeilen einschließlich Inline-Kommentaren ≤ 79 Zeichen (Ruff E501); Docstrings und eigenständige Kommentare ≤ 72 Zeichen (Ruff W505; Inline-Kommentare prüft W505 nicht); SQL-Kommentare manuell auf ≤ 72 Zeichen geprüft; Ausnahmen begründet.
- [ ] C2 `PascalCase` Klassen, `snake_case` Funktionen und Variablen, `UPPER_CASE` Konstanten, `_` für Privates.
- [ ] C3 Deutsche Fachbezeichner konsistent zu Anforderungen und Entwurf; keine unklaren Abkürzungen.
- [ ] C4 Typannotationen an allen öffentlichen Schnittstellen.

## D. Code Smells

- [ ] D1 Keine Wiederholungen, die ohne Entwurfsänderung vermeidbar sind.
- [ ] D2 Keine überlangen Methoden oder unklaren Verantwortlichkeiten.
- [ ] D3 Keine implizite Kopplung (z. B. Spaltennamen an Feldnamen über `**dict(row)`).

## E. Fehlerbehandlung und Ressourcen

- [ ] E1 Fachliche Fehler (`fehler.py`) sind von technischen Fehlern (`sqlite3.Error`) getrennt.
- [ ] E2 Ausnahmen werden nicht verschluckt; die Ursache bleibt erhalten (`raise … from exc`).
- [ ] E3 Verbindungen werden in jedem Fall geschlossen; Transaktionen werden bei Fehlern zurückgerollt.
- [ ] E4 Keine falsche Erfolgsmeldung bei technischen Fehlern.

## F. Datenbankintegrität und Sicherheit

- [ ] F1 Alle SQL-Parameter gebunden; kein SQL außerhalb von `repositories/`.
- [ ] F2 `PRAGMA foreign_keys = ON` pro Verbindung.
- [ ] F3 UNIQUE (halle_id, datum, zeitfenster_nummer) und atomare Schreibvorgänge erhalten.
- [ ] F4 CHECK-Regeln für Datum (gültiger Kalendertag) und Uhrzeiten (HH:MM, Beginn < Ende).
- [ ] F5 Passwörter nur als nachweislich gültiger Werkzeug-Hash; nur fiktive Demo-Zugangsdaten.
- [ ] F6 Eigentümerprüfung serverseitig in derselben Anweisung wie die Änderung.

## G. Architektur- und Entwurfstreue

- [ ] G1 Schichten Routen → Services → abstrakte Repositorys → SQLite (ADR-01).
- [ ] G2 Klassen, Methodensignaturen und Datenmodell entsprechen dem Klassendiagramm und ER-Diagramm.
- [ ] G3 Zeitfenster nur aus Startdaten (ADR-03); keine fest kodierte Anzahl.
- [ ] G4 Abweichungen vom Entwurf sind begründet und dokumentiert.

## H. Statische Codeanalyse (Ruff)

- [ ] H1 `python -m ruff check .` mit Projektkonfiguration (`pyproject.toml`) ohne Befunde.
- [ ] H2 Keine pauschal deaktivierten Regeln, keine `noqa` ohne Begründung.
- [ ] H3 Optionaler erweiterter Lauf (z. B. `D`, `PL`, `SIM`, `RUF`) ausgewertet und bewertet; ein grüner Linter ersetzt kein Review.

## I. Tests und Traceability

- [ ] I1 Zu jeder Änderung passende Tests mit ID, Anforderungsbezug und Orakel aus der Spezifikation.
- [ ] I2 Alle Tests bestehen; Zeilen- und Zweigüberdeckung getrennt ausgewiesen.
- [ ] I3 Traceability, KI-Nutzung und CHANGELOG aktualisiert; nur vorhandene Artefakte eingetragen.

## J. Web, Session und Formulare (ergänzt 06.12.2026, #26)

- [ ] J1 Jedes zustandsändernde Formular (POST) ist durch ein CSRF-Token geschützt; Anfragen ohne gültiges Token werden abgewiesen.
- [ ] J2 Die Session enthält als einzige Identitätsangabe die Nutzer-ID und wird bei Anmeldung und Abmeldung vollständig geleert.
- [ ] J3 Keine Geheimnisse im Repository; der `SECRET_KEY` kommt nur aus der Umgebung, ohne festen oder zufälligen Ersatzwert.
- [ ] J4 Fehlgeschlagene Anmeldungen erhalten eine neutrale Meldung; unbekannte Konten sind weder an der Meldung noch an einem fehlenden Hashvergleich erkennbar.
- [ ] J5 Keine Passwort-Hashes oder internen Fehlerdetails in Templates und Antworten; Jinja-Autoescaping aktiv.
- [ ] J6 Keine offenen Weiterleitungen über frei übergebene Ziele (z. B. `next`).

---

**KI-Nutzung:** Checkliste erstellt mit Claude Code (Opus) am 05.12.2026 auf Grundlage von CLAUDE.md und Coding-Standard; Abschnitt J am 06.12.2026 für #26 ergänzt. Prüfung durch den Projektverantwortlichen steht aus.
