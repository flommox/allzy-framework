---
phase: P02
scope: owner-handoffs
status: ARCHITECTURE_FINAL_FROZEN
---
# P02 – Abhängigkeiten und Übergaben

## Physisch verifizierte Vorgänger
| Paket | Muss vorliegen | Bytehash |
|---|---|---|
| P00 Baseline | ja, unverändert eingebettet | `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78` |
| P01 FINAL | ja, unverändert eingebettet | `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0` |
| P02 | dieses Dokumentationspaket | SHA256 im Abschlussbericht |

**Keine** angenommene P03-Datei wird verwendet; P03 ist erst der nächste Schritt. Die P02-Owner-Requirements wurden direkt aus P00 `registries/requirements.json` entnommen; P00/P01 wurden nicht verändert. In jedem Stand muss die lokale/nicht-hosted Bearbeitung möglich sein.

## Export für P03 (verbindlicher erwarteter Input)
P03 erhält das versionierte SpecManifest, aktives ContractRegistry, YinIntents, YangObligations mit den unveränderten P00 Contract Anchors, Applicability ASTs, Verifikationsprofile, BaselineLock und ein Source-/Contract-Change-Log. P03 prüft geschlossene Norminventare, echte `yin_to_yang`-Referenzen, Coverage-Denominator, zulässige `NOT_APPLICABLE` und Change-Deltas. P02 garantiert syntaktische Identifizierbarkeit und die festgelegte semantische Referenzbasis, aber nicht P03s Runtime-Coverage.

## Vertragliche Übergaben an P04–P12
| Empfänger | Konsumiert | Darf nicht aus P02 folgern |
|---|---|---|
| P04 Gate | Baseline/Policy-Digests, normative Pflichtmenge, Preflight-Klassen | Schema valid ⇒ Code PASS |
| P05 Static | typed Contracts, Pattern-Constraint, Tests/Orakel | Syntax von Spec ⇒ korrekte Implementierung |
| P06 Runtime | Contract Assertions, Edge- und Fehlerszenarien | Testdefinition ⇒ Test bestanden |
| P07 Semantics | Yin/Yang Text/Anker/authorized Profiles | KI-Plausibilität ⇒ beweiskräftige Evidence |
| P08 Evidence | Baseline-Lock, Source-Digests, Trust-Claims | SHA256 allein ⇒ Autorenschaft |
| P09 Repair | Contract-IDs, Source-Refs, Klärungsstatus | Reparaturvorschlag ⇒ Norm-Änderung |
| P10 Transport | Formatversionen/IDs/Schemas | vorgeschriebener Service/Provider |
| P11 Operations | Parser-/Trust-/Safety-Grenzen | sichere Ausführung ohne Sandbox |
| P12 Gesamtaudit | echte FINALs aller vorherigen Phasen | Vorwegnahme eines bereits erfolgten Cross-Audit |

## Change Control und Konflikte
Widersprüche zu P00/P01 dürfen nicht durch Umdeklarieren der Phase gelöst werden. Ein inkompatibler Fall wird dokumentiert, Contract Owner wird benachrichtigt, und die nächste Phase bleibt gegebenenfalls `BLOCKED_CONFLICT`. P02 führt keine geheimen Scope-Updates aus. Änderungen am P02-Normformat benötigen ausdrücklich versioniertes P02-Erratum plus Auswirkungen auf Downstream-Phasen; ursprüngliche P02-FINAL-Datei wird nicht überschrieben.

## Nächster Schritt
Bei bestandenem Paket-Audit: `P03 – Traceability & Coverage Engine`. Vor Beginn müssen P00, P01 und dieses vollständige P02 FINAL physisch verfügbar sein, und ihre Bytehashes sowie die interne Dokument-/Requirements-Traceability müssen verifiziert werden. Andernfalls ist der Status `BLOCKED_DEPENDENCY`.
