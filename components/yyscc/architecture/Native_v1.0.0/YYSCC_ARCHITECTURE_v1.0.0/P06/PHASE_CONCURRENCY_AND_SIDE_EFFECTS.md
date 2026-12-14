# Concurrency And Side Effects


## Ressourcen-/Konfliktmodell
Jede Runtime-Task deklariert exklusiv oder geteilt benutzte Lock-Gruppen (DB, Port, IPC-Bus, Dateisystem, Testqueue, Geräte, external staging), Lease-TTLs, Zeitfenster und erlaubte Parallelität. Unabhängige isolierte Tasks können parallel laufen. Mögliche Konflikte oder unklare Zustandsisolation führen zu Serialisierung oder `BLOCKED`, nie zu optimistischem 'safe'. P04 verwaltet scheduling DAG, P06 meldet konkrete Runner-/Isolation-Claims.

### Seiteneffekte
Eingangs-, Laufzeit- und Abschlusszustand einer `sandbox_resource_id` werden in einem Ledger als `CREATED`, `MUTATED`, `REVERTED`, `CLEANUP_CONFIRMED` dokumentiert. Ein Test, der Daten verändert, muss die Zustandsgrenzen, erwartete Mutationen und Bereinigung angeben. `scope=production` ist für fremden automatisierten Runtime-Test verboten. Side-effect-Ledger ist kein vollständiger P08 Vertrauensbeweis, nur ein qualifizierbarer Nachweiskandidat.

### Rennen und Nebenbedingungen
Race-Tests definieren Task-/Scheduler-Interleaving, Synchronisationspunkte, erlaubte Retry-Strategie, Lock-State, gemeinsame Fixture-Revisionsbindung und klare Oracles. Eine Mutation anderer Test-Suites, der Spec- oder Code-Baseline oder persistenten Services ist stets Policy-Verstoß. Kein Test darf aus seiner Gastumgebung eigene Isolation behaupten.

### Cleanup-Anforderung
Wenn Side-Effects nicht lückenlos rückverfolgbar oder aufgeräumt sind, kann P06 kein `ASSERTED_PASS` melden. Ein dauerhafter, ausdrücklich von einem sicherheitsverantwortlichen Owner eingerichteter Test-Staging-Service ist nur zulässig, wenn die Isolation und das Cleanup für **dieses** Projekt konkret verifiziert sind; er wird nicht in die Framework-Core-Pflicht erhoben.
