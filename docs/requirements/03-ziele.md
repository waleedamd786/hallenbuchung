# 03 – Ziele und Zielbaum

**Status:** Zielentwurf vor den Interviews. Bezug: geplantes Issue #7. Der grafische Zielbaum in `ziele.drawio.svg` wird nach der Validierung erstellt.

## Zielübersicht
| ID | Ziel | Geplanter Bezug |
|---|---|---|
| Z-0 | Hallenzeiten fair und einfach vergeben. | REQ-01 bis REQ-05 |
| Z-1 | Freie Hallenzeiten sichtbar machen. | REQ-02, REQ-03 |
| Z-2 | Online buchen und stornieren ermöglichen. | REQ-01, REQ-04, REQ-05 |
| Z-2.1 | Buchung mit wenigen Klicks ermöglichen. | REQ-04 |
| Z-3 | Doppelbelegungen ausschließen. | REQ-04 |
| Z-3.1 | Buchungen automatisch auf Verfügbarkeit prüfen. | REQ-04; gewählte Variante |
| Z-3.2 | Buchungen durch Hallenverwalter freigeben lassen. | Alternative, außerhalb des MVP |
| Z-3.3 | Jede Buchung ausführlich bestätigen. | Diskussionsalternative, nicht beschlossen |

**Quelle für alle Ziele:** Claude-Gesamtplan vom 28.11.2026, S. 10 (Zielbaumbeispiel), sowie S. 2–3 (geplanter Umfang). Interviewquellen sind noch offen. Die IDs und Zuordnungen sind vorläufig.

## Struktur des Zielbaums
- Z-0 wird durch Z-1, Z-2 und Z-3 gemeinsam erreicht (UND-Zerlegung).
- Z-2.1 konkretisiert Z-2.
- Z-3.1 und Z-3.2 sind alternative Lösungswege für Z-3 (ODER-Zerlegung). Für den MVP ist Z-3.1 vorgesehen.
- Z-3.3 ist eine mögliche zusätzliche Sicherheitsmaßnahme und steht im Konflikt mit Z-2.1, wenn sie den Buchungsablauf unnötig verlängert. Dies ist ein zu prüfender Zielkonflikt, keine bestätigte Nutzerforderung.
## Grafischer Zielbaum

![UND-/ODER-Zielbaum von HallenBuchung](ziele.drawio.svg)


## Zielkonflikt und Entscheidung
Eine ausführliche Bestätigung kann Fehlbuchungen reduzieren, jedoch zusätzliche Schritte erfordern. Für den kleinen MVP ist eine einfache Buchung mit automatischer Verfügbarkeitsprüfung vorgesehen. Die endgültige Entscheidung und eine messbare Bedienbarkeitsanforderung werden nach der Erhebung festgelegt.

## Nächste Schritte
- [ ] Ziele anhand der Interviewaussagen validieren und Quellen-IDs ergänzen.
- [x] Zielbaum in draw.io erstellen (UND: durchgezogen; ODER: gestrichelt; Konflikt kennzeichnen).
- [ ] Querverweise zu detaillierten Anforderungen und Traceability-Matrix ergänzen.

[Produktvision](01-einleitung.md) · [Stakeholder](02-stakeholder.md)

---
**KI-Nutzung:** Entwurf mit ChatGPT (30.11.2026), Prompt P-01: Markdown-Dateien für HallenBuchung erstellen. Eigene Prüfung und Änderungen: noch offen. Details: [KI-Protokoll](../ki-nutzung.md).
