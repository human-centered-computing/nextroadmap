# NextAI

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Status:** Planned.

- [Existing NextAI design](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAI).

## NA-01 — Provider contract and registry
**What / why:** Normalize task and result, capabilities, provider-specific configuration, approved data policies and costs; support Codex, other commercial providers and local models without vendor lock-in.
**Acceptance:** Mock and two authorized distinct adapters pass the same contract. Deny unsupported capabilities, unapproved access and restricted data transfer. Provider-specific secrets remain outside Git.

## NA-02 — Local and hybrid operation (deferred)
**What / why:** Enable local models where suitable and offline human work with no external AI dependency. Collaborate with [NextDeveloper](../NextDeveloper/README.md).
**Acceptance:** Simulate provider unavailability, bounded retries, safe fallback or blocked state, human pause/approval, recorded provenance. No provider account, paid service or model install authorized.

## 2026-12-01 — NextVoice lifecycle dependency

[Response, transformation, closure/usefulness and AI analysis](../NextVoice/LIFECYCLE-AND-BENEFIT.md) supplements this module's proposed contracts and acceptance. New integration/automation is not implemented; see the dated analysis supplement.
