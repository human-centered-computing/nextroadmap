# Yerel Altı Depo Pilot Devamı ve Doğrulama Kanıtı (2026-12-01)

[English](LOCAL-PILOT-VERIFICATION-2026-12-01.md) · [Türkçe](LOCAL-PILOT-VERIFICATION-2026-12-01.tr.md)

- **Tarih:** 2026-12-01
- **Kapsam:** `nextdeveloper`, `nexthuman`, `nextcontribution`, `nextai`, `nextconfig` ve `nextroadmap` depolarında yerel özellik dalları üzerinde devam eden geliştirme ve uçtan uca yerel Docker doğrulaması. `origin/main` üzerine gönderim, üretim dağıtımı, ücretli API çağrısı veya onaysız model indirmesi yapılmamıştır.
- **Durum:** Sentetik verilerle yerelde doğrulanmıştır; bağımsız insan incelemesi ve birleştirme kararı beklemektedir.

## 1. Yerel Donanım Envanteri (`NH-P02-01`)

- **Mimari / İşletim sistemi:** `x86_64`, macOS `26.7.1`
- **İşlemci:** `Intel(R) Core(TM) i9-10910 CPU @ 3.60GHz` (20 mantıksal çekirdek)
- **Sistem RAM:** `128 GiB` (GPU VRAM'den ayrıdır)
- **Boş disk alanı:** `~237 GiB`
- **Araç zinciri:** Apache Maven `3.9.16`, sabitlenmiş Docker imajları (`maven:3.9.9-eclipse-temurin-21-noble`, `eclipse-temurin:21-jre-noble`, `postgres:17-alpine`), Python `3.10.16`
- **Yerel LLM durumu:** Konak makinede `ollama`/`llama-server` kurulu değil; `nexthuman/compose.yaml` içinde opsiyonel `llama-cpp` CPU profili (`--profile local-llm`) hazırlanmış ancak ayrı model sağlama/indirme onayına kadar kapalı bırakılmıştır.

## 2. Doğrulanan Yerel Dallar ve Güvenlik Taramaları

Beş uygulama/yapılandırma deposunun tamamı `repository_guard.py` taramasından `findings: []` (`status: passed`) sonucuyla geçmiştir:

- `nextdeveloper` (`feat/phase-a-java-factory-pilot` @ `c20116b`): `NextHuman`, `NextContribution` ve `NextAI` (`nextai-gateway`) için güvenli kapanan canlı adaptörler eklendi (`16/16` Maven testi, `9/9` guard testi, saf JDK 21 çekirdek derlemesi geçti).
- `nexthuman` (`feat/nh-p02-local-oversight-pilot` @ `b1fc2b1`): NH-P02 gözetim rubriği (`nh-rubric-2026-12-01-v1`), 7 geçersiz kılınamaz kritik engel (`HB-01`–`HB-07`), opsiyonel yerel LLM adaptörü ve 24 senaryolu sentetik kıyaslama uygulandı (`4/4` Maven testi + canlı Docker kıyaslamasında `8/8` kritik tespit / `0` yanlış negatif / `8/8` belirsiz yükseltme / `8/8` uygun eşleşme).
- `nextcontribution` (`feat/nct-a01-attribution-pilot` @ `23dfb94`): NCT-A01 puanlama öncesi görünürlük kayıt servisi (PostgreSQL 17 + Flyway, 3 ayrı profil, yükleyici/katkıcı ayrımı, tekrar bastırma, öz-inceleme ve AI-inceleme `403` engeli, itiraz geçmişi) uygulandı ve 4 zorunlu senaryo hem Maven'da hem canlı PostgreSQL'de doğrulandı.
- `nextai` (`feat/shared-assist-contract` @ `a4574ec`): Paylaşımlı `/api/nextai/providers` ve `/api/nextai/assist` uç noktaları insan incelemesi ve güvenli kapanma korunarak eklendi (`4/4` Maven testi + canlı Docker sağlıklı).
- `nextconfig` (`feat/harran-factory-oversight-pilot` @ `4761066`): `NextDeveloper` güncel `main` ile port çakışması olmadan uzlaştırıldı (`NextVoice` `8196/8197` korunurken `NextDeveloper` `8206/8207`, `NextHuman` `8209`, `NextContribution` `8211`), `nextlife.conf` ve `module-catalog.json` güncellendi.

## 3. Canlı Yerel Harran Yığını Doğrulaması

- `https://nextlife.harran.edu.tr/api/modules` 14 sağlıklı modülü (`nextdeveloper`, `nexthuman`, `nextcontribution`, `nextai`, `nextvoice` dahil) keşfetti.
- `https://nextlife.harran.edu.tr/nextdeveloper` -> `301 /nextdeveloper/`, arayüz ve `runtime-config.json` doğrulandı.
- `https://nextlife.harran.edu.tr/nextdeveloper/api/v1/integrations/status` üzerinden canlı konteynerler arası bağlantı doğrulandı (`NextHuman: AVAILABLE`, `humanCenterednessVerified: false`, `NextContribution: LIVE_NEXTCONTRIBUTION_SERVICE`, `NextAI: SHARED_ASSIST_GATEWAY_FAIL_CLOSED`, `NextID OIDC: enabled`).
- Kimlik doğrulamasız `/nextdeveloper/api/v1/tasks` ve `/nextdeveloper/api/v1/roles` çağrıları `401` ile reddedildi.
- Mevcut `https://nextlife.harran.edu.tr/home` ve `https://nextlife.harran.edu.tr/nextvoice` yolları HTTP `200` vermeye devam etti.

## 4. Yerel `llama.cpp` + `Qwen3-8B-GGUF` CPU Kıyaslaması ve Canlı Bağlantı (`NH-P02-02` / `NH-P02-04`)

- **Sabitlenmiş çıkarım imajı (MIT):** `ghcr.io/ggml-org/llama.cpp@sha256:11db9939fa0e13f9710791550f6f1b9601ebb9a4c70d63b6aae828d69bb82e6f`
- **Doğrulanmış model ağırlığı (Apache-2.0, Git dışı `.runtime/models/`):**
  - Dosya: `Qwen3-8B-Q4_K_M.gguf` (`5,027,783,488` bayt)
  - SHA-256: `d98cdcbd03e17ce47681435b5150e34c1417f50b5c0019dd560e4882c5745785`
- **Sertleştirilmiş konteyner:** Yalnız CPU (`--threads 10`, `--ctx-size 4096`), `read_only`, `cap_drop: ALL`, `/models:ro`, `12g` bellek sınırı, yalnızca loopback `127.0.0.1:8210` ve iç ağ `hcc-llama-cpp:8080`.
- **Ölçülen iMac (`i9-10910`, 128 GiB RAM) CPU sonuçları:**
  - Tepe RAM kullanımı: `8.567 GiB / 12 GiB`
  - Doğrudan `/v1/chat/completions` (65 Türkçe token): `12.93 sn` duvar gecikmesi, **`5.04 token/sn`** üretim (ilk önbelleksiz çağrı `15.88 sn`)
- **Canlı `NextHuman` (`DETERMINISTIC_PLUS_LOCAL_LLM_ASSIST`):** Temiz vakada `SUITABLE` + canlı `Qwen3-8B` risk/soru yorumu üretti (`humanApprovalGranted: false`); prompt-injection vakasında `HB-05` -> `NOT_SUITABLE` kuralı model tarafından aşılamadı.
- **Canlı tarayıcı uçtan uca akışı (`muratdelen` NextID PKCE):** `nextdeveloper-web` ve 64 KB başlık sınırı düzeltmesi sonrası `task-d7dca0dc-9045-443c-ae3f-9f1b9b50fc8d` görevi 2 turlu izole Git öz-düzeltmesini (`ec67f40b4f433f9843859874ace5a452b4bb7633`, `ALL FEATURE ACCEPTANCE CHECKS PASSED`, `findings: []`) tamamlayıp `INDEPENDENT_REVIEW` -> `HUMAN_APPROVED` aşamasına geçti ve her iki revizyonu canlı `NextContribution` PostgreSQL'e yazdı.
- **Güncel yerel commit'ler (`repository_guard.py`: 0 bulgu):** `nextdeveloper` `78e5da9`, `nexthuman` `9e8bf94`, `nextconfig` `c22ba51`.

## 5. Sınırlamalar

- Tüm değişiklikler yerel dallardadır; bağımsız insan incelemesi olmadan `main` dalına birleştirilmemiştir.
- `NextAI` güvenli kapalı kiptedir (`NEXTAI_PROVIDER_APPROVED=false`); yerel `Qwen3-8B` yalnızca yerel pilot testi için `NextHuman` ve `NextDeveloper` (`local-llm`) üzerine bağlanmıştır. Sentetik test sonuçları gerçek kullanıcı faydasının kanıtı değildir (`NextResult` gereklidir).


## 6. Host CLI Bridge Doğrulaması (`codex-cli` ve `gemini-cli`, 2026-12-02)

- **Commit'ler**:
  - `nextdeveloper` (`feat/phase-a-java-factory-pilot`): `a8c7454f002007884f2003871358a5e7b99b5bac` (`repository_guard.py` geçti, `0` bulgu; `18/18` Maven testi, `4/4` `test_cli_bridge.py`, `9/9` `test_repository_guard.py`).
  - `nextconfig` (`feat/harran-factory-oversight-pilot`): `7409c5d9d2d8d59d118076f005a0f1360f89bc87` (`repository_guard.py` geçti, `0` bulgu).
- **Mimari**: Yalnızca loopback (`127.0.0.1:8215`) üzerinde çalışan Python Host CLI Bridge (`nextdeveloper/scripts/cli_bridge.py`), sertleştirilmiş `hcc-nextdeveloper-api-1` konteynerinden `http://host.docker.internal:8215` üzerinden sabit-zamanlı Bearer token (`NEXTDEVELOPER_CLI_BRIDGE_TOKEN`, Git dışı `harran.edu.tr/.runtime/secrets.env`) ile çağrılır; host CLI kimlik bilgileri konteynere kopyalanmaz.
- **Canlı Tarayıcı Doğrulaması (`https://nextlife.harran.edu.tr/nextdeveloper/`)**:
  - `GET /api/v1/integrations/status`: `cliBridge.status=UP`, `codex-cli` (`0.172.0`, `authenticated=true`, ChatGPT aboneliği), `gemini-cli` (`0.71.1`, `authenticated=false`, kullanıcının Terminal'de tek seferlik `gemini` girişi bekleniyor), `aiProviders.mode=HOST_CLI_BRIDGE_AND_LOCAL_LLM_CONFIGURED`.
  - Güvenli kapalı (fail-closed) test (`task-8e90542b-4ae0-4770-a127-b780d893b492`): Oturumsuz `gemini-cli` çağrısı HTTP `422` (`CAPABILITY_UNSUPPORTED` / köprü HTTP `503`) ile temiz reddedildi; görev `SCOPED` durumunda korundu.
  - Canlı abonelik testi (`task-8e90542b-4ae0-4770-a127-b780d893b492`, `run-5eee1c18-2b1`): Üretici `codex-cli` + Bağımsız İnceleyici `local-llm` (`Qwen3-8B-Q4_K_M.gguf`) `1/2` turda (`HTTP 200`) tamamlandı, izole Git commit `c9509d3fcca179d73cde8cf4cd296d689fc6ce6e` üretildi, `AUTOMATED_TESTS` ve `SECURITY_CHECK` (`0` bulgu) geçti ve zorunlu insan onayı için `INDEPENDENT_REVIEW` aşamasında durdu.
  - Bilinen Faz A sınırı: `IsolatedGitWorkspaceWorker` şu an sağlayıcı çıktısını sentetik tek-betik şablona (`README.md` + `src/status.sh` + `tests/run_tests.sh`) gömmektedir ve host CLI boş salt-okunur geçici dizinde çalışır; gerçek hedef depolarda çok-dosyalı kod ve test üretimi bir sonraki fazın konusudur.


## 7. Faz B Canlı Çok-Dosyalı Yazılım Üretimi ve ZIP İndirme Doğrulaması (2026-12-02)

- **Commit'ler**:
  - `nextdeveloper` (`main`, PR #10 / `v0.1.0-rc.1`): `a281b9b7559df2392fda468ee2cf25a0f0219b81` (`34/34` Maven testi, `5/5` `test_cli_bridge.py`, `9/9` `test_repository_guard.py`, `repository_guard.py` `0` bulgu).
  - `nextdeveloper` (`fix/codex-cli-bridge-reasoning-effort`, yerel köprü iyileştirmesi): `0bb36fb8b1f23022dd6a3c6ae5380765cb1da699` (`model_reasoning_effort="low"`, araç yoklaması kapalı, kompakt 3–5 dosya sınırı, artırılmış zaman aşımı tavanı; `5/5` `test_cli_bridge.py`, `repository_guard.py` `0` bulgu).
  - `nextconfig` (`feat/harran-factory-oversight-pilot`): `2e59d450954a64a96a938603e5942d895ba8893d` (`nextdeveloper` `a281b9b` sürümüne sabitlendi, `repository_guard.py` `0` bulgu; `NextDeveloper` Flyway `V3` ve `/usr/bin/python3` ile yeniden derlendi).
- **Canlı Çok-Dosyalı Üretim (`task-c9f7bf5a-45cc-411d-bed5-c063008e7e06`, `run-7c37dad1-0e4`, `codex-cli`)**:
  - 4 dosyalı saf Python 3 yazılımı üretildi (`README.md`, `src/scheduler.py`, `src/cli.py`, `tests/test_scheduler.py`) ve `nd/task-c9f7bf5a-45cc-411d-bed5-c063008e7e06-run-7c37` dalında `d2223c5fe1adf1f2e141270fa1f57f22ee8d0461` commit'ine kaydedildi.
  - Kesin-commit güvenlik taraması: `SECURITY_CHECK: PASSED` (`0` bulgu).
  - Kimlik doğrulamalı ZIP indirme (`GET /api/v1/tasks/task-c9f7bf5a-45cc-411d-bed5-c063008e7e06/runs/run-7c37dad1-0e4/bundle.zip`): **HTTP 200**, `5.9 kB`.
  - Üretilen dosyaların kimlik-bilgisiz izole geçici dizinde doğrulanması: `python3 -m unittest discover -s tests -v` -> **`Ran 14 tests in 0.754s — OK`**.
  - **Doğrulanan güvenlik sınırı (fail-closed)**: `hcc-nextdeveloper-api-1` içinde `ND_EXECUTE_GENERATED_TESTS` varsayılan olarak `false` olduğundan, API konteyneri AI tarafından üretilen test kodunu kendi ortamında çalıştırmayı reddetti ve 2 sınırlı tur sonunda güvenli biçimde `BLOCKED` durumuna yükseltti. Hat içi otomatik test çalıştırma için sıradaki doğru güvenlik adımı kimlik-bilgisiz, ağsız (`network_mode: none`) izole test koşucu (runner) konteyneridir.


## 8. Kimlik-Bilgisiz Ağsız Test Runner ve Tek Tuşla Uçtan Uca Canlı Yazılım Üretimi (2026-12-02)

- **Commit'ler**:
  - `nextdeveloper` (`fix/codex-cli-bridge-reasoning-effort`): `5f56b6deb7f9103176964ead85d107d4a289df4d` (kimlik-bilgisiz `runner/test_runner.py` + sabitlenmiş `runner/Dockerfile`, `RemoteTestRunnerClient.java`, arayüzde akıllı canlı sağlayıcı varsayılanları, ilerleme göstergesi, üretilen dosya etiketleri ve `300 sn` zaman aşımı; `34/34` Maven, `4/4` `test_runner_service.py`, `5/5` `test_cli_bridge.py`, `9/9` `test_repository_guard.py`, `repository_guard.py`: `0` bulgu).
  - `nextconfig` (`feat/harran-factory-oversight-pilot`): `afc47d10782be63b2b9c3635fe99012f4a551ff9` (`internal: true` `runner_net` üzerinde `read_only`, `cap_drop: ALL`, `no-new-privileges`, `pids_limit: 64`, `mem_limit: 256m`, sıfır gizli bilgiyle sertleştirilmiş `test-runner` konteyneri ve `/nextdeveloper/` gateway `300 sn` zaman aşımı; `repository_guard.py`: `0` bulgu).
- **Test Runner İzolasyon Kanıtı (`hcc-nextdeveloper-test-runner-1`)**:
  - `db:5432` (`gaierror`), `host.docker.internal:8215` (`gaierror`) ve dış internet `1.1.1.1:443` (`OSError`) erişimleri kapalı; çocuk test süreçleri yalnızca temizlenmiş asgari ortam değişkenleri alır.
  - `GET /api/v1/integrations/status`: `isolatedTestRunner.status=UP`, `credentialFree=true`.
- **Tam Uçtan Uca Canlı Üretim (`https://nextlife.harran.edu.tr/nextdeveloper/`)**:
  - Görev: `task-14179130-9db6-4156-9465-238c8c8af874` (*Harran Campus Study Room Scheduler v2*, `INTERNAL`).
  - Akıllı varsayılanlar Üretici=`codex-cli`, Bağımsız İnceleyici=`local-llm`, Azami Tur=`2` olarak otomatik seçildi.
  - Tek tıkla `▶ Fabrikayı Çalıştır` `1/2` turda tamamlandı (`HTTP 200`, `run-9a234aca-3b6`, commit `f7522a06c8079ee46179ed3718b3920d07b48059`, dal `nd/task-14179130-9db6-4156-9465-238c8c8af874-run-9a23`):
    - Üretilen dosyalar: `README.md`, `src/scheduler.py`, `tests/test_scheduler.py`
    - `AUTOMATED_TESTS: PASSED` (`hcc-nextdeveloper-test-runner-1` içinde): `$ python3 -m unittest discover -s tests -v` -> **`Ran 11 tests in 2.727s — OK`**
    - `SECURITY_CHECK: PASSED`: kesin commit `f7522a06c8079ee46179ed3718b3920d07b48059` üzerinde `0` bulgu
    - `[local-llm/Qwen3-8B-Q4_K_M.gguf]` bağımsız teknik incelemesi kaydedildi
    - Görev otomatik onaylanmadan **`INDEPENDENT_REVIEW`** (`READY_FOR_HUMAN_APPROVAL`) aşamasında durdu
    - `Proje ZIP dosyasını indir` (`bundle.zip`): **HTTP 200** (`application/zip`, `5.972` bayt).


## 9. 12 Kanonik Rol İçin Yönetişimli GitHub Çalışma Alanı Entegrasyonu (2026-12-02)

- **Commit'ler**:
  - `nextdeveloper` (`fix/codex-cli-bridge-reasoning-effort`): `e40bf668b7da7a3a5b310d0b0718b34fc2952ada` (`scripts/github_bridge.py`, `scripts/cli_bridge.py`, `GitHubWorkspaceClient.java`, `IntegrationController.java`, `FactoryController.java`, `FactoryPipelineOrchestrator.java`, `ui/public/index.html`, `ui/public/app.js`; `34/34` Maven, `4/4` `test_github_bridge.py`, `5/5` `test_cli_bridge.py`, `4/4` `test_runner_service.py`, `9/9` `test_repository_guard.py`, `repository_guard.py`: `0` bulgu).
  - `nextconfig` (`feat/harran-factory-oversight-pilot`): `be7758613d4c58053c513a203feaa77fc1e8ab22` (`repository_guard.py`: `0` bulgu).
- **Güvenlik ve Yönetişim Sınırları**:
  - SSH anahtarları ve isteğe bağlı `gh` CLI oturumu yalnızca host üzerindeki loopback Bearer token köprüsünde (`127.0.0.1:8215`) kalır; Docker konteynerine asla kopyalanmaz.
  - Yalnızca `human-centered-computing/*` organizasyon depoları izinli.
  - GitHub yayınlama (`POST /api/v1/tasks/{taskId}/publish-github`) yalnızca insan operatörlere açıktır, `HUMAN_APPROVED` (veya `DELIVERED`) durumunu zorunlu kılar, yalnızca `nd/...` feature dallarına izin verir (`main`/`master` yasaklı), push öncesi kesin-commit `repository_guard.py` taramasından geçirir ve asla otomatik merge yapmaz.
- **Canlı Tarayıcı Doğrulaması (`https://nextlife.harran.edu.tr/nextdeveloper/`)**:
  - Sekme 2 (`12 Rol ve Çalışma Alanları`) ve `GET /api/v1/github/workspaces`: **`12/12` kanonik rol `CONNECTED`** (canlı `HEAD` SHA'larıyla birlikte `nextdeveloper`, `nextroadmap`, `nexthumancenteredtransformationarchitect`, `nextarchitecture`, `nextdesign`, `nextcode`, `nextopensource`, `nextsecurity`, `nextaudit`, `nextdevops`, `nextapproval`).
  - Sekme 3 (`AI Sağlayıcılar ve Sözleşmeler`): **`GitHub 12-Workspace Bridge (SSH / gh)`** kartı **`UP`** (`roles: 12/12`).
  - Sekme 1 (`Fabrika ve Görevler`): `Görev Hedefi Yap` rol ve depoyu otomatik doldurdu; `human-centered-computing/nextcode` için açılan görev (`task-465a2d2f-6ea4-404f-96bd-81fb2e62c24e`) canlı GitHub `HEAD` SHA'sı `fcb8858f9db40f6c4f3b03773132ee4843ed7ed9` ile otomatik eşlendi; `🐙 GitHub Dal & PR Gönder (nd/...)` butonunun `HUMAN_APPROVED` öncesinde kapalı olduğu doğrulandı.

## 10. NextProject Proje Seçimi, 12 Kanonik Rol Sıralı Akışı ve Yerel Docker/NextLife Doğrulaması (2026-12-02)

- **Commit'ler**:
  - `nextdeveloper` (`fix/codex-cli-bridge-reasoning-effort`): `bfb351d2c645d696808964050c0330160d021b5d` (`NextProjectClient.java`, `DockerVerificationClient.java`, `TwelveRoleOrchestrationService.java`, `RoleStageJdbcRepository.java`, `V4__role_pipeline_stages.sql`, `scripts/docker_verifier.py`, `scripts/cli_bridge.py`, `ui/public/index.html`, `ui/public/app.js`; `34/34` Maven, `5/5` `test_cli_bridge.py`, `4/4` `test_github_bridge.py`, `2/2` `test_docker_verifier.py`, `4/4` `test_runner_service.py`, `9/9` `test_repository_guard.py`, `repository_guard.py`: `0` bulgu).
  - `nextconfig` (`feat/harran-factory-oversight-pilot`): `17058f350a63cb81f3aeab57dac06e7f33e230c8` (`NEXTPROJECT_API_URL` bağlantısı, `nextdeveloper @ bfb351d` kilidi ve `nextdeveloper-web` Keycloak OIDC istemcisine `harran-institution-scope`, `nextproject-api-audience`, `nextresult-api-audience`, `nextai-api-audience` protokol eşleyicilerinin `institution-init` ile canlı uygulanması; `repository_guard.py`: `0` bulgu).
- **Canlı NextProject Entegrasyonu (`https://nextlife.harran.edu.tr/nextdeveloper/`)**:
  - Kimlik doğrulamalı NextID OIDC belirteci `NextProject` API'sine iletildi (`GET /api/v1/nextproject/projects` -> **HTTP 200**).
  - `#nextproject-select` (`NextProject Kaynağı`) canlı **`NextCode [DRAFT]`** projesini (`projectId = f2ba9c62-5236-48e4-b7ff-c92a3499f500`) listeledi ve seçildiğinde `projectId`, `title`, `naturalLanguageNeed`, `purpose`, `benefitHypothesis` ve hedef depo (`human-centered-computing/nextcode`) alanlarını otomatik doldurdu.
- **Canlı 12 Rol Sıralı Akışı ve Yerel Sıkılaştırılmış Docker/NextLife Doğrulaması (`task-41395053-3a7d-49c0-86db-a5bf0eaad87d`, `run-eac07984-fb5`)**:
  - `POST /api/v1/tasks/task-41395053-3a7d-49c0-86db-a5bf0eaad87d/run-12-role-pipeline` (**HTTP 200**; harici ChatGPT Codex CLI kullanım limiti penceresinde olduğu için Üretici=`mock-codex`, Bağımsız İnceleyici=`local-llm/Qwen3-8B-Q4_K_M.gguf`, Azami Tur=`2`) ile çalıştırıldı.
  - 12 kanonik rolün tamamı `factory_role_stages` tablosuna `<projectId>/` klasör yapısıyla kaydedildi:
    - Aşama 1–6 (`COMPLETED`): `ORCHESTRATOR` (`nextdeveloper`), `ANALYST` (`nextroadmap` -> `f2ba9c62-5236-48e4-b7ff-c92a3499f500/ANALYSIS.md`), `HCTA` (`nexthumancenteredtransformationarchitect`), `ARCHITECT` (`nextarchitecture`), `UX_UI_DESIGNER` (`nextdesign`), `OPEN_SOURCE_SPECIALIST` (`nextopensource`).
    - Aşama 7 (`COMPLETED`): `DEVELOPER` (`human-centered-computing/nextcode`, izole dal `nd/task-41395053-3a7d-49c0-86db-a5bf0eaad87d-run-eac0`, commit `a3dfb777f57baa2b6189cf581a939892c7e8bb83`).
    - Aşama 8–10 (`COMPLETED`): `TEST_SPECIALIST` (kimlik bilgisiz `hcc-nextdeveloper-test-runner-1`, `PASSED`), `SECURITY_SPECIALIST` (`repository-guard`, `0` bulgu), `AUDITOR` (`local-llm/Qwen3-8B-Q4_K_M.gguf`).
    - Aşama 11 (`COMPLETED`): `DEVOPS` (`nextdevops`, `docker-verifier`) geçici sıkılaştırılmış konteyner (`python:3.12-slim@sha256:4a68d3169...`, `read-only`, `cap-drop=ALL`, `no-new-privileges`, `memory=256m`, `pids-limit=64`) derleyip `hcc-harran-ingress` ağına bağladı, `/health` **HTTP 200** yanıtını ve `hcc-nextlife-gateway-1` üzerinden canlı erişilebilirliği (`nextLifeGatewayReachable=true`, `1698 ms`) doğrulayıp temizledi.
    - Aşama 12 (`WAITING_HUMAN`): `HUMAN_APPROVER` (`nextapproval`, `INDEPENDENT_REVIEW`) zorunlu insan onay kapısında temiz biçimde durdu; aşama bazlı GitHub dal gönderme butonları `HUMAN_APPROVED` öncesinde kilitli kaldı.
  - `.zip` ürün paketi indirme (`GET .../runs/run-eac07984-fb5/bundle.zip`): **HTTP 200** (`1.248` bayt).
