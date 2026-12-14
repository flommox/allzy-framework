# Beispiel 02 — Erfolgreiche Lektion statt falsch gelernter Erinnerung

Ein Build schlägt zunächst fehl. Nach einer bestätigten Korrektur bestehen die Tests. Der Agent schlägt einen Kandidaten vor: „Für dieses Repository ist vor dem Testlauf Schritt Q erforderlich“ und verweist auf tatsächlich durchgeführte Tests. Der Maintainer bestätigt, dass die Beobachtung über die einmalige Sitzung hinaus gültig ist. Eine später geänderte Konfiguration lässt den Memoryeintrag stale werden. Der Agent prüft die neue Datei, statt den alten Schritt blind auszuführen.

**Ergebnis:** Wissen ist nützlich, aber keine selbstbestätigte Modellbehauptung.
