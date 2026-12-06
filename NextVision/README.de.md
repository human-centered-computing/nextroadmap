# NextVision

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: Planung und Repository-Gerüst; keine Implementierung, Bereitstellung, Forschungsresultate oder Beschaffung behauptet. Erster Pilot vorgesehen an der Harran University, vorbehaltlich institutioneller und ethischer Freigabe; zuerst synthetische Daten, später freiwillige Betriebe.**

## Zweck
Eigenständige, wiederverwendbare Bild- und Videoverarbeitung, weder ein reines Agrarsubsystem noch NextView.

## Teilbereiche und Umfang
Bildverbesserung (RetinexTapetum), Erkennung, Segmentierung, Klassifikation, Tracking, Videoanalyse (Tapetum Sentinel), OCR, Training, Auswertung und versionierte Inferenz-APIs.

## Diskussions- und Forschungsfragen
- Verbessert Low-Light-Aufbereitung auch Erkennung und Tracking?
- Wie generalisieren Modelle über Labor, Gewächshaus, Campus, Jahreszeiten und Drohnenbilder ohne Datenleck?
- Wie verteilen sich Genauigkeit, Latenz, Ressourcen, Datenschutz und Fehlalarme zwischen Edge und zentraler Inferenz?

## Grenzen und Verantwortlichkeiten
NextVision besitzt visuelle Jobs, Pipeline-/Modellversion und Ergebnisse; NextAI Modellzugriff per API, NextIoT Kameraaufnahme/Metadaten, NextStorage erlaubte Medien und NextGeo Georeferenz. Tapetum-Identität, Historie und Lizenzen wahren. Keine biometrische Überwachung oder unbestätigte Diagnose.

## Vorgeschlagener erster Meilenstein
Reproduzierbarer Job mit synthetischen/lizenzierten Bildern; Rohbild gegen Verbesserung, Detektion, optional Tracking, Status, Modellschwelle und prüfbares Ergebnis; zuerst Batch.

## Vorgeschlagene Wirkungs- und Akzeptanzkriterien
Vorschlag: identischer Holdout; PSNR/SSIM/LPIPS bei Referenz; mAP, Precision/Recall, Fehlalarm, ggf. IDF1, p95-Latenz und Ressourcen; Medienzugriff zwischen Mandanten verweigern; keine ungemessene Verbesserung versprechen.

## Entwurfsabhängigkeiten (keine Laufzeitintegration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextEthics](https://github.com/human-centered-computing/nextethics) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextNotify](https://github.com/human-centered-computing/nextnotify)

**Erwartete Nutzer-Module:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## Verwandte Arbeiten und Quellen
- Eigenständiges Produkt-Repository: [NextVision](https://github.com/human-centered-computing/nextvision)
- Kanonische Analyse: [NVISION-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextVision/ANALYSIS.md)
- Forschungsdiskussion: [NextAgora / NextVision](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-vision)
- Framework-Spezifikation: [NextVision](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVision)

Kanonische main-Links werden nach Prüfung und Zusammenführung der koordinierten Dokumentations-PRs verfügbar.

**Quellen (geprüft 2026-12-06; Kandidaten, keine freigegebenen Versionen):**
- [RetinexTapetum / tapetum-framework](https://github.com/human-centered-computing/tapetum-framework)
- [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel)
- [OpenCV](https://opencv.org/about/)

Verantwortliche Person und unabhängige Prüfung vor Umsetzung benennen. KI-unterstützt erstellt; Fragen und Ziele sind Vorschläge, keine Ergebnisse.

HCC-Standardsoftwarelizenz: AGPL-3.0. Modelle, Datensätze und importierte Inhalte können eigene Genehmigungen/Lizenzen erfordern. Kein Drittcode oder -daten kopiert.
