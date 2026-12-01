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

## 4. Sınırlamalar

- Tüm değişiklikler yerel dallardadır; bağımsız insan incelemesi olmadan `main` dalına birleştirilmemiştir.
- Gerçek model ağırlıkları/canlı API anahtarları etkinleştirilmemiştir; sentetik test sonuçları gerçek kullanıcı faydasının kanıtı değildir (`NextResult` gereklidir).
