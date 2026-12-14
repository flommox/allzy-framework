---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Aggregation And Policy

## Das einzige strict-Gate-Orakel
Ein strict Release-PASS ist eine deterministische Funktion `G(B,P,R,V,E,S)` aus locked Baseline B, autorisierter Policy P, vollständigem Pflichtinventar R, individuellen Verifikationsresultaten V, qualifizierten Evidence-Eigenschaften E und Security-/Execution-Erfolg S. Eingangsreihenfolge, Anzahl durchlaufener Testprozesse und Formatierung des Reports ändern das Ergebnis nicht.

### Mathematische Bedingungen
P03: `R=A ⊎ N ⊎ U`, wobei A alle anwendbaren Muss-Criteria, N Owner-genehmigte N/A und U ungelöste Geltung enthält. Release-PASS erfordert `R` geschlossen und nichtleer, `U=∅`, `A≠∅`, `V=A` (V bezeichnet vollständig qualifiziert belegte PASS-Criteria). Für jede `c∈A` müssen **alle** nach P02/P03 verpflichtenden Methoden erfüllt sein. `|V|/|A|=1` ist eine notwendige, aber **nicht hinreichende** PASS-Bedingung. Null/NaN/float-Rundung darf kein PASS begründen. Counts werden exakt als ganze Zahlen verglichen, `mandatory_coverage` ist nur abgeleitete Anzeige.

Für Release-PASS gelten zusätzlich: `mode=release`; autorisiertes `gate_profile=strict`; `allow_waivers=false`; `semantic_review_can_authorize_pass=false`; `require_evidence_for_all_mandatory=true`; Owner N/A korrekt; Preflight READY; Locked Digest-Tupel unverändert; Test-/Adapter-/Scope-Methodenkontext vollständig; keine fatalen Findings oder unaufgelösten Konflikte; Evidence gültig/frisch/vertrauenswürdig; Security-Zustand sauber; Gate-Ergebnis nicht nachträglich mutiert. Ein Custom-Profile kann ein externes *advisory* Ergebnis erhalten, aber nicht den strikten PASS-Status imitieren. Ein `diagnostic`-Run hat auch bei 100 % Teildeckung kein strict Release-PASS.

### Kanonische Reduktion pro Criterion
`NOT_APPLICABLE` nur bei gültigem Owner-Approval, sonst `UNKNOWN` und Blocker. `FAIL` nur bei belastbarem Beleg der Implementierungsabweichung. `ERROR` bei Ausführungs-/Verifier-/Integritätsproblemen. `UNKNOWN` bei fehlendem Oracle, unsupported Methode, ungelöster Semantik oder Geltung. `NOT_RUN` bei nicht gestarteter/übersprungener notwendiger Prüfung. `PASS` nur bei komplett vertrauenswürdig belegten Pflichtmethoden. Gegensätzliche gleichqualifizierte Evidence erzeugt `EVIDENCE_CONFLICT`, niemals Mehrheits-PASS. Eine valider kontradiktorischer Nachweis darf nicht durch einen weiteren PASS-Bericht überstimmt werden.

### Unveränderliche Entscheidung
Für die kanonische Aggregation werden Criterion-IDs, Method-IDs, Evidence-IDs und Blockgründe deterministisch normalisiert, sortiert und dedupliziert; abweichende doppelte IDs blockieren. Eine Revisionsänderung der Decision-Policy führt zu neuem Run. `gate_status` wird ausschließlich PASSED→PASS oder BLOCKED/CANCELLED→BLOCKED projiziert. Keine Gate-Freigabe ohne bestandenen Preflight und erfüllte Vollständigkeit, auch wenn die Einzelstatusfelder leer sind.

### Block reasons (P00-only Enum)
- `CONTRACT_FAILURE`: belegter Norm-/Code-Verstoß.
- `SPEC_CONFLICT`: widersprüchliche normative Spec; Spec-Owner.
- `SPEC_GAP`: fehlende, ungültige oder formal unentscheidbare Norm/Geltung.
- `COVERAGE_INCOMPLETE`: unverifizierte Pflicht, fehlender Test, ungeschlossener Nenner.
- `EVIDENCE_INVALID`: stale, widerrufener oder widersprüchlicher Nachweis.
- `RUNTIME_ERROR`: Zeitüberschreitung, Runner-/Adapterdefekt.
- `UNSUPPORTED_CAPABILITY`: verlangter Verifier nicht verfügbar.
- `POLICY_MISMATCH`: Policy geändert/nicht autorisiert/keine strict-Policy.
- `BASELINE_DRIFT`: eine gebundene Inputrevision driftet.
- `SECURITY_POLICY`: Execution Permission, Isolation oder Sicherheitsregel verletzt.
- `CANCELLED`: Abbruch des Laufs.
- `NO_APPLICABLE_CHECKS`: A ist leer oder Pflichtumfang ist nicht auflösbar.
Mehrere Blockgründe sind möglich und müssen vollständig, einmalig und sortiert sein. Für präzise Diagnosen darf ein Finding zusätzliche `detail_code` liefern, ohne den P00-Enum zu verändern.

### Normativer Pseudocode
```
validate(locked_request, policy, preflight, plan, evidence, criterion_results)
if any critical validation fails: BLOCKED with exact reasons
R,A,N,U = requireClosedAuthorizedP03Sets()
if R empty or A empty: BLOCKED(NO_APPLICABLE_CHECKS)
if U nonempty: BLOCKED(SPEC_GAP)
for each c in A:
    require every mandatory verifier method has a matched, qualified evidence
    require exactly one settled, conflict-free status == PASS
if any c not PASS: BLOCKED(reasons for all defects)
if any unresolved policy / trust / security / spec / scope problem: BLOCKED(all reasons)
if mode != release or profile != strict or waivers enabled: BLOCKED(POLICY_MISMATCH)
else PASS with bound report, counts and decision digest
```
Eine frühe negative Entscheidung darf Tasks abbrechen, nicht das Audit der fehlenden Pflichtfelder löschen. Im Preflight-Block sind `criterion_results=[]` und `mandatory_coverage=null` im P03-Coverage-Modell sinnvoll; der P00-Report schreibt ein numerisches Feld vor, daher ist vor vollständiger Inventarauswertung dessen P00-Report-Coverage vorsichtig `0.0` mit ausdrücklicher `limitations` zu behandeln, **nicht** als festgestellte 0-%-Prüfabdeckung. P10 kann später diese Abstraktionsdifferenz in kompatiblen Exporten eindeutig kennzeichnen, ohne die P00-Schemaform zu ändern.
