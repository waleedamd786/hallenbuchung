# 04.1 – Epics, User Stories und funktionale Anforderungen


**Status:** Arbeitsstand nach dem Abgleich mit zwei anonymisierten und bestätigten Interviews (02.12.2026). Die MVP-Abgrenzung und die fachlichen Grundlagen wurden unter Berücksichtigung der Interviewergebnisse weiterentwickelt. Die detaillierte Validierung der fünf User Stories, funktionalen Unteranforderungen, Akzeptanzkriterien und Quellenzuordnungen steht noch aus. Alle Akzeptanzkriterien sind geplante Prüfbedingungen und keine Testergebnisse.


## 1. Grundlagen

HallenBuchung unterscheidet die Rollen **Gast** (ohne Anmeldung) und **Nutzer** (angemeldet). Beide Rollen dürfen Hallen und Zeitfenster ansehen. Nur Nutzer dürfen buchen und ihre eigenen Buchungen verwalten. Die Begriffe werden wie im [Glossar](glossar.md) verwendet.

**Geplanter Ausgangsstand:** Pro Halle und Datum gibt es fünf feste Zeitfenster von je einer Stunde (17–18, 18–19, 19–20, 20–21 und 21–22 Uhr). Ein Zeitfenster darf je Halle und Datum höchstens einmal gebucht werden. Hallen und Testkonten werden als Startdaten bereitgestellt.


**Quellenschlüssel:** P = Claude-Gesamtplan vom 28.11.2026, S. 2–3 und 10. I-01 und I-02 = zwei anonymisierte und von den Interviewpartnern bestätigte Interviews. Die Interviewbezüge zu den fünf User Stories wurden ergänzt.
Die Zuordnung konkreter Einzelaussagen mit Antwort-IDs wird im nächsten Bearbeitungsschritt weiter präzisiert. Konkrete MVP-Ausgestaltungen, die nicht ausdrücklich in den Interviews genannt wurden, werden als Projektentscheidungen gekennzeichnet. Die Zuordnungen zu Stakeholdern, Zielen und Use Cases werden mit den jeweiligen Dokumentationen abgeglichen.


## 2. Epics

| ID | Epic | Beschreibung | User Stories | Ziele |
|---|---|---|---|---|
| E-1 | Konto | Mit einem bestehenden Testkonto anmelden, um persönliche Buchungen zu verwalten. | US-01 | Z-2 |
| E-2 | Hallen finden | Hallen nach Stadt finden und freie Zeitfenster für ein Datum einsehen. | US-02, US-03 | Z-1 |
| E-3 | Buchen | Freie Zeitfenster buchen, Doppelbuchungen vermeiden und eigene Buchungen verwalten. | US-04, US-05 | Z-2, Z-3 |

Quelle aller Epics: P; Interviewvalidierung offen.

## 3. User Stories, detaillierte Anforderungen und Akzeptanzkriterien

Die detaillierten Anforderungen verwenden die Satzschablone „Das System muss …“ bzw. „Falls …, muss das System …“. Unter-IDs verfeinern die fünf bestehenden REQ-IDs, ohne den geplanten Funktionsumfang zu vergrößern. Die Akzeptanzkriterien folgen Gegeben–Wenn–Dann. Die angegebenen Hallen, Konten und Daten sind hypothetische Testdaten.

### US-01 – Anmelden (REQ-01)

Als Gast möchte ich mich mit meinem vorhandenen Benutzerkonto anmelden, um Hallenzeiten buchen und meine Buchungen verwalten zu können.


**Zuordnung:** E-1 · Ziel Z-2 · Stakeholder S-01/S-02 · UC-01 · Quelle P; die Anmeldung mit vorhandenem Konto ist eine MVP-Entscheidung und wurde in I-01/I-02 nicht ausdrücklich als Bedarf genannt.


**Detaillierte Anforderungen:**

- **REQ-01.1:** Das System muss dem Gast die Möglichkeit bieten, sich mit den gültigen Zugangsdaten eines bestehenden Testkontos anzumelden.
- **REQ-01.2:** Falls die Zugangsdaten ungültig sind, muss das System die Anmeldung ablehnen und einen verständlichen Hinweis anzeigen.

**Akzeptanzkriterien:**

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-01.1 | Ein Gast besitzt ein gültiges Testkonto. | Er gibt die korrekten Zugangsdaten ein und meldet sich an. | Er ist als Nutzer angemeldet und darf die Buchungsfunktionen aufrufen. |
| AK-01.2 | Ein Gast gibt ein falsches Passwort ein. | Er versucht sich anzumelden. | Er bleibt Gast und erhält einen verständlichen Hinweis. |

### US-02 – Hallen finden (REQ-02)

Als Gast möchte ich die verfügbaren Hallen anzeigen und nach Stadt filtern, um eine Halle in einem passenden Ort zu finden.


**Zuordnung:** E-2 · Ziel Z-1 · Stakeholder S-01/S-02 · UC-02 · Quelle P; I-01 und I-02 stützen den allgemeinen Bedarf, passende Hallen und Hallenzeiten zu finden. Der Stadtfilter ist eine MVP-Ausgestaltung und wurde nicht ausdrücklich als Interviewwunsch genannt.


**Detaillierte Anforderungen:**

- **REQ-02.1:** Das System muss dem Gast die vorhandenen Hallen mit ihrem Namen und ihrer Stadt anzeigen.
- **REQ-02.2:** Das System muss dem Gast die Möglichkeit bieten, die Hallenliste nach einer Stadt zu filtern.

**Akzeptanzkriterien:**

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-02.1 | Die Startdaten enthalten Halle A in Stadt X und Halle B in Stadt Y. | Der Gast öffnet die ungefilterte Hallenübersicht. | Beide Hallen werden mit Name und Stadt angezeigt. |
| AK-02.2 | Die Hallen liegen in unterschiedlichen Städten. | Der Gast filtert nach Stadt X. | Nur Halle A wird angezeigt. |

**Nachträgliche Erweiterung 07.12.2026 (Issue #71):** Die Startdaten enthalten zusätzlich zu den drei fiktiven Demo-Hallen 30 reale Sporthallen in Flensburg, Heide, Husum, Kiel, Rendsburg und Neumünster. Die Hallenübersicht zeigt neben Name und Stadt auch Postleitzahl und Adresse; fiktive Demo-Hallen sind als solche gekennzeichnet. Jede Seite weist darauf hin, dass die Anwendung ein Studienprojekt ist: Die Hallenstandorte sind real, Verfügbarkeiten und Buchungen werden ausschließlich simuliert, mit den Betreibern besteht keine Kooperation. Die Erweiterung ist eine nachträgliche, vom Projektverantwortlichen freigegebene Verbesserung der Startdaten und der Anzeige. Sie stammt nicht aus den Interviews I-01/I-02 und nicht aus einer Vorgabe der Lehrveranstaltung. REQ-02.1, REQ-02.2, AK-02.1, AK-02.2 und alle übrigen Anforderungen bleiben unverändert; die zusätzlichen Angaben gehen über REQ-02.1 hinaus, ohne es zu ändern. Nicht Teil der Erweiterung: Suche nach Postleitzahl oder Umkreis, Kartendarstellung, externe Dienste, echte Buchungssysteme und Änderungen an den fünf Zeitfenstern. Quellen und Prüfstand: [hallendaten-quellen.md](hallendaten-quellen.md).

**Änderung 09.12.2026 (Issue #75, Entfernen der Demo-Hallen):** Der Projektverantwortliche hat nachträglich und ausdrücklich entschieden, die drei fiktiven Demo-Hallen (IDs 1 bis 3) aus den regulären Startdaten zu entfernen. Die Hallenübersicht zeigt seitdem nur die 30 realen Hallen. Die Testkonten demo1 und demo2 und der Hinweis zum Studienprojekt bleiben unverändert. REQ-02.1 bis REQ-02.5 und alle übrigen Anforderungen bleiben im Wortlaut unverändert; die Entscheidung betrifft nur die Startdaten. Bestehende Datenbanken verlieren die Demo-Hallen beim nächsten Start, sofern zu ihnen keine Buchung gespeichert ist (Entwurf §5.2). Der Absatz zu #71 oben beschreibt den damaligen Stand.

**Nachträgliche Erweiterung 07.12.2026 (Issue #73): Postleitzahlsuche.** Der Projektverantwortliche hat nach #71 eine Suche nach Postleitzahl als weitere Verbesserung freigegeben. Sie stammt nicht aus den Interviews I-01/I-02 und nicht aus einer Vorgabe der Lehrveranstaltung. Sie ergänzt REQ-02 um die folgenden Unteranforderungen und Akzeptanzkriterien. REQ-02.1, REQ-02.2, AK-02.1, AK-02.2 und alle übrigen Anforderungen bleiben unverändert. Der Ausschluss „Suche nach Postleitzahl“ im Absatz zu #71 betraf nur den Umfang von #71. Weiterhin nicht Teil der Anwendung: Umkreissuche, Standortbestimmung (GPS), Karten, externe Dienste, bundesweite Hallensuche und echte Buchungssysteme. Use Case: UC-09.

- **REQ-02.3:** Das System muss dem Gast die Möglichkeit bieten, die Hallenliste nach einer Postleitzahl zu filtern. Verglichen wird exakt, ohne Teilwort- oder Umkreissuche. Ist zusätzlich eine Stadt gewählt, muss eine Halle beide Bedingungen erfüllen (UND-Verknüpfung).
- **REQ-02.4:** Das System muss eine Postleitzahleingabe nach dem Entfernen führender und nachfolgender Leerzeichen nur annehmen, wenn sie aus genau fünf Ziffern 0–9 besteht. Die Postleitzahl wird als Zeichenkette behandelt, damit führende Nullen erhalten bleiben. Ein leeres Feld bedeutet: kein Postleitzahlfilter. Eine andere Eingabe muss das System serverseitig mit dem Hinweis „Bitte gib eine gültige fünfstellige Postleitzahl ein.“ ablehnen, ohne eine Hallenliste anzuzeigen.
- **REQ-02.5:** Findet das System zu einer gültigen Postleitzahl, gegebenenfalls zusammen mit der gewählten Stadt, keine Halle, muss es den Hinweis „Für deine Suche wurden keine Sporthallen gefunden.“ anzeigen.

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-02.3 | Mehrere Hallen haben die Postleitzahl P, eine weitere Halle eine andere Postleitzahl; die fiktiven Demo-Hallen haben keine Postleitzahl. | Der Gast sucht nach P, auch mit Leerzeichen am Anfang oder Ende. | Genau die Hallen mit der Postleitzahl P werden angezeigt, keine Demo-Halle und keine Halle mit nur teilweise übereinstimmender Postleitzahl. Das Suchfeld zeigt P, der aktive Filter wird genannt. Ein leeres Suchfeld zeigt alle Hallen. |
| AK-02.4 | Die Hallenübersicht ist geöffnet. | Der Gast gibt eine Postleitzahl ein, die nicht aus genau fünf Ziffern besteht (z. B. „2574“, „257466“, „25a46“). | Der Hinweis „Bitte gib eine gültige fünfstellige Postleitzahl ein.“ erscheint; es wird keine Hallenliste angezeigt und kein Serverfehler ausgelöst. |
| AK-02.5 | Keine Halle hat die Postleitzahl Q. | Der Gast sucht nach der gültigen Postleitzahl Q. | Der Hinweis „Für deine Suche wurden keine Sporthallen gefunden.“ erscheint. |
| AK-02.6 | Hallen mit der Postleitzahl P liegen in Stadt X, nicht in Stadt Y. | Der Gast wählt Stadt X und P bzw. Stadt Y und P. | Bei X und P erscheinen genau die Hallen, die beide Bedingungen erfüllen; bei Y und P erscheint der Hinweis aus AK-02.5. |
| AK-02.7 | Ein Stadt- oder Postleitzahlfilter ist aktiv. | Der Gast wählt „Filter zurücksetzen“. | Beide Filter sind aufgehoben; alle Hallen einschließlich der Demo-Hallen werden angezeigt. |

**Änderung 09.12.2026 (Issue #75, R30-12):** Die Hinweise in REQ-02.4, REQ-02.5, AK-02.4 und AK-02.5 sprechen die Nutzer jetzt mit „du“ an, weil die Anwendung seit #75 durchgehend duzt. Bisher lauteten sie „Bitte geben Sie eine gültige fünfstellige Postleitzahl ein.“ und „Für Ihre Suche wurden keine Sporthallen gefunden.“. Fachlicher Inhalt, Prüfregeln und Akzeptanzkriterien sind unverändert. Die Du-Ansprache hat der Projektverantwortliche im Auftrag zu #75 festgelegt.

**Änderung 09.12.2026 (Issue #75, Entfernen der Demo-Hallen):** Die Vorbedingung von AK-02.3 („die fiktiven Demo-Hallen haben keine Postleitzahl“) und die Formulierung „einschließlich der Demo-Hallen“ in AK-02.7 stammen aus der Zeit mit Demo-Hallen. Mit den aktuellen Startdaten bedeutet AK-02.7: Alle 30 Hallen werden angezeigt. AK-02.3 gilt weiter für jede Halle ohne Postleitzahl, etwa eine Demo-Halle in einer isolierten Testdatenbank (TC-165, TC-168). Die Kriterien selbst sind nicht geändert.

**Hinweistext seit Issue #75:** Der Hinweis zum Studienprojekt aus #71 steht als Hinweisleiste oben auf jeder Seite und in der Fußzeile: „Diese Anwendung ist ein Studienprojekt. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“ Die Fußzeile ergänzt: „Die Hallenstandorte sind real, ausgenommen die als fiktiv gekennzeichneten Hallen ohne Anschrift.“ Inhaltlich entspricht das dem Hinweis aus #71.

**Änderung 09.12.2026 (Issue #75, R75-11):** Auf Vorgabe des Projektverantwortlichen steht in der Hinweisleiste und in der Fußzeile seitdem derselbe Wortlaut: „Diese Anwendung ist ein Studienprojekt. Die in der Hallenübersicht angezeigten Sporthallen existieren tatsächlich. Verfügbarkeiten und Buchungen werden ausschließlich simuliert. Es besteht keine Kooperation mit den Hallenbetreibern.“ Der Satz der Fußzeile zu fiktiv gekennzeichneten Hallen entfällt, weil die Übersicht nur noch reale Hallen zeigt. Der Absatz oben beschreibt den Stand bis dahin.

**Änderung 09.12.2026 (Issue #75, R75-09, ehemalige Demo-Hallen):** Der Projektverantwortliche hat eine minimale Fachregel für Altbestände ausdrücklich freigegeben. Eine ehemalige Demo-Halle ist eine Halle, die in ID, Name und Stadt genau einer der früheren Demo-Hallen entspricht und keine Anschrift hat. Für sie gilt:
- Sie erscheint nicht in der Hallenübersicht, nicht in Stadtfilter oder Postleitzahlsuche und nicht in Treffer- oder Kennzahlen.
- Sie kann nicht neu gebucht werden, auch nicht über direkte HTTP-Anfragen; die Zeitfensteransicht behandelt sie wie eine unbekannte Halle.
- Bestehende Buchungen bleiben vollständig erhalten. Sie erscheinen unter „Meine Buchungen“ mit der Kennzeichnung „Ehemalige fiktive Demo-Halle – nicht mehr buchbar“ und lassen sich stornieren (REQ-05.1, REQ-05.2 unverändert).
- Nach der letzten Stornierung entfernt der nächste Start die Halle (Entwurf §5.2).

Die Regel betrifft nur Datenbanken mit Altbeständen; die regulären Startdaten enthalten keine Demo-Hallen. REQ-02.1 bis REQ-02.5, REQ-04 und REQ-05 bleiben im Wortlaut unverändert.

### US-03 – Freie Zeitfenster ansehen (REQ-03)

Als Gast möchte ich die freien Zeitfenster einer Halle an einem gewählten Datum sehen, um meine Sportaktivität planen zu können.


**Zuordnung:** E-2 · Ziel Z-1 · Stakeholder S-01/S-02 · UC-03 · Quelle P; I-01 bevorzugt feste Zeitfenster und I-02 wünscht buchbare Zeitfenster. Die fünf Zeitfenster von jeweils 60 Minuten zwischen 17:00 und 22:00 Uhr sind eine MVP-Entscheidung. Beide Interviewpartner nannten 90 Minuten als gewünschte Nutzungsdauer.


**Detaillierte Anforderungen:**

- **REQ-03.1:** Das System muss dem Gast für eine ausgewählte Halle und ein ausgewähltes Datum die fünf festgelegten Zeitfenster anzeigen.
- **REQ-03.2:** Das System muss für jedes dieser Zeitfenster anzeigen, ob es frei oder belegt ist.

**Akzeptanzkriterien:**

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-03.1 | Für Halle A bestehen am 10.12.2026 keine Buchungen. | Der Gast wählt Halle A und dieses Datum. | Alle fünf Zeitfenster von 17 bis 22 Uhr werden als frei angezeigt. |
| AK-03.2 | Für Halle A ist am 10.12.2026 das Zeitfenster 18–19 Uhr gebucht. | Der Gast öffnet die Zeitfensterübersicht für diese Halle und dieses Datum. | 18–19 Uhr ist belegt; die übrigen ungebuchten Zeitfenster sind frei. |

### US-04 – Zeitfenster buchen (REQ-04)

Als angemeldeter Nutzer möchte ich ein freies Zeitfenster buchen, um eine verlässliche Hallenzeit für mein Training zu haben.


**Zuordnung:** E-3 · Ziele Z-2, Z-2.1, Z-3, Z-3.1 · Stakeholder S-01/S-02 · UC-04 · Quelle P und MVP-Entscheidung; I-01 und I-02 stützen den Bedarf an buchbaren Hallenzeiten beziehungsweise Zeitfenstern. Die automatische Verfügbarkeitsprüfung und der Ausschluss von Doppelbuchungen sind festgelegte MVP-Lösungen und keine ausdrücklich bestätigten Interviewanforderungen.


**Detaillierte Anforderungen:**

- **REQ-04.1:** Das System muss dem angemeldeten Nutzer die Möglichkeit bieten, ein freies Zeitfenster einer Halle an einem Datum zu buchen und die erfolgreiche Buchung zu bestätigen.
- **REQ-04.2:** Falls ein Zeitfenster für dieselbe Halle und dasselbe Datum bereits gebucht ist oder mehrere Buchungsversuche gleichzeitig eingehen, muss das System höchstens eine Buchung speichern und alle weiteren Buchungsversuche ablehnen sowie einen verständlichen Hinweis anzeigen.
- **REQ-04.3:** Falls eine Person nicht angemeldet ist, muss das System deren Buchungsversuch ablehnen. Es darf keine Buchung entstehen.
- **REQ-04.4:** Falls das Datum eines Buchungsversuchs vor dem aktuellen Kalenderdatum in der Anwendungszeitzone Europe/Berlin liegt, muss das System den Buchungsversuch ablehnen und einen verständlichen Hinweis anzeigen. Es darf keine Buchung entstehen. Die Prüfung muss serverseitig erfolgen und gilt auch für direkt übermittelte HTTP-Anfragen; eine Absicherung allein über die Oberfläche genügt nicht. Maßgeblich ist nur das Kalenderdatum: Buchungen für heute und für zukünftige Tage bleiben nach REQ-04.1 und REQ-04.2 möglich, auch wenn die Uhrzeit eines Zeitfensters am heutigen Tag bereits vergangen ist.

**Akzeptanzkriterien:**

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-04.1 | Nutzer A ist angemeldet; Halle A ist am 10.12.2026 von 18–19 Uhr frei. | Nutzer A bucht dieses Zeitfenster. | Genau eine Buchung für Nutzer A entsteht, eine Bestätigung erscheint und das Zeitfenster ist belegt. |
| AK-04.2 | Nutzer A und Nutzer B sind angemeldet. Nutzer A hat das Zeitfenster bereits gebucht. | Nutzer B versucht, dieselbe Halle am selben Datum im selben Zeitfenster zu buchen. | Die zweite Buchung wird abgelehnt und ein verständlicher Hinweis angezeigt. Die erste Buchung bleibt unverändert. |
| AK-04.3 | Ein Gast ist nicht angemeldet und das Zeitfenster ist frei. | Der Gast versucht eine Buchung auszulösen. | Es wird keine Buchung angelegt. |
| AK-04.4 | Zwei angemeldete Nutzer versuchen gleichzeitig, dasselbe freie Zeitfenster derselben Halle am selben Datum zu buchen. | Beide Buchungsversuche werden verarbeitet. | Genau eine Buchung entsteht. Der andere Buchungsversuch wird abgelehnt und der betroffene Nutzer erhält einen verständlichen Hinweis. |
| AK-04.5 | Heute ist in Europe/Berlin der 10.12.2026. Nutzer A ist angemeldet; für Halle A besteht am 09.12.2026 keine Buchung. | Nutzer A versucht, Halle A am 09.12.2026 im Zeitfenster 18–19 Uhr zu buchen, sowohl über die Oberfläche als auch mit einer direkt übermittelten Anfrage ohne die Oberfläche. | Beide Buchungsversuche werden abgelehnt und der Hinweis „Vergangene Tage können nicht gebucht werden.“ erscheint. Es wird keine Buchung gespeichert; bestehende Buchungen bleiben unverändert. |
| AK-04.6 | Heute ist in Europe/Berlin der 10.12.2026. Nutzer A ist angemeldet; Halle A ist am 10.12.2026 von 18–19 Uhr frei. | Nutzer A bucht dieses Zeitfenster. | Genau eine Buchung für Nutzer A entsteht, eine Bestätigung erscheint und das Zeitfenster ist belegt. |
| AK-04.7 | Heute ist in Europe/Berlin der 10.12.2026. Nutzer A ist angemeldet; Halle A ist am 11.12.2026 von 18–19 Uhr frei. | Nutzer A bucht dieses Zeitfenster. | Genau eine Buchung für Nutzer A entsteht, eine Bestätigung erscheint und das Zeitfenster ist belegt. |

**Änderung 07.12.2026 (Issue #29):** REQ-04.4 und AK-04.5 bis AK-04.7 ergänzen die Buchungsregel für vergangene Tage nach verbindlicher fachlicher Entscheidung des Projektverantwortlichen; das aktuelle Kalenderdatum wird ausschließlich in der Anwendungszeitzone Europe/Berlin bestimmt. In AK-04.5 bis AK-04.7 ist „heute“ ein festgelegtes Szenariodatum (10.12.2026, Europe/Berlin). Für die Prüfung wird dieses Datum vorgegeben, damit die Ergebnisse unabhängig vom tatsächlichen Ausführungsdatum und von der Systemuhr reproduzierbar sind. REQ-04.1 bis REQ-04.3 und AK-04.1 bis AK-04.4 bleiben unverändert.

### US-05 – Eigene Buchungen verwalten (REQ-05)

Als angemeldeter Nutzer möchte ich meine eigenen Buchungen ansehen und stornieren, um meine Trainingszeiten im Blick zu behalten und bei Planänderungen Hallenzeiten wieder freizugeben.


**Zuordnung:** E-3 · Ziel Z-2 · Stakeholder S-01/S-02 · UC-05 (Stornieren), UC-06 (Ansehen) · Quelle P und MVP-Entscheidung. Eine persönliche Buchungsübersicht und die Stornierung eigener Buchungen wurden in I-01/I-02 nicht ausdrücklich als Funktionen gefordert. I-02-A6 nennt flexible Angebote bei kurzfristigem Entfall als verwandten, aber nicht gleichbedeutenden Erweiterungsbedarf.


**Detaillierte Anforderungen:**

- **REQ-05.1:** Das System muss dem angemeldeten Nutzer eine Übersicht seiner eigenen Buchungen mit Halle, Datum und Zeitfenster anzeigen.
- **REQ-05.2:** Das System muss dem angemeldeten Nutzer die Möglichkeit bieten, eine eigene bestehende Buchung zu stornieren, sodass das zugehörige Zeitfenster wieder frei wird.
- **REQ-05.3:** Falls ein Nutzer versucht, die Buchung eines anderen Nutzers einzusehen oder zu stornieren, muss das System diesen Zugriff ablehnen; die fremde Buchung darf nicht verändert werden.

**Akzeptanzkriterien:**

| ID | Gegeben | Wenn | Dann |
|---|---|---|---|
| AK-05.1 | Nutzer A und Nutzer B haben jeweils eine Buchung. | Nutzer A öffnet seine Buchungsübersicht. | Nur die eigene Buchung von A wird mit Halle, Datum und Zeitfenster angezeigt. |
| AK-05.2 | Nutzer A ist angemeldet und besitzt eine Buchung. | Er storniert seine Buchung. | Die Buchung erscheint nicht mehr in seiner Übersicht und das Zeitfenster wird wieder frei. |
| AK-05.3 | Nutzer A ist angemeldet; eine Buchung gehört Nutzer B. | A versucht direkt auf diese fremde Buchung zuzugreifen oder sie zu stornieren. | Der Zugriff wird abgelehnt, die Buchung bleibt erhalten und belegt das Zeitfenster weiterhin. |

## 4. Priorisierung nach MoSCoW

Must = zwingend im MVP; Should = wichtig, aber verzichtbar; Could = optional; Won't = nicht Bestandteil dieser Projektversion. Die Projektaufgabe P1 (S. 2) verlangt eine Priorisierung mit Begründung je Anforderung und nennt MoSCoW als Beispiel. Die Prioritäten beruhen auf dem Projektplan. Der Projektverantwortliche hat sie am 13.12.2026 validiert (R40-06):
- Unter den funktionalen Anforderungen gibt es keine Should-Anforderung.
- Could sind REQ-02.3 bis REQ-02.5.
- Die Prioritäten der nichtfunktionalen Anforderungen stehen in [05-nfr](05-nfr.md), Abschnitt 5.

| ID | Anforderung | Priorität | Begründung (Rationale) |
|---|---|---|---|
| REQ-01 | Mit vorhandenem Konto anmelden | Must | Buchungen und Stornierungen müssen einer Identität zugeordnet werden können. |
| REQ-02 | Hallen anzeigen und nach Stadt filtern | Must | Eine passende Halle muss vor der Buchung gefunden werden können. |
| REQ-02.3 bis REQ-02.5 | Hallenliste nach Postleitzahl filtern (nachträgliche Erweiterung #73) | Could | Optionale Funktion, nicht Teil des ursprünglichen MVP. Der Stadtfilter (REQ-02.2) ermöglicht weiterhin die vollständige Hallenauswahl. Entscheidung des Projektverantwortlichen vom 13.12.2026. |
| REQ-03 | Freie Zeitfenster für Halle und Datum anzeigen | Must | Die Sichtbarkeit der Verfügbarkeit ist Grundlage der Buchung. |
| REQ-04 | Freies Zeitfenster buchen und Doppelbuchungen verhindern | Must | Die verlässliche Buchung ist der zentrale Nutzen des Systems. |
| REQ-04.4 | Vergangene Buchungstage ablehnen | Must | Vergangene Buchungstage dürfen nicht buchbar sein, da sonst fachlich ungültige Buchungen entstehen könnten. Grundlage ist die Entscheidung des Projektverantwortlichen vom 07.12.2026; Priorität bestätigt am 13.12.2026. |
| REQ-05 | Eigene Buchungen ansehen und stornieren | Must | Nutzer brauchen Übersicht und müssen nicht benötigte Zeitfenster wieder freigeben können. |
| REQ-06 | Registrierung neuer Nutzer | Won't | Vorhandene Testkonten genügen für den geplanten Funktionsnachweis. |
| REQ-07 | Hallenverwaltung durch den Hallenverwalter | Won't | Hallen werden zunächst als Startdaten bereitgestellt. |
| REQ-08 | Bezahlung, E-Mail und Kartenansicht | Won't | Diese Funktionen liegen außerhalb des begrenzten Semesterumfangs. |

**Vererbungsregel (präzisiert am 13.12.2026, R40-06):**
- Eine Unteranforderung übernimmt die Priorität und die Begründung ihrer übergeordneten Anforderung, wenn die Tabelle keine eigene Zeile für sie enthält.
- Eine eigene Zeile mit eigener Begründung ist nötig, wenn die Unteranforderung nachträglich ergänzt wurde oder von der Priorität der übergeordneten Anforderung abweicht.

Daraus ergibt sich:
- **Must durch Übernahme:** REQ-01.1, REQ-01.2, REQ-02.1, REQ-02.2, REQ-03.1, REQ-03.2, REQ-04.1 bis REQ-04.3 und REQ-05.1 bis REQ-05.3.
- **Eigene Zeile:** REQ-02.3 bis REQ-02.5 (Could) und REQ-04.4 (Must).

Die Priorität sagt aus, wie verzichtbar eine Anforderung für den Projektumfang ist. Das Wort „muss“ in den Anforderungstexten beschreibt dagegen das verbindliche Verhalten der angebotenen Funktion. Beides bleibt unverändert, ebenso alle Akzeptanzkriterien, auch bei der Could-Anforderung REQ-02.3 bis REQ-02.5. Die Gründe der übernommenen Prioritäten ergeben sich aus der zugehörigen Story und der konkretisierten Funktion (gültige Anmeldung, gezielte Suche, sichtbare Verfügbarkeit, Konfliktvermeidung bzw. eigene Buchungsverwaltung).

**Ergänzungen ohne eigene ID (Entscheidung 13.12.2026):**
- Das Abmelden (#26) ist REQ-01 zugeordnet.
- Die realen Hallenstandorte (#71) sind REQ-02 zugeordnet.
- Das Webdesign (#75) ist eine dokumentierte Gestaltungsentscheidung, keine Anforderung.
- Neue REQ-IDs entstehen dadurch nicht.
- Die Kandidaten K-02 (Preisübersicht) und K-03 (Hallengröße und Materialien) bleiben Could-Kandidaten in der [Interviewauswertung](erhebung/auswertung.md), Abschnitt 5. Sie haben keine REQ-ID und sind keine verbindlichen Anforderungen.

**Änderungsvermerk 13.12.2026 (#40, R40-06):**
- **Bisheriger Stand:** „In diesem bewusst kleinen MVP sind bisher keine Should- oder Could-Anforderungen festgelegt. Die Prioritäten beruhen auf dem Projektplan und sind zu validieren.“ Die Unteranforderungen erbten pauschal die Priorität der übergeordneten Anforderung.
- **Neu nach Entscheidung des Projektverantwortlichen:**
  - Validierung der Prioritäten;
  - Zeilen für REQ-02.3 bis REQ-02.5 (Could) und REQ-04.4 (Must, mit ausdrücklicher Begründung);
  - präzisierte Vererbungsregel;
  - Zuordnung der Ergänzungen ohne ID;
  - Hinweis auf P1, S. 2.
- **Unverändert:** IDs, Anforderungstexte und Akzeptanzkriterien.
- Die Formulierung erfolgte mit Claude Code (Opus). Claude Code hat P1 nicht selbst eingesehen.

## 5. Übersicht der Querverweise

| Epic | Story | Anforderung | Ziel(e) | Geplanter Use Case | Akzeptanzkriterien |
|---|---|---|---|---|---|---|
| E-1 | US-01 | REQ-01 | Z-2 | UC-01 | AK-01.1 bis AK-01.2 |
| E-2 | US-02 | REQ-02 | Z-1 | UC-02 (UC-08, UC-09) | AK-02.1 bis AK-02.7 (AK-02.3 bis AK-02.7 seit #73) |
| E-2 | US-03 | REQ-03 | Z-1 | UC-03 | AK-03.1 bis AK-03.2 |
| E-3 | US-04 | REQ-04 | Z-2, Z-2.1, Z-3, Z-3.1 | UC-04 | AK-04.1 bis AK-04.7 |
| E-3 | US-05 | REQ-05 | Z-2 | UC-05, UC-06 | AK-05.1 bis AK-05.3 |

Die Won't-Anforderungen erhalten keine Implementierungs- oder Testzuordnung für diese Projektversion. Akzeptanztest-IDs (AT-…) werden später aus den AK-IDs abgeleitet und in der [Traceability-Matrix](../traceability.md) verknüpft.

## 6. Offene Punkte und Validierung

- [ ] Echte Interviewantworten auswerten und passende Aussagen mit IDs (z. B. I-01-A1) zuordnen. Keine Quellen-IDs ohne tatsächlich dokumentierte Aussage vergeben.
- [ ] Anforderungen, Prioritäten, feste Zeitfenster und Zielbezüge überprüfen; Abweichungen dokumentieren.
- [ ] Akzeptanzkriterien auf Eindeutigkeit, Vollständigkeit und Prüfbarkeit kontrollieren.
- [ ] Use-Case-Diagramm und Beschreibungen erstellen (Issue #10); Querverweise prüfen.
- [ ] Nichtfunktionale Anforderungen separat dokumentieren (Issue #11).
- [ ] Traceability-Matrix ergänzen (Issue #12), zentrale KI-Dokumentation aktualisieren und Validierung vor v0.1 abschließen (Issue #13).

## Quellen

- Offizielle Projektaufgabe Software Engineering WS 2026/27, Kai Petersen, S. 2, Abschnitt 3, Artefakt 1 (Anforderungen).
- Claude-Gesamtplan vom 28.11.2026, S. 2–3 und 10 (MVP, Epics, User Stories, Satzschablone, Priorisierung).
- Musterlösung Übungsblatt 2, S. 3–4, Aufgabe 3 (User-Story-Vorlage und detaillierte Anforderungen).

---
**KI-Nutzung:** Entwurf mit ChatGPT (01.12.2026). Prompt sinngemäß: Im laufenden HallenBuchung-Projekt mit Epics, User Stories, Akzeptanzkriterien und funktionalen Anforderungen gemäß Projektplan fortfahren. ChatGPT hat die vorhandenen REQ-IDs beibehalten, Unter-IDs und AK-IDs zur eindeutigen Zuordnung vorgeschlagen und die Prüfbedingungen formuliert. Eigene Prüfung und Änderungen durch den Projektverantwortlichen: noch offen. Ergänzung von REQ-04.4 und AK-04.5 bis AK-04.7 am 07.12.2026 mit Claude Code (Opus) nach den fachlichen Entscheidungen des Projektverantwortlichen (vergangene Tage, Zeitzone Europe/Berlin, Hinweistext); Prüfung durch den Projektverantwortlichen steht aus. Hinweis zur nachträglichen Erweiterung #71 unter US-02 am 07.12.2026 mit Claude Code (Opus); Prüfung durch den Projektverantwortlichen steht aus. REQ-02.3 bis REQ-02.5 und AK-02.3 bis AK-02.7 (#73) am 07.12.2026 mit Claude Code (Opus) nach den Vorgaben des Projektverantwortlichen im Arbeitsauftrag zu #73 formuliert; Prüfung durch den Projektverantwortlichen steht aus. Details: [KI-Protokoll](../ki-nutzung.md).
