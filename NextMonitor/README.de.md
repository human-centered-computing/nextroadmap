# NextMonitor — Grundlagenplan

> Übersetzungsstatus: KI-unterstützter Entwurf, menschliche Sprachprüfung ausstehend.

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan-ID:** NMON-01

**Status:** Vorgeschlagen / zurückgestellt – nur Planung.

**Entwurfsreferenz:** [Bestehender Arbeitsbereich NextMonitor](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextMonitor).

## Was und warum
Zuverlässigkeit, Fehler, Ressourcennutzung und Kontinuität überwachen; Uptime ist kein menschlicher Nutzen.

## Geplante Arbeit (nicht begonnen)
1. Health, Verfügbarkeit, Latenz, Fehler, Rückstand, Abhängigkeiten, Ressourcen und Dienstziele definieren; Schwellen menschlich prüfen.
2. Zugriffsbeschränkte nicht sensible Metriken, Alerts, Triage, Eskalation, Recovery und Rollback; lokale/GitHub-Ausfälle überwachen.
3. Grenzen und Kosten erfassen; Technik separat mit NextResult verbinden, keine Mitarbeiterbewertung.

## Voraussetzungen und Abnahme
Menschliche Autorisierung, Verantwortlicher, genehmigter Umfang, Abhängigkeits- und Datenschutzprüfung, unabhängige Prüfung und synthetische Testdaten.
- Synthetischer Fehler erzeugt handlungsfähigen Alert und kontrollierten degradierten Modus; Recovery, fehlende Telemetrie, Fehlalarme testen.
- Keine sensiblen Meldungen, Produktionszugriffe oder Kosten; echte Schwellen/Zuverlässigkeit erst nach Zieltests.

## Ergebnis und nächster Schritt
Bestehende Architekturdokumentation geprüft. Kein Code, Dienst, Konfiguration, Zugriffsrecht, Deployment oder tatsächlicher Abnahmetest hier genehmigt oder behauptet. Künftige Umsetzung und Belege mit dem Plan verknüpfen. [Grundlagenreihenfolge](../NextLife-Framework/README.md).

## NMON-02 — Unabhängige Module und zentrale Betriebssteuerung (07.12.2026)

Im Gespräch bestätigte Architektur: Jedes Modul muss unabhängig bereitgestellt, gestartet, gestoppt und getestet werden können. Kommunikation über authentifizierte, versionierte APIs ohne modulübergreifenden Datenbankzugriff. NextMonitor ist eine Kontrollinstanz, keine Laufzeitabhängigkeit und kein API-Gateway. Ausfälle dürfen nur abhängige Funktionen beeinträchtigen.

- Modulmanifest: ID, Instanz, Version, Umgebung, Verantwortlicher, Abhängigkeiten, API-Endpunkte, Lebenszyklusfunktionen. Vorschlag: OpenAPI, /health/live, /health/ready, geschütztes /metrics, Timeouts, begrenzte Retries, Circuit Breaker.
- Dashboard: Soll-/Ist-Zustand, letzte Beobachtung, Uptime, API-Verfügbarkeit, Latenz, Fehler, Abhängigkeitsgraph, CPU/RAM/Disk/Netzwerk, Containerstatus, Version, Deployment- und Testnachweise. Fehlende Telemetrie bedeutet unbekannt. Container auch bei gestoppter Anwendung beobachten.
- Autorisierter Start/Stopp/Neustart über separaten minimal privilegierten Adapter (zunächst Docker vorgeschlagen), umgebungsbezogene NextID/NextRole-Rechte oder genehmigtes Äquivalent, Bestätigung störender Aktionen, Operations-ID, Audit und Ist-Zustandsprüfung. Kein unbeschränkter Docker-Socket in der UI, kein ungenehmigter automatischer Neustart; ohne erforderliche Autorisierung/Audit Aktion ablehnen.
- NextLog-Korrelation, NextNotify-Alarme und NextAudit/NextLedger über APIs, soweit verfügbar. Optionale Integrationen dürfen den Betrieb nicht blockieren.

Abnahme: Module einzeln und API-Verträge separat testen; Peer stoppen und kontrollierte Einschränkung prüfen; NextMonitor stoppen und fortgesetzten Modul-/API-Betrieb prüfen; beim Neustart fehlende/veraltete Telemetrie abgleichen. In synthetischer Umgebung berechtigte Aktionen, Ablehnung unberechtigter Aktionen, Timeouts, Adapterausfälle, Recovery, Datenschutz und Audit testen. Nachweise erfassen.

Reihenfolge: Manifest/API, Einzel-/Vertragstests, lesende Überwachung, gesicherte Betriebssteuerung. Nur Planung; NMON-01-Schutzmaßnahmen bleiben gültig. Keine Implementierungs- oder Produktionsfreigabe.
