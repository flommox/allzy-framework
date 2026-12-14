---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Evidence And Recheck

## P04 konsumiert P08, ersetzt P08 nicht
Eine Evidence ist nur qualifiziert, wenn der Proof auf die exakte P00-Baseline, P02 Contract-/Methodrevision, P03 Pflicht-/Geltungsscope und P08 Issuer-/Trust-/Freshness-Entscheidung zeigt. P04 wertet diese Qualifikation aus und setzt Verdicts, aber entwickelt weder Kryptografie noch eigene Evidence-Retention, Revoke-Listen oder Signaturalgorithmen.

Evidence-IDs dürfen nicht doppelt mit unterschiedlichen Payloads auftauchen. Der Coverage-Denominator stammt nie aus `evidence[]`. Bei zwei verlässlichen, aber gegensätzlichen Belegen ist EVIDENCE_CONFLICT zu melden, die betroffene Pflicht bleibt unqualifiziert. Bei zeitlich späterer Evidence ohne gültige deterministische Revocation-/Supersession-Regel darf eine frühere valide Verletzung nicht bloß durch `latest_PASS` verschwinden. Logs und KI-Kommentare sind kein Beweis.

Ein `diagnostic_recheck` darf Teilmengen prüfen, muss `mode=diagnostic`, `eligible_for_release=false` und einen fehlenden Release-PASS ausgeben. Ein `release_verification` braucht alle Pflichtmethoden und entweder aktuell gültige Ausführungen oder ausdrücklich P08-qualifizierten Evidence-Reuse für unveränderte Inputs. Hier entsteht kein automatischer Copy-PASS. Was sich beim Test verändert hat, macht den alten Lauf revisionsgebunden historisch.
