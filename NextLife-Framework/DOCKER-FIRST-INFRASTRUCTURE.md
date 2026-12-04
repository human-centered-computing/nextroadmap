# NextLife — Docker-first portable infrastructure and local AI

[English](DOCKER-FIRST-INFRASTRUCTURE.md) · [Türkçe](DOCKER-FIRST-INFRASTRUCTURE.tr.md)

- Analysis ID: NLF-A04; date: 2026-12-02.
- Direction confirmed by founder: deploy through Docker to make use across platforms easier. Docker-first, API-first, open-source-first; exception proposals for host-only acceleration and desktop tools require compatibility and security review.
- Status: architecture direction confirmed; component selection, implementation, benchmarking, independent review and production authorization pending. AI-assisted analysis; accountable HCC maintainer, independent reviewer to be assigned.
- Baseline: existing [module routing and local Docker evidence](MODULE-ROUTING.md), [NextAI](../NextAI/ANALYSIS.md), [project-driven factory](../NextDeveloper/PROJECT-DRIVEN-FACTORY.md), and [NH-P01](../NextHuman/LOCAL-AI-PILOT.md) preserved. The earlier factory-first priority and twelve-role review sequence remain intact.

## 1. Human need and scope

Reduce repeated installation work, environment-specific errors, migration effort and provider dependence for developers, operators, researchers and institutional users. Same service contracts and versioned deployment artifacts on macOS, Linux and Windows using Linux containers; support native amd64/arm64 images where validated. Portability is a goal, not a claim that any image, GPU or data directory runs unchanged everywhere. No installation, migration, expenditure, license change or production authorization follows from this plan.

## 2. Reported environment and placement

| Resource | iMac (founder-reported, not independently measured) | Institutional server |
|---|---|---|
| CPU | iMac20,2; Intel Core i9-10910, 10 cores/20 threads, 3.60 GHz; amd64 | Intel CPU reported; exact model, cores, instruction-set, architecture and virtualization constraints to verify |
| RAM | 128 GB system RAM | Unknown |
| GPU | AMD Radeon Pro 5700 XT, 16 GB dedicated VRAM, Metal 3 | Do not assume GPU; CPU baseline pending inventory |
| Storage | 1 TB NVMe, approximately 228 GB free (snapshot, not guaranteed) | Capacity, IOPS, quotas, backups unknown |
| OS | macOS 26.7.1 / 25G241 reported; confirm version and Docker support | OS/distribution, permissions, container runtime and network unverified |
| Role | Local development and authorized test environment, local AI inference | Central, continuously available services only after owner/capacity/access approval |

Docker Desktop uses a Linux VM on macOS; ordinary Linux containers cannot access the iMac's native Metal AMD GPU through Docker GPU passthrough. Start with CPU-only llama.cpp or Ollama. 128 GB physical RAM is not container-available RAM; assign and monitor VM resources. Optional native llama.cpp Metal acceleration is a replaceable API provider only after CPU-vs-GPU correctness, stability and latency checks; Intel AMD compatibility is uncertain. LM Studio is excluded for this Intel Mac (official requirements exclude Intel Macs); do not rely on it as an open-source component. Linux GPU profile requires validated hardware/drivers/runtime and actual need. Windows uses compatible Linux-container infrastructure; validate separately. Do not assume the iMac is a 24/7 shared inference server.

Proposed initial total local model/development disk allowance 50–70 GB only if free capacity permits, including image layers/cache, model weights, volumes and backups; retain headroom, monitor disk and do not download all candidates. Initial 4–8K context with bounded concurrency; tune CPU thread count, VM RAM and context from benchmarks. No tokens/s, model quality, or GPU success guaranteed.

## 3. Candidate component and model register

Candidates below are evaluated against existing product/Core first; choose one per overlapping function where possible. Links are upstream references, not pinned dependency approvals. Exact edition/version, image manifest, source/license notices, transitive dependencies, SBOM, update/security status and model checksum must be recorded by NextOpenSource before adoption.

| Function | Candidate | Placement / proposed service port (internal unless explicitly bound) |
|---|---|---|
| Model runtime | [llama.cpp](https://github.com/ggml-org/llama.cpp), [Ollama](https://github.com/ollama/ollama) — select one CPU baseline; alternate optional | both; 8080 / 11434 |
| Provider abstraction | NextAI's existing provider contract / [Spring AI](https://github.com/spring-projects/spring-ai); optional [LiteLLM](https://github.com/BerriAI/litellm) adapter/proxy only if useful | both; optional proxy 4000 |
| Exploratory chat UI | [LibreChat](https://github.com/LibreChat-AI/LibreChat) or [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm), or built-in runtime UI; not replacement for NextAI UX | selective local/server; LibreChat 3080 |
| Existing Core UI | [Open WebUI](https://github.com/open-webui/open-webui) (branding restrictions for later versions; existing Core exact license and permission first) | optional only; no unapproved rebranding |
| Python/data science | [JupyterLab](https://github.com/jupyterlab/jupyterlab), pandas, Matplotlib; isolated per-task code execution | both; 8888 restricted |
| Document parsing | [Docling](https://github.com/docling-project/docling), optional [MarkItDown](https://github.com/microsoft/markitdown) | both; worker, no public port |
| Retrieval | [Qdrant](https://github.com/qdrant/qdrant) or [pgvector](https://github.com/pgvector/pgvector); choose based on existing ownership; optional [RAGFlow](https://github.com/infiniflow/ragflow) later | server or isolated dev; 6333 / 5432 |
| Workflow / agents | existing NextDeveloper orchestration; optional [LangGraph](https://github.com/langchain-ai/langgraph), [Flowable](https://github.com/flowable/flowable-engine), [Node-RED](https://github.com/node-red/node-red) by actual domain need | isolated worker/server |
| Code / CI | existing GitHub + NextCode first; [Forgejo](https://forgejo.org/) or [Gitea](https://about.gitea.com/) optional self-hosted, [Jenkins](https://www.jenkins.io/) optional | both/server; example host Git UI 3001 mapped to service port 3000 only if required |
| Developer workstation | [VSCodium](https://vscodium.com/), [Cline](https://github.com/cline/cline), [Aider](https://github.com/Aider-AI/aider), optional [OpenHands](https://github.com/All-Hands-AI/OpenHands); evaluate Continue maintenance and compatibility before reuse | IDE/native UI exception; CLI/agent in isolated containers when practical |
| Identity / authorization | existing NextID/Keycloak and NextRole; optional [OpenFGA](https://github.com/openfga/openfga) after evaluation | both; example Keycloak host 8081 only in dev |
| Data / messaging | [PostgreSQL](https://www.postgresql.org/), [Valkey](https://github.com/valkey-io/valkey), [RabbitMQ](https://github.com/rabbitmq/rabbitmq) as needed | internal; 5432/6379/5672 |
| Storage / search | existing NextStorage implementation first; evaluate MinIO edition/license/maintenance and Garage or SeaweedFS; [OpenSearch](https://opensearch.org/) optional | server; preserve data ownership |
| Monitoring / security | [Prometheus](https://github.com/prometheus/prometheus), [Grafana OSS](https://github.com/grafana/grafana), [OpenTelemetry](https://opentelemetry.io/), [Trivy](https://github.com/aquasecurity/trivy) | both/server; 9090/3000 internal; Grafana host 3002 if needed |
| Speech / evaluation | [whisper.cpp](https://github.com/ggml-org/whisper.cpp), [Ragas](https://github.com/explodinggradients/ragas) optional | later scoped workers |

No new public port by default. Existing NextLife canonical module routing and identity endpoints remain authoritative. Docker Desktop terms are separate from the open-source Docker Engine/Compose; review institutional use terms or evaluate compatible host alternatives. Software may be open-core or have restricted features; downloadable model weights are not necessarily fully open-source AI.

| Model candidate | Task | Approximate Q4 weights (not peak RAM/VRAM) | Context capability / placement |
|---|---|---:|---|
| [Qwen3-8B GGUF](https://huggingface.co/Qwen/Qwen3-8B-GGUF) | general / NH-P01 oversight benchmark | 5–7 GB | existing initial baseline; CPU, bounded context |
| [Qwen2.5-Coder-7B](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | coding, SQL, data | 5–6 GB | up to 128K with appropriate configuration; start 4–8K; iMac/server if capable |
| [Qwen2.5-Coder-1.5B](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B) | completion | 1–2 GB | prefer permissive-weight candidate; FIM-compatible model/config when needed |
| [Qwen2.5-Coder-14B](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct) | harder coding | 9–11 GB | up to 128K with appropriate configuration; later CPU/validated GPU benchmark |
| [DeepSeek-R1-Distill-Qwen-14B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B) | reasoning / architecture challenge | 9–11 GB | inspect exact model/runtime context and license; later benchmark |
| [Qwen2.5-Coder-3B](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct) | lightweight coding | 2–3 GB | Qwen Research License; do not select for institutional deployment without specific license review |
| [bge-m3](https://huggingface.co/BAAI/bge-m3) | Turkish/English multilingual embeddings | format-dependent; budget measured separately | up to 8192 tokens per input; 1024-dimensional embedding; server or local pilot |
| BGE reranker | optional retrieval quality | model dependent | later, measure quality/latency |

Model RAM includes weights, KV cache, scratch buffers and runtime; long context and parallel requests may exceed VRAM or VM resource limits. For Qwen 7B/14B long context may require YaRN and distinct validation; model-advertised max is not a recommended runtime setting. Use one base model first (preserve Qwen3 8B NH-P01); add coding 7B/1.5B and bge-m3 only when the relevant factory/RAG pilot needs them. No universal model ranking or performance promise.

## 4. Deployment contract and responsibilities

- Versioned product Dockerfiles and Compose service definitions, reusable deployment baseline referencing independent products; institution and environment overlays in private NextConfig. No giant mandatory single stack. One API contract, independent module data ownership, no second orchestration or identity authority. Linux/amd64 first; validate linux/arm64 manifests and architecture-dependent dependencies before claiming multi-platform support.
- Proposed profiles: core (required common services may be unprofiled), ai (gateway), cpu (one inference backend), gpu (validated accelerator override), rag (document/embedding/retrieval), developer (isolated factory runners), monitoring. Example future command: `docker compose --profile ai --profile cpu up -d`; profile dependencies must be checked; CPU/GPU providers must not unintentionally start together. Not a runnable Compose file yet.
- Product code owns images, migrations and service health; NextArchitecture defines stable API/event boundaries; NextOpenSource reviews reuse/licenses; NextDevOps builds, validates and produces approved release/rollback evidence; NextConfig owns desired tenant/environment settings and secret references; NextAI owns authorized provider routing; NextDeveloper owns scoped agent/workflow execution; NextHuman retains independent evaluation and NextCouncil/NextApproval human gates. NextSecurity/NextAudit independently verify; NextLog/NextMonitor monitor; NextResult measures outcomes.
- Pin tested image versions/digests, model revisions/checksums and dependencies; explicit upgrade and rollback plan, build provenance/SBOM; no unbounded latest tags. Publish only after approved release. Compose healthchecks/readiness, bounded restart/retry, dependency readiness, resource quotas and fail-visible service states. Separate networks and named volumes; document migrations/backup/restore (never assume volume copy is a consistent database backup).
- Local development, test, institution production isolated; private networks, loopback-only host access by default, authenticated/TLS ingress and canonical module URLs; protected service identities and tenant checks. Model API, Jupyter and databases not exposed directly. No privileged agents, host Docker socket mounts or uncontrolled tools/egress; sandbox generated code, restrict network, resource/time and file access. Secrets outside Git/image/log, sensitive data not in prompts or telemetry without authorized policy. Signed/verified releases and independent approval stay in existing gates.
- Optional native host inference or remote GPU uses an authenticated, restricted, configurable endpoint (host networking is environment-specific). Never hard-code local host addresses or grant broad network access. Same provider contract, explicit safe fallback; no automatic private-to-cloud transfer. Desktop editors/IDE extensions are client tools, not required runtime services.

## 5. Proposed sequence and acceptance

1. Inventory both hosts and existing Compose/service revisions, actual disk and resources, licensed editions and architecture manifests. Record exact baseline and owner; no production changes.
2. After separate authorization, minimal CPU inference in isolated local Compose with one model; compare representative Turkish/English quality, schema validity, correctness, cold-start latency, throughput, peak RAM, CPU, disk and impact on other work; test optional native Metal only against CPU baseline. Verify unavailable-provider handling, cancellation, permissions and no unauthorized external transfer.
3. Under existing factory-first sequence, validate NextDeveloper's actual target checkout, isolated test, reviewed exact container artifact and NextLife integration; connect through NextAI only as authorized; add coding/autocomplete models and RAG/analytics after a demonstrated need and next approval. Integrate independent NextHuman pilot in its existing order, not as a new factory stage.
4. Reproduce selected stack on authorized Linux server using same image digests and reviewed overlays; validate clean boot, health, data migrations, backup/restore, restart and rollback. Run compatible arm64 and Windows Linux-container smoke tests when hosts available, or label them unverified. Check no hard-coded host paths, port collisions, secret leakage, cross-tenant or unrestricted code tools.
5. Compare installation/recovery time, manual steps, errors, model throughput/cost, user review burden, accessibility and affected people's outcomes against measured baseline. Proposed success: same service/API acceptance suite on iMac and server, successful restore/rollback and zero unresolved critical privacy/security/license violations. Agree quantitative latency/resource/benefit targets with owner before pilot; do not equate portability or generated output with verified human benefit.

References checked for key constraints: [Docker GPU passthrough](https://docs.docker.com/desktop/features/gpu/), [multi-platform builds](https://docs.docker.com/build/building/multi-platform/), [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/), [LM Studio requirements](https://lmstudio.ai/docs/app/system-requirements), [Ollama macOS](https://docs.ollama.com/macos), [Intel AMD Metal risk](https://github.com/ggml-org/llama.cpp/issues/30702), [Open WebUI license](https://docs.openwebui.com/license/). Upstream component links above are research starting points; exact versions and licensing decisions remain pending. No installation, benchmark, source implementation, independent acceptance or production deployment performed.
