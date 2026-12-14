# P11 – Cross-Owner Verträge und Übergaben

| Upstream owner | P11 consumption | Must not override | Cross-audit negative |
|---|---|---|---|
| P00 | 12 SEC-MUST, security baseline, strict-gate statements | ursprüngliche Normrevision | P11 verschiebt Requirement zu optional |
| P01 | Framework independence, read-only role | Product boundaries | proprietäre Account-Pflicht |
| P02 | spec lock, schema revisions, contract authority | Owner sign-off / Normen | Host-Security-Policy editiert Yang |
| P03 | full applicable inventory and trace | denominator / applicability | Sicherheitsausnahme reduziert MUST-Inventar |
| P04 | gate state/terminal status, strict block | single release authority | P11 Runner Success als PASS |
| P05 | static analyzer capabilities/source snapshot | static proof semantics | Parser-only als proof |
| P06 | isolated execution, oracle claims, fixtures | runtime oracle semantics | OOM als Code-FAIL umetikettiert |
| P07 | AI advisory, prompt injection boundaries | AI verdict no proof authority | AI fordert unauthorized tool write |
| P08 | evidence freshness, signatures, trust, retention classes | authoritative qualification | Hash wird als trusted issuer dargestellt |
| P09 | repair routing, retries and recheck | externally owned code changes | P11 korrigiert Code automatisch |
| P10 | CLI/CI, plugins, export, offline | public interface semantics | Utility Exit0 als Release PASS |
| P12 | overall audit and architecture freeze | future global freeze decision | P11 behauptet externes Gesamt-Freeze |

## Offener P10/P00-Auslegungspunkt
P10 trennt Utility-Exit0 (kein Release) und Release-Verify-Exit0 (nur nach P04-PASS). P00 formuliert zugleich ein sehr strenges Exitcode-0-Signal. P11 wertet **niemals** ein Exitcode-0-Ereignis ohne `VERIFY_RELEASE`, gebundene P04/P08-Referenzen, passenden Code-/Spec-/Policy-Digest und bestätigten Status als Release-Freigabe. Dieser Normauslegungspunkt bleibt **offen für P12-Autoritätsentscheid**, darf nicht stillschweigend als P00-revidiert gelten. Eine etwaige Normänderung erfordert P00-Owner-Revision.

## Formatabweichungen und Cross-Audit
P00/P01 Archive können ältere Manifeststrukturen verwenden (`files` als Mapping oder Liste). Der Auditvalidator unterstützt beide Formen, prüft in jedem Fall File-Closure, SHA256/Size und ZIP CRC. Zusätzlich fehlt bei den eingefrorenen P02–P07 ausschließlich der jeweils im Original-ZIP vorhandene `AUDIT/P0x_VALIDATION_RESULT.json` im damaligen internen Dateimanifest; der P11-Validator führt dafür eine phasenspezifisch enge Allowlist, prüft den Bericht als JSON und sichert seine unveränderten Bytes über den bestätigten Gesamtarchiv-SHA. Das ist eine dokumentierte Legacy-Manifest-Unvollständigkeit, keine nachträgliche Korrektur oder ein Anspruch vollständiger innerer SHA-Abdeckung. Das Format wird nicht in den eingefrorenen Originalen geändert. JSON-Schemas von P11 sind **P11-Vertragsvorschläge**, keine heimliche Extension der P00/P02 Registries; P12 prüft interphasige Semantikkonflikte vollständig.
