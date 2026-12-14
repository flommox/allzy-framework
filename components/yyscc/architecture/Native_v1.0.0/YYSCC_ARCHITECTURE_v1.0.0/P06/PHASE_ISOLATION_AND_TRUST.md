# Isolation And Trust


## Bedrohungsmodell und vertrauenswürdige Durchsetzung
Testartefakte enthalten potentiell feindlichen Quellcode, Dependency-Scripts, Build-Plugins, fremde Binaries und Prompt-Injection-Texte. Ein Wrapper ohne Isolation ist keine Sandbox. Die P06-Isolation muss gegen Host-Filesystem, Produktionsdaten, Credentials, Netzexfiltration, Prozessausbruch, Geräte- und Kernelzugang verteidigen. Der vertrauenswürdige Control Plane gilt als getrennt vom Gast; P11 auditiert gesamtes Security-Modell, P08 Trust-Nachweise.

### Drei deklarative, keine anbietergebundenen Profile
`trusted_local`: bewusst genehmigte eigene Tests; kontrollierte Schreibflächen und nachgewiesene Produktionsabgrenzung, aber **kein** generischer Untrusted-Isolations-Claim. `isolated_untrusted`: technisch starke Prozess-/Dateisystem-/Kernel-/Netztrennung für untrusted code, z.B. geeignet gehärtete VM/MicroVM oder wirklich äquivalente Isolation. `restricted_remote`: optionale fremde Test-Infrastruktur, nur bei autorisierter Trust-Domäne, Eingabeminimierung und belegten Schutzkontrollen. Es gibt keine stumme Eskalation vom `trusted_local` zum `isolated_untrusted`.

### Pflichtfelder einer wirksamen Policy
- `authority_ref`, `policy_digest`, `effective_tier`, `isolation_enforced`, `rootless/guest_privilege`, `allowed_mounts`, `allowed_devices`, `egress` mit Default `DENY`, `secret_injection` Default `NONE`, `resource_limits`, `process_tree_termination`, `artifact_export_filter`, `cleanup_required`.
- Snapshot-Mounts sind grundsätzlich read-only, beschreibbare Volumes ephemeral; keine Schreibfreigabe für Source-, Spec- oder Policy-Baseline.
- Egress nur für explizit autorisierte Ziel-/Port-/Protokollregeln und nur wenn vom Host tatsächlich durchsetzbar; kein stilles DNS-Tunneling.
- Ungesicherte Host-Sockets, privileged Container, Device Passthrough und Produktions-Credentials im Guest sind für `isolated_untrusted` unzulässig.
- Logs werden begrenzt, sanitisiert, signatur-/hashfähig gespeichert; keine geheimen Werte in Repair-Handoffs.

### Preflight und Failure
Wenn eine durch P04/P02 verlangte Sicherheitskontrolle nicht durchsetzbar ist, wird der Run **nicht gestartet**. Ein Guest darf seine eigene Sicherheits-Attestation nicht ausstellen. Sandboxing kann nie absolute Sicherheit garantieren; Trust- und Escape-Risiken werden nachvollziehbar dokumentiert. P06 liefert formale Mindestanforderungen; P11 muss aus konkreten Backend-Implementierungen einen überprüfbaren Sicherheitsnachweis ableiten.

### Process/Container/VM
Die Backend-Art alleine beweist kein Protection-Level: Ein normaler Prozess mit Ressourcengrenze ist keine sichere isolierte Laufzeit für unbekannte fremde Binaries. Ein ungehärteter Container ist nicht automatisch feindcodegeeignet. Die Capability- und effektive Attestation entscheiden.
