# 27 — Governance, Änderungen nach Freeze und Kompatibilität

## 27.1 Dokumentationsarchitektur versus optionale Implementierungen

Diese Architektur wird als **Methode** gepflegt. Ihre normative Aussage ist nicht, dass ein bestimmtes `memory.py`, MCP-Tool, Agentenhost oder Backend existiert. Ein späteres Beispiel für neue Hosts, andere Modellprovider oder veränderte MCP-Versionen darf die fünf Stufen, Quellenautorität, Statuswahrheit und Nullabhängigkeitsoption nicht unbemerkt ändern.

## 27.2 Zulässige Änderungskategorien

| Kategorie | Beispiele | Verfahren |
|---|---|---|
| Redaktionell | Tippfehler, zusätzliche Quelle, bessere Gliederung | dokumentieren; Link-/Inhaltsprüfung |
| Additiv-nichtnormativ | neues optionales Hostbeispiel | Hostversion, Nachweis, keine Kernpflicht |
| Normativer Methodenvertrag | Veränderung von Promotion, Datenfreigabe, Teststatus | nachvollziehbarer Änderungsantrag, Regression der 35 FWM-Gates, unabhängige Prüfung, neue Version |
| Optionale Implementierung | neuer MCP-Adapter oder Sync-Anbieter | eigene Spezifikation, Threat Model, echte Code-/Hosttests, Versionierung |
| Öffentliche Lizenz/Distribution | erstmalige OSI-Lizenz, Herkunftsangaben | Rechteinhaberentscheidung, Lizenzreview, Releasegate |

## 27.3 Architekturänderungsantrag (ADR-Muster)

Jede normative Änderung dokumentiert: Problem, betroffene FWM-/MEM-T-IDs, heutige Gültigkeit, neuer Vorschlag, Alternativen, Privacy-/Sicherheitsfolgen, Auswirkungen auf manuelle Nutzung, Migration von Beispielen, Akzeptanztests und tatsächliche Entscheidung. Der Maintainer kann neue technische Integrationen ergänzen, ohne die allgemeine Methode zu verändern.

## 27.4 Rückwärtsverträglichkeit der Dokumentation

Kopierbare alte Memory-Handoffs bleiben als Text verwendbar, solange sie nicht unzutreffende Autoritäts- oder Freigabezusicherungen enthalten. Ein neues Dateiformat darf vorgeschlagen werden, aber ohne separate Entscheidung **nicht** die bisherige manuelle Methode verdrängen. Historische `CMR`-, `DEC`- und `SEC`-IDs bleiben in privaten Auditregistern zugeordnet; sie sind keine neue Norm.

## 27.5 Änderungssperren nach dokumentarischem Freeze

Eine normative Änderung ohne Beleg und unabhängigen Cross-Audit hebt den Freeze für die betroffenen Kapitel auf. Freigaben zu Runtime, Security, End-to-End-Nutzung oder Lizenz werden nicht durch eine Markdown-Version geerbt. Eine neue MCP-Spezifikation führt nur zu Review eines **konkreten optionalen MCP-Beispiels**, nicht zu einem automatischen Architekturbruch der allgemeinen Methode.

## 27.6 Veröffentlichungstrennung

Die öffentlichen Dokumente dürfen keine historischen internen ZIP-Baselines, fremde Geschäftsunterlagen, private Agentenlogs, reale Secrets oder nicht freigegebene Lizenztexte enthalten. `LICENSE_REQUIRED.md` ist ausdrücklich keine Open-Source-Lizenz. Ohne Owner-Lizenzentscheidung heißt der Distributionsstatus `BLOCKED_PUBLIC_RELEASE`, auch wenn ein **dokumentarischer Architecture Freeze** möglich ist.
