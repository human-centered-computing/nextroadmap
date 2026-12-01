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
