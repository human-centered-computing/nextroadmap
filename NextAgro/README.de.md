# NextAgro

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: Planung und Repository-Gerüst; keine Implementierung, Bereitstellung, Forschungsresultate oder Beschaffung behauptet. Erster Pilot vorgesehen an der Harran University, vorbehaltlich institutioneller und ethischer Freigabe; zuerst synthetische Daten, später freiwillige Betriebe.**

## Zweck
Menschenzentrierte Plattform zwischen Hochschule und Landwirtschaft: wissenschaftliches Wissen und erlaubte Felddaten für praktische Produktion und messbaren Nutzen. Harran University ist als erster Pilot vorgesehen, vorbehaltlich Genehmigung; externe Betriebe folgen.

## Teilbereiche und Umfang
Hochschulbereich (Forschungsstandorte, geprüfte Beratung, erlaubte Daten, Experimente, Wirkung); Betriebsbereich (Farm, Soil, Water, Climate, Vision, Energy, Advisor, Support, Market, Performance); zugängliche mehrsprachige mobile Nutzung auch bei schlechter Verbindung.

## Diskussions- und Forschungsfragen
- Verbessern nachvollziehbare und fachlich geprüfte Empfehlungen Produktion und Wasser-, Energie- und Inputeffizienz gegenüber bisheriger Praxis?
- Wie erhalten Betriebe mit und ohne Sensoren gleichen Zugang über Text/Sprache und menschliche Beratung?
- Wie bleiben Empfehlungen, amtliche Förderquellen und Ergebnisse nachvollziehbar ohne Datenkontrollverlust oder übertriebene Kausalität?

## Grenzen und Verantwortlichkeiten
NextAgro besitzt Agrarkontext, Kulturen, Aufgaben, Beratung, Förderfälle und Wirkung; nutzt die fünf anderen Module per API. NextAI berät; Sensorschätzung ist kein Laborbefund. Keine automatische Dosierung, Fördergarantie, Antragstellung oder unbefugte Weitergabe. Getrennte Mandanten, erlaubte Forschungsdaten, Widerruf und minimale Offenlegung.

## Vorgeschlagener erster Meilenstein
Simuliertes Harran-Gewächshaus und Betriebsfall mit getrennten Rollen, Boden-/Wasser-/Energie-/Bilddaten und Herkunft; NextVoice-Anfrage, Expertenprüfung, Empfehlung, Follow-up, NextResult-Wirkung; amtliche datierte Förderquelle. Keine realen Geräte, Personendaten oder Anträge.

## Vorgeschlagene Wirkungs- und Akzeptanzkriterien
Vorschlag: keine unberechtigten Datenzugriffe; ein simulierter Beratungsfall bis unabhängiger Prüfung; Belege/Konfidenz je Empfehlung, datierte amtliche Förderinfo. Antwortzeit, kg/m², m³/kg, kWh/kg und Nettokosten zur vorab definierten Baseline mit Unsicherheit; Barrierefreiheit, Fehlalarm, Ungleichheit und Aufwand.

## Entwurfsabhängigkeiten (keine Laufzeitintegration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextID](https://github.com/human-centered-computing/nextid) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextOrg](https://github.com/human-centered-computing/nextorg) · [NextVoice](https://github.com/human-centered-computing/nextvoice) · [NextApproval](https://github.com/human-centered-computing/nextapproval) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextResult](https://github.com/human-centered-computing/nextresult) · [NextArticle](https://github.com/human-centered-computing/nextarticle) · [NextEthics](https://github.com/human-centered-computing/nextethics)

## Verwandte Arbeiten und Quellen
- Eigenständiges Produkt-Repository: [NextAgro](https://github.com/human-centered-computing/nextagro)
- Kanonische Analyse: [NAGRO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextAgro/ANALYSIS.md)
- Forschungsdiskussion: [NextAgora / NextAgro](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-agro)
- Framework-Spezifikation: [NextAgro](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgro)

Kanonische main-Links werden nach Prüfung und Zusammenführung der koordinierten Dokumentations-PRs verfügbar.

**Quellen (geprüft 2026-12-06; Kandidaten, keine freigegebenen Versionen):**
- [FAO WaPOR agricultural productivity](https://www.fao.org/land-water/resources/tools/databases/wapor/en)
- [FAO Crop Water Requirements](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [Türkiye Ministry of Agriculture rural development portal](https://kirsalkalkinma.tarimorman.gov.tr/)

Verantwortliche Person und unabhängige Prüfung vor Umsetzung benennen. KI-unterstützt erstellt; Fragen und Ziele sind Vorschläge, keine Ergebnisse.

HCC-Standardsoftwarelizenz: AGPL-3.0. Modelle, Datensätze und importierte Inhalte können eigene Genehmigungen/Lizenzen erfordern. Kein Drittcode oder -daten kopiert.

- [Shared university–farmer architecture (EN)](INTEGRATION.md) · [Türkçe](INTEGRATION.tr.md)
