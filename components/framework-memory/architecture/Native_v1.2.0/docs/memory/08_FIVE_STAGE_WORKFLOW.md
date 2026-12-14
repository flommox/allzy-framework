# 08 — Memory im fünfstufigen Framework-Prozess

Memory verändert die **Methodik nicht**, sondern hilft ihr bei längeren, kontextübergreifenden Aufgaben. Die fünf Stufen bleiben: `Genesis → Segmentation → Modularization → Specification (Yin/Yang) → Execution`.

## 1. Genesis

Ziel: Problem, Nutzerabsicht, Nichtziele, Alternativen, Quellenstand, Erfolgskriterien und offene Entscheidungen verstehen. Memory darf frühere Absichten **als historischen Kontext** abrufen, nicht als automatisch gültige aktuelle Produktentscheidung. Der Genesis-Output bleibt ein menschlich lesbares Master Document, **kein Code** und keine vorgezogene technische Architektur. Relevante bestätigte Nutzerentscheidungen werden mit Herkunft übernommen; Konflikte werden markiert.

**Memory-Ausgabe:** Quellenliste, bestätigte Entscheidungen, korrigierte Altannahmen, offene Punkte. **Nicht:** vollständiger Chatdump.

## 2. Segmentation

Ziel: Das fachliche Problem in nachvollziehbare Verantwortungsbereiche gliedern. Erinnerungen können frühere Randfälle oder Fehler sichtbar machen; Segmente werden aus aktuellem Master Document abgeleitet, nicht aus Memory-Benennungen oder Datenbankmodulen.

**Memory-Ausgabe:** segmentbezogene Warnungen/Historie mit Stale-Status.

## 3. Modularization

Ziel: Kleine sichere Arbeitseinheiten für eine Agenten-Session definieren. Memory kann die Erfahrungen früherer ähnlicher Änderungen bereitstellen, aber **keine Pflichtmodule** oder neue Deploymentarchitektur erfinden. Jede Einheit hat Ein-/Ausgänge, Akzeptanztests und echte Abhängigkeiten.

**Memory-Ausgabe:** relevante Lektionen und früher bestätigte Schnittstellen nur, soweit für Einheit/Scope gültig.

## 4. Specification (Yin/Yang)

Ziel: **Yin** beschreibt die Nutzerabsicht und den gewünschten Effekt; **Yang** prüfbare technische Verträge, Invarianten, Fehler und negative Fälle. Memory kann frühere Vereinbarungen belegen, darf Widersprüche nicht still schließen. Testkriterien müssen unabhängig von einer bestimmten AI sein. Die Spezifikation kann **ausdrücklich** bestimmen, ob Memory bei dieser Aufgabe benutzt wird oder nicht.

**Memory-Ausgabe:** entscheidungsbezogene Quellen; keine impliziten Sicherheitsfreigaben.

## 5. Execution / Verification / Maintenance

Ziel: Kleiner Patch, Tests, Code-Review, Regressionsprüfung, Rückschau und sauberer Handoff. Memory darf vor Implementierung relevante aktuelle Regeln liefern; nach Tests nur belegte Erkenntnisse als Kandidaten vorschlagen. Der eigentliche Code bleibt autoritative technische Quelle, das Ergebnis wird durch tatsächliche Tests und Diff überprüft.

**Memory-Ausgabe:** knapper Rehydration-Handoff, neue Kandidaten samt Testbeleg, offene Risiken. **Nicht:** pauschale Behauptung einer erfolgreichen Implementierung.

## Stufenübergreifende Regel

Wenn Memory nicht vorhanden, nicht autorisiert oder nicht tatsächlich aktiviert ist, bleiben Genesis, Segmentation, Modularization, Yin/Yang und Execution voll nutzbar. Ein qualitativ guter manueller Handoff ist besser als ein automatischer, aber falscher Abruf.
