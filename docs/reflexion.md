# Reflexion – Softwareprojekt HallenBuchung

## Projektverlauf und Motivation

Die Idee für HallenBuchung entstand, weil ich das Problem mit der Buchung von Sporthallen kenne. Außerdem hatte ich auf dem Markt keine passende Lösung gefunden, die meinen Vorstellungen entsprach. Deshalb wollte ich eine eigene Anwendung entwickeln, die den Buchungsprozess einfacher und übersichtlicher macht.

Zu Beginn des Projekts führte ich zwei Interviews mit Personen aus dem Sportbereich durch. Ich entschied mich bewusst für einen Sportlehrer, den ich persönlich kenne, und einen Kommilitonen, der regelmäßig in Sporthallen Sport treibt. Die Interviews waren für mich sehr hilfreich, da ich dadurch unterschiedliche Perspektiven und tatsächliche Bedürfnisse kennenlernen konnte.

Besonders interessant war der Wunsch beider Befragten nach 90-minütigen Buchungszeiten statt der ursprünglich geplanten 60 Minuten. Trotzdem entschied ich mich bewusst für 60 Minuten. Ein Handballspiel dauert beispielsweise ebenfalls 60 Minuten. Außerdem wollte ich ermöglichen, dass möglichst viele Sportgruppen an einem Tag dieselbe Halle nutzen können, anstatt dass einzelne Gruppen mehrere Stunden hintereinander buchen. Rückblickend halte ich diese Entscheidung für sinnvoll.

## Anforderungen und Weiterentwicklung

Die Anforderungsphase war einer der längsten und umfangreichsten Teile des Projekts. Dabei habe ich gelernt, wie wichtig es ist, die Bedürfnisse der Nutzer frühzeitig zu verstehen und daraus konkrete Anforderungen abzuleiten.

Ursprünglich war geplant, lediglich drei Demo-Hallen anzuzeigen und auf eine Postleitzahlsuche zu verzichten. Während der Entwicklung merkte ich jedoch, dass mir diese Funktionen für eine realistische Anwendung fehlten. Deshalb ergänzte ich umliegende Städte, integrierte 30 reale Sporthallen, entwickelte eine Postleitzahlsuche und verbesserte das Webdesign deutlich. Rückblickend waren diese Erweiterungen für mich besonders wertvoll, weil sie die Anwendung praxisnäher und professioneller machten.

Im weiteren Projektverlauf wurde außerdem die ursprünglich vorgesehene Bearbeitung von Änderungsanforderungen auf Entscheidung des Professors vollständig gestrichen.

## Architektur und Implementierung

Besonders viel Spaß hatte ich an der Gestaltung und Implementierung der Anwendung. Nach der langen Planungs- und Dokumentationsphase war es motivierend, endlich ein sichtbares Produkt entstehen zu sehen.

Das Feedback meines Professors am 04.12. war dabei besonders wertvoll. Er gab mir hilfreiche Tipps zur Programmierung und Implementierung, die meine weitere Arbeitsweise deutlich verbessert haben.

Während des Projekts konnte ich mein technisches Verständnis erheblich erweitern. Ich habe einen guten Einblick in Python und die verschiedenen Architekturschichten bekommen. Insbesondere die Implementierung der Anmeldung, Buchung und Stornierung kann ich inzwischen gut nachvollziehen und größtenteils erklären. Natürlich kann ich noch nicht jede einzelne Codezeile vollständig erklären, aber mein Verständnis hat sich im Laufe des Projekts deutlich verbessert.

## Qualitätssicherung und Zusammenarbeit mit KI

Eine wichtige Erfahrung war für mich die Qualitätssicherung. Ich habe gelernt, dass eine funktionierende Anwendung nicht automatisch eine qualitativ hochwertige Anwendung ist. Tests, Codequalität, Dokumentation und regelmäßige Überprüfungen gehören ebenfalls zu einer guten Softwareentwicklung.

Bei der Arbeit mit KI-Werkzeugen habe ich unterschiedliche Aufgaben verteilt. ChatGPT nutzte ich überwiegend für Kommunikation, Planung, Prompting und Dokumentation. Außerdem hat ChatGPT die erste Implementierung der Datenzugriffsschicht erstellt (Commit `75d448c`). Claude Code war für mich die wichtigste Unterstützung bei der eigentlichen Implementierung. Besonders überzeugt haben mich die Qualität der Ergebnisse, die direkte Verbindung mit VS Code und GitHub sowie die Möglichkeiten zur automatisierten Durchführung von Tests.

Trotz dieser Unterstützung wurde mir bewusst, dass man die Ergebnisse einer KI verstehen und überprüfen muss. Ich kann inzwischen einen großen Teil des Codes nachvollziehen, allerdings ist meine eigene vollständige Quellcodeprüfung noch nicht abgeschlossen.

## Dokumentation und Projektorganisation

Der Dokumentationsaufwand war sehr hoch und teilweise zeitaufwendig. Trotzdem habe ich dadurch verstanden, wie ein Softwareentwicklungsprojekt von Grund auf organisiert wird. Ohne eine gute Dokumentation verliert man schnell den Überblick über Anforderungen, Entscheidungen und den aktuellen Entwicklungsstand.

Besonders hilfreich war für mich die Arbeit mit GitHub. Durch Issues, Releases und Milestones konnte ich jederzeit nachvollziehen, welche Aufgaben noch offen waren und welche bereits abgeschlossen wurden. Außerdem habe ich gelernt, wie wichtig eine strukturierte Versionsverwaltung für die Zusammenarbeit und Organisation eines Softwareprojekts ist.

## Verbesserungsmöglichkeiten und Fazit

Zu Beginn des Projekts entstand zunächst Zeitdruck, weil ich den tatsächlichen Aufwand eines so großen Softwareprojekts noch nicht richtig einschätzen konnte. Durch kontinuierliche Arbeit und mehrere Stunden täglich konnte ich den Zeitplan jedoch zunehmend besser bewältigen.

Bei einem zukünftigen Projekt würde ich insbesondere die einzelnen Phasen realistischer planen, die Anforderungen früher stabilisieren und eigene Codeüberprüfungen von Anfang an regelmäßig durchführen. Auch die Dokumentation und Rückverfolgbarkeit würde ich direkt während der Entwicklung konsequent pflegen.

Mein wichtigstes Lernergebnis ist, dass man ein Softwareentwicklungsprojekt immer als Ganzes betrachten muss. Jedes einzelne Artefakt ist wichtig und bildet die Grundlage für weitere Arbeitsschritte. Interviews, Anforderungen, Architektur, Entwurf, Implementierung und Testing hängen eng miteinander zusammen. Wenn ein Bereich nicht sorgfältig bearbeitet wird, kann sich das auf alle nachfolgenden Schritte auswirken.

Das Projekt hat mir gezeigt, dass erfolgreiche Softwareentwicklung weit mehr bedeutet als nur Programmieren. Entscheidend ist das Zusammenspiel aller Phasen, von der ersten Idee bis zur fertigen Anwendung.

---

**KI-Nutzung:** Die persönlichen Erfahrungen, Bewertungen und Schlussfolgerungen in dieser Reflexion stammen vom Projektverantwortlichen. ChatGPT hat bei der Ausarbeitung unterstützt: gezielte Fragen, Strukturierung und Formulierung des ersten vollständigen Entwurfs. Claude Code (Opus 5.5) hat die Reflexion mit der Projektdokumentation abgeglichen und überarbeitet (Anzahl der Demo-Hallen, Hinweis auf `75d448c`, Formatierung). Einzelheiten: [KI-Nutzung](ki-nutzung.md#reflexion-schreiben-42-14122026).
