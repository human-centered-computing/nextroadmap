# NextEnergy

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: Planung und Repository-Gerüst; keine Implementierung, Bereitstellung, Forschungsresultate oder Beschaffung behauptet. Erster Pilot vorgesehen an der Harran University, vorbehaltlich institutioneller und ethischer Freigabe; zuerst synthetische Daten, später freiwillige Betriebe.**

## Zweck
Gemeinsames Energie- und Forschungsmodul für Hochschulgebäude und Landwirtschaft, zunächst für Photovoltaik.

## Teilbereiche und Umfang
PV-Anlagen und Zähler, Erzeugung, Bezug, Einspeisung, Verbrauch, Speicherzustand, Energiebilanz, Ertrag, Prognose, Anomalien, Wartung und Kostenszenarien.

## Diskussions- und Forschungsfragen
- Wie lassen sich Messungen mit PVGIS, Wetter und Unsicherheit vergleichen?
- Welche Maßnahmen erhöhen Eigenverbrauch und Energieeffizienz ohne Nachteile für Zuverlässigkeit oder Kosten?
- Wie trennt man Verschmutzung, Schatten, Wetter und Defekte anhand von Belegen?

## Grenzen und Verantwortlichkeiten
NextEnergy besitzt Energiemetriken; NextIoT Telemetrie und sichere Befehle, NextGeo Standort, NextVision genehmigte visuelle Belege, NextAI Modelle per API. Kein ungeprüfter Netz- oder Speicherbetrieb, keine Tarif- oder Planungsgarantie.

## Vorgeschlagener erster Meilenstein
Simulierte PV-Anlage und Zähler je für Campus und Betrieb; lesbares Dashboard mit kW, kWh, Tagesbilanz, Alarm und klarer Trennung von Messung und Prognose.

## Vorgeschlagene Wirkungs- und Akzeptanzkriterien
Vorschlag: synthetische kWh-Bilanz innerhalb 1 % Rundung; Lücken markieren; Prognose-MAE gegen Persistenz auf Testtagen; kWh je Output und Einsparung anhand verifizierter Baseline.

## Entwurfsabhängigkeiten (keine Laufzeitintegration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole)

**Erwartete Nutzer-Module:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextWater](https://github.com/human-centered-computing/nextwater)

## Verwandte Arbeiten und Quellen
- Eigenständiges Produkt-Repository: [NextEnergy](https://github.com/human-centered-computing/nextenergy)
- Kanonische Analyse: [NENERGY-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextEnergy/ANALYSIS.md)
- Forschungsdiskussion: [NextAgora / NextEnergy](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-energy)
- Framework-Spezifikation: [NextEnergy](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextEnergy)

Kanonische main-Links werden nach Prüfung und Zusammenführung der koordinierten Dokumentations-PRs verfügbar.

**Quellen (geprüft 2026-12-06; Kandidaten, keine freigegebenen Versionen):**
- [SunSpec Modbus](https://sunspec.org/modbus/)
- [SunSpec specifications](https://sunspec.org/specifications/)
- [JRC PVGIS user manual](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en)

Verantwortliche Person und unabhängige Prüfung vor Umsetzung benennen. KI-unterstützt erstellt; Fragen und Ziele sind Vorschläge, keine Ergebnisse.

HCC-Standardsoftwarelizenz: AGPL-3.0. Modelle, Datensätze und importierte Inhalte können eigene Genehmigungen/Lizenzen erfordern. Kein Drittcode oder -daten kopiert.
