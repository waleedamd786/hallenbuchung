# Testbericht – HallenBuchung

**Stand:** 10.12.2026 (Issue #38). Der Bericht fasst die Ergebnisse der Qualitätssicherung zusammen. Er übernimmt ausschließlich vorhandene, nachgewiesene Ergebnisse und verweist auf die Originalprotokolle; für diesen Bericht wurden keine Tests erneut ausgeführt. Das Vorgehen beschreibt das [Testkonzept](testkonzept.md).

## 1. Ziel und Prüfgegenstand

- **Ziel:** Nachweisen, dass HallenBuchung die Must-Anforderungen REQ-01 bis REQ-05 mit ihren 21 Akzeptanzkriterien und die nichtfunktionalen Anforderungen NFR-01 bis NFR-06 erfüllt. Eingeschlossen sind die freigegebenen Erweiterungen #71, #73 und #75. Grenzen und offene Punkte werden benannt.
- **System:** Webanwendung mit Flask, Jinja und SQLite in Schichtenarchitektur (ADR-01 bis ADR-03).
  - Funktionen: Anmeldung mit Testkonten, Hallenübersicht mit Stadt- und Postleitzahlfilter, fünf Zeitfenster je Tag aus den Startdaten, Buchen ohne Doppelbuchung, eigene Buchungen anzeigen und stornieren.
  - Daten: 30 reale Hallen; Verfügbarkeiten und Buchungen sind simuliert.
- **Geprüfter Softwarestand:** `main` mit Commit `04af0cd` (Merge von #37).
  - Anwendungscode (`src/`) und Unit- bzw. Integrationstests (`tests/unit/`, `tests/integration/`) sind seit `46d2ec4` (Merge von #35) unverändert; `git diff` ist dafür leer.
  - Seitdem **ergänzt** wurden nur Prüfwerkzeuge, die pytest nicht sammelt: die Browser-Testskripte unter `tests/akzeptanz/` (#36) sowie die NFR-05-Prüfmechanik `tests/qualitaet/pruefe_nfr05.py` mit dem zugehörigen CI-Schritt (#37).
  - Die Ergebnisse stammen deshalb aus verschiedenen Ständen mit demselben Anwendungscode (Zuordnung in Abschnitt 4). Sie gelten für `04af0cd`.

## 2. Teststrategie und Testverfahren

| Bereich | Verfahren | Durchführung |
|---|---|---|
| Statische QS | Ruff mit Projektkonfiguration; KI-unterstütztes Review je Issue nach [Review-Checkliste](review-checkliste.md) A–J und [Coding-Standard](../coding-standard.md) | automatisiert bzw. KI-unterstützt; menschliches Quellcode-Review **nicht** durchgeführt |
| Unit-Tests | Services mit Testattrappen; Äquivalenzklassen und Grenzwerte (Blackbox); Zweigüberdeckung (Whitebox) | automatisiert, 110 Ausführungen |
| Integrationstests | Flask-Testclient mit echter temporärer SQLite-Datenbank; Sicherheit, Datenbankregeln, Nebenläufigkeit, NFR-01/04/06 | automatisiert, 251 Ausführungen |
| Akzeptanztests | AT-01 bis AT-08 und Altbestand im Browser, abgeleitet aus den AK | automatisiert (Headless Chrome) **und** menschlich (Projektverantwortlicher, 10.12.2026) |
| Testfallableitung | aus AK, Äquivalenzklassen, Grenzwerte, gezielte Kombinationen, C0/C1 | siehe [Testkonzept](testkonzept.md), Abschnitt 7 |
| Wirksamkeit | Mutationsproben als Stichproben (#34, #35, #73, #75) | KI-unterstützt |

## 3. Testumgebung

| Bestandteil | Dokumentierte Angabe | Quelle |
|---|---|---|
| Betriebssystem | Windows 10 Home 10.0.19045 (lokal); `ubuntu-latest` (GitHub Actions) | [Reviewprotokoll #37](reviewprotokoll-37.md); [`ci.yml`](../../.github/workflows/ci.yml) |
| Python | 3.12.10 in der `.venv`; 3.12 in GitHub Actions | Reviewprotokoll #37; `ci.yml` |
| pytest | 9.2.0 | Reviewprotokoll #37 |
| pytest-cov / Coverage.py | 7.1.0 / 7.18.0 (C-Erweiterung) | Reviewprotokoll #37 |
| Ruff | 0.17.6 | Reviewprotokoll #37 |
| Chrome | Headless Chrome 158.0.8127.108 (automatisierte Läufe #36); Chrome, Version nicht dokumentiert (menschliche Prüfung) | [akzeptanztests.md](akzeptanztests.md) |
| SQLite | 3.49.1 lokal; je Test bzw. Lauf eine eigene, neue Datenbank | [testfaelle.md](testfaelle.md), Abschnitt 1 |
| GitHub Actions | Ruff; `pytest --cov=hallenbuchung --cov-branch`; NFR-05-Prüfung mit [`pruefe_nfr05.py`](../../tests/qualitaet/pruefe_nfr05.py) | `ci.yml` |

## 4. Testergebnisse

Die Zahlen gehören zu drei getrennten Prüfarten und werden bewusst **nicht** addiert:

- **pytest-Tests:** automatisierte Unit- und Integrationstests, 361 Ausführungen.
- **Browserprüfschritte:** Schritte der Akzeptanzläufe im Browser, 93 automatisiert, dazu die menschliche Prüfung.
- **CI-Prüfmechanik:** 16 Prüffälle des Skripts `pruefe_nfr05.py`. Sie prüfen das Prüfwerkzeug selbst, nicht die Anwendung.

Die Spalte „Datum, Stand“ nennt den Softwarestand der jeweiligen Messung.

| Prüfart | Ergebnis | Datum, Stand | Nachweis |
|---|---|---|---|
| Unit-Tests (`tests/unit/`) | **110 / 110 bestanden** | 10.12.2026, `1698681` | [Reviewprotokoll #37](reviewprotokoll-37.md), Abschnitt 2; [#34](reviewprotokoll-34.md) |
| Integrationstests (`tests/integration/`) | **251 / 251 bestanden** | 10.12.2026, `1698681` | Reviewprotokoll #37; [#35](reviewprotokoll-35.md) |
| pytest gesamt | **361 / 361 bestanden**, 0 fehlgeschlagen | 10.12.2026, `1698681` | Reviewprotokoll #37 |
| Automatisierte Browserprüfschritte AT-01 bis AT-08 | **88 / 88 bestanden** | 10.12.2026; Anwendungscode `46d2ec4`, Skripte aus Branch `akzeptanztests-36`; zweimal ausgeführt (vor und nach R36-02) | [akzeptanztests.md](akzeptanztests.md), „Läufe zu Issue #36“; [Reviewprotokoll #36](reviewprotokoll-36.md) |
| Automatisierte Altbestandsprüfung (R75-09) | **5 / 5 bestanden** | wie oben | wie oben |
| Automatisierte Browserprüfschritte insgesamt | **93 / 93 bestanden** | wie oben | wie oben |
| Menschliche Akzeptanzprüfung | **19 von 21 AK** menschlich bestanden, davon AK-04.3 und AK-04.5 nur auf Oberflächenebene; keine Abweichung | 10.12.2026 | Abschnitt 8; Reviewprotokoll #36, Abschnitt 1a |
| Prüfung der NFR-05-CI-Mechanik | **16 / 16 Prüffälle wie erwartet** (gültige, unzureichende, fehlende und ungültige Messdaten) | 10.12.2026; Branch `testabdeckung-37`, committet mit `4533ca9`; Anwendungscode wie `46d2ec4` | Reviewprotokoll #37, Abschnitt 9.2 |
| Ruff, Projektkonfiguration | **0 Meldungen** | 10.12.2026 | Reviewprotokoll #37 |

**CI-Status:** Claude Code kann GitHub Actions nicht einsehen (privates Repository, kein `gh`, die API liefert 404). Dass die Läufe zu #37 einschließlich des neuen NFR-05-Schritts erfolgreich waren, ist deshalb hier nicht selbst geprüft. Der Projektverantwortliche bestätigt es auf der Actions-Seite (R38-01).

**Nachtrag 14.12.2026 (#44, R26-05):** Nach der deutschen CSRF-Fehlerseite (Abschnitt 10) lief die Testsuite erneut (Claude Code, Branch `qualitaetskontrolle-44`, vor dem Commit): **371 / 371 bestanden** (110 Unit, 261 Integration; neu TC-210 bis TC-213), 0 fehlgeschlagen; Ruff ohne Befund. Die Tabelle oben bleibt der Stand von #37. Browserläufe wurden nicht wiederholt. Die abschließende Messung auf dem finalen Stand folgt in #44, Phase 2.

## 5. Testabdeckung

Gemessen am 10.12.2026 auf `1698681` mit `pytest --cov=hallenbuchung --cov-branch` ([Reviewprotokoll #37](reviewprotokoll-37.md)). Es gibt keine Ausschlüsse und keine eigene Messkonfiguration.

| Modul | Anweisungen (C0) | Zweige (C1) |
|---|---|---|
| `__init__.py` | 34 / 34 | 4 / 4 |
| `fehler.py` | 5 / 5 | 0 / 0 |
| `models.py` | 30 / 30 | 0 / 0 |
| `repositories/datenbank.py` | 32 / 32 | 6 / 6 |
| `repositories/schnittstellen.py` | 27 / 27 | 0 / 0 |
| `repositories/sqlite_repository.py` | 86 / 86 | 8 / 8 |
| `routes.py` | 168 / 168 | 24 / 24 |
| `services/anmeldung_service.py` | 25 / 25 | 6 / 6 |
| `services/buchung_service.py` | 40 / 40 | 10 / 10 |
| `services/hallen_service.py` | 38 / 38 | 8 / 8 |
| **Gesamt** | **485 / 485 = 100 %** | **66 / 66 = 100 %** |

**NFR-05:**
- Der BuchungService allein durch die 110 Unit-Tests erreicht 40 / 40 Anweisungen und **10 / 10 Zweige = 100 %** (Soll mindestens 80 %).
- Die Anforderung ist **erfüllt**. Der Nachweis kommt aus der getrennten Messung, nicht aus der Gesamtüberdeckung (QS-05).
- Seit #37 prüft GitHub Actions dies bei jedem Push automatisch und scheitert unter 80 % oder bei ungültigen Messdaten.

**Nachtrag 14.12.2026 (#44, R26-05):** `routes.py` jetzt 173 / 173 Anweisungen und 24 / 24 Zweige; Gesamt **490 / 490 = 100 %** C0 und **66 / 66 = 100 %** C1. NFR-05 unverändert 10 / 10 Zweige allein durch die 110 Unit-Tests. Einzelheiten in [testfaelle.md](testfaelle.md), Abschnitt 4.

## 6. Erfüllung der Anforderungen

### 6.1 Funktionale Anforderungen

| ID | Prüfverfahren | Testnachweis | Ergebnis | Status | Dokumentation |
|---|---|---|---|---|---|
| REQ-01 Anmeldung | Unit, Integration, Akzeptanz | TC-36, TC-37, TC-45 bis TC-57, TC-204, TC-207, TC-208; AT-01 | alle bestanden; AT-01 8/8; menschlich bestanden außer Schritt 8 (Start ohne SECRET_KEY) | erfüllt | [testfaelle.md](testfaelle.md) 3.1 |
| REQ-02 Übersicht, Stadtfilter, PLZ-Suche (REQ-02.3 bis 02.5) | Unit, Integration, Akzeptanz | TC-29, TC-30, TC-58 bis TC-67, TC-130 bis TC-171; AT-02, AT-06, AT-07 | alle bestanden; AT 8/8, 8/8, 10/10; menschlich bestanden | erfüllt | 3.2, 3.8, 3.9 |
| REQ-03 Zeitfenster | Unit, Integration, Akzeptanz | TC-68 bis TC-85; AT-03 | alle bestanden; AT-03 10/10; menschlich bestanden (Datenbankschritte nur automatisiert) | erfüllt | 3.3 |
| REQ-04 Buchen, inkl. REQ-04.4 | Unit, Integration (auch nebenläufig), Akzeptanz | TC-01 bis TC-08, TC-22, TC-86 bis TC-105, TC-194, TC-195; AT-04 | alle bestanden; AT-04 13/13; menschlich bestanden außer echter Gleichzeitigkeit und direkter HTTP-Anfrage | erfüllt | 3.4, 3.5 |
| REQ-05 eigene Buchungen | Unit, Integration, Akzeptanz | TC-09, TC-10, TC-106 bis TC-129; AT-05 | alle bestanden; AT-05 13/13; menschlich bestanden außer manipulierter Anfrage | erfüllt | 3.6, 3.7 |
| REQ-06 bis REQ-08 | – | – | – | Won't: nicht implementiert, nicht getestet (vereinbarter Umfang) | [04-1](../requirements/04-1-epics-user-stories.md), Abschnitt 4 |

Should- und Could-Anforderungen sind laut 04-1 nicht festgelegt. Die abschließende MoSCoW-Validierung folgt mit #40.

**Nachtrag 13.12.2026 (#40, R40-06):** Der Projektverantwortliche hat die Prioritäten validiert. REQ-01 bis REQ-05 bleiben Must, einschließlich REQ-04.4. REQ-02.3 bis REQ-02.5 (Postleitzahlsuche) sind jetzt Could. Die NFRs haben Prioritäten erhalten: NFR-01, NFR-03, NFR-04 und NFR-05 Must, NFR-02 und NFR-06 Should; siehe [04-1](../requirements/04-1-epics-user-stories.md), Abschnitt 4, und [05-nfr](../requirements/05-nfr.md), Abschnitt 5. Die Überschrift lautete bisher „Funktionale Anforderungen (alle Must)“. Ergebnisse, Nachweise und Status dieses Berichts ändern sich dadurch nicht.

### 6.2 Akzeptanzkriterien

„Automatisiert“ steht für Unit- bzw. Integrationstests und Browserläufe, alle bestanden. Die Spalte „Menschlich“ zeigt die eigene Prüfung des Projektverantwortlichen vom 10.12.2026.

| AK | Automatisierter Nachweis | Menschlich | Status |
|---|---|---|---|
| AK-01.1 | TC-36, TC-45, TC-52, TC-22, TC-87; AT-01/4–5, AT-04/1–4 | bestanden | erfüllt |
| AK-01.2 | TC-37, TC-46, TC-53, TC-204; AT-01/2–3 | bestanden | erfüllt |
| AK-02.1 | TC-29, TC-58, TC-62, TC-140; AT-02/2 | bestanden | erfüllt |
| AK-02.2 | TC-30, TC-59, TC-64, TC-139, TC-168; AT-02/3–6 | bestanden | erfüllt |
| AK-02.3 | TC-146, TC-149, TC-154, TC-158, TC-164, TC-165; AT-07/2 | bestanden | erfüllt |
| AK-02.4 | TC-148, TC-151, TC-161; AT-07/4 | bestanden | erfüllt |
| AK-02.5 | TC-150, TC-160; AT-07/3 | bestanden | erfüllt |
| AK-02.6 | TC-152, TC-155, TC-166, TC-167; AT-07/5–6 | bestanden | erfüllt |
| AK-02.7 | TC-169; AT-07/7, AT-02/7 | bestanden | erfüllt |
| AK-03.1 | TC-32, TC-73; AT-03/4 | bestanden | erfüllt |
| AK-03.2 | TC-70, TC-74; AT-03/6–7 | bestanden | erfüllt |
| AK-04.1 | TC-01, TC-22, TC-142; AT-04/4 | bestanden | erfüllt |
| AK-04.2 | TC-05, TC-86; AT-04/7 | bestanden | erfüllt |
| AK-04.3 | TC-87, TC-89; AT-04/8–9 | bestanden für die Oberfläche; direkter Aufruf nur automatisiert | erfüllt |
| AK-04.4 | TC-23, TC-93, TC-94 (je 30 parallele Versuche); kein Browsertest möglich (R36-04) | nicht menschlich geprüft | erfüllt (automatisiert) |
| AK-04.5 | TC-99, TC-103; AT-04/11 | bestanden für die Oberfläche; direkte Anfrage nur automatisiert | erfüllt |
| AK-04.6 | TC-100, TC-104; AT-04/12 | bestanden | erfüllt |
| AK-04.7 | TC-100, TC-104; AT-04/13 | bestanden | erfüllt |
| AK-05.1 | TC-39, TC-106, TC-110, TC-111; AT-05/4–5 | bestanden | erfüllt |
| AK-05.2 | TC-09, TC-40, TC-114, TC-115, TC-143; AT-05/6b–8 | bestanden | erfüllt |
| AK-05.3 | TC-10, TC-41, TC-116; AT-05/9–10 | nicht menschlich geprüft (manipulierte Anfrage) | erfüllt (automatisiert) |

Alle 21 AK haben einen bestandenen automatisierten Nachweis. 19 davon sind zusätzlich menschlich geprüft, AK-04.3 und AK-04.5 nur auf Oberflächenebene. Einzelheiten stehen im [Reviewprotokoll #36](reviewprotokoll-36.md), Abschnitt 1a.

### 6.3 Nichtfunktionale Anforderungen

| ID | Prüfverfahren | Testnachweis | Tatsächliches Ergebnis | Status | Dokumentation |
|---|---|---|---|---|---|
| NFR-01 Anzeige ≤ 1 s | Zeitmessung im Testclient und im Browser | TC-85 (1.000 Buchungen), TC-145, TC-171; AT-03 | Jede Messung ≤ 1 s; Zeitfensteransicht mit 1.000 Buchungen: Testclient Median 2,78 ms, Browser Median 12,4 ms (Bedingungen unter der Tabelle) | erfüllt unter den dokumentierten Bedingungen (lokal, ein Nutzer, höchstens 1.000 Buchungen); keine Last mit mehreren Nutzern geprüft | [testfaelle.md](testfaelle.md) 3.3; Reviewprotokoll #36 |
| NFR-02 ≤ 3 Klicks | Klickzählung im Browser; Zählweise ab der Übersicht nach der Anmeldung („Zeitfenster anzeigen“, Datumslink, „Buchen“) | AT-04/4, AT-08/10 | automatisiert 3 Klicks; menschlich höchstens 3 Klicks bestätigt, Klickzahl nicht berichtet | erfüllt | [akzeptanztests.md](akzeptanztests.md) |
| NFR-03 nur Hashes | Integration, Unit | TC-36, TC-37, TC-53, TC-204 | Kein Klartext gespeichert; Prüfung nur über `check_password_hash`; Dummy-Hash mit gleichem Aufwand | erfüllt | 3.1, 3.13 |
| NFR-04 genau eine Buchung bei Gleichzeitigkeit | Nebenläufige Integrationstests | TC-23, TC-93, TC-94 (je 30 Wiederholungen), TC-122 (Stornieren) | Je Wiederholung genau ein Erfolg, keine Doppelbuchung, kein Serverfehler | erfüllt (automatisiert; menschlich nicht nachstellbar) | 3.4, 3.6 |
| NFR-05 ≥ 80 % Zweige im BuchungService | Unit-Tests allein, getrennte Messung; CI-Prüfung | 110 Unit-Tests; `pruefe_nfr05.py` | 10 / 10 = 100 % | erfüllt | Abschnitt 5; Reviewprotokoll #37 |
| NFR-06 andere Zeitfenster ohne Codeänderung | Integration mit abweichenden Startdaten (vier Zeitfenster à 90 Minuten) | TC-44, TC-84, TC-95, TC-124; TC-03, TC-04 | Anzeige, Buchen und Stornieren mit den neuen Zeiten ohne Änderung an Klassen oder Methoden | erfüllt | 3.3, 3.4, 3.6 |

**Messbedingungen zu NFR-01:** Gemessen wurde lokal unter Windows 10 mit einem Nutzer und isolierter SQLite-Datenbank.

- **Zeitfensteransicht** (Gegenstand von NFR-01):
  - **TC-85:** Testclient, Datenbank mit genau 1.000 Buchungen, 20 Messungen nach einem Aufwärmabruf. Median 2,78 ms, Maximum 2,99 ms (Lauf vom 07.12.2026, #28).
  - **AT-03:** Headless Chrome, 1.000 Buchungen, Zeit bis `loadEventEnd`, 30 reale Hallen. Median 12,4 ms, Maximum 14,9 ms (Lauf zu #36, Anwendungscode `46d2ec4`).
- **Ergänzend die Übersicht:**
  - **TC-145:** ungefiltert, damals 33 Hallen einschließlich der Demo-Hallen. Median 0,96 ms, Maximum 1,19 ms.
  - **TC-171:** gefiltert nach Heide und 25746. Median 1,12 ms, Maximum 1,44 ms.
- Die Grenze von 1 s sichern die Tests in jedem Lauf zu, auch im Lauf zu #37 auf `1698681`; dort wurden keine Einzelwerte aufgezeichnet.
- Eine Last mit mehreren gleichzeitigen Nutzern und ein entfernter Server wurden nicht geprüft.

## 7. Statische Qualitätssicherung

- **Coding-Standard:** Der [Coding-Standard](../coding-standard.md) folgt Kapitel 5 (Folien 32–45; Angabe aus `CLAUDE.md` und dem Coding-Standard, Claude Code hat die Folien nicht selbst gelesen). Er verlangt:
  - PEP 8 und PEP 257, Google-Docstrings, Typangaben an öffentlichen Schnittstellen;
  - Modulköpfe mit Autor, Datum, Bezug und KI-Hinweis;
  - 79 Zeichen für Code und 72 Zeichen für Kommentare.
- **Ruff:** Die Projektkonfiguration meldet 0 Befunde (`E4`, `E7`, `E9`, `F`, dazu `E501` und `W505`). Erweiterte Läufe (`E,W,F,I,N,D,UP,B,SIM,ANN,RUF,PL`) melden für `src/` und `tests/` ohne die Browser-Skripte 0 Befunde. Für die Browser-Skripte unter `tests/akzeptanz/` sind 368 stilistische Befunde bewusst akzeptiert: Typangaben, magische Sollwerte, Importstruktur ([Reviewprotokoll #36](reviewprotokoll-36.md), Abschnitt 6a).
- **Reviews:** Je Issue gibt es ein KI-unterstütztes Reviewprotokoll nach der Checkliste A–J mit Befund-IDs: [25/31](reviewprotokoll-25-31.md), [26](reviewprotokoll-26.md) bis [30](reviewprotokoll-30.md), [71](reviewprotokoll-71.md), [73](reviewprotokoll-73.md), [75](reviewprotokoll-75.md), [34](reviewprotokoll-34.md) bis [37](reviewprotokoll-37.md). Ein Teil der Reviews zu #25/#31 stammt von ChatGPT.
- **Menschliche und KI-unterstützte Prüfung:** Ein **menschliches Quellcode-Review hat nicht stattgefunden.** In allen Protokollen steht die Spalte „Menschliche Prüfung“ auf „ausstehend“. Entscheidungen zu Befunden hat der Projektverantwortliche getroffen. Das ist keine Codeinspektion.
- **Behobene Befunde (Auswahl):**
  - R30-03: HTTP 500 bei zu großen Pfad-IDs;
  - R30-12/R30-13: Du-Ansprache und deutsche 404-Seite;
  - R71-06: schmale Bildschirme;
  - R35-05: Reihenfolge der Zeitfenster;
  - R36-01: Browser-Skripte gesichert;
  - R37-03: NFR-05 in CI.
- **Akzeptierte Befunde:** in Abschnitt 10.

## 8. Menschliche Akzeptanzprüfung

- **Prüfer:** Projektverantwortlicher (waleedamd786). **Datum:** 10.12.2026. **Umgebung:** Chrome; Version, Betriebssystem und Python-Version nicht dokumentiert; Stand `4ac7169` (Branch `akzeptanztests-36`, Anwendungscode wie `46d2ec4`).
- **Durchführung:** Alle browserbezogenen Schritte von AT-01 bis AT-08 nach der [Anleitung](anleitung-menschliche-akzeptanztests.md) wurden ausgeführt, ohne Abweichung.
  - Ein Teil ist mit Bildschirmfotos belegt, die ChatGPT zur Bestätigung vorgelegt wurden. Die Bildschirmfotos liegen nicht im Repository.
  - Die übrigen Schritte hat der Projektverantwortliche nachträglich ohne Einzelbericht persönlich bestätigt.
- **Responsive Darstellung:** Chrome-Gerätemodus 393 × 852 px mit Einzelbericht; weitere Breiten persönlich bestätigt. Ein echtes Gerät wurde nicht verwendet.
- **Altbestand (R75-09):** persönlich durchgeführt und als erfolgreich bestätigt.
- **Nicht menschlich geprüft:**
  - echte gleichzeitige HTTP-Anfragen (AK-04.4);
  - manipulierte bzw. direkte HTTP-Anfragen (AK-05.3, AT-04/9);
  - Datenbankprüfungen (AT-03/5, 8, 10; AT-04/10);
  - Quellenabgleich AT-06/9;
  - echtes Smartphone oder Tablet, Screenreader;
  - gesonderte Tastatur-, Graustufen- und Zoomprüfung;
  - Start ohne SECRET_KEY;
  - menschliches Quellcode-Review.

  Für diese Teile gibt es nur automatisierte Nachweise oder keine.
- **Nachweis:** [akzeptanztests.md](akzeptanztests.md), Abschnitt „Menschliche Akzeptanzprüfung“.

**Nachtrag 14.12.2026 (#44, R26-05):** Die Browserprüfung der deutschen CSRF-Fehlerseite wurde vom Projektverantwortlichen privat durchgeführt und am 14.12.2026 nachträglich als bestanden bestätigt. Geprüft wurden Anmeldung, Buchung, Stornierung und Abmeldung ohne CSRF-Token, die normale Anmeldung und eine Gegenprobe mit gültigem Token (Schritte A bis F). Ausführungsdatum und Browserversion sind nicht dokumentiert, Bildschirmfotos liegen nicht vor. Anfragen mit ungültigem Token (TC-211) und die Abgrenzung zur PLZ-Fehlerseite (TC-213) sind nur automatisiert geprüft. Das menschliche Quellcode-Review bleibt offen. Einzelheiten: [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 3.9.

## 9. Grenzen der Qualitätssicherung (R37-04)

1. **100 % Überdeckung ist keine Fehlerfreiheit.** Tests können Fehler zeigen, aber nicht ihre Abwesenheit beweisen. Die Messung sagt nur, dass jede Anweisung und jeder erfasste Zweig mindestens einmal ausgeführt wurde.
2. **Ausgeführt heißt nicht fachlich geprüft.** Code, der nebenbei läuft, zählt als überdeckt, auch wenn kein Test sein Ergebnis zusichert. Die Aussagekraft hängt an den Testorakeln. Die Mutationsproben (#34, #35, #73, #75) zeigen stichprobenartig, dass die Zusicherungen Fehler erkennen, aber nicht vollständig: Einzelne Mutationen blieben begründet unerkannt (U01, R73-05, R75-10).
3. **Grenzen der Anweisungsüberdeckung (C0, Folien 35–36):** Leere `else`-Fälle und nicht genommene Verzweigungsausgänge bleiben unbemerkt. C0 erkennt deshalb nur einen Teil der Fehler.
4. **Grenzen der Zweigüberdeckung (C1, Folien 37–38):**
   - C1 verlangt jeden Ausgang einmal, aber keine Kombinationen von Zweigen, keine mehrfachen Schleifendurchläufe und keine Teilbedingungen zusammengesetzter Ausdrücke.
   - Coverage.py zählt bedingte Ausdrücke und Comprehensions nicht als Zweige; TC-31/TC-33 prüfen solche Stellen gezielt.
5. **Keine Bedingungs-, MC/DC- oder Pfadüberdeckung (Folien 40–49).** Sie wurde weder gemessen noch gefordert. C1 ist laut Folie 50 das praktische Mindestkriterium und vollständig erreicht.
6. **Templates und SQL werden nicht direkt gemessen.** Jinja-Templates, `schema.sql` und SQL-Texte in den Repositorys sind für Coverage.py kein Python. Sie prüfen die Integrationstests (Flask-Testclient, echte SQLite-Datenbank; z. B. UNIQUE-Regel TC-21, Startdaten TC-130 ff., Oberfläche TC-172 bis TC-185) und die Akzeptanztests fachlich.
7. **Grenzen der automatisierten Prüfungen:**
   - Gleichzeitigkeit wird mit je 30 Wiederholungen geprüft; das ist kein Beweis für beliebige Last.
   - Antwortzeiten gelten lokal mit einem Nutzer.
   - Die Browserläufe laufen nur in Chrome unter Windows.
   - Es gibt keine Last-, Penetrations- oder Barrierefreiheitstests.
8. **Grenzen der menschlichen Prüfungen:**
   - Nur ein Prüfer, der zugleich Entwickler-Verantwortlicher ist.
   - Ein Teil ist ohne Einzelbericht bestätigt.
   - Es gab keine echten Geräte, keine Hilfstechnik und kein menschliches Quellcode-Review.
   - Tests und Reviews sind überwiegend KI-unterstützt entstanden.

## 10. Fehler und offene Befunde

| Befund | Beschreibung | Auswirkung | Status | Begründung | Folgeissue |
|---|---|---|---|---|---|
| R30-03 | HTTP 500 bei zu großen Pfad-IDs (vorbestehend aus #28/#29) | Serverfehler statt 404 | **behoben** (#30) | TC-125 bis TC-128 | – |
| R35-05 | Zeitliche Reihenfolge der Zeitfenster nicht zugesichert | mögliche falsche Anzeige | **behoben** (#35) | TC-209 | – |
| R37-03 | NFR-05 nicht automatisch in CI geprüft | unbemerkter Rückgang möglich | **behoben** (#37) | `pruefe_nfr05.py`, 16/16 Prüffälle | – |
| R26-05 | Abgelaufenes oder fehlendes CSRF-Token führte zur englischen Standardseite „400 Bad Request“ | keine Sicherheitslücke: Die Anfrage wurde und wird abgelehnt, ohne Zustandsänderung (TC-54); betroffen war nur die Darstellung | **behoben** (#44, 14.12.2026) | deutsche Fehlerseite mit Status 400, CSRF-Schutz unverändert; TC-210 bis TC-213; Browserprüfung A bis F nachträglich menschlich bestätigt (14.12.2026); [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 3 und 3.9 | – |
| R30-14 / R75-07 | Rückfrage vor dem Stornieren nur mit JavaScript (Inline-Handler) | ohne JavaScript keine Rückfrage; Server prüft unabhängig | **akzeptierte Einschränkung** | Schutz nur vor Fehlklicks | – |
| R73-05, R75-10, U01 | Einzelne Mutationen ohne beobachtbare Wirkung bzw. nur indirekt erkannt | keine fachliche Lücke festgestellt | **akzeptiert** | doppelte Absicherung bzw. Ergebnis für Nutzer gleich | – |
| R36-03 | Historische Wortlaute in AT-01 bis AT-07 | Leser müssen die Hinweise zu #75 beachten | **akzeptiert** | historische Prüfgrundlagen erhalten | – |
| R36-04 | Gleichzeitigkeit von Hand nicht nachstellbar | AK-04.4 nur automatisiert | **akzeptiert** | TC-93, TC-94 | – |
| R36-02 | 368 stilistische Ruff-Befunde in den Browser-Skripten | nur Werkzeugcode | **akzeptiert** | keine Programmierfehler; Docstrings ergänzt | – |
| R34-07 | Kein eigenes Testkonzept-Dokument | Vorgehen verstreut | **erledigt** (#38) | [Testkonzept](testkonzept.md) | – |
| R37-04 | Grenzen der Testabdeckung im Testbericht darstellen | Aussagekraft der 100 % | **erledigt** (#38) | Abschnitt 9 | – |
| R37-01 | Originaltext von Issue #37 nicht abrufbar | Abgleich der AK von #37 offen | **offen** | Bestätigung durch den Projektverantwortlichen | – |
| S-21 (R38-04) | Keine gemeinsame Basisausnahme in `fehler.py` | keine: Routen fangen jede Ausnahme gezielt; weder Coding-Standard noch Architektur, Entwurf oder Anforderungen verlangen eine Basisausnahme | **akzeptiert** (Designentscheidung) | Refactoring ohne fachlichen Grund; [Reviewprotokoll #25/#31](reviewprotokoll-25-31.md), Abschnitt 6 | – |
| D-08 (R38-04) | AK-04.4 war ursprünglich nur auf Repository-Ebene nachgewiesen (TC-23) | – | **erledigt** | TC-94 (Service) und TC-93 (Route) mit je 30 gleichzeitigen Versuchen; Reviewprotokoll #25/#31, Abschnitt 6 | – |
| R38-01 | CI-Status für Claude Code nicht einsehbar | erfolgreiche Läufe nicht selbst geprüft | **offen** | Bestätigung auf der Actions-Seite | – |
| – | Menschliches Quellcode-Review und Sonderprüfungen (Abschnitt 8) | keine unabhängige menschliche Codeprüfung | **offen** | nicht durchgeführt | Entscheidung des Projektverantwortlichen |
| – | MoSCoW-Priorisierung „zu validieren“ | Einordnung des Umfangs | **erledigt** (Nachtrag 13.12.2026) | vom Projektverantwortlichen validiert (R40-06) | #40 |

Bekannte offene Fehler im Anwendungsverhalten: **keine**. Alle automatisierten Tests und Browserprüfschritte sind bestanden, und die menschliche Prüfung ergab keine Abweichung. Die vollständige Befundliste steht in den Reviewprotokollen. Weitere Einzelbefunde sind dort dokumentiert oder akzeptiert, z. B. R71-01 (Verteilung der Hallen), R75-08 und R75-14.

## 11. Abschließendes Qualitätsurteil

**Technische Freigabefähigkeit:** Der Softwarestand `04af0cd` ist aus Sicht der Qualitätssicherung **technisch freigabefähig** für den vereinbarten MVP.
- Alle fünf Must-Anforderungen und alle 21 Akzeptanzkriterien sind automatisiert nachgewiesen, 19 davon zusätzlich menschlich.
- NFR-01 bis NFR-06 sind unter den dokumentierten Bedingungen erfüllt.
- 361 / 361 Tests und 93 / 93 automatisierte Browserprüfschritte sind bestanden.
- Die Überdeckung beträgt 100 % C0 und C1; NFR-05 liegt bei 100 % und ist in CI abgesichert. Ruff meldet nichts.
- Es ist kein offener Fehler im Anwendungsverhalten bekannt.

Das ist ein begründetes Urteil auf Grundlage der vorhandenen Nachweise, **keine Zusicherung von Fehlerfreiheit** (Abschnitt 9).

**Endgültige Projektabgabe:** Sie setzt mehr voraus als die technische Freigabe:
- die Bestätigung erfolgreicher GitHub-Actions-Läufe (R38-01);
- die Entscheidung zur Darstellung bei R26-05 (#44), die Bestätigung von R37-01 und R38-02 sowie eine Entscheidung zum fehlenden menschlichen Quellcode-Review;
- die MoSCoW-Validierung (#40) und das Release (#39);
- die menschliche Prüfung dieses Berichts.

Diese Schritte liegen beim Projektverantwortlichen bzw. in späteren Issues.

**Nachtrag 14.12.2026 (#44):** Die Entscheidung zu R26-05 ist gefallen; die Darstellung ist behoben (Abschnitt 10). Der Anwendungscode hat sich damit gegenüber `04af0cd` geändert. Das Urteil oben bezieht sich weiter auf `04af0cd`; das Freigabeurteil für den finalen Stand folgt in #44, Phase 2.

**Nachtrag 15.12.2026 (#44, Phase 2):** Abschlusslauf durch Claude Code auf dem integrierten Stand `ab7bb7a` (`main` mit #42 und #43 zusammengeführt; Anwendungscode wie `b3164c4`), lokale `.venv`, Python 3.12.10, Befehle wie in `.github/workflows/ci.yml`: Ruff ohne Befund; 371 von 371 Testausführungen bestanden (110 Unit, 261 Integration), 490 von 490 Anweisungen und 66 von 66 Zweigen abgedeckt (je 100 %); NFR-05 mit 10 von 10 Zweigen allein durch die 110 Unit-Tests, `pruefe_nfr05.py` meldet „ERFÜLLT“. Browserläufe wurden nicht wiederholt. Die automatisierten Kriterien sind damit auch auf dem finalen Stand erfüllt; die Freigabe durch den Projektverantwortlichen steht aus ([Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 4).

**Nachtrag 16.12.2026 (#45):** Der Projektverantwortliche hat am 16.12.2026 bestätigt, die offenen menschlichen Prüfungen aus [Reviewprotokoll #44](reviewprotokoll-44.md), Abschnitt 4.7, persönlich durchgeführt und abgeschlossen zu haben. Dazu gehören ein menschliches Quellcode-Review mindestens der kritischen Stellen, die Sonderprüfungen aus Abschnitt 8, die Prüfung des Nachtrags in diesem Bericht und die Freigabe dieses Berichts und von #44. Es handelt sich um menschliche Prüfungen, nicht um KI-Prüfungen. Einzelergebnisse und Ausführungsdaten sind nicht dokumentiert. Eine formale Inspektion hat nicht stattgefunden. Nach seiner Angabe fanden die manuellen Browserprüfungen in Google Chrome und Microsoft Edge bei 1366 × 768 Pixeln und 100 % Zoom statt; Browserversionen und die Zuordnung je Prüfung sind nicht dokumentiert. Der CI-Lauf #136 auf `main` für `decbe4d` war erfolgreich; Claude Code hat das am 16.12.2026 über die öffentliche GitHub-API nachgeprüft. Die Originaltexte der Issues #37 und #38 hat Claude Code am 16.12.2026 ebenfalls über die API gelesen; die Nachweise decken sie ab, R37-01 und R38-02 sind damit behoben ([Reviewprotokoll #37](reviewprotokoll-37.md), [Reviewprotokoll #38](reviewprotokoll-38.md)). Die Aussagen oben bleiben als historischer Stand unverändert.

## Quellen und Vorlesungsbezug

- Kai Petersen, *Qualitätssicherung II – Blackbox- und Whitebox-Test*, 11.11.2026 (`06-2-blackbox-whitebox.pdf`):
  - Folien 5–15: Äquivalenzklassen und Grenzwerte (Testkonzept, Abschnitt 7);
  - Folien 29–33: Kontrollflussgraphen, nicht als eigenes Artefakt erstellt;
  - Folien 35–38: C0 und C1 (Abschnitte 5 und 9);
  - Folien 40–49: Bedingungs- und Pfadüberdeckung, nicht gemessen;
  - Folie 50: Hierarchie, C1 als Mindestkriterium;
  - Folie 51: Zusammenspiel der Verfahren.

  **Die Originalfolien hat ChatGPT eingesehen, nicht Claude Code.** Der Abgleich ist im [Reviewprotokoll #37](reviewprotokoll-37.md), Abschnitt 9.1, dokumentiert und hier übernommen.
- Kapitel 5 (Folien 32–45, Coding-Standard): Angabe aus `CLAUDE.md` und [coding-standard.md](../coding-standard.md); von Claude Code nicht selbst gelesen.
- Projektdokumente: [04-1](../requirements/04-1-epics-user-stories.md), [04-2](../requirements/04-2-use-cases.md), [05-nfr](../requirements/05-nfr.md), [Qualitätsszenarien](../architecture/qualitaetsszenarien.md), [Traceability](../traceability.md), [Testfälle](testfaelle.md), [Akzeptanztests](akzeptanztests.md).

---

**KI-Nutzung:** Erstellt mit Claude Code (Opus) am 10.12.2026 nach dem Arbeitsauftrag zu #38, ausschließlich aus vorhandenen Nachweisen; keine Tests erneut ausgeführt. Eine menschliche Prüfung dieses Berichts steht aus. Nachträge für #44 am 14.12.2026 (R26-05) und 15.12.2026 (Phase 2) mit Claude Code (Opus 5.5); dafür hat Claude Code die Tests selbst ausgeführt. Nachtrag vom 16.12.2026 (#45) mit Claude Code (Opus 5.5); er dokumentiert nur die Bestätigung des Projektverantwortlichen.
