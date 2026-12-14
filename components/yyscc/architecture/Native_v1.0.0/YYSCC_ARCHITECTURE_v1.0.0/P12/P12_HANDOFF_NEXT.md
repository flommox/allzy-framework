# P12 – Übergabe nach Architektur-Freeze

Der nächste Schritt ist **nicht** eine weitere Architekturphase und nicht ein generischer Implementierungs-PASS. Nach P12 werden gemäß P00 zuerst die tatsächlichen Yin- und Yang-Module für den YYSCC-Checker selbst aus der eingefrorenen Sollarchitektur abgeleitet und von einem normativen Owner abgenommen. Erst danach folgen konkrete modulweise Implementierung, testbare Laufzeit, realer Testplan, echte Trust-/Sandbox-Nachweise und ein auf den Checker-Code selbst bezogener vollständiger VerificationRequest.

## Pakettransfer
- Ein neues Arbeitsumfeld muss das P12-ZIP auspacken, das `START_HIER.md` öffnen, das P11-Original und alle darin direkt enthaltenen P00–P10-Originalarchive anhand von `AUDIT/ORIGINAL_ARCHIVE_HASHES.json` prüfen und `AUDIT/verify_p12.py` ausführen.
- Keine alte P00-Datei nachträglich überschreiben. Das Dokument `P12_CLI_EXITCODE_RESOLUTION.md` ist bei der Yang-Ausarbeitung der öffentlichen CLI zwingend mitzunehmen.
- Externe Adapter, CI-Provider und KI-Reviewer bleiben optionale Consumers. Der Checker prüft Source/Norm/Evidence read-only und kann nur externe Agenten zur Reparatur anweisen.
- Jede Änderung am festgelegten System verlangt eine neue Architekturrevision mit vollständigem Re-Audit; innerhalb einer noch unveränderten Version sind ausschließlich Nichtnorm-Errata zulässig.

## Offene Abnahmepflichten vor Produktfreigabe
Implementierungs-Konformität, Host-/Sandbox-Security, Test-Oracle-Vertrauen, Signatur- und Revocation-Wirkung, Format-Interop, API-/CLI-/CI-Abnahme, Partial-vs-Full-Recheck, sichere Ausgabe-Renderer, Failure-Injection, Egress und Datenschutz. Ohne diese keine echte Produktfreigabe.
