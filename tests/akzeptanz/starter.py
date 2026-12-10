"""starter – Startet die Anwendung mit festem Anwendungsdatum.

Wird von den Browserläufen als Serverprozess gestartet.
Das Datum kommt aus der Umgebungsvariablen AT04_HEUTE; der Port
aus dem ersten Argument. Nur für die Browserläufe.

Autor/Projektverantwortlicher: waleedamd786
Erstellt: 07.12.2026 im Scratchpad; ins Repository übernommen am
10.12.2026 (Issue #36); dabei nur formale Ruff-Korrekturen,
Prüflogik und Sollwerte unverändert
Bezug: REQ-04.4; Issues #29, #36
KI-Unterstützung: vollständig mit Claude Code (Opus) erstellt.
Prüfung durch den Projektverantwortlichen steht aus.
"""
import os
import sys
from datetime import date

from hallenbuchung import create_app

HEUTE = date.fromisoformat(os.environ["AT04_HEUTE"])
app = create_app({"HEUTE": lambda: HEUTE})
app.run(host="127.0.0.1", port=int(sys.argv[1]))
