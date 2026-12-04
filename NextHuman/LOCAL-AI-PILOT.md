# NextHuman — portable, extensible local oversight pilot

[English](LOCAL-AI-PILOT.md) · [Türkçe](LOCAL-AI-PILOT.tr.md)

- Plan: NH-P01, 2026-12-01; owner: HCC human maintainer (independent reviewer to be appointed).
- Status: founder-directed planning decision; implementation, model download, deployment and independent acceptance remain pending. AI-assisted analysis. Preserve NH-A01, NHAI-A01, HCC-R01 and ND-01–ND-10.
- Baseline: NextDeveloper is currently a documentation/architecture foundation, not an operational factory. The founder reports having ChatGPT/Codex and Gemini on their desktop, plus an Intel iMac with Radeon Pro 5700 XT (16 GB VRAM); RAM, OS, Docker availability and throughput remain unverified. Existing desktop subscriptions do not establish API access or included usage.

## Purpose and ownership

Three initial execution resources: authorized ChatGPT/Codex, Gemini, and a local open-model worker on the iMac. NextDeveloper coordinates scoped tasks and specialist workspaces; roles can rotate by capability, privacy, cost, latency and evidence. Example: Codex produces a change, Gemini performs independent technical challenge, local NextHuman evaluates human needs, rights, benefit, harms, accessibility, uncertainty and evidence. This is a proposed division, not a permanent model-role binding or guarantee of independence. NextHuman is a separate oversight module, not merely a model name or a competing NextAI provider layer. NextAI owns reusable provider adapters; NextHuman owns the versioned evaluation policy, rubric, case/report contract and escalation. NextHumanAI retains the specialist research/evaluation method. NextSecurity and NextAudit own independent technical/security/evidence verification; NextResult measures observed outcomes. NextCouncil and authorized humans decide consequential matters through NextApproval. Routine reversible preparation may be automated under approved policy; scope changes, unresolved material risks and release decisions require appropriate human oversight. No self-approval, autonomous release or model consensus as proof. The same approach reviews work from humans, AI, hybrids and other systems.

## Selected starting stack — not permanent dependencies

| Component | Decision and rationale |
|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT-licensed modular inference engine; CPU Docker server for Intel x64, GGUF models, OpenAI-compatible local API and built-in Web UI. Use it as the replaceable local provider behind NextAI, not as the oversight logic. |
| [Qwen3-8B-GGUF Q4_K_M](https://huggingface.co/Qwen/Qwen3-8B-GGUF) | Apache-2.0 model weights, approximately 5.03 GB download; selected as the first manageable baseline, not the final model and not a demonstrated substitute for frontier reasoning. Memory overhead/context and actual speed must be measured. Replace with better models or add providers after reproducible evaluation. |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | MIT-licensed optional reusable UI/knowledge retrieval/agent workspace for exploratory local evaluation; only if it improves the pilot. Its generic OpenAI-compatible provider can connect to llama.cpp, avoiding duplicate inference engines. Keep its naming/attribution and evaluate dependency/security, permission and document-indexing behavior. NextHuman's own evaluation contracts and rules remain independent; do not fork a UI prematurely or duplicate NextAI/NextKnowledge. |
| Docker Compose | Portable deployment contract for NextHuman; include local model backend and optional UI as separate containers, with stable internal names, health checks and profiles. Use pinned versions/digests and a model checksum after inventory and review. Docker Desktop is infrastructure, not assumed open-source. Compare compliant alternatives for production if needed. |

Alternatives: llama.cpp built-in Web UI/API alone (preferred minimal first test); AnythingLLM optional if structured retrieval adds measurable value; existing Ollama and NextAI interfaces remain candidates/compatible alternatives; compare larger/newer open or open-weight models and CPU/GPU resources rather than lock into Qwen. Specialized tuning or training only if a benchmark demonstrates a meaningful gap. Evaluate exact licenses, notices, source versions, dependency SBOM, maintenance, model provenance and compute costs before integration.

## Technology selection report — why these three components?

Clarification confirmed by the founder on 2026-12-01: **three distinct components, just one initial local model**. ChatGPT/Codex and Gemini are separate external AI resources; neither is a part of the local inference stack.

| Layer | What it does | Why selected | Long-term substitution |
|---|---|---|---|
| Qwen3-8B-GGUF (Q4_K_M) | The model weights: generates and evaluates text using the supplied context. | Apache-2.0 weights; manageable initial download and a practical local benchmark on the iMac. Its human-centered review competence must be measured rather than assumed. | Compare future open models or multiple model combinations via the same contract; replace weights without rewriting the product. |
| llama.cpp | Inference engine: loads GGUF weights and performs computation, serving results via a local API. | MIT license; lightweight, reproducible CPU baseline, container support, and native/API options. | Engines can be replaced behind NextAI's provider interface without altering NextHuman's policies or report schema. |
| AnythingLLM (optional) | User interface and knowledge retrieval: an operator can supply approved rules and evidence and inspect model responses. | MIT license; reusable local workspace and interoperable API provider configuration. | Use the built-in llama.cpp UI for the simplest pilot; replace or omit AnythingLLM if it provides no measurable benefit. Build a distinct product UI only when justified. |

NextHuman's durable value is its independent human-centered evaluation policy, evidence contracts, measurable criteria, deterministic checks, versioned reports and human escalation—not the particular model, engine or UI. Docker Compose packages the module consistently for workstation/server deployments. This separation prevents model and vendor lock-in, supports upgrades and rollback, and makes evaluation quality independently measurable. Each component's exact version, license, provenance and practical resource/quality performance must still pass the planned acceptance checks before release.

## Deployment and portability

One version-controlled Compose baseline, environment schema and standard installation/health/backup/restore procedure, from personal workstation to Linux server. Services use internal isolated network and loopback-only operator access at first; no public ports, privileged containers, host Docker socket mounts or unrestricted agent tools. Separate persistent model cache, configuration, authorized evidence/index data and logs; keep secrets outside Git; nonsecret environment template plus documented secret provisioning. Same API and image contract across environments, with CPU default and reviewed accelerator profiles; migrate via documented backup/restore and verify checksums and health. Host-specific resource limits, CPU architecture, accelerator drivers, secrets, endpoints, access control and model artifacts necessarily vary; aim for parameterized configuration, not a false claim of zero configuration. Docker Desktop on macOS does not pass through the iMac's AMD GPU to ordinary Linux containers. Start on CPU with limited context and measured performance; optional separately authorized native inference can be tested with CPU/GPU correctness comparisons (AMD Metal compatibility is uncertain), or move to a Linux GPU host with validated driver/runtime. Never assume the listed 16 GB VRAM is system RAM. A server GPU profile is conditional on compatibility and measured need.

NextHuman evaluates a structured request: exact task/artifact revision, author/producer, authorized purpose and affected people, expected outcome, approved policy and evidence IDs. It retrieves approved HCC policies and domain evidence only, runs deterministic checks and evidence-grounded local-model assessment; optional authorized independent cloud challenge receives only permitted data. Return revision-linked suitable/conditional/not suitable or defer/escalate recommendation, benefit/harm evidence, uncertainty, missing evidence, corrective owner, review/appeal path and model/policy versions. No model can grant itself permission or claim verified benefit; hard rights/security blockers and missing evidence cannot be overridden by a score. Use least privilege, read-only evidence for reviewers, protected logs, no secret prompts, retention/minimization, prompt-injection resistance, human ability to stop/correct. Multilingual English canonical/default, Turkish, German, Arabic including RTL where UI is localized.

## Proposed sequence and acceptance (no deployment authorized)

1. Inventory iMac architecture, RAM, free disk, OS and Docker; confirm authorized provider access and budget (desktop apps alone are not automation APIs). Select pinned images/model hashes and review license/security/provenance.
2. After separate authorization, run an isolated CPU-only Compose pilot on the iMac with synthetic cases, no production data/credentials. Measure cold start, peak RAM, tokens/s, response latency, power/host burden and report validity; optionally compare native GPU against CPU for correctness and speed. Select a useful context/resource cap.
3. Define versioned human-centered criteria from NH-A01/NHAI-A01 and HCC-R01, with representative affected people and independent reviewers; write structured evidence-linked report schema and deterministic gates. Evaluate local-model candidates using fixed revisions and predeclared thresholds against manual and rules-only baselines: planted critical harms and errors, absent evidence, contradictory claims, privacy, bias, multilingual accessibility, escaped/prompt-injected evidence. Require all agreed critical blockers to be detected or escalated; false positives, false negatives, uncertainty, latency and energy/cost measured. No unsupported verified-benefit claims or AI-only consequential approval.
4. Connect scoped NextDeveloper and NextAI interfaces through mock then approved distinct providers; validate rotation, independent revision-specific review, safe provider failure, authorized data egress and human escalation. Route work to each module's existing independent repository. This supplement does not authorize ND-01 implementation or reorder the core roadmap.
5. Reproduce the same Compose deployment on a separately authorized server with configuration profiles and verified persistent backup/restore, health checks, isolation, version upgrades and rollback. Changed policy/model/revision resets applicable verification; compare upgrades before promotion. Keep provider-neutral contracts and allow manual/no-model fallback rather than dependence on a vendor or local model.
6. Evaluate actual affected people's outcomes with NextResult, including burden, review time, accuracy, rights, benefit distribution and harms. Preserve distinction between expected, observed and verified benefit; independent audit and human review remain necessary.

## Evidence and limitations (checked 2026-12-01)

- [llama.cpp license and project](https://github.com/ggml-org/llama.cpp), [server/API](https://github.com/ggml-org/llama.cpp/tree/master/tools/server), [Docker images](https://github.com/ggml-org/llama.cpp/blob/master/docs/docker.md), [Intel macOS release artifacts](https://github.com/ggml-org/llama.cpp/releases).
- [Qwen official GGUF repository and license/model artifact](https://huggingface.co/Qwen/Qwen3-8B-GGUF/tree/main).
- [AnythingLLM license](https://github.com/Mintplex-Labs/anything-llm/blob/master/LICENSE), [Docker built-in model limitations](https://docs.anythingllm.com/installation-docker/built-in-llm), [generic provider](https://docs.anythingllm.com/setup/llm-configuration/cloud/openai-generic).
- [Docker GPU passthrough limits](https://docs.docker.com/desktop/features/gpu); [reported Intel/AMD Metal correctness problem](https://github.com/ggml-org/llama.cpp/issues/30702) is a risk to test, not a claim that this specific iMac fails.

No repository implementation, Docker installation, model download, benchmark, billable API call, production deployment or human-benefit outcome has been completed. The design is intentionally model- and deployment-portable for long-term evolution.


## Actionable work list (NH-P02)

See [implementation backlog](IMPLEMENTATION-BACKLOG.md) for 14 planned tasks, dependencies, owners, a synthetic evaluation proposal and three acceptance gates. This supplements NH-P01; no implementation is authorized.

## Factory-first sequencing clarification

The founder subsequently prioritized NextDeveloper: see [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.md). This NextHuman pilot follows its independently tested minimum factory (Gate FA), then the human-value modules integrate under independent review. Technology choices and NH-P02 acceptance remain unchanged.

## Shared runtime ownership clarification (2026-12-01)

NextAI, not NextHuman, owns the common local model/runtime (Qwen3-8B via llama.cpp) and external provider adapters. NextHuman remains a separate independently deployed Docker Compose evaluation service with its own policy/evidence/report data and credentials, using the scoped versioned NextAI API. Optional AnythingLLM remains a replaceable interface/retrieval tool, not an oversight authority. NH-P02-03 is divided across the NextAI runtime Compose and NextHuman evaluation Compose; its original security and reproducibility acceptance criteria apply to both. NH-P02-04 measures the shared CPU runtime; NH-specific quality gates are unchanged. Reuse previously qualified NextAI components rather than duplicate them. Gate FA retains priority, and independent review, distinct actors and evidence remain mandatory. See [NextAI](../NextAI/ANALYSIS.md) and [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.md). No implementation authorized.

## 2026-12-02 — confirmed cross-platform direction and reported hardware update

See [NLF-A04](../NextLife-Framework/DOCKER-FIRST-INFRASTRUCTURE.md): founder reports Intel i9-10910 (10c/20t), 128 GB RAM, AMD 5700 XT 16 GB VRAM, approximately 228 GB free SSD; OS and runtime compatibility, VM allocation and throughput still require measurement. CPU-only container baseline and optional native API acceleration remain; Qwen3-8B remains the first manageable model. Server hardware unknown. Factory-first remains unchanged. No benchmark or deployment performed.
