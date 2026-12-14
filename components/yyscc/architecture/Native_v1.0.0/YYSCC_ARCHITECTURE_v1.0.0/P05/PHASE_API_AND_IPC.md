# P05 – Api And Ipc


## Geltungsbereich
API-/IPC-Verträge werden aus P02/Yang als gebundene `operation_id` und versionierte Interface-Surfaces gelesen: HTTP/REST, RPC, Commands, Events und lokale IPC. P05 beschreibt neutrale Strukturen: `interface_kind`, Operationen, Method/Route/Topic/Procedure, Request/Response-Typ, Status/Fehlerdomäne, Authn/Authz, Idempotenz-/Replay-/Versionierungsvorgaben. Nichts davon setzt einen konkreten Webserver oder eine API-Gateway-Software voraus.

## Reachability und Middleware
Unmittelbare Handler-Definitionen sind nicht gleich Endpunktverhalten. Router-Alias, Prefix-Mounts, Policy-Middleware, Transformationsadapter, Conditional Build und nicht aufgelöste Plugins müssen anhand belegter statischer Semantik aufgelöst werden. Ist die Route vom Entry-Point unbekannt oder ein Wrapper unmodelliert, darf nur der nachgewiesene Teilumfang geltend gemacht werden. Auth-Attribute dürfen nicht allein aus einem Dekoratornamen als garantiert inferiert werden.

## Normative Assertions
- `method` + `path` + `version` – nur bei gebundenem HTTP-Vertrag; andere Interfaces nutzen ihre eigene stabile operation-Identität.
- Request/Response/Errors/Status – vollständige deklarierte Checks plus relevante Umwandlungspfade.
- Fehlende Pflichtauthentisierung – `CONTRADICTED` nur bei bewiesener Bypass-Route; unaufgelöste Policy → `INCONCLUSIVE`.
- Undeclared endpoint – nur als `CONTRACT_FAILURE` bei ausdrücklicher normativer Scope-Schließung oder Verbot nach P02; sonst Review-Hinweis mit P03 unreferenced-code Trace.
- Version-Konflikte zwischen Consumer und Producer – P07 übernimmt Cross-Modul-Verifikation; P05 kann einzelne statische Surfaces belegen.

## Beispielmatrix
`GET /records`, Vertrag fordert 200+404 und Auth. 200-Implementierung ist beweisbar, 404-Handler fehlt, aber dynamischer error handler nicht auflösbar → `INCONCLUSIVE`, kein passender statischer Vollbeweis. Ein nachweislicher 500 statt normativ 404 auf bestimmtem code path → `CONTRADICTED`. Eine Teststichprobe der echten API liegt bei P06.
