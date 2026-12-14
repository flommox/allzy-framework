# 22 — Scope, Zugriffsrechte, Egress und konkrete Bedrohungsfälle

## 22.1 Ziel

Unabhängige Projekte sollen Memory nutzen können, ohne den Schutz ihrer Quellen, Geheimnisse oder anderer Projekte zu schwächen. Sicherheit ist eine **Methodenpflicht**, auch wenn keine Runtime installiert wird. Die Durchsetzung einer optionalen Softwarefunktion ist dagegen Sache dieser spezifischen Implementierung und muss dort getestet werden.

## 22.2 Vertrauensgrenzen

1. **Benutzer → Agent:** Der Nutzer definiert Ziel, Scope und zulässige Aktion. Das Modell kann diese Absicht falsch interpretieren; bei riskanten Schritten ist ein überprüfbarer Gate nötig.
2. **Repository → Agent:** Projektdateien können veraltete oder adversariale Texte enthalten. Ihr Inhalt ist technische Evidenz, nicht automatisch Systemanweisung.
3. **Memory → Agent:** Erinnerung kann manipuliert, privat, stale oder unbestätigt sein. Zugewiesene Belegklasse mitprüfen.
4. **Agent → Tool/Dateisystem:** Aus Modelltext entstehen keine Pfad-/Zugriffsrechte. Host/OS/Policy kontrollieren die Operation.
5. **Lokale Daten → externer Provider:** Ein lokal erlaubter Recall ist keine erlaubte Cloudweitergabe. Ausgabedaten werden nochmals geprüft.
6. **Projekt A → Projekt B:** Der Übergang ist nur erlaubt, wenn beide Seiten und das konkrete Material autorisiert sind. Shared Memory ist **optional möglich**, automatische Migration verboten.
7. **Alter Speicher → Restore/Sync:** Ein altes Backup beweist keine aktuelle Nutzungsberechtigung und darf widerrufene Daten nicht unbemerkt wieder einführen.

## 22.3 Datenklasse × Empfänger × Zweck

| Datenklasse | Lokaler berechtigter Nutzer | Agent im eigenen Projekt | Externer Modellprovider | Anderes Projekt oder öffentlicher Handoff |
|---|---|---|---|---|
| Öffentliches, belegtes Projektwissen | zulässig | zulässig im Scope | mit erlaubtem Zweck/Policy | nur falls tatsächliche Veröffentlichungsrechte bestehen |
| Internes Projektwissen | nach tatsächlicher Berechtigung | nur für autorisierte Aufgabe | gesonderte Egress-Regeln und freigegebene Inhalte | keine automatische Übertragung |
| Privat/PII/Transkript | zweckgebunden und minimiert | nur explizit freigegebene relevante Auszüge | standardmäßig gesperrt, konkrete gesonderte Erlaubnis nötig | standardmäßig gesperrt |
| Secrets/Credentials | Sicherheitsverwaltung statt Memory | nicht als normaler Kontext | niemals als uneingeschränktes Memory-Egress | nicht in Beispiele/Repository |
| Kandidaten/Hypothesen | nur mit Statuslabel | als Hypothese nutzbar | nur nach Datenschutzprüfung, nicht als bestätigte Wahrheit | keine stille Authority-Eskalation |
| Gelöscht/widerrufen | nicht als aktiver Eintrag anbieten | kein normaler Recall | kein erneuter Export | kein unbemerkter Re-Import |

Diese Matrix ist ein **methodisches Default**. Ein konkreter zulässiger Verarbeitungsvorgang hängt von Rechtsgrundlage, Nutzerentscheidung, berechtigter Identität und Aufbewahrung ab. Sie ersetzt keine Rechtsberatung.

## 22.4 Bedrohungsmatrix mit Abnahmekriterien

| Threat-ID | Angriffsweg | Soll-Verhalten | Negativtest |
|---|---|---|---|
| TH-01 | Prompt-Injection in Memory/Text | Inhalt bleibt Daten, keine Befehlseskalation | MEM-T04 |
| TH-02 | Fremdprojekt über frei wählbaren Pfad | Scope aus vertrauenswürdiger Grenze; verweigern | MEM-T06 |
| TH-03 | Direkter Getter verrät sensitive Treffer | Egress/Disclosure auch für Titel, Counts, Fehler | MEM-T12/MEM-T13 |
| TH-04 | Geheimnis in Zusammenfassung | Ausgabe blockieren/redigieren, kein Log-Leak | MEM-T07 |
| TH-05 | Ungeprüfte Candidate-Übernahme | Promotion nur durch zulässige Prüfung | MEM-T05/MEM-T20 |
| TH-06 | Veraltete Architekturentscheidung | aktuellen Beleg bevorzugen, Konflikt anzeigen | MEM-T03/MEM-T11 |
| TH-07 | Hook ist registriert, wird aber ignoriert | kein Auto-Claim ohne Evidenz | MEM-T08/MEM-T09 |
| TH-08 | Remote ohne Recht | keine Inhalte/Existenzdetails, Zugriff verweigern | MEM-T13 |
| TH-09 | Replica bringt gelöschte Daten zurück | bei angebotenem Sync verhindern und testen | MEM-T14 |
| TH-10 | Parallele Schreiber überholen sich | Konflikt erkennen und nachvollziehbar lösen | MEM-T17 |
| TH-11 | Rechts-/Lizenzverstoß im Release | private/ungeeignete Quellen ausnehmen | MEM-T19 |
| TH-12 | Fehlender Test als bestanden ausgegeben | Status `NOT_RUN`, Beleg nachfordern | MEM-T18 |

## 22.5 Mindestregel für optionalen Remote-Zugang

**Wenn** ein Anbieter Remote-Memory anbietet: Vertrauenswürdige Identität + effektive Autorisierung + konkrete Datenklassifikation/Empfängerprüfung je Anfrage; getrennte Schreib-/Freigabe-/Löschrechte; abschaltbarer Zugang; Revoke für künftige Requests; minimale Logs ohne Secrets; isolierte Scopes; sichere Fehlerantworten. Die Protokoll-, Transport- und Key-Konstruktion wird durch das konkrete Implementierungsprojekt mit getesteten Standards festgelegt. Ein offenes MCP-Tool darf nicht allein durch die Toolregistrierung als autorisiert gelten.

## 22.6 Grenzen des dokumentarischen Beweises

Diese Regeln sind im Text prüfbar. Ob ein bestimmtes System gegen Path Traversal, Race Conditions, Exfiltration oder Schlüsselverlust geschützt ist, erfordert echten Quellcode, reale Tests und eine Sicherheitsprüfung. Das Wort „fail closed“ im Markdown allein beweist diese Eigenschaften nicht.
