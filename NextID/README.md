# NextID — foundation plan

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan ID:** NI-01  
**Status:** Proposed / deferred — planning only.  
**Design reference:** [Existing NextID workspace](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextID).

## What and why
Portable human and workload identity, authentication and account lifecycle. Reuse approved identity components; do not bind identity to GitHub usernames or a model provider.

## Planned work (not started)
1. Inventory existing NextID/Core identity contracts and review migration provenance, dependencies, license and secrets; do not copy unreviewed code.
2. Define stable principal identifiers, human/workload authentication, explicit identity linking, revocation and account lifecycle; a hybrid team is not one shared credential.
3. Evaluate local operation, federation and secure test credentials; separate identity from roles and contribution attribution.

## Prerequisites and acceptance
Human authorization, responsible owner, approved scope, dependency and privacy review, independent reviewer, and synthetic test data.
- Distinct synthetic humans and AI workloads authenticate independently; revoked/expired credentials fail, unauthorized linking is rejected, and provider or Git host change preserves the logical identity.
- Recovery and offline behavior are documented; secrets and personal identity mappings remain restricted. No live identity service until separately approved.

## Result and next step
Existing architecture documentation reviewed. No code, service, configuration, access grant, deployment or actual acceptance test is authorized or claimed here. Link future implementation and evidence to this plan. See [foundation sequencing](../NextLife-Framework/README.md).
