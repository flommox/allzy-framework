---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-008
requirement_id: YYSCC-SEC-008
---

# P11-SEC-008 – Transport, Artifact & Plugin Integrity

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-008` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Autorität und Beweisgrenzen
P11 übernimmt die P08-Trennung: Hash = Byteintegrität, Signatur = kryptografische Schlüsselbindung (nur nach echtem Verify), Trust-Policy = akzeptierter Aussteller und Zweck. Ein vorhandenes `signature`-Feld oder ein Digest alleine sind **keine** qualifizierte Evidenz. Signierte Software kann trotzdem schädlich sein.

## Artefakt- und Pipeline-Sicherung
Statisch-/Runner-/Provider-Binaries, Testinventory, Plugin-Manifeste, Baseline, Policies und Exporte müssen auf exakte Digests und deklarierte Versionen gebunden sein. Vor Ausführung und auf relevantem Recheck/Resume wird Drift erkannt. Transport verwendet Authentisierung, Kanalvertraulichkeit und Replay-/Downgrade-Schutz, soweit Remote-Transporte aktiviert wurden; offline Filesystem-Handoffs erhalten Hash+Trust-Bindung und sichere ACLs. Kein implizites Vertrauen in DNS oder Git-Namen.

## Update-/Supply-Chain-Vertrag
Jeder Adapterwechsel verlangt Capability-Probe (P10), Replay-Scope-Check (P09) und eine neue P08-Qualifizierung. Versionen/Abhängigkeiten sind als immutable Input im Manifest gebunden; verdächtige Transitiv-Downgrades oder nicht autorisierte Binary-Substitution erzeugen `INTEGRITY_DRIFT` oder `UNQUALIFIED_ISSUER`. Reproducible Build ist eine Option mit definierter Platform-/Toolchain-Granularität, kein gefälschtes Muss für alle Umgebungen.

## Anti-Bypass und Monitoring
Nicht dokumentierte Assertions, deaktivierte Scanner, manipuliertes Testinventar, modifizierte Runner oder doppelte Evidence-Refs dürfen die 100-%-Pflichtmenge nicht verkleinern. Runtime-Checks sind nicht über `COMPLIANT` aus einem Plugin ersetzbar. Der Host muss die Integrität der eigenen Prüfkomponenten vor einer qualifizierten Veröffentlichung der Ergebnisse überprüfen.

## Tests
Unsignierter Binary-Wechsel, beschädigte Prüfsumme, fremder Trust-Root, Replay eines alten Artefakts, isolierter Channel ohne Peer-Auth und Dependency-Version-Swap sind Negativfälle. Positiv: hashgesperrtes Paket und getrennt autorisierte Trust-Probe; das endgültige Evidence Qualification bleibt P08.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
