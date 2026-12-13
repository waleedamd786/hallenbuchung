# Softwarearchitektur – HallenBuchung

**Status:** Freigegebener Architekturentwurf für v0.2, 03.12.2026. Grundlage ist die Anforderungsdokumentation aus v0.1. Die beiden UML-Diagramme und drei ADRs sind in diesem Arbeitsstand verknüpft. Der Projektverantwortliche hat das Architekturreview und die Freigabe am 03.12.2026 bestätigt. Die Architektur beschreibt die geplante Lösung, nicht bereits implementierte oder gemessene Eigenschaften.

## 1. Ausgangslage und Architekturziele

HallenBuchung ist eine Web-Anwendung, mit der Gäste und angemeldete Nutzer Hallen und deren freie Zeitfenster einsehen können. Angemeldete Nutzer können freie Zeitfenster buchen sowie eigene Buchungen ansehen und stornieren. Eine Doppelbuchung derselben Halle am selben Datum im selben Zeitfenster muss ausgeschlossen sein.

Der MVP umfasst REQ-01 bis REQ-05. REQ-06 bis REQ-08 (Registrierung, Hallenverwaltung, Bezahlung, E-Mail und Kartenansicht) bleiben außerhalb des Umfangs. Fünf feste Zeitfenster à 60 Minuten zwischen 17:00 und 22:00 Uhr bilden den Ausgangsstand. Anzahl und Uhrzeiten sollen als Daten gepflegt werden, nicht als fest programmierte Regeln.

Grundlagen: [Ziele](../requirements/03-ziele.md), [funktionale Anforderungen](../requirements/04-1-epics-user-stories.md), [Use Cases](../requirements/04-2-use-cases.md), [nichtfunktionale Anforderungen](../requirements/05-nfr.md).

## 2. Gewählter Architekturstil

Die Anwendung verwendet eine Schichtenarchitektur im Client-Server-Modell. Der Browser kommuniziert mit einer serverseitigen Flask-Anwendung, die als zusammenhängende Anwendung bereitgestellt wird (geschichteter Monolith). Die fachliche Logik wird von der Darstellung und dem Datenbankzugriff getrennt.

| Ebene | Verantwortung | Geplante Umsetzung |
|---|---|---|
| Client | Seiten anzeigen und Eingaben der Besucher entgegennehmen | Webbrowser |
| Präsentation | HTTP-Anfragen verarbeiten, Eingaben entgegennehmen, Services aufrufen und Ergebnisse darstellen | Flask-Routen in `routes.py`, Jinja-HTML-Vorlagen in `templates/` |
| Geschäftslogik | Anmeldung, Hallensuche, Verfügbarkeits- und Berechtigungsprüfung, Buchung und Stornierung | `services/` |
| Datenzugriff | Daten lesen und speichern; Datenbankoperationen und Transaktionen kapseln | `repositories/` |
| Persistenz | Nutzer, Hallen, Zeitfenster und Buchungen dauerhaft speichern | SQLite (`hallenbuchung.db`), `schema.sql` |

Die fachlichen Datenobjekte werden in `models.py` beschrieben. Die Initialisierung der Anwendung erfolgt über `create_app()` in `__init__.py`. Die genauen Klassen, Methoden und Datenstrukturen werden in v0.3 festgelegt.

### Abhängigkeitsrichtung

Browser → Präsentation → Geschäftslogik → Repository-Schnittstellen → SQLite-Repositorys → SQLite-Datenbank.

Die Präsentation greift nicht direkt auf SQLite zu. Die Services verwenden Repository-Schnittstellen, statt von konkreten SQLite-Implementierungen abhängig zu sein. Die SQLite-Repositorys implementieren diese Schnittstellen. Dadurch lässt sich die Geschäftslogik mit Testattrappen unabhängig von Browser und Datenbank prüfen (ADR-01, NFR-05).

## 3. Betrachtete Alternativen

| Architekturstil | Wartbarkeit | Testbarkeit | Entwicklungs- und Betriebsaufwand |
|---|---|---|---|
| Monolith ohne Schichtentrennung | Geringer bei wachsender Anwendung: Darstellung, Logik und Datenzugriff sind vermischt. | Fachlogik ist schwer isoliert prüfbar. | Zu Beginn gering; spätere Änderungen können aufwendiger sein. |
| Schichtenarchitektur als Monolith (gewählt) | Klare Zuständigkeiten; Änderungen bleiben möglichst lokal. | Services können unabhängig von Darstellung und konkreter Datenbank getestet werden. | Für das kleine Semesterprojekt überschaubar; zusätzliche Schnittstellen und Schichten erfordern etwas Strukturaufwand. |
| Microservices | Einzelne Dienste können unabhängig geändert werden, jedoch entstehen zusätzliche Schnittstellen und Abhängigkeiten. | Einzelne Dienste sind isoliert testbar; verteilte Integration ist aufwendiger. | Höher durch mehrere Prozesse, Netzwerkkommunikation und Bereitstellung. |

**Entscheidung und Begründung:** Die Schichtenarchitektur ist für den begrenzten Funktionsumfang und die Einzelentwicklung angemessen. Sie unterstützt insbesondere Testbarkeit und Änderbarkeit, ohne eine verteilte Dienstlandschaft aufzubauen.

**Trade-off:** Die Anwendung wird als Ganzes bereitgestellt und skaliert; einzelne fachliche Komponenten sind nicht unabhängig deploybar oder skalierbar. Der zusätzliche Schicht- und Schnittstellenaufwand wird zugunsten der Wartbarkeit und Testbarkeit akzeptiert. Für die geplante Demonstrationsanwendung wird keine eigenständige Skalierung einzelner Dienste benötigt. Eine Eignung für produktiven Betrieb unter hoher Last ist damit nicht nachgewiesen.

## 4. Komponentensicht

Das folgende UML-Komponentendiagramm visualisiert die geplante Komponentenstruktur.

![UML-Komponentendiagramm – HallenBuchung](komponenten.drawio.svg)

[Komponentendiagramm als SVG öffnen](komponenten.drawio.svg).

**Anforderungsbezug:** REQ-01 bis REQ-05, UC-01 bis UC-09, NFR-01 bis NFR-06.

Es stellt die folgenden logischen Komponenten und ihre bereitgestellten bzw. benötigten Schnittstellen dar. Die Komponenten sind Teile derselben Flask-Anwendung, keine unabhängig deployten Microservices.

| Komponente | Aufgabe | Bereitgestellte Schnittstelle (Entwurfsname) | Benötigte Schnittstellen | Anforderungsbezug |
|---|---|---|---|---|
| Web-Oberfläche | Eingaben, HTTP-Routen, HTML-Ansichten und Rückmeldungen | HTTP-Oberfläche | AnmeldungService, HallenService, BuchungService | REQ-01 bis REQ-05; UC-01 bis UC-09 |
| Anmeldung | Zugangsdaten prüfen und Nutzeridentität ermitteln | AnmeldungService | NutzerRepository | REQ-01; UC-01; NFR-03 |
| Hallen | Hallen anzeigen und nach Stadt oder Postleitzahl filtern; Zeitfenster und Belegungsstatus ermitteln | HallenService | HalleRepository, ZeitfensterRepository, BuchungRepository | REQ-02, REQ-03; UC-02, UC-03, UC-08, UC-09; NFR-01, NFR-06 |
| Buchung | Verfügbarkeit prüfen, buchen, eigene Buchungen anzeigen und stornieren | BuchungService | HalleRepository, ZeitfensterRepository, BuchungRepository | REQ-04, REQ-05; UC-04 bis UC-07; NFR-02, NFR-04, NFR-05, NFR-06 |
| Datenzugriff | Daten lesen und schreiben; Integritätsregeln beim Speichern durchsetzen | NutzerRepository, HalleRepository, ZeitfensterRepository, BuchungRepository | SQLite über Python `sqlite3` | REQ-01 bis REQ-05; NFR-01, NFR-04, NFR-06 |

**Änderungsvermerk 13.12.2026 (#40, R40-04):** UC-09 „Nach Postleitzahl suchen“ (REQ-02.3 bis REQ-02.5, nachträgliche Erweiterung #73 vom 07.12.2026) ist im Anforderungsbezug ergänzt. Die Architektur selbst ist unverändert: keine neue Komponente, Schnittstelle oder Schicht, und das Komponentendiagramm gilt weiter. Die Suche verwendet die vorhandenen Komponenten in der bestehenden Abhängigkeitsrichtung:
- **Web-Oberfläche:** Route `start` mit dem GET-Parameter `plz` in `routes.py`, Suchfeld in `start.html`.
- **Hallen:** `pruefe_postleitzahl` und `HallenService.hallen_anzeigen(stadt, plz)` in `services/hallen_service.py`.
- **Datenzugriff:** `HalleRepository.liste(stadt, plz)` in `repositories/schnittstellen.py`, mit gebundenen Parametern umgesetzt in `SqliteHalleRepository.liste` (`repositories/sqlite_repository.py`).

Die Zeile „Datenzugriff“ führt wie bisher nur Anforderungen, keine Use Cases.

Die Namen außer `BuchungService` und `BuchungRepository` sind vorgeschlagene Schnittstellennamen zur Konkretisierung des Gesamtplans. Sie werden bei der Erstellung des Diagramms und im Detailentwurf konsistent übernommen bzw. abgestimmt.

Das Komponentendiagramm verwendet bereitgestellte Schnittstellen als Lollipop und benötigte Schnittstellen als Socket. Ein Browserzugriff erfolgt über die HTTP-Oberfläche. Die Web-Oberfläche entnimmt die Nutzeridentität der serverseitig geprüften Flask-Session; geschützte Buchungsfunktionen setzen eine gültige Anmeldung voraus. Die Berechtigung für eigene Buchungen wird in der Geschäftslogik geprüft, nicht allein durch das Ausblenden von UI-Elementen.

## 5. Verteilungssicht

Das folgende UML-Verteilungsdiagramm zeigt zwei Ausführungsknoten und den Kommunikationspfad zwischen ihnen.

![UML-Verteilungsdiagramm – HallenBuchung](verteilung.drawio.svg)

[Verteilungsdiagramm als SVG öffnen](verteilung.drawio.svg).

**Anforderungsbezug:** REQ-01 bis REQ-05; unterstützt NFR-01, NFR-04 durch serverseitigen lokalen Datenzugriff.

| Knoten | Darauf ausgeführte bzw. gespeicherte Elemente |
|---|---|
| Rechner des Nutzers | Webbrowser |
| Server (für die Demonstration ggf. derselbe physische Rechner) | Python-Laufzeit, Flask-Anwendung, SQLite-Datenbankdatei `hallenbuchung.db` |

Der Browser kommuniziert mit der Flask-Anwendung über HTTP in der lokalen Demonstrationsumgebung. Die Anwendung greift lokal über `sqlite3` auf die Datenbankdatei zu; ein eigenständiger Datenbankserver ist nicht erforderlich. Ein öffentlich erreichbarer Produktivbetrieb würde weitere Sicherheits- und Betriebsmaßnahmen erfordern, insbesondere HTTPS. Diese sind nicht Bestandteil des aktuellen Demonstrationsumfangs.

## 6. Architekturmaßnahmen für Qualitätsanforderungen

| Qualitätsanforderung | Vorgesehene Architekturmaßnahme | Späterer Nachweis |
|---|---|---|
| NFR-01 – Zeitverhalten | Lokaler SQLite-Zugriff und gezielte Abfrage der Belegung nach Halle und Datum (ADR-02). | Anzeige innerhalb von höchstens 1 Sekunde unter definierten Messbedingungen prüfen. |
| NFR-02 – Bedienbarkeit | Kurzer Buchungsablauf in der Web-Oberfläche, keine zusätzliche verpflichtende Bestätigungsseite. | Höchstens 3 Klicks nach Anmeldung; Ausgangspunkt und Zählweise im UI-/Testentwurf festlegen. |
| NFR-03 – Sicherheit | Passwörter werden mit `generate_password_hash` aus Werkzeug gehasht; beim Anmelden erfolgt der Vergleich mit `check_password_hash`. Keine Klartextpasswörter in der Datenbank. | Speicherung und Anmeldung anhand der Testkonten prüfen. |
| NFR-04 – Korrektheit | Zentrale Konfliktprüfung im BuchungService; Eindeutigkeitsregel für Halle, Datum und Zeitfenster in SQLite (ADR-02). | Bei zwei gültigen gleichzeitigen Buchungsversuchen für dasselbe freie Zeitfenster wird genau eine Buchung gespeichert (u. a. TC-21 für die Eindeutigkeitsregel). |
| NFR-05 – Testbarkeit | Trennung der Schichten und Verwendung von Repository-Schnittstellen (ADR-01). | Mindestens 80 % Zweigüberdeckung im BuchungService messen. |
| NFR-06 – Änderbarkeit | Zeitfenster mit Nummer, Beginn und Ende als Daten speichern; Anzeige und Gültigkeitsprüfung aus gespeicherten Zeitfenstern ableiten (ADR-03). | Andere Zeitfenster durch geänderte Startdaten und angepasste Tests ohne Änderung an Klassen oder Methoden nachweisen. |

Die sechs [Qualitätsszenarien QS-01 bis QS-06](qualitaetsszenarien.md) konkretisieren die Auslöser, erwarteten Reaktionen und messbaren Reaktionsmaße und verknüpfen diese mit den vorgesehenen Taktiken und dem Architekturmuster. Die Ergänzung steht zur fachlichen Prüfung; die bisherige Architekturfreigabe bleibt unverändert.

Die Maßnahmen unterstützen die NFRs, ersetzen aber keinen Nachweis. Die genaue Ausgestaltung der Tests erfolgt in den späteren Phasen.

### Schutz vor Doppelbuchungen

Eine vorherige Verfügbarkeitsprüfung allein reicht bei konkurrierenden Buchungsanfragen nicht aus. Die Datenbank erhält deshalb eine Eindeutigkeitsregel für die Kombination aus Halle, Datum und Zeitfenster. Das Repository speichert die Buchung transaktional. Wird die Eindeutigkeitsregel verletzt, darf keine weitere Buchung angelegt werden; die Geschäftslogik liefert eine entsprechende Rückmeldung an die Oberfläche. Andere Datenbankfehler sind davon zu unterscheiden. Die genaue Ausnahmebehandlung wird im Detailentwurf festgelegt.

## 7. Architekturentscheidungen (ADRs)

| ID | Entscheidung | Zugeordnete NFRs | Anforderungs- und Zielbezug |
|---|---|---|---|
| [ADR-01](adr/ADR-01-schichten.md) | Schichtenarchitektur statt Geschäftslogik direkt in den Seiten | NFR-05 | REQ-01 bis REQ-05; unterstützt Z-0 |
| [ADR-02](adr/ADR-02-sqlite.md) | SQLite mit Eindeutigkeitsregel für Halle, Datum und Zeitfenster | NFR-04, NFR-01 | REQ-03, REQ-04; Z-1, Z-3, Z-3.1 |
| [ADR-03](adr/ADR-03-zeitfenster.md) | Zeitfenster als Daten statt fest im Programmcode | NFR-06 | REQ-03, REQ-04; unterstützt Z-1 und Z-2 |

Die drei ADRs sind separat im Ordner `adr/` mit Kontext, betrachteten Alternativen, Entscheidung, Status und positiven sowie negativen Konsequenzen dokumentiert. Sie stehen nach der fachlichen Freigabe auf „Akzeptiert“. Die technischen Nachweise folgen in späteren Phasen.

Eine spätere Änderung des Zeitfenstermodells ist kein Bestandteil dieses Architekturentwurfs. Die fünf einstündigen Zeitfenster bleiben gültig. Der Nachweis der Änderbarkeit bleibt unabhängig davon vorgesehen, ob das im Gesamtplan beschriebene Änderungsbeispiel CR-01 später tatsächlich umgesetzt wird.

## 8. Querverweise und Architekturreview

- [Traceability-Matrix](../traceability.md): Architekturzuordnungen zu allen fünf Must-Anforderungen und sechs NFRs ergänzt.
- Beide UML-Diagramme sind in Abschnitt 4 und 5 eingebunden; die Kontrolle der Diagramme wurde vom Projektverantwortlichen bestätigt.
- Drei ADR-Dateien sind in Abschnitt 7 verlinkt; fachliche Freigabe und Statuswechsel sind dokumentiert.
- Anforderungen aus v0.1 bleiben unverändert. Detailentwurf, Implementierung und technische Qualitätsnachweise sind Gegenstand der folgenden Phasen.

## Quellen

- HallenBuchung – Gesamtplan und Schritt-für-Schritt-Anleitung, Stand 28.11.2026, S. 12–13 (Architektur) sowie S. 3–4 (Technik).
- Offizielle Projektaufgabe Software Engineering WS 2026/27, Kai Petersen, HS Flensburg, S. 2, Artefakt 2 (Architektur).
- Anforderungsdokumentation von HallenBuchung, v0.1 (siehe Querverweise).

---

**KI-Nutzung:** ChatGPT unterstützte am 03.12.2026 bei der Formulierung des Architekturentwurfs auf Grundlage des Claude-Gesamtplans und der vorhandenen Anforderungsdokumentation. Ergänzt wurden die konkreten Verantwortlichkeiten, vorgeschlagene Schnittstellennamen und Maßnahmen zur Umsetzung der NFRs. ChatGPT unterstützte zusätzlich bei der Einbindung der UML-Diagramme und ADRs und beim Abgleich mit der Traceability-Matrix. Der Projektverantwortliche hat die Eigenprüfung, die Diagrammkontrolle und die fachliche Freigabe am 03.12.2026 bestätigt. ChatGPT unterstützte bei der anschließenden Aktualisierung der Statusangaben. ChatGPT ergänzte die Querverweise zu den Qualitätsszenarien; diese Ergänzung ist noch fachlich zu prüfen. Details: [KI-Nutzungsdokumentation](../ki-nutzung.md).
