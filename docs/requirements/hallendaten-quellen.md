# Quellenverzeichnis der realen Hallendaten (Issue #71)

**Stand:** 07.12.2026 · **Bezug:** Issue #71, REQ-02.1, REQ-02.2, Entwurf §5.2, [schema.sql](../../src/hallenbuchung/schema.sql) (Hallen-IDs 4 bis 33)

## 1. Zweck und Einordnung

Die Startdaten von HallenBuchung enthalten seit Issue #71 zusätzlich zu den drei fiktiven Demo-Hallen (IDs 1 bis 3) 30 reale Sporthallen in Schleswig-Holstein mit Postleitzahl und Adresse. Die Erweiterung ist eine **nachträgliche, vom Projektverantwortlichen freigegebene Verbesserung** der Startdaten (Implementierungsauftrag zu #71). Sie stammt weder aus den Interviews noch aus einer Vorgabe der Lehrveranstaltung. **Seit dem 09.12.2026** (Abschlusskorrektur zu #75, Entscheidung des Projektverantwortlichen) enthalten die Startdaten nur noch diese 30 realen Hallen; die Demo-Hallen sind entfernt (Entwurf §5.2).

Die Anwendung bleibt ein Studienprojekt:

- Real sind nur die **Hallenstandorte** (Name, Stadt, PLZ, Adresse).
- **Verfügbarkeiten und Buchungen werden ausschließlich simuliert.**
- Mit den Hallenbetreibern, Schulen, Vereinen oder Städten besteht **keine Kooperation**; sie wurden nicht kontaktiert.
- Jede Seite der Anwendung zeigt einen entsprechenden Hinweis (TC-144).

## 2. Vorgehen bei der Recherche und Prüfung

- **Wer und wann:** Claude Code (Opus) hat die Quellen am **07.12.2026** automatisiert abgerufen (Webseitenabruf und Websuche) und Name, Stadt, PLZ und Adresse mit dem Quelltext der Seiten abgeglichen. PDF-Dateien wurden lokal entpackt und als Text gelesen. **Eine menschliche Prüfung der Quellen hat noch nicht stattgefunden**; sie steht beim Projektverantwortlichen aus (siehe Abschnitt 6).
- **Bevorzugte Quellen:**
  - Offizielle Quellen: Stadt Flensburg und Schulwebseiten.
  - Sportstättenverzeichnisse von Trägern oder Vereinen, die die Halle selbst nutzen, mit vollständiger Anschrift je Halle.
  - Allgemeine Kartendienste und Branchenverzeichnisse wurden nicht verwendet.
- **Aufnahmeregel:** Eine Halle wurde nur aufgenommen, wenn eine abrufbare Quelle Hallenname, Straße mit Hausnummer und Postleitzahl belegt. Kandidaten mit fehlender oder widersprüchlicher Angabe wurden verworfen (Abschnitt 5). Nichts wurde geschätzt oder ergänzt.
- **Schreibweise:** Namen und Adressen stehen so, wie die Quelle sie nennt, auch uneinheitliche Formen wie „Hansastr. 25“, „Herrenstraße 30 - 32“ oder „Ernst-Barlach Gymnasium“. Ausnahmen sind in der Tabelle vermerkt.

## 3. Die 30 Hallen

Geprüft am 07.12.2026 (automatisiert, siehe Abschnitt 2).

### Flensburg (3)

| ID | Halle | PLZ | Adresse | Quelle |
|---|---|---|---|---|
| 4 | Dreifeldhalle Altes Gymnasium | 24937 | Selckstraße 1 | Hallenliste: https://www.flensburg.de/media/custom/2306_5533_1.PDF · Schule: https://altesgymnasium-flensburg.lernnetz.de/ |
| 5 | Eineinhalbfeldhalle Auguste-Viktoria-Schule | 24937 | Südergraben 34 | Hallenliste wie oben · Schule: https://www.auguste-viktoria-schule.de/service/kontakt/ |
| 6 | Dreifeldhalle Hannah-Arendt-Schule | 24937 | Friesische Lücke 17 | Hallenliste wie oben · Schule: https://www.has-fl.de/ |

**Herkunft der Flensburger Angaben:**

- Die Hallenliste der Stadt Flensburg (Kommunale Immobilien, Stand 2017, PDF) nennt Hallenart, Schule und Straße, aber keine Postleitzahl.
- PLZ und Anschrift stammen deshalb von der Webseite der jeweiligen Schule.
- Der Hallenname ist aus Hallenart und Schule zusammengesetzt, so wie beide in der Liste stehen.

### Heide (5)

Quelle für alle fünf: Sportstätten des MTV von 1860 e.V. Heide, https://www.mtv-heide.de/sportstaetten/. Die Seite nennt je Halle Straße, Hausnummer und „25746 Heide“.

| ID | Halle | PLZ | Adresse |
|---|---|---|---|
| 7 | Helmut-Lanzke-Halle | 25746 | Bürgermeister-Vehrs-Straße 13 |
| 8 | Sporthalle der Kreisberufsschule | 25746 | Rungholtstraße 3 |
| 9 | Sporthallen des Werner-Heisenberg-Gymnasiums | 25746 | Rosenstraße 41 |
| 10 | Sporthallen der Klaus-Groth-Schule | 25746 | Klaus-Groth-Straße 20 |
| 11 | Sporthalle Sophie-Dethleffs-Str. | 25746 | Sophie-Dethleffs-Straße 48 |

### Husum (1)

| ID | Halle | PLZ | Adresse | Quelle |
|---|---|---|---|---|
| 12 | Sporthalle Theodor-Storm-Schule | 25813 | Ludwig-Nissen-Straße 62 | Hallenname: Husumer SV, https://sportinhusum.de/verein/ueber-uns/gebaeude-anlagen/sportanlagen/ · Anschrift: Theodor-Storm-Schule, https://tss-husum.lernnetz.de/ |

### Kiel (6)

Quelle: Sportstätten der Kieler Turnerschaft von 1883 e.V., eine Seite je Halle.

| ID | Halle | PLZ | Adresse | Quelle |
|---|---|---|---|---|
| 13 | Sporthalle Muhliusschule | 24103 | Legienstraße 23 | https://www.kt83.de/index.php/sportstaetten/sporthalle-muhliusschule |
| 14 | Sporthalle Goetheschule | 24118 | Hansastr. 25 | https://www.kt83.de/index.php/sportstaetten/sporthalle-goehtschule |
| 15 | Sporthalle Westring | 24118 | Westring 360 | https://www.kt83.de/index.php/sportstaetten/sporthalle-westring |
| 16 | Sporthalle Wellsee | 24145 | Schoolkamp 14 | https://www.kt83.de/index.php/sportstaetten/sporthalle-wellsee |
| 17 | Ernst-Barlach Gymnasium | 24106 | Charles-Roß-Ring 53 | https://www.kt83.de/index.php/sportstaetten/ernst-barlach-gymnasium |
| 18 | Turnhalle Ricarda-Huch-Schule | 24118 | Westring 390 | https://www.kt83.de/index.php/sportstaetten/sporthalle-ricarda-huch-schule |

Die Adresse der Goetheschule (`sporthalle-goehtschule`) steht in der Quelle so; die Schreibweise der URL stammt vom Betreiber der Seite.

### Rendsburg (7)

Quelle: Sportstättenverzeichnis der SportRegion Rendsburg, betrieben von der LAG Eider- und Kanalregion Rendsburg (AktivRegion) e.V. Je Halle gibt es eine Detailseite unter `https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/`.

| ID | Halle | PLZ | Adresse | Detailseite |
|---|---|---|---|---|
| 19 | Sporthalle BBZ am Nord-Ostsee-Kanal | 24768 | Herrenstraße 30 - 32 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/sporthalle-bbz-am-nord-ostsee-kanal-124 |
| 20 | Turnhalle Schule Obereider | 24768 | Pastor-Schröder-Straße 66-68 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/turnhalle-schule-obereider-94 |
| 21 | Turnhalle Schule Neuwerk | 24768 | Moltkestraße 22-24 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/turnhalle-schule-neuwerk-96 |
| 22 | Sporthalle Herderschule | 24768 | Am Stadtsee 11-17 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/sporthalle-herderschule-100 |
| 23 | Sporthalle Schule Kronwerk | 24768 | Eckernförderstraße 58 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/sporthalle-schule-kronwerk-99 |
| 24 | Mehrzweckhalle Mastbrook | 24768 | Ostlandstraße 46 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/mehrzweckhalle-mastbrook-93 |
| 25 | Alte Halle Schule Altstadt | 24768 | An der Bleiche 1 | https://www.sportregion-rendsburg.de/sportstaetten/details/sportstaette/alte-halle-schule-altstadt-101 |

### Neumünster (8)

Quelle: Ortsseiten des SV Tungendorf von 1912 e.V.

| ID | Halle | PLZ | Adresse | Quelle |
|---|---|---|---|---|
| 26 | Mühlenhofschule Sporthalle | 24534 | Mühlenhof 22 | https://www.svt-neumuenster.de/orte/sporthalle-muhlenhofschule |
| 27 | Gustav-Hansen Sporthalle | 24539 | Dithmarscher Str. 6 | https://www.svt-neumuenster.de/orte/sporthalle-gustav-hansen-schule |
| 28 | Immanuel-Kant Sporthalle | 24534 | Mozartstraße 36 | https://www.svt-neumuenster.de/orte/sporthalle-immanuel-kant-schule |
| 29 | Holstenschule Sporthalle | 24534 | Altonaer Str. 40 | https://www.svt-neumuenster.de/orte/sporthalle-holstenschule |
| 30 | Alexander von Humboldt Sporthalle | 24536 | Roschdohler Weg 11 | https://www.svt-neumuenster.de/orte/alexander-von-humboldt-schule |
| 31 | Faldera Sporthalle | 24537 | Ehndorfer Str. 108 | https://www.svt-neumuenster.de/orte/sporthalle-faldera |
| 32 | Rudolf Tonner Sporthalle | 24536 | Preußerstraße 1 | https://www.svt-neumuenster.de/orte/sporthalle-rudolf-tonner-schule |
| 33 | Walter-Lehmkuhl Sporthalle | 24537 | Roonstraße 90 | https://www.svt-neumuenster.de/orte/sporthalle-walter-lehmkuhl-schule |

## 4. Verteilung: Vorgabe und begründete Abweichung

| Stadt | Vorgabe #71 | Umgesetzt | Differenz |
|---|---|---|---|
| Flensburg | 5 | 3 | −2 |
| Heide | 5 | 5 | 0 |
| Husum | 4 | 1 | −3 |
| Kiel | 6 | 6 | 0 |
| Rendsburg | 4 | 7 | +3 |
| Neumünster | 6 | 8 | +2 |
| **Summe** | **30** | **30** | 0 |

Der Auftrag erlaubt eine begründete Anpassung der Verteilung. **Der Projektverantwortliche hat die angepasste Verteilung am 07.12.2026 akzeptiert** ([Reviewprotokoll #71](../testing/reviewprotokoll-71.md), R71-01, Abschnitt 2a).

- **Gründe:** Für Flensburg und Husum ließen sich am 07.12.2026 nicht genug Hallen mit vollständig belegter Anschrift finden (Abschnitt 5). Erfundene oder geschätzte Postleitzahlen wären ausgeschlossen gewesen.
- **Ausgleich:** Die fünf fehlenden Hallen kommen aus Rendsburg (+3) und Neumünster (+2). Dort nennen die Verzeichnisse je Halle eine vollständige Anschrift.
- **Ergebnis:** Alle sechs Städte sind vertreten, und die Gesamtzahl von 30 bleibt erhalten.

## 5. Verworfene Kandidaten

| Kandidat / Quelle | Grund |
|---|---|
| Turnklub Flensburg, Seite der Hallen | Seite lieferte HTTP 404 |
| TSB Flensburg, Seiten der Hallen | keine Anschriften angegeben |
| Fördegymnasium Flensburg | Webseite war nur ein Platzhalter |
| Fridtjof-Nansen-Schule Flensburg (igs-flensburg.de) | Domain nicht auflösbar (DNS-Fehler). Die Anschrift fand sich nur in einem möglicherweise veralteten Verzeichnis (IQSH-Hospitationsschulen, 24934). Dessen weitere Angaben widersprachen einer anderen Quelle, und eine Bestätigung durch die Schule fehlte; deshalb nicht aufgenommen |
| Hermann-Tast-Schule Husum | Webseite mit abgelaufenem Zertifikat, Inhalt nicht verlässlich abrufbar |
| Weitere Husumer Hallen (Husumer SV) | Liste der Hallen ohne Anschriften |
| Klaus-Groth-Schule Husum | keine prüfbare Anschrift gefunden |
| TSV Husum (tsvhusum.de) | Domain geparkt |
| Hallenliste Flensburg (weitere Hallen) und Anlage der Stadt Neumünster | nur Straßennamen ohne PLZ; die Neumünsteraner Anlage ist zudem ein älteres Planungsdokument |

## 6. Grenzen und offene Punkte

- **Aktualität:** Die Daten geben den Stand der Quellen am 07.12.2026 wieder. Die städtische Hallenliste Flensburg stammt von 2017; die Schulwebseiten bestätigen die Anschriften jedoch aktuell.
- **Keine Prüfung durch Betreiber:** Ob eine Halle tatsächlich vermietet wird, ist für das Studienprojekt unerheblich und wurde nicht geprüft. Die Belegung in der Anwendung ist simuliert.
- **Menschliche Prüfung offen:** Der Projektverantwortliche sollte stichprobenartig mindestens eine Halle je Stadt anhand der verlinkten Quelle prüfen und das Ergebnis im [Reviewprotokoll #71](../testing/reviewprotokoll-71.md) eintragen. Diese Prüfung ist trotz der akzeptierten Verteilung weiterhin offen.
- **Korrektur:** Änderungen an Namen oder Adressen erfolgen in `schema.sql` und hier. Bestehende Datenbanken übernehmen eine Korrektur nicht automatisch, weil das Einfügen mit `ON CONFLICT(id) DO NOTHING` vorhandene Zeilen unverändert lässt. Siehe Entwurf §5.2.

**KI-Nutzung:** Recherche, Quellenabgleich und Text mit Claude Code (Opus) am 07.12.2026; Prüfung durch den Projektverantwortlichen steht aus. Details: [KI-Nutzung](../ki-nutzung.md).
