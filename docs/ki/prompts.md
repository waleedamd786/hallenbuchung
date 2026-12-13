# Promptprotokoll

Dieses Protokoll enthält Prompts im **Originalwortlaut**. Prompts, deren Wortlaut nicht erhalten ist, stehen im [KI-Protokoll](../ki-nutzung.md) nur als „Prompt sinngemäß“, also als Rekonstruktion.

## P-01 – Markdown-Dateien und Lesefassung

**Datum:** 30.11.2026  
**Werkzeug:** ChatGPT

Wortlaut der letzten beiden Nutzeranfragen zum Auftrag:

> erstellete hier nicht die md dattein

> Dateien zum herunterladen und zusätzlich pdf damit ich mir das durchlesen kann

Kontext: Die zuvor genannten sieben Markdown-Dateien für HallenBuchung sollen auf Grundlage des aktuellen Claude-Gesamtplans und der offiziellen Projektaufgabe erstellt werden.

Ergebnis: Sieben Markdown-Entwürfe, dieses ergänzende Promptprotokoll und eine gemeinsame PDF-Lesefassung. Keine Interviews, Implementierungen oder eigenen Prüfungen des Studierenden werden als durchgeführt behauptet.

Frühere Originalprompts (insbesondere an Claude) sind noch durch den Studierenden nachzutragen.

**Nachtrag 14.12.2026 (#41):** Der letzte Satz war der Stand vom 30.11.2026. Inzwischen gilt:

- **Claude-Gesamtplan vom 28.11.2026:** Der Originalprompt und der vollständige Plantext sind **nicht erhalten**. Der Plan wurde im Chat bereitgestellt und mit ChatGPT ausgewertet. Es gibt keine Rekonstruktion.
- **ChatGPT ab dem 30.11.2026:** Außer P-01 sind keine Originalprompts erhalten.
- **Claude Code ab dem 04.12.2026:** Ausgewählte Originalaufträge stehen unten (P-02 bis P-24).

## Originalaufträge an Claude Code (P-02 bis P-24)

**Quelle und Auswahl:**

- Die Auszüge stammen aus dem lokalen Sitzungsprotokoll von Claude Code. Es ist nicht Teil des Repositorys.
- Claude Code hat die Auszüge am 14.12.2026 (#41) im Auftrag des Projektverantwortlichen ausgewählt und übernommen.
- Aufgenommen ist je Auftrag der Anfang oder ein kennzeichnender Abschnitt im Originalwortlaut. Ausgelassene Stellen sind mit „[…]“ markiert.
- Vollständige Aufträge und Sitzungsverläufe sind nicht übernommen.
- Entfernt sind persönliche Angaben wie Benutzer- und Kontonamen, E-Mail-Adressen und lokale Pfade. Zugangsdaten oder Geheimnisse enthielten die Auszüge nicht.
- Die Zeitangaben sind Ortszeit (MEZ), umgerechnet aus den UTC-Zeitstempeln des Protokolls.

**Herkunft des Wortlauts:** Der Projektverantwortliche hat die Aufträge in Claude Code eingefügt. Ob ein Auftragstext vorher mit ChatGPT vorformuliert wurde, ist je Auftrag nicht dokumentiert. Für Issue- und Commit-Beschreibungen hat der Projektverantwortliche die Nutzung von ChatGPT angegeben ([KI-Protokoll](../ki-nutzung.md#weitere-chatgpt-nutzung-ab-04122026)).

**Arbeitsmodi:**

- P-02 bis P-07 entstanden im Plan- bzw. manuellen Modus.
- Ab P-08 lief Claude Code im Auto-Modus.
- Einzelheiten stehen im [KI-Protokoll](../ki-nutzung.md#arbeitsmodi-von-claude-code).

### P-02 – Review des Datenzugriffs (#25, #31, #35)

**Datum:** 04.12.2026, 21:05 · **Werkzeug:** Claude Code (Opus 5.5), Planmodus

> Lies zuerst CLAUDE.md und die vorhandene Projektdokumentation. […]
>
> Mein Professor hat mir am 04.12.2026 empfohlen, besonders auf Kommentare, Docstrings, Quellcodedokumentation, Code-Reviews sowie statische und dynamische Qualitätssicherung zu achten.
>
> Führe deshalb zunächst ein systematisches Review des vorhandenen Quellcodes durch. […]
>
> Erstelle einen deutschsprachigen Prüfbericht mit folgenden Angaben:
> - Dateipfad und Zeilennummer
> - Konkreter Befund
> - Schweregrad
> - Begründung
> - Verbesserungsvorschlag

### P-03 – Freigabe der Überarbeitung (#25, #31)

**Datum:** 04.12.2026, 21:22 · **Werkzeug:** Claude Code (Opus 5.5)

> Ich habe deinen Prüfbericht ausgewertet und erteile die Freigabe zur Überarbeitung des vorhandenen Codes. […]
>
> - Verwende den Google-Docstring-Stil mit Args, Returns, Yields und Raises, soweit relevant.
> - Berücksichtige alle vier Kommentararten aus der Vorlesung: Inline-Kommentare, Blockkommentare, Docstrings und Modulkommentare. […]
> - Zeilenlänge: 79 Zeichen für Code und 72 für Kommentare und Docstrings. Begründe notwendige Ausnahmen.
> - Konfiguriere Ruff mit einer Zeilenlänge von 79 Zeichen und der Regel E501, damit diese Vorgabe automatisch überprüft wird. […]
>
> Grundlage: Vorlesung Kapitel 5, insbesondere Folien 32–37 und 39–45, sowie das persönliche Professorenfeedback vom 04.12.2026.

### P-04 – Abschließender Review- und Verbesserungsplan (#25, #31, #35)

**Datum:** 05.12.2026, 16:33 · **Werkzeug:** Claude Code (Opus 5.5), Planmodus

> # Abschließender Review- und Verbesserungsplan – HallenBuchung
>
> Erstelle einen vollständigen, priorisierten Plan für die abschließende Überarbeitung des aktuellen Projektstands.
>
> ## 1. Verbindliche Regeln
>
> - Keine Dateien verändern. […]
> - Keine neuen funktionalen Anforderungen implementieren.
> - Keine unnötigen Refactorings oder Umstrukturierungen. […]

### P-05 – Umsetzung im manuellen Modus (K1–K9)

**Datum:** 05.12.2026, 17:08 · **Werkzeug:** Claude Code (Opus 5.5), manueller Modus

> 1. Bleibe im manuellen Modus.
> 2. Bearbeite weiterhin den Branch `datenbank-repositories`.
> 3. Zeige mir vor jeder Änderung den geplanten Diff. Warte auf meine Freigabe.
> 4. Keine Commits, keine Pushes und kein Merge.
> 5. Ändere ausschließlich die genannten Dateien und keine fachlichen Anforderungen. […]
>
> - Menschliche Quellcodeprüfung und formale Inspektion weiterhin als ausstehend kennzeichnen, solange sie nicht tatsächlich durchgeführt wurden.

### P-06 – Begonnene menschliche Quellcodeprüfung (#25, #31)

**Datum:** 06.12.2026, 01:33 bis 11:54 · **Werkzeug:** Claude Code (Opus 5.5), manueller Modus

> Wir beginnen jetzt mit der persönlichen menschlichen Quellcodeprüfung. […]
>
> 1. Wir prüfen alle 36 Prüfpunkte von A1 bis I3. […]
> 7. Trage nichts eigenständig in die Spalte „Menschliche Prüfung“ ein.
> 8. Warte nach jedem Prüfpunkt auf meine persönliche Entscheidung.

Urteil des Projektverantwortlichen zu A1, 06.12.2026, 01:35:

> Mein Urteil für A1: erfüllt mit Anmerkung. […] Die Methode `speichere` ist mit 35 Rumpfzeilen die längste Funktion und stellt einen Grenzfall hinsichtlich der Kürze dar. […] Eine zweite, unabhängige Verantwortung ist daher nicht erkennbar.
>
> Bitte noch nichts in die Datei eintragen. […]

Fortsetzung am 06.12.2026, 11:54:

> Wir haben entschieden, die vollständige Einzelprüfung aller 36 Reviewpunkte nicht durchzuführen. Stattdessen machen wir eine kompakte menschliche Prüfung der wichtigsten kritischen Codebereiche. […]
>
> Bitte kontrolliere zunächst ausschließlich lesend folgende Bereiche: […]

Einordnung im [KI-Protokoll](../ki-nutzung.md#stand-der-eigenen-prüfungen-statusnachtrag-14122026).

### P-07 – Implementierungsplan Issue #26

**Datum:** 06.12.2026, 15:20 · **Werkzeug:** Claude Code (Opus 5.5), Planmodus

> # Issue #26 – REQ-01: Finaler Implementierungsplan
>
> Die Bestandsaufnahme ist abgeschlossen. Die sechs Entscheidungen des Projektverantwortlichen liegen jetzt verbindlich vor.
>
> ## 1. Verbindliche Entscheidungen
>
> 1. CSRF-Schutz: Flask-WTF.
> 2. Abmelden: Ja, als ergänzende Funktion.
> 3. E-Mail-Normalisierung: Leerzeichen entfernen und Kleinschreibung.
> 4. Fehlermeldung: Eine neutrale Meldung für unbekannte E-Mail und falsches Passwort.
> 5. SECRET_KEY: Ausschließlich über eine Umgebungsvariable; Tests dürfen eine eigene Testkonfiguration verwenden.
> 6. Weiterleitung: Vorläufige Startseite, bis Issue #27 die Hallenübersicht implementiert.

### P-08 – Vollständiger Arbeitsauftrag Issue #26

**Datum:** 06.12.2026, 22:59 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Deine Aufgabe ist es, Issue #26 vollständig abzuschließen. Die Implementierung ist bereits vorhanden und committed. Du sollst den bestehenden Stand unabhängig überprüfen, notwendige Verbesserungen durchführen, alle möglichen Tests ausführen, Fehler selbstständig beheben und die gesamte zugehörige Dokumentation aktualisieren.
>
> Arbeite selbstständig im Auto-Modus. Frage nicht nach Freigabe für gewöhnliche Entwicklungs-, Review- und Testschritte.
>
> **Wichtig:** Commit, Push, Pull Request und Merge erfolgen erst nach meiner ausdrücklichen Freigabe.

### P-09 – Issue #27 (REQ-02)

**Datum:** 06.12.2026, 23:37 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Arbeite selbstständig im Auto-Modus. Analysiere zunächst den vorhandenen Projektstand, implementiere die gesamte Anforderung, führe ein systematisches Code Review durch, teste die Anwendung und aktualisiere sämtliche betroffenen Dokumentationen.
>
> Keine unnötigen Zwischenfragen. Keine kleinteiligen Freigaben während der Implementierung. […]
>
> Falls der Zugriff nicht möglich ist, verwende die verbindlichen Projektanforderungen in den vorhandenen Dokumenten […]

### P-10 – Issue #28 (REQ-03)

**Datum:** 07.12.2026, 00:15 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Du übernimmst eigenständig:
> - Projektanalyse
> - Implementierung
> - Unit- und Integrationstests […]
> - Performance-Messung NFR-01
> - Browser-Akzeptanztest AT-03
> - Systematisches Code Review […]
> - Commit und Push
> - Abschlussbericht
>
> Arbeite im Auto-Modus. Stelle keine unnötigen Zwischenfragen.

### P-11 – Issue #29 (REQ-04)

**Datum:** 07.12.2026, 00:42 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> 4. Prüfung von Doppelbuchungen und gleichzeitigen Anfragen.
> 5. NFR-02, NFR-04, NFR-05 und NFR-06 nachweisen.
> 6. Automatisierter Browser-Akzeptanztest AT-04. […]
>
> Arbeite im Auto-Modus. Stelle keine unnötigen Zwischenfragen.
>
> Ich möchte die technische Arbeit vollständig an dich übergeben.

### P-12 – Issue #29, REQ-04.4

**Datum:** 07.12.2026, 10:46 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> **Ein Issue – ein vollständiger Arbeitsauftrag.**
>
> Du übernimmst die Implementierung, Dokumentation, Reviews und sämtliche technischen Tests selbstständig. Ich möchte am Ende nur noch den Pull Request erstellen, den Merge durchführen und das Issue schließen. […]
>
> Alle folgenden Entscheidungen sind vom Projektverantwortlichen freigegeben.
>
> ### A. Zeitzone und Abhängigkeit
>
> - Verbindliche Anwendungszeitzone: `Europe/Berlin`. […]

### P-13 – Issue #30 (REQ-05)

**Datum:** 07.12.2026, 19:15 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Die tatsächlichen Projektdateien sind maßgeblich. Keine Anforderungen erfinden. […]
>
> Die Nutzer-ID darf ausschließlich aus der gültigen Flask-Session stammen.
>
> Es dürfen keine fremden Buchungen angezeigt werden.

### P-14 – Issue #71 (reale Hallen)

**Datum:** 07.12.2026, 20:13 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> - Arbeitsmodus: selbstständige Umsetzung im Auto-Modus […]
>
> Recherchiere 30 zusätzliche, tatsächlich existierende Sporthallen in Schleswig-Holstein. […]
>
> Die regionale Verteilung darf begründet angepasst werden, sofern insgesamt 30 verifizierte reale Hallen aufgenommen […]

### P-15 – Issue #73 (Postleitzahlsuche)

**Datum:** 07.12.2026, 21:08 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Die Postleitzahlsuche ist eine nachträglich vom Projektverantwortlichen freigegebene Erweiterung der Hallenübersicht.
>
> Ergänze die bestehende Anforderung REQ-02 um geeignete, eindeutig identifizierbare und testbare Teilanforderungen.

### P-16 – Issue #75 (Webdesign)

**Datum:** 07.12.2026, 22:00 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Ziel ist eine hochwertige, moderne, sportliche und benutzerfreundliche Webanwendung, die bei der Projektvorführung einen professionellen Eindruck vermittelt. […]
>
> Die vorhandene Geschäftslogik, Sicherheit, Datenbank und Softwarearchitektur müssen erhalten bleiben.

### P-17 – Issue #34 (Unit-Tests)

**Datum:** 09.12.2026, 23:41 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Prüfe die tatsächliche Aufgabenbeschreibung und die Akzeptanzkriterien von Issue #34, sofern Zugriff möglich ist.
>
> Falls kein Zugriff auf den Issue-Inhalt besteht, melde dies ausdrücklich. Keine unbekannten Akzeptanzkriterien erfinden.

### P-18 – Issue #35 (Integrationstests)

**Datum:** 10.12.2026, 00:10 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Falls der Issue-Text aufgrund des privaten Repositorys und fehlender GitHub-CLI nicht abrufbar ist, dokumentiere diese Einschränkung ausdrücklich. Keine unbekannten Akzeptanzkriterien erfinden.

### P-19 – Issue #36 (Akzeptanztests)

**Datum:** 10.12.2026, 08:49 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> # Arbeitsauftrag – Issue #36: Akzeptanztests durchführen […]
>
> - Ursprüngliche Aufgabenbeschreibung von #36 berücksichtigen, sofern verfügbar.
> - Anforderungen, Akzeptanzkriterien, Use Cases und vorhandene Akzeptanztestdokumentation prüfen.

### P-20 – Issue #37 (Testabdeckung)

**Datum:** 10.12.2026, 22:35 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Die globale Coverage darf nicht als alleiniger Nachweis für NFR-05 verwendet werden. […]
>
> Keine künstliche Erhöhung der Coverage durch Ausschlüsse, Änderungen der Messkonfiguration oder fachlich sinnlose Tests.

### P-21 – Issue #38 (Testbericht)

**Datum:** 10.12.2026, 23:33 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Fehlende Inhalte sinnvoll ergänzen. Unterscheide zwischen geplanten Verfahren und tatsächlich durchgeführten Verfahren.
>
> Keine nicht durchgeführten Tests oder Testverfahren als durchgeführt darstellen.

### P-22 – Issue #39 (Release v0.9)

**Datum:** 10.12.2026, 23:58 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Die Implementierungs- und Testphase ist weitgehend abgeschlossen. […]
>
> - GitHub Actions erfolgreich, sofern einsehbar.
> - Genaue Aufgabenstellung und Akzeptanzkriterien von Issue #39, sofern zugänglich. […]
>
> Falls der Originaltext von #39 nicht abrufbar ist, dokumentiere diese Einschränkung.

### P-23 – Issue #40 (Traceability)

**Datum:** 13.12.2026, 23:28 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> Originalbeschreibung:
>
> „Anforderungen bis zur Architektur, zum Entwurf, zum Code und zu den Testfällen nachvollziehbar verknüpfen.“ […]
>
> Keine vollständige Neuanalyse bereits abgeschlossener Implementierungsarbeiten. […]
>
> Bewahre korrekte vorhandene Inhalte.

### P-24 – Issue #41 (KI-Nutzung)

**Datum:** 14.12.2026, 00:27 · **Werkzeug:** Claude Code (Opus 5.5), Auto-Modus

> GitHub Issue #41:
>
> „Nutzung von Claude und ChatGPT, Prompts und eigene Überprüfungen vollständig dokumentieren.“
>
> Ziel ist eine vollständige, nachvollziehbare und ehrliche Dokumentation der KI-Nutzung im Software-Engineering-Projekt HallenBuchung.

---
**KI-Nutzung:**

- Entwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen.
- Am 14.12.2026 von Claude Code (Opus 5.5) für #41 ergänzt: Nachtrag zu P-01 und Auszüge P-02 bis P-24 aus dem lokalen Sitzungsprotokoll, ausgewählt und um persönliche Angaben bereinigt.
- Eine dokumentierte eigene Prüfung des Entwurfs vom 30.11.2026 liegt nicht vor. Die Prüfung der Ergänzung vom 14.12.2026 durch den Projektverantwortlichen steht aus.

Details: [KI-Protokoll](../ki-nutzung.md).
