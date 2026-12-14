---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-001
requirement_id: YYSCC-SEC-001
---

# P11-SEC-001 – Untrusted Code / Test Isolation

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-001` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Normativer Zweck
Alle fremden Quelltexte, Buildskripte, Testdateien, Dependency-Hooks, nativen Binärartefakte und ausgeführten Testprozesse sind untrusted; auch ein von einem früheren Run stammendes Artefakt wird nicht automatisch trusted. Der Kern darf diese Daten ausschließlich als Daten lesen oder in einer abgesicherten, abgesonderten Laufzeit ausführen. Diese Phase spezifiziert **Sicherheitsvoraussetzungen**, während P06 die Testoracle- und Runner-Fachverträge besitzt.

## Boundary- und Execution-Vertrag
1. Vor dem Start erstellt der Host einen an `run_id`, `baseline_digest`, `code_digest`, `policy_digest`, `sandbox_profile_digest` und Trust-Status gebundenen Isolation-Lease. Ohne genehmigte Host-Prüfung bleibt der Lease `REJECTED`; ein bloßes Docker-Flag oder ein Environment-Variable-Claim ist kein Beweis.
2. Source, Spec und Policy werden auf nachgewiesen read-only gemountete und revisionsgesperrte Handles begrenzt. Schreibbar sind ausschließlich kurzlebige isolierte Work-/Output-Bereiche, die nie auf den Quellbaum, Host-Home, Credential-Stores oder den Docker-/Hypervisor-Socket zeigen.
3. Die Default-Policy ist `egress=DENY`, kein Root/privileged, keine Host-Namespaces, keine uneingeschränkten Geräte, keine überzähligen Linux-Capabilities und keine Secrets. Toolchain-Dependencies dürfen nur über autorisierte, prüfbare Staging-Artefakte eingebracht werden; `npm install` oder analoge Scripts können bereits beliebigen Code ausführen und gehören zur untrusted Ausführung.
4. Minimaler Schutz umfasst Readonly-Inputs, Namespace-/Prozessgrenzen, Netzwerkisolierung, Resource-/File-Descriptor-/Prozess-Limits, Quota für Output/Temp, Verbot von Host-Credential-Mounts und sichere Beendigung sämtlicher Kinder. Stärkeres Boundary-Profil (VM/MicroVM) ist bei hohem Risiko konfigurierbar, aber nicht universell implementierbar.
5. Host-Probes müssen Features nachweisen: `fs_readonly`, `network_deny`, `no_host_secrets`, `non_privileged`, `process_tree_kill`, `resource_limits`, `temp_isolation`, `no_host_socket`; fehlende Muss-Capability ist `UNSUPPORTED_CAPABILITY`, nicht stilles Downgrade. Betriebssystemabhängige Verfahren sind austauschbar und kein proprietärer Core-Zwang.
6. Sandboxing ist kein absoluter Schutz gegen Kernel-/Hypervisor-Exploits oder schädliche CPU/Hardware-Nebenkanäle; ein Host ohne hinreichend starke Garantien blockiert die betroffene Verifikation oder verlangt eine explizit separate, risikoautorisierte Umgebungsrevision, nie einen automatischen PASS.

## Race- und Nebenwirkungsverträge
TOCTOU zwischen Snapshot und Runner ist per gesperrtem Content-Handle beziehungsweise erneuter Content-Prüfung vor/nach dem Run zu entdecken. Symlink-/Bind-Mount-/Hardlink-Escapes müssen vor Exekution geprüft und während des Laufs beschränkt bleiben. Jede Prozessgruppe muss über die Ressourcen- und Cancel-Grenze hinweg gekillt werden können. Der Checker darf keinen `SUCCESS` ausgeben, solange er die Kindprozesse/Temp-Artefakte nicht verlässlich isoliert oder abgeschlossen hat.

## Operationale Fehlerzuordnung
`SANDBOX_UNAVAILABLE`, `MOUNT_SCOPE_VIOLATION`, `HOST_CAPABILITY_MISSING`, `CREDENTIAL_EXPOSURE_RISK`, `PROCESS_ESCAPE`, `SANDBOX_TEARDOWN_FAILED` erzeugen einen P04-blockierenden Infra-/Security-Befund und revisionsgebundene P08-Evidenz. Die Ursache ist kein bewiesener Yin/Yang-Code-FAIL, solange kein Vertrag mittels gültigem Oracle verletzt wurde.

## Negative und Positive Akzeptanz
Host-Secret-Zugriff, egress trotz `DENY`, Workspace-Mutierung, privileged-Runner und ein verwaistes Kind nach Timeout müssen abgewiesen werden. Ein Test, der ausschließlich in einem isolierten beschränkten Temp-Verzeichnis schreibt und seine gültigen Oracles erfüllt, darf als Kandidat an P06 zurückgegeben werden; die Release-Qualifikation bleibt P08/P04.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
