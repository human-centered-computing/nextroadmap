# NextGeo

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: Planung und Repository-Gerüst; keine Implementierung, Bereitstellung, Forschungsresultate oder Beschaffung behauptet. Erster Pilot vorgesehen an der Harran University, vorbehaltlich institutioneller und ethischer Freigabe; zuerst synthetische Daten, später freiwillige Betriebe.**

## Zweck
Gemeinsames GIS und räumliche Analyse für Campus, Betriebe und spätere Stadtanwendungen.

## Teilbereiche und Umfang
Standorte, Flurstücke, CRS, Kartenebenen, Gelände, Höhe und Neigung, Georeferenzierung von Satelliten-/Drohnenbildern, Risiko-Screening, Zugriffsrechte und Herkunft.

## Diskussions- und Forschungsfragen
- Wie genau beschreiben lizenzierte Höhenmodelle, Vermessung und Bilder Gefälle und Risiken?
- Welche Transformationen und Metadaten verhindern Scheingenauigkeit?
- Wie schützen wir sensible Grundstücksdaten bei aggregierten Forschungskarten?

## Grenzen und Verantwortlichkeiten
NextGeo besitzt Geometrien und Ebenenmetadaten, ersetzt weder Kataster noch amtliche Gefahren- oder Ingenieurbewertung. NextVision erstellt Bildmerkmale, NextGeo verortet sie; NextAgro Betrieb, NextWater Hydraulik, NextData Katalog und Rechte.

## Vorgeschlagener erster Meilenstein
Synthetische Polygone für Campus und Betrieb, Höhenebene, erlaubte Anlagenkarte, Neigung mit CRS und Auflösung, Unsicherheitswarnung, isolierter Zugriff; kein Kataster-Scraping.

## Vorgeschlagene Wirkungs- und Akzeptanzkriterien
Vorschlag: alle Geometrie-Fixtures und CRS-Rücktransformationen in Toleranz; Höhe/Neigung mit erlaubten Vermessungsdaten vergleichen; Mandantenzugriff verweigern; Quelle/Datum/Auflösung/Lizenz je Ebene und Zeit/Fehler der Kartenerstellung messen.

## Entwurfsabhängigkeiten (keine Laufzeitintegration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig)

**Erwartete Nutzer-Module:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro)

## Verwandte Arbeiten und Quellen
- Eigenständiges Produkt-Repository: [NextGeo](https://github.com/human-centered-computing/nextgeo)
- Kanonische Analyse: [NGEO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextGeo/ANALYSIS.md)
- Forschungsdiskussion: [NextAgora / NextGeo](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-geo)
- Framework-Spezifikation: [NextGeo](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextGeo)

Kanonische main-Links werden nach Prüfung und Zusammenführung der koordinierten Dokumentations-PRs verfügbar.

**Quellen (geprüft 2026-12-06; Kandidaten, keine freigegebenen Versionen):**
- [OGC API Features](https://www.ogc.org/standards/ogcapi-features/)
- [PostGIS](https://postgis.net/)
- [TKGM Parsel Sorgu](https://parselsorgu.tkgm.gov.tr/)

Verantwortliche Person und unabhängige Prüfung vor Umsetzung benennen. KI-unterstützt erstellt; Fragen und Ziele sind Vorschläge, keine Ergebnisse.

HCC-Standardsoftwarelizenz: AGPL-3.0. Modelle, Datensätze und importierte Inhalte können eigene Genehmigungen/Lizenzen erfordern. Kein Drittcode oder -daten kopiert.
