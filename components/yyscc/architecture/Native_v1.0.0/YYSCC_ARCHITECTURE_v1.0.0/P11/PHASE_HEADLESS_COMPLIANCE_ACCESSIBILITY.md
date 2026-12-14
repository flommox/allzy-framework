---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-010
requirement_id: YYSCC-SEC-010
---

# P11-SEC-010 – Headless, Accessibility & Compliance Boundaries

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-010` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Normativer Zweck
Das Framework muss ohne GUI, Herstelleraccount, Zahlungsdienst, persistente Cloud-Datenbank oder bestimmten Betriebssystem-UI-Stack verwendbar sein. Eine vollständig dokumentierte CLI und maschinenlesbare Reports bilden den zugänglichen Referenzpfad. Visuelle Desktop/Web-/IDE-Oberflächen sind optionale Consumer und dürfen den Checker nicht als versteckte exklusive Abhängigkeit verändern.

## Accessibility- und Language-Verträge
CLI-Ausgaben besitzen stabile Exit-/Message-Codes, getrennte maschinenlesbare stdout- und redigierte stderr-Kanäle, keine bedeutungstragenden ANSI-Farben, verständliche Hilfetexte, Unicode-/UTF-8-Regeln, deterministische Argumentprüfung und konsistente Nutzung ohne Maus. Eine optionale UI soll keyboard only, Fokus-, Screenreader- und Kontrastanforderungen erfüllen, aber sie ist **keine** Pflicht für die Core-Nutzung. Nutzertexte können übersetzt werden, während Maschinenkeys stabil EN bleiben.

## Transparenz / Compliance
Das Projekt gibt technische Privacy-/Security-Kontrollen und dokumentierte Zuständigkeiten vor, aber keine pauschale DSGVO-/WCAG-/SOC-2-/ISO-27001-Zertifizierung. Rechtliche Konformität hängt vom konkreten Deployment, Zweck, Rollen und Datenverarbeitung ab. Öffentliche Open-Source-Dokumentation enthält Licence/Contribution/Disclosure-Policy, keine verpflichtende proprietäre Identity-/Billing-Integration.

## Auditability
Auch bei nicht unterstützter UI bleiben dieselben P04-Gate-Befunde und P08-Referenzen über CLI/JSON zugänglich. Der API-Consumer darf Fehlermeldungen nicht als grün oder optional umetikettieren. Stille UI-Suppression oder versteckte Warnings ist kein zulässiger Produktpfad.

## Tests
CLI ohne Display/Account/Netz, Terminal mit Screenreader und keine ANSI-only-Fehlermeldung, locale-wechsel bei stabilen Codes, optionales UI mit Tastaturbedienung. Negative: Pflicht-Web-Login, GUI-only, Warnung nur als Farbe, Compliance-Zertifikat ohne reale Prüfung.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
