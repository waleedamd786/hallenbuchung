# Traceability-Matrix -- HallenBuchung

**Status:** Arbeitsstand v0.1, 02.12.2026. Die Zuordnungen der
funktionalen Anforderungen REQ-01 bis REQ-05 zu Zielen, Quellen, User
Stories und Use Cases sind eingetragen. Noch offene
Projektentscheidungen sind ausdrücklich gekennzeichnet.

## Zweck

Die Traceability-Matrix stellt die Nachvollziehbarkeit der Anforderungen
sicher: von der ursprünglichen Quelle und dem Projektziel über User
Stories und Use Cases bis zur späteren Architektur, zum Entwurf, zur
Implementierung und zum Test.

## Matrix

  --------------------------------------------------------------------------------------------------------
  Ziel     Quelle                   Anforderung   User    Use Case Architektur   Entwurf   Code    Test
                                                  Story                                            
  -------- ------------------------ ------------- ------- -------- ------------- --------- ------- -------
  Z-0, Z-2 I-01-A8; I-02-A8; P      REQ-01        US-01   UC-01    offen         offen     offen   offen
           (vorhandene Testkonten                                                                  
           als MVP-Entscheidung)                                                                   

  Z-0, Z-1 I-01-A3, I-01-A4;        REQ-02        US-02   UC-02,   offen         offen     offen   offen
           I-02-A4; P (Stadtfilter                        UC-08                                    
           als MVP-Ausgestaltung)                                                                  

  Z-0, Z-1 I-01-A4, I-01-A5,        REQ-03        US-03   UC-03    offen         offen     offen   offen
           I-01-A7; I-02-A5,                                                                       
           I-02-A6, I-02-A7; P;                                                                    
           D-01                                                                                    
           (90-Minuten-Vorschlag,                                                                  
           Freigabe offen)                                                                         

  Z-0,     I-01-A2, I-01-A3;        REQ-04        US-04   UC-04,   offen         offen     offen   offen
  Z-2,     I-02-A6; P                                     UC-07                                    
  Z-2.1,   (Doppelbuchungsschutz                                                                   
  Z-3,     als fachliche MVP-Regel,                                                                
  Z-3.1    nicht ausdrücklich als                                                                  
           Interviewproblem                                                                        
           bestätigt)                                                                              

  Z-0, Z-2 I-02-A6 (indirekter      REQ-05        US-05   UC-05,   offen         offen     offen   offen
           Bezug zu kurzfristigen                         UC-06                                    
           Ausfällen); P (eigene                                                                   
           Buchungsübersicht und                                                                   
           Stornierung als                                                                         
           MVP-Entscheidung)                                                                       
  --------------------------------------------------------------------------------------------------------

## Quellen und Einordnung

-   **I-01:** [Interview I-01 --
    Hallensportnutzer](requirements/erhebung/interview-01.md). I-01-A1
    bis I-01-A8 bezeichnen die einzelnen Interviewaussagen.
-   **I-02:** [Interview I-02 -- Sportlehrer und
    Sportveranstalter](requirements/erhebung/interview-02.md). I-02-A1
    bis I-02-A8 bezeichnen die einzelnen Interviewaussagen.
-   **Auswertung:** [Gemeinsame Auswertung der
    Anforderungserhebung](requirements/erhebung/auswertung.md). Sie
    dokumentiert, welche Interviewaussagen Anforderungen unterstützen
    und welche Punkte Projektentscheidungen bleiben.
-   **P:** Claude-Gesamtplan vom 28.11.2026. Er beschreibt den geplanten
    MVP-Umfang und dient als Quelle für die ursprüngliche
    Projektplanung.
-   **D-01:** Entscheidungsvorschlag aus der gemeinsamen
    Interviewauswertung: vier feste Zeitfenster à 90 Minuten statt fünf
    Zeitfenster à 60 Minuten. Die Freigabe durch den
    Projektverantwortlichen ist noch offen.

**Wichtig zur Interpretation:** Eine Interviewaussage ist nicht
automatisch eine bestätigte Systemanforderung. Insbesondere sind der
Stadtfilter, vorhandene Testkonten, der Schutz vor Doppelbuchungen sowie
die eigene Buchungsübersicht und Stornierung teilweise begründete
MVP-Entscheidungen. Diese dürfen nicht als ausdrücklich von den
Interviewpartnern geforderte Funktionen dargestellt werden.

## Ausgeschlossene Anforderungen (Won't)

Die folgenden Anforderungen gehören laut aktueller MoSCoW-Priorisierung
nicht zum MVP. Sie werden deshalb nicht als umzusetzende Anforderungen
mit Architektur-, Code- oder Testzuordnung geführt.

  ---------------------------------------------------------------------------
  ID                Anforderung        Priorität         Begründung
  ----------------- ------------------ ----------------- --------------------
  REQ-06            Registrierung      Won't             Vorhandene
                    neuer Nutzer                         Testkonten genügen
                                                         für den geplanten
                                                         Funktionsnachweis.

  REQ-07            Hallenverwaltung   Won't             Hallen werden
                    durch den                            zunächst als
                    Hallenverwalter                      Startdaten
                                                         bereitgestellt.

  REQ-08            Bezahlung, E-Mail  Won't             Diese Funktionen
                    und Kartenansicht                    liegen außerhalb des
                                                         begrenzten
                                                         Semesterumfangs.
  ---------------------------------------------------------------------------

## Nichtfunktionale Anforderungen (NFR)

Die NFR-Zeilen werden ergänzt, sobald die endgültige Datei
`requirements/05-nfr.md` abgeglichen wurde. NFR-IDs, Qualitätsmerkmale
und messbare Kriterien sollen direkt aus dieser Datei übernommen werden.
Bis dahin werden keine NFR-Zuordnungen zu Zielen, User Stories oder Use
Cases vorweggenommen.

## Pflege der Matrix

-   **v0.1:** Ziele, Quellen, funktionale Anforderungen, User Stories
    und Use Cases zuordnen.
-   **v0.2:** Architekturartefakte und Architekturentscheidungen
    verknüpfen.
-   **v0.3:** Entwurfsartefakte verknüpfen.
-   **v0.9:** Implementierung und Testfälle zuordnen.
-   **v1.0:** Vollständigkeit und Konsistenz prüfen.

Bei Änderungen werden die betroffenen Verweise aktualisiert. Soweit
möglich, werden relative Links zu den jeweiligen Artefakten verwendet.
Bei jeder Zuordnung ist zwischen Interviewaussage, Projektplan und
ausdrücklich getroffener Projektentscheidung zu unterscheiden.

## Verknüpfte Projektdokumente

-   [Ziele und Zielbaum](requirements/03-ziele.md)
-   [Epics, User Stories und funktionale
    Anforderungen](requirements/04-1-epics-user-stories.md)
-   [Use Cases](requirements/04-2-use-cases.md)
-   [Interview I-01](requirements/erhebung/interview-01.md)
-   [Interview I-02](requirements/erhebung/interview-02.md)
-   [Gemeinsame Auswertung](requirements/erhebung/auswertung.md)

## Grundlage

-   Claude-Gesamtplan vom 28.11.2026: vorgesehene Spalten und Pflege der
    Traceability-Matrix.
-   Interviewprotokolle I-01 und I-02; Antworten und Member Checking
    laut Projektverantwortlichem bestätigt.
-   Gemeinsame Auswertung der Anforderungserhebung: Interviewbezüge,
    offene Punkte und Entscheidungsvorschläge D-01 bis D-03.
-   `04-1-epics-user-stories.md`: REQ-01 bis REQ-05, User Stories und
    Akzeptanzkriterien.
-   `04-2-use-cases.md`: Zuordnung der Anforderungen zu UC-01 bis UC-08.

------------------------------------------------------------------------

**KI-Nutzung:** Die Matrix wurde mit ChatGPT anhand der vorhandenen
Projektdokumente und der beiden Interviewprotokolle strukturiert. Die
Interviewaussagen wurden nicht durch KI erzeugt. Die Zuordnungen
unterscheiden zwischen Interviewquellen und Projektentscheidungen. Die
fachliche Prüfung und Freigabe durch den Projektverantwortlichen bleibt
erforderlich.
