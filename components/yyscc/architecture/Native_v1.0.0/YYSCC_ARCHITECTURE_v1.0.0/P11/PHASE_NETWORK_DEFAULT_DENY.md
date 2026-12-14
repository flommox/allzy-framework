---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-007
requirement_id: YYSCC-SEC-007
---

# P11-SEC-007 – Network Egress & Explicit Consent

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-007` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Default / Positive Freigabe
Der universelle Checker funktioniert vollständig offline. `DENY_ALL` gilt für Kern, Parser, Runner, Plugins, Renderer, KI-Reviewer und Agent-Handoffs, sofern der jeweilige Run nicht eine gezielte, prüfbare, vorab autorisierte Ausnahme erhält. Ein globales `ALLOW_NETWORK` genügt nicht. Remote-Optionen sind **optional** und dürfen keine Pflichtabhängigkeit für lokal überprüfbare Contracts bilden.

## Consent-Vertrag
Eine zulässige Ausnahme bindet `run_id`, `actor`, `adapter_digest`, `purpose`, `destination_allowlist`, `method`, `data_classes`, `max_bytes`, `expires_at`, `policy_digest`, `consent_ref`. Ein Authorization-Granter muss unabhängig vom Adapter authentifiziert sein; eine vom Plugin gelieferte Consent-Zeichenfolge ohne Validierung ist kein Owner-Beweis. Secret-Übertragungen sind für normale Reports/Tests nicht zulässig; sie benötigen einen separaten, explizit autorisierten externen Betriebsweg ohne YYSCC-Pflicht.

## Technische Ausführung
Anwendungsebene-Guards allein reichen nicht. Soweit verfügbar Host- oder Network-Namespace-/Firewall-Default-Deny, keine transparenten Proxy-/DNS-Escapes, Schutz vor SSRF zu internen Metadatenendpunkten, DNS-Rebinding, Redirect auf nicht erlaubte Hosts, IPv6-Bypass und Alt-Svc. Zielprüfung bei tatsächlichem Verbindungsaufbau erneut durchsetzen; DNS/URL-Strings allein erzeugen kein Allow. Übertragung zum Provider nur nach Redaction/Klassifikation (P08/P11) und mit P10-Transport-Bindung.

## Ergebnisse
`EGRESS_DENIED` bei unautorisierter Verbindung; `NETWORK_CAPABILITY_UNAVAILABLE` bei fehlender Durchsetzung; `CONSENT_EXPIRED` oder `POLICY_DRIFT` bei geänderter Genehmigung. Wenn erforderliche Netzwerkisolierung technisch nicht verifizierbar ist, wird die Capability blockiert. Ein optionaler Adapter darf ausfallen, ohne den Framework-Core als Ganzes unbenutzbar zu machen; verlangt der aktuelle Pflichtvertrag diesen Adapter, blockiert der konkrete Prüfauftrag wegen unzureichender Fähigkeit.

## Nachweise und Tests
Beobachtbare Host-Events, Reject-/Allow-Counts und policygebundene Netzprobes werden minimal ohne sensible Payload protokolliert. Negativ: stiller Source-Upload, Telemetrie ohne Consent, Redirect zu RFC1918/Loopback, DNS-Rebinding, expired/anderer Run-Consent, DNS-vs-IP-Bypass. Positiv: rein lokale Prüfung und eng begrenzte erlaubte Remote-Operation mit neuem Consent.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
