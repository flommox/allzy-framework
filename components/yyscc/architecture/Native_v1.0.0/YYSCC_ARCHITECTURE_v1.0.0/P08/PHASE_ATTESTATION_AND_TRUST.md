# P08 – Issuer Trust, Attestation und Schlüsselverwaltung

## Trust-Quellen
Trust ist eine explizite **Host-/Projektpolicy**, kein Framework-autoritärer Globaldienst. Anerkannte Attestationen können digitale Signaturen eines zulässigen Schlüssels, eine vom Host tatsächlich gesicherte Trusted-Local-Collector-Channel-Attestation oder externe Attestation-Protokolle mit eigenem überprüfbaren Root sein. Der reine Text `issuer=trusted` ist nie ausreichend.

## Kryptographische Schritte
1. Signierten Inhalt anhand einer eindeutig versionierten, kanonischen Byteform normalisieren; jede Attestation bindet semantisch Subject- und Statement-Digests, `run_id`/`lock_digest`, Typ, Rolle, `nonce`, Signature Algorithm und Domain Separator. Unbekannter Algorithmus oder fehlende Canonicalization => `UNKNOWN`/`REJECTED`.
2. Subject-Inhalt aus tatsächlichen Bytes neu hashen; Algorithmusfeld und Wert müssen präzise übereinstimmen. Keine bloße Gegenprüfung zweier aus demselben ungeprüften Dokument kopierten Strings.
3. Signatur mit akzeptiertem Verfahren und Public Key **wirklich kryptographisch** prüfen; das Schema allein kann das nicht. Trust-Root nach Hostpolicy validieren, Key-Usage und Widerruf prüfen, Issuer/Role/Methode vergleichen, nonces/replay berücksichtigen.
4. Zeitpunkt: Key-Validity-Fenster muss die unter vertrauenswürdigen Annahmen erfasste Signaturerstellung abdecken. `created_at` aus fremdem JSON ist kein vertrauenswürdiger Zeitstempel; bei fehlender Trust-Time => `UNKNOWN`.
5. Quorum: Policy nennt `minimum_signatures` und akzeptierte Schlüsseltypen. Mehrere Signaturen vom selben Trust-Key zählen nicht als verschiedene Parteien; unabhängige Threshold-Regeln benötigen eindeutige Roots/Identitäten.
6. Rotation: Altbelege behalten historische Prüfbarkeit nur bei nachweisbarer Signaturzeit und zugehöriger gültiger Historical-Trust-Policy; Widerruf/Compromise kann diese Qualifikation rückwirkend blockieren. Key-Fingerprint und Root-Version sind im Lock/Report fixiert.

## Selbstattestation und Agentenbetrug
Ein Coding-Agent, der zugleich Code ändern kann, kann keinen eigenen PASS durch einen selbst ausgestellten Schlüssel legitimieren. Der Host kann einen unabhängigen lokalen Prüfer mit vorab konfiguriertem Trustmaterial betreiben; dann ist der tatsächlich abgesicherte Collector-Boundary entscheidend, nicht die lokale Existenz irgendeines Keys. `self_attestation_allowed=false` ist Kernpolicy und darf nicht durch einen Adapter umgangen werden.

## Drei getrennte Prüfwerte
`signature_state`: gültige Signatur oder autorisierte lokale Collector-Attestation; `chain_state`: Trusted Root/Rolle/Keyusage; `revocation_state`: gültiger Widerrufsstatus. **Nur wenn alle dimensionsspezifisch akzeptabel und zeitlich gültig sind**, kann `assessment=ACCEPTABLE` entstehen. Ein korrekter Artifact-Hash allein hebt keinen dieser Werte an.

## Beispiele / Grenzen
Schemas führen beispielhaft `ED25519` und `ECDSA_P256_SHA256` als mögliche Algorithmus-IDs; die Framework-Architektur erzwingt keine bestimmte Krypto-Library. Für spätere Interoperabilität müssen Algorithmusprofile versionsgesteuert registriert und Negativvektoren implementiert werden. Keine realen Signaturen befinden sich in den P08-Samples.
