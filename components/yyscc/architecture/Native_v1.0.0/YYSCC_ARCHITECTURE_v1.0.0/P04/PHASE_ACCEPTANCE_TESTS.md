# Teststatus
Die 104 fachlichen Szenarien sind **spezifiziert**, nicht gegen eine finale Engine ausgeführt. Der in diesem Paket enthaltene Python-Auditvalidator prüft dagegen Archiv-, Register-, Schema- und **synthetische Beispielkonsistenz**; beides muss deutlich getrennt werden. Jedes der 13 Requirements hat vier positive und vier negative Szenarien.

## YYSCC-GAT-001 – Fail-Closed Default-Gate

### P04-T-001-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Fail-Closed Default-Gate: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Fail-Closed Default-Gate: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Fail-Closed Default-Gate: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Fail-Closed Default-Gate: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Fail-Closed Default-Gate: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Fail-Closed Default-Gate: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Fail-Closed Default-Gate: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Status:** `PLANNED_NOT_RUN`

### P04-T-001-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Fail-Closed Default-Gate: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-002 – Exakter Gate-Scope eingefroren

### P04-T-002-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Exakter Gate-Scope eingefroren: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Exakter Gate-Scope eingefroren: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Exakter Gate-Scope eingefroren: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Exakter Gate-Scope eingefroren: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Exakter Gate-Scope eingefroren: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Exakter Gate-Scope eingefroren: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Exakter Gate-Scope eingefroren: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-002-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Exakter Gate-Scope eingefroren: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-003 – Getrennte Criterion-Statuswerte

### P04-T-003-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Getrennte Criterion-Statuswerte: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Getrennte Criterion-Statuswerte: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Getrennte Criterion-Statuswerte: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Getrennte Criterion-Statuswerte: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Getrennte Criterion-Statuswerte: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Getrennte Criterion-Statuswerte: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Getrennte Criterion-Statuswerte: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-003-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Getrennte Criterion-Statuswerte: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-004 – Keine 100-%-Label für Ausnahmeprofile

### P04-T-004-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Status:** `PLANNED_NOT_RUN`

### P04-T-004-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Keine 100-%-Label für Ausnahmeprofile: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-005 – Vollständige Preflight-Verifikation

### P04-T-005-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Vollständige Preflight-Verifikation: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Vollständige Preflight-Verifikation: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Vollständige Preflight-Verifikation: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Vollständige Preflight-Verifikation: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Vollständige Preflight-Verifikation: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Vollständige Preflight-Verifikation: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Vollständige Preflight-Verifikation: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Status:** `PLANNED_NOT_RUN`

### P04-T-005-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Vollständige Preflight-Verifikation: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-006 – Deterministische Resultataggregation

### P04-T-006-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Deterministische Resultataggregation: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Deterministische Resultataggregation: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Deterministische Resultataggregation: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Deterministische Resultataggregation: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Deterministische Resultataggregation: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Deterministische Resultataggregation: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Deterministische Resultataggregation: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Status:** `PLANNED_NOT_RUN`

### P04-T-006-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Deterministische Resultataggregation: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-007 – Selbstständiger Engine-Zustandsautomat

### P04-T-007-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Status:** `PLANNED_NOT_RUN`

### P04-T-007-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Selbstständiger Engine-Zustandsautomat: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-008 – Timeout, Cancellation und Runner-Fehler eindeutig

### P04-T-008-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Status:** `PLANNED_NOT_RUN`

### P04-T-008-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Timeout, Cancellation und Runner-Fehler eindeutig: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-009 – Spec-Konflikte von Codefehlern unterscheiden

### P04-T-009-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Status:** `PLANNED_NOT_RUN`

### P04-T-009-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Spec-Konflikte von Codefehlern unterscheiden: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-010 – Keine ungesicherte Gate-Selbstausnahme

### P04-T-010-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Status:** `PLANNED_NOT_RUN`

### P04-T-010-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Keine ungesicherte Gate-Selbstausnahme: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-011 – Freshness aller benötigten Evidenz

### P04-T-011-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Freshness aller benötigten Evidenz: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Freshness aller benötigten Evidenz: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Freshness aller benötigten Evidenz: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Freshness aller benötigten Evidenz: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Freshness aller benötigten Evidenz: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Freshness aller benötigten Evidenz: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Freshness aller benötigten Evidenz: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-011-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Freshness aller benötigten Evidenz: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-012 – Abhängige Prüfungen korrekt planen

### P04-T-012-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Abhängige Prüfungen korrekt planen: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Abhängige Prüfungen korrekt planen: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Abhängige Prüfungen korrekt planen: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Abhängige Prüfungen korrekt planen: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Abhängige Prüfungen korrekt planen: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Abhängige Prüfungen korrekt planen: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Abhängige Prüfungen korrekt planen: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Status:** `PLANNED_NOT_RUN`

### P04-T-012-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Abhängige Prüfungen korrekt planen: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Status:** `PLANNED_NOT_RUN`

## YYSCC-GAT-013 – Keine Verwechslung von Checker-Bewertung und Deployment-Gate

### P04-T-013-S01 – POSITIVE / minimaler gültiger Verifikationsumfang
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Der Prüfer verarbeitet einen vollständigen gültigen Snapshot und erhält das definierte positive Orakel.

**Erwartet:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S02 – POSITIVE / versionsgebundene Alternativdarstellung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Anders sortierte, aber logisch identische Eingaben ergeben dieselbe normkonforme Entscheidung.

**Erwartet:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S03 – POSITIVE / parallele zulässige Verarbeitung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Unabhängige Subtasks dürfen parallel laufen; das normative Ergebnis bleibt unverändert.

**Erwartet:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S04 – POSITIVE / autorisierte, reproduzierbare Wiederholung
**Setup:** Stabile P00-P03 Baseline, autorisierte strict Policy, passende Evidence und kontrollierte Runtime.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Identische und vollständig qualifizierte Inputs reproduzieren die Entscheidung mit nachvollziehbarer Herkunft.

**Erwartet:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S05 – NEGATIVE / fehlender erforderlicher Nachweis
**Setup:** Negativmutation: Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.; zusätzlich fehlender erforderlicher nachweis.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Die Gegenprobe entfernt ein Pflichtfeld oder eine qualifizierte Evidence und erwartet BLOCKED ohne Schein-PASS.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S06 – NEGATIVE / unerlaubte Scope- oder Policy-Änderung
**Setup:** Negativmutation: Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.; zusätzlich unerlaubte scope- oder policy-änderung.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Die Gegenprobe verändert einen gebundenen Input beziehungsweise eine Owner-Entscheidung und erwartet sichere Blockierung.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S07 – NEGATIVE / falsche Ergebnisinterpretation
**Setup:** Negativmutation: Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.; zusätzlich falsche ergebnisinterpretation.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Ein Fehler-/UNKNOWN-/NOT_RUN-Zustand wird absichtlich als PASS angeboten und muss zurückgewiesen werden.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Status:** `PLANNED_NOT_RUN`

### P04-T-013-S08 – NEGATIVE / alte, manipulierte oder ungeeignete Quelle
**Setup:** Negativmutation: Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.; zusätzlich alte, manipulierte oder ungeeignete quelle.

**Ausführung:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate: Ein veralteter, nicht vertrauenswürdiger oder widersprüchlicher Nachweis wird zurückgewiesen.

**Erwartet:** BLOCKED/Verwerfungsbefund; niemals strict PASS. Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Status:** `PLANNED_NOT_RUN`

