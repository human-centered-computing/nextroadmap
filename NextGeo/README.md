# NextGeo

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status: planning and repository scaffold only. No implementation, deployment, research finding or procurement is asserted. Harran University is the intended first pilot, subject to institutional and ethics approval; begin with synthetic data and later invite farmers on a voluntary basis.**

## Purpose
Shared geographic information and spatial analysis for campus, farms and later urban applications.

## Subsections and scope
Sites and parcels; coordinate reference systems; map layers; terrain/elevation/slope; satellite and drone georeferencing; hazard-screening overlays; map permissions and provenance.

## Discussion and research questions
- How accurately can licensed DEM, surveyed ground points and imagery characterize slope and spatial risk?
- Which coordinate transformations and metadata preserve traceability and avoid false precision?
- How can sensitive parcel and infrastructure maps remain private while aggregate maps support research?

## Boundaries and responsibilities
Owns spatial geometries and map layer metadata, not legal title, cadastral certification or engineering hazard determinations. NextVision produces image features; NextGeo maps them. NextAgro owns farm operations; NextWater hydraulic domain; NextData catalog and rights; external cadastral layers only with permitted access.

## Proposed first milestone
Synthetic campus and farm polygons and sample elevation layer; map assets and permitted geometry; compute slope with source resolution/CRS, flag uncertain overlays and demonstrate access isolation. No live cadastral scraping.

## Proposed evaluation and acceptance
Proposed: validate 100% of geometry fixtures and CRS round trips within fixture tolerance; compare elevation/slope against an authorized survey sample; reject cross-tenant queries, label every layer with source/date/resolution/license; measure map setup time and error rates.

## Design dependencies (not runtime integration)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig)

**Expected consumers:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro)

## Related work and references
- Independent product repository: [NextGeo](https://github.com/human-centered-computing/nextgeo)
- Canonical analysis: [NGEO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextGeo/ANALYSIS.md)
- Research discussion: [NextAgora / NextGeo](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-geo)
- Framework specification: [NextGeo](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextGeo)

Canonical main links become available after the coordinated documentation pull requests are reviewed and merged.

**Source references (checked 2026-12-06; candidates, not approved versions):**
- [OGC API Features](https://www.ogc.org/standards/ogcapi-features/)
- [PostGIS](https://postgis.net/)
- [TKGM Parsel Sorgu](https://parselsorgu.tkgm.gov.tr/)

Accountable maintainer and independent reviewer are to be recorded before implementation. Prepared with AI assistance; research questions and acceptance targets are proposals, not findings.

HCC default software license: AGPL-3.0. Separate licenses and permissions may apply to models, datasets and imported assets. No third-party code or data has been copied.
