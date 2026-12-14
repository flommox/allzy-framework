# P10 — synthetische Testdaten

Enthalten sind 5 positive und 14 negative Schemafixtures. Die Werte sind vollständig synthetisch. Ein Schema-PASS oder eine erwartete Schema-Zurückweisung ist **keine** funktionierende IFA-Implementierung. Die eigentlichen Sicherheits-Reference-Tests befinden sich in `06_AUDIT/VERIFY_UPSTREAM_ARCHIVES.py` und betreffen in-memory Metadaten; sie extrahieren keine Fremddateien. Die 110 geplanten Runtime-Tests stehen separat in `04_REGISTERS/P10_TEST_MATRIX.json` mit `NOT_EXECUTED_ON_APPLICATION`.
