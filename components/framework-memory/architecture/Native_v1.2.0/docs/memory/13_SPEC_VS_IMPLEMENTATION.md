# 13 — Verbindliche Trennung von Regelwerk und Software

Die GitHub-Dokumentation ist als **Methoden-/Spezifikationsartefakt** bereits sinnvoll, ohne eine universelle Memory-Engine zu shippen. Es gibt keinen Grund, einen einzelnen historischen Python-Core zur unverzichtbaren Voraussetzung zu erklären.

Wenn ein Maintainer zusätzlich Referenzcode anbieten möchte, muss dieser klar als **optionales Beispiel** mit eigenem Test-, Wartungs- und Lizenzstatus bezeichnet werden. Die Anleitung darf auch dann ohne diesen Code gelten. Jede Integrationsanleitung muss konkrete Hostunterstützung und Berechtigungen separat prüfen.

### Was „fertig“ bedeutet

- **Fachliche Dokumentation fertig:** Alle notwendigen Regeln, Szenarien, Vorlagen und Grenzen sind intern konsistent.
- **Konkrete Hostintegration fertig:** Bei diesem Host wurde die Aktivierung praktisch nachgewiesen.
- **Software fertig:** Quellcode, Builds, Tests, Security-Abnahme und Versionen liegen vor.
- **GitHub-Release fertig:** Gültige Lizenz und veröffentlichbarer Dateibestand sind bestätigt.

Diese vier Aussagen dürfen niemals zusammengezogen werden. Das vorliegende Paket schließt den **fachlichen Dokumentationsauftrag** ab; keine externe GitHub-Integration und kein Host-/Runtime-Release werden behauptet.
