# 30 — Integration in ein öffentliches Framework-Repository und Release-Gates

## 30.1 Öffentlicher Inhalt

Zum neutralen GitHub-Bestand gehören `README.md`, das Memory-Kapitel, Beispiele, Vorlagen, Checklisten und eine ausdrücklich ausgewählte gültige Lizenz. **Nicht öffentlich übernehmen:** private P00–P08-Phasenarchive, Quellsnapshots aus fremden Geschäftsbereichen, proprietäre Lizenztexte als vermeintliche Freigabe, echte Chat-Transkripte oder interne Arbeits-/Secretdateien. Die Herkunft des Inhalts muss der Betreiber vor tatsächlichem Release prüfen.

## 30.2 Integrationscheckliste

- [ ] Aktuelle Framework-README, Navigationsstruktur und Methodikstufen im echten Repository prüfen.
- [ ] Memory als **optionales** Querschnittskapitel verlinken, keine sechste Pflichtphase einführen.
- [ ] Alle Platzhalterpfade/Beispiele eindeutig als illustrative Werte kennzeichnen.
- [ ] Keine proprietären Module, APIs oder Produktnamen als Pflichtvoraussetzungen aufnehmen.
- [ ] Links zwischen Dokumenten im finalen Repository prüfen; bei Umstrukturierung anpassen.
- [ ] Ein manuelles Beispiel komplett nachvollziehen können.
- [ ] 35 FWM-Anforderungen zu Quellstellen und Acceptance-Protokollen verfolgen.
- [ ] 20 MEM-T-Tests nur als Entwurf markieren, sofern sie nicht real ausgeführt wurden.
- [ ] Keine gespeicherten Keys, persönlichen Daten oder private Quellarchive im Public-Paket.
- [ ] Open-Source-Lizenz durch Rechteinhaber festlegen und korrekten Lizenztext einschließlich Drittquellenhinweisen hinzufügen.
- [ ] Danach das tatsächlich veröffentlichte GitHub-HEAD und reale Release-Dateiliste prüfen.

## 30.3 Rechte und Lizenzentscheidung

Ein internes „All rights reserved“-Dokument ist keine Open-Source-Lizenz. Die [Open Source Definition](https://opensource.org/osd) verlangt insbesondere zulässige Weiterverbreitung und Bearbeitung. Eine **eigene** neue freie Lizenz für neu verfasste Dokumentation ersetzt nicht die Rechteprüfung eventuell integrierter Fremdquellen. `LICENSE_REQUIRED.md` ist ein bewusstes Blockerzeichen, kein Ersatz für eine gültige `LICENSE`.

## 30.4 Endzustände

**Methodenarchitektur eingefroren:** geprüftes, widerspruchsfreies Regelwerk und vollständige Traceability. **Public Release freigegeben:** erst nach Lizenz-/Quellrechte- und Zielrepository-Prüfung. **Hostintegration bestanden:** nur mit konkretem tatsächlichem Test. **Runtime vollständig:** nur bei separat beauftragter Software und echten Code-, Build- und Sicherheitstests. Diese Statusangaben dürfen nicht aus Bequemlichkeit zusammengelegt werden.
