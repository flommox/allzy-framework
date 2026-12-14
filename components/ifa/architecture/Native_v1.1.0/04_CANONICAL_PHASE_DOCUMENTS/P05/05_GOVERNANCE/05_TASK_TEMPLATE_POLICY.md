# P05 — Phasenaufträge und Prompt-Vorlagen

Die P05-eigenen neutralen `05_TASK_TEMPLATES/*.template.md` sind **von dieser Architekturphase normativ spezifizierte Aufgaben-Texte**, keine implementierte Prompt-Engine. Sie führen keinen KI-Agenten aus. Sie sind weder eine Kopie von Genesis-Vorlagen noch ein Ersatz für fremde Model-Format-Profile. Ihre Platzhalter sind explizit im P05 Task Template Register aufgeführt; unbekannte oder nicht gefüllte Slots blockieren. Der P04-Renderer wird die physisch vorhandenen Promptbytes samt Versions-/Hash-/Weitergaberechten materialisieren.

Genesis selbst hat einen historischen, tatsächlich vorhandenen Full-/Compact-Quellbestand (siehe `06_REFERENCE_INPUTS`). Der Nutzer wählt zulässige Vorlage/Profil; die Application schreibt Genesis nicht. Die Aufgaben-Specs für Segmentation, Modularization und Package Planning sind Stage-spezifische Handoffinstruktionen an **externe** Agenten; deren fachliche Rückgaben werden P05-normalisiert und formal geprüft.

Ein ausgefüllter Prompt ist keine fachliche Quelle und kein Approval. Offene Unklarheiten oder fehlende Quellbytes bleiben Blocker/Review. P05-Task-Vorlagen dürfen künftig nur versioniert und mit aktualisierten Quellen-/Hashes verändert werden. Sie enthalten keine Marken-, Commercial- oder Infrastrukturzwänge.
