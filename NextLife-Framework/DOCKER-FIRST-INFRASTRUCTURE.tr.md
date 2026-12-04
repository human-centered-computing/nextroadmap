# NextLife — Docker öncelikli taşınabilir altyapı ve yerel yapay zekâ

[English](DOCKER-FIRST-INFRASTRUCTURE.md) · [Türkçe](DOCKER-FIRST-INFRASTRUCTURE.tr.md)

**NLF-A04 — 02.12.2026.** Kurucu yönlendirmesi: farklı platformlarda kolay kurulum için Docker öncelikli yaklaşım. API-first, open-source-first; yalnız donanım hızlandırması veya masaüstü araçlarında gerekçeli istisna. Mimari yön belirlenmiştir; bileşen seçimi, uygulama, performans testleri, bağımsız inceleme ve üretim dağıtım yetkisi bekliyor. Yapay zekâ destekli analiz. Önceki [NLF-A03](MODULE-ROUTING.md), [NextAI](../NextAI/ANALYSIS.md), [NextDeveloper](../NextDeveloper/PROJECT-DRIVEN-FACTORY.md) ve [NH-P01](../NextHuman/LOCAL-AI-PILOT.md) kayıtları korunur.

## 1. Amaç ve donanım

Kurulum, taşıma, bakım ve ortam farklılıklarından kaynaklanan insan emeği ve hataları azaltmak; farklı kurumlarda aynı ürün ve API'leri kullanmak. Linux konteynerleri macOS, Linux ve Windows üzerinde uygun altyapıyla çalıştırmak; doğrulanan amd64 ve arm64 imajlarını desteklemek. Aynı imajın her GPU veya işletim sisteminde değişikliksiz işleyeceği anlamına gelmez.

| Bileşen | iMac (kurucu bildirimi, bağımsız ölçüm yapılmadı) | Kurum sunucusu |
|---|---|---|
| CPU | iMac20,2, Intel i9-10910, 10 çekirdek/20 iş parçacığı, 3.60 GHz | Intel bildirildi; model, çekirdek, mimari doğrulanacak |
| RAM | 128 GB | Bilinmiyor |
| GPU | AMD Radeon Pro 5700 XT, 16 GB ayrı VRAM, Metal 3 | GPU varsayılmayacak |
| Disk | 1 TB NVMe, yaklaşık 228 GB boş | Kapasite, IOPS, kota/yedek bilinmiyor |
| OS | macOS 26.7.1 / 25G241 bildirildi; Docker uyumu doğrulanacak | Dağıtım, runtime ve ağ doğrulanacak |
| Görev | Geliştirme, yetkili test, yerel AI | Yetkili, sürekli merkezi servisler |

macOS Docker Linux VM'i normal Linux konteynerlerine AMD Metal GPU'sunu doğrudan aktaramaz. Önce CPU Docker llama.cpp/Ollama; native llama.cpp Metal ancak CPU ile doğruluk, hız ve kararlılık karşılaştırması geçerse isteğe bağlı API sağlayıcısı. LM Studio Intel Mac'i desteklemediği için hariç. GPU profili uyumlu Linux donanımı ve sürücülerle koşullu. Fiziksel RAM ile Docker VM RAM'i ayrı; VRAM sistem belleği değildir. Başlangıçta disk boşluğu elverirse toplam 50–70 GB model/imaj/cache/hacim bütçesi, 4–8K bağlam ve sınırlı eşzamanlılık; gerçek kullanım ölçülür. 7/14B performansı garanti edilmez.

## 2. Bileşen adayları

Önce mevcut ürün/Core ve tek işlev için tek araç değerlendirilir. Kesin sürüm, lisans/edition, imaj mimarisi/digest, SBOM, kaynak, bakım ve güvenlik NextOpenSource tarafından incelenecek. Aşağıdaki portlar öneridir; çoğu yalnız iç ağdadır.

| Amaç | Adaylar | Yer/port |
|---|---|---|
| Model motoru | llama.cpp veya Ollama | Her ikisi; 8080 / 11434 |
| AI ortak erişim | NextAI, Spring AI, gerekirse LiteLLM | Her ikisi; 4000 isteğe bağlı |
| Sohbet | LibreChat, AnythingLLM veya runtime arayüzü | Seçimli; LibreChat 3080 |
| Mevcut Core | Open WebUI; markalama koşulları ve izin incelenecek | İsteğe bağlı |
| Analiz | JupyterLab, pandas, Matplotlib; izole kod çalıştırma | Her ikisi; 8888 kısıtlı |
| Belge | Docling, MarkItDown | Worker; dış port yok |
| RAG | Qdrant veya pgvector, ileri aşama RAGFlow | 6333 / 5432 |
| Akış/ajan | NextDeveloper orkestrasyonu, gerekirse LangGraph, Flowable, Node-RED | İzole worker/sunucu |
| Kod/CI | GitHub + NextCode öncelikli; Forgejo veya Gitea ve Jenkins isteğe bağlı | Git UI örnek 3001 |
| Geliştirici | VSCodium, Cline, Aider; isteğe bağlı OpenHands; Continue bakım/uyum kontrolü | IDE native, CLI/ajan izole konteyner |
| Kimlik/yetki | Mevcut NextID/Keycloak, NextRole; OpenFGA koşullu | Keycloak geliştirme 8081 örnek |
| Veri/mesaj | PostgreSQL, Valkey, RabbitMQ | 5432/6379/5672, iç ağ |
| Depolama/arama | Mevcut NextStorage öncelikli; MinIO sürüm/lisans/bakım, Garage/SeaweedFS, OpenSearch | Sunucu |
| İzleme/güvenlik | Prometheus, Grafana OSS, OpenTelemetry, Trivy | 9090/3000 iç ağ, Grafana yerel 3002 örnek |
| Ses/değerlendirme | whisper.cpp, Ragas | İleri aşama |

Open WebUI serbest yeniden markalama varsayılmaz; Docker Desktop lisansı Docker Engine/Compose açık kaynak bileşenlerinden ayrı değerlendirilir. Açık ağırlıklı model ile tamamen açık kaynak AI aynı değildir. Her adayın upstream bağlantısı ve koşulları [İngilizce ana analizde](DOCKER-FIRST-INFRASTRUCTURE.md).

| Model | Görev | Yaklaşık Q4 ağırlık boyutu | Kullanım |
|---|---|---:|---|
| Qwen3-8B GGUF | Genel, NextHuman benchmark | 5–7 GB | NH-P01 ilk model korunur |
| Qwen2.5-Coder-7B | Kod, SQL, veri | 5–6 GB | Gerektikçe; başlangıç 4–8K |
| Qwen2.5-Coder-1.5B | Tamamlama | 1–2 GB | Uygun FIM yapılandırması |
| Qwen2.5-Coder-14B | İleri kod | 9–11 GB | Sonraki CPU/GPU testi |
| DeepSeek-R1-Distill-Qwen-14B | Muhakeme ve mimari | 9–11 GB | Sonraki test; kesin bağlam/lisans incelenecek |
| Qwen2.5-Coder-3B | Hafif kod | 2–3 GB | Qwen Research License; özel lisans incelemesi olmadan kurumsal seçim değil |
| bge-m3 | TR/EN çok dilli RAG | Biçime bağlı | 8192 token, 1024 boyut |
| BGE reranker | Arama sıralaması | Modele bağlı | İleri aşama |

Ağırlık dosyası toplam RAM/VRAM değildir; KV cache, çalışma belleği ve paralellik eklenir. Qwen 7B/14B 128K kapasitesi uygun yapılandırma/YaRN ve ayrı test gerektirebilir. İlk model Qwen3-8B; 7B/1.5B ve embedding yalnız ilgili aşamada eklenir.

## 3. Ortak kurulum sözleşmesi

- Bağımsız ürün Dockerfile/Compose dosyaları, sürümlü imaj digest ve model checksum; kurum/ortam overlay'leri özel NextConfig'te. amd64 önce, arm64 ve Windows uyumu ayrı test. Tek devasa zorunlu yığın yok.
- Profiller: `core`, `ai`, `cpu`, `gpu`, `rag`, `developer`, `monitoring`. Zorunlu temel servisler profilsiz olabilir. Örnek gelecek komutu: `docker compose --profile ai --profile cpu up -d`. Uygulama dosyası henüz oluşturulmadı; CPU/GPU profil bağımlılıkları, tek aktif runtime ve çakışmalar doğrulanır.
- Healthcheck, hazır olma, sınırlı tekrar, kaynak kotaları, isimli volume, ayrılmış ağ, veritabanı tutarlı yedek/restore ve rollback. Kontrolsüz latest yok. Yerel/test/üretim ayrımı; dizin kopyalama her veritabanında güvenli yedek değildir.
- NextLife ortak modül URL standardı ve NextID uçları korunur. Model, Jupyter ve veritabanı dışa açılmaz. TLS, NextID/NextRole, kurum izolasyonu; sırlar Git/imaj/log dışında. Ajanlara host Docker socket, privileged veya sınırsız ağ/dosya erişimi yok; üretilen kod izole. Native/uzak GPU, yetkili yapılandırılabilir API; sabit host adresi yok, izinsiz bulut fallback yok.
- NextAI ortak sağlayıcı katmanı, NextDeveloper mevcut 12 rol ve izole yürütme, NextOpenSource lisans/yeniden kullanım, NextArchitecture teknik tasarım, NextDevOps imaj/kurulum/geri alma, NextConfig kurum ayarları. NextHuman bağımsız değerlendirme, NextCouncil ve NextApproval insan kararları, NextSecurity/NextAudit bağımsız kontrol, NextLog/NextMonitor izleme ve NextResult gerçek fayda analizi korunur.

## 4. Sıra ve kabul

1. iMac ve sunucu envanteri, mevcut Compose sürümleri, imaj/lisans/kapasite ve sahiplik doğrulaması.
2. Ayrı yetkiyle CPU tek model sentetik test; TR/EN kalite, doğruluk, schema, cold-start, token/s, RAM/CPU/disk, iş yükü; GPU varsa CPU ile sonuç ve hız karşılaştırması. İptal, izin, kesinti, izinsiz veri aktarımı kontrolü.
3. Factory-first kararı korunarak NextDeveloper gerçek hedef repo, izole test, onaylı imaj ve NextLife entegrasyonu; izinli NextAI model erişimi. İhtiyaçla RAG/analiz ve ek modeller; NextHuman önceki sırası ve bağımsızlığı korunur.
4. Aynı onaylı imajlarla Linux sunucu pilotu, sağlık, yedekten dönüş, migration ve rollback; arm64/Windows testi mümkünse; yoksa doğrulanmamış. Port çakışması, sabit yol, yetkisiz erişim, sır sızıntısı, kurum yalıtımı kontrolü.
5. Kurulum/kurtarma süresi, hata, insan emeği, maliyet/performans ve inceleme yükü başlangıç ölçümüyle karşılaştırılır. Önerilen kabul: aynı API kabul paketi iMac ve sunucuda geçer, yedek/geri alma başarılı, çözülmemiş kritik güvenlik/gizlilik/lisans ihlali yok. Sayısal hedefleri pilot öncesi sorumlu ve bağımsız inceleyici belirler; gerçek insan faydası NextResult ile ölçülür.

Kaynaklar: [Docker GPU](https://docs.docker.com/desktop/features/gpu/), [çoklu mimari](https://docs.docker.com/build/building/multi-platform/), [Compose profilleri](https://docs.docker.com/compose/how-tos/profiles/), [LM Studio](https://lmstudio.ai/docs/app/system-requirements), [Ollama macOS](https://docs.ollama.com/macos), [Intel AMD Metal riski](https://github.com/ggml-org/llama.cpp/issues/30702), [Open WebUI lisansı](https://docs.openwebui.com/license/).

**Durum:** Analiz; kurulum, model indirme, benchmark, geliştirme veya canlı sunucu değişikliği yapılmadı. Mevcut görev sırası, bağımsız inceleme ve ayrı uygulama/dağıtım onayı korunur.
