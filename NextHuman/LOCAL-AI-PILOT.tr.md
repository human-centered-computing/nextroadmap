# NextHuman — taşınabilir ve geliştirilebilir yerel denetim pilotu

[English](LOCAL-AI-PILOT.md) · [Türkçe](LOCAL-AI-PILOT.tr.md)

- Plan: NH-P01, 01.12.2026. Sorumlu: HCC insan karar sahibi; bağımsız inceleyici belirlenecek.
- Durum: Kurucunun planlama kararı, yapay zekâ destekli analiz. Uygulama, model indirme, dağıtım ve kabul henüz yapılmadı; NH-A01, NHAI-A01, HCC-R01 ve ND-01–ND-10 korunur.

## Amaç ve görev paylaşımı

NextDeveloper yazılım fabrikası, kullanıcının mevcut ChatGPT/Codex, Gemini ve Intel iMac üzerinde çalışacak yerel modeli birlikte, sağlayıcıdan bağımsız kullanacaktır. Örnek: Codex üretir, Gemini bağımsız teknik inceleme yapar, NextHuman insan faydası, haklar, güvenlik, etik, erişilebilirlik ve kanıtları değerlendirir. Roller modele kalıcı olarak bağlanmaz; uzmanlık, kalite, gizlilik, maliyet ve hız dikkate alınır. NextHuman bağımsız insan merkezli denetim modülüdür; NextAI ortak sağlayıcı arayüzlerini, NextHumanAI değerlendirme araştırmasını, NextDeveloper üretim koordinasyonunu, NextSecurity/NextAudit teknik/kanıt denetimini, NextResult gerçekleşen insan faydasını sahiplenir. NextCouncil ve NextApproval üzerinden kritik insan kararları korunur. Her kod satırı için insan onayı gerekmez; kapsam değişikliği, önemli riskler ve yayına alma insan yetkisindedir. Model uzlaşması kanıt değildir; kendi işini onaylama yasaktır. İnsan, yapay zekâ, sistem ve karma ekip çıktıları eşit değerlendirilir.

## Başlangıç kararı

| Bileşen | Görev ve seçim gerekçesi |
|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT lisanslı, değiştirilebilir yerel model motoru; GGUF, Intel x64 CPU Docker sunucusu, OpenAI uyumlu API ve dahili web arayüzü. |
| [Qwen3-8B-GGUF Q4_K_M](https://huggingface.co/Qwen/Qwen3-8B-GGUF) | Apache-2.0 model ağırlıkları, yaklaşık 5,03 GB indirme. İlk ölçüm modeli; nihai model değil, ChatGPT/Gemini düzeyinde denetim yaptığı doğrulanmadı. RAM ve bağlam maliyeti ayrıca ölçülecek. |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | MIT lisanslı isteğe bağlı arayüz, bilgi getirme ve ajan çalışma alanı. Gerekirse llama.cpp'ye uyumlu API ile bağlanır; motor tekrar kurulmaz. NextHuman'ın kendi kuralları ve API'si bağımsız kalır; NextAI/NextKnowledge tekrarlanmaz. |
| Docker Compose | NextHuman modülü için taşınabilir dağıtım standardı. Motor ve isteğe bağlı arayüz ayrı konteynerler; sürüm/hash sabitleme, sağlık kontrolü ve profiller kullanılır. Docker Desktop'ın kendisinin açık kaynak olduğu varsayılmaz. |

İlk etapta en sade çözüm llama.cpp'nin dahili arayüzüdür; AnythingLLM ölçülebilir fayda sağlarsa eklenir. Ollama ve mevcut NextAI arayüzleri alternatif olarak korunur. Gelecekte model ve motor değişebilir, birden çok model eklenebilir. Eğitim veya ince ayar ancak ölçümle gerekçelendirilirse düşünülür. Sürüm, lisans, kaynak, bağımlılık, güvenlik, bakım, kaynak ve maliyet incelemesi yapılacaktır.

## Teknoloji seçim raporu — bu üç bileşeni neden seçtik?

01.12.2026 kurucu görüşmesinde netleştirildi: **Üç farklı bileşen, tek başlangıç yerel yapay zekâ modeli.** ChatGPT/Codex ve Gemini ayrı dış yapay zekâ kaynaklarıdır; yerel motorun parçaları değildir.

| Katman | Ne işe yarar? | Neden seçildi? | Uzun vadede |
|---|---|---|---|
| Qwen3-8B-GGUF (Q4_K_M) | Yapay zekâ modelidir; verilen bağlam üzerinden metin üretir ve değerlendirme yapar. | Apache-2.0 lisanslı model ağırlıkları, yönetilebilir başlangıç boyutu ve iMac'te ölçüm yapmaya uygun ilk aday. İnsan merkezli denetim başarısı henüz doğrulanmadı. | Daha güçlü açık modellerle veya çoklu model yapısıyla değiştirilebilir; ürün yeniden yazılmaz. |
| llama.cpp | Modeli çalıştıran, hesaplamayı yapan ve yerel API üzerinden sonuç veren motordur. | MIT lisansı, hafif yapı, CPU üzerinde ilk referans ölçümü, konteyner ve API desteği. | NextAI sağlayıcı arayüzü arkasında motor değişebilir; NextHuman'ın denetim mantığı korunur. |
| AnythingLLM (isteğe bağlı) | Onaylı bilgi kaynaklarını ve kanıtları bağlamak, model ile etkileşmek ve sonuçları incelemek için arayüz/bilgi getirme katmanıdır. | MIT lisansı, yeniden kullanılabilir yerel çalışma alanı ve uyumlu API yapılandırması. | Katkısı ölçülmezse kullanılmayabilir; başlangıçta llama.cpp'nin dahili arayüzü yeterli olabilir. Gerektiğinde kendi özgün arayüzümüz geliştirilebilir. |

NextHuman'ın asıl kalıcı değeri belirli bir model değil; bağımsız insan merkezli değerlendirme politikası, ölçülebilir kriterler, kanıt sözleşmeleri, otomatik kontroller, sürümlenmiş raporlar ve insan denetimine yönlendirme mekanizmasıdır. Docker Compose aynı modülü iMac'ten sunucuya taşımayı, sürüm yükseltmeyi ve geri almayı kolaylaştırır. Model, motor ve arayüz bağımsız değiştirilebilir. Kesin sürümler, lisanslar, kaynak ve gerçek performans/kalite ayrı kabul testleri ile doğrulanacaktır.

## Taşınabilirlik

iMac ve Linux sunucu için bir sürümlenmiş Compose tanımı, standart ortam değişkenleri, sağlık kontrolü, yedekleme/geri yükleme ve güncelleme prosedürü. Model/kanıt/veri kalıcı hacimleri ayrılır. İlk çalışmada yerel erişim, kapalı ağ, en az yetki, gizli anahtarların Git dışında tutulması; ayrıcalıklı konteyner, Docker soketi ve açık dış port yok. CPU varsayılan profil, desteklenen GPU sunucusu için doğrulanmış hızlandırıcı profili. Donanım sürücüleri, RAM, gizli anahtarlar ve sunucu adresleri değişebilir; hedef sıfır yeniden tasarım, tüm konfigürasyonun yok olması değil. iMac'in bildirilen Radeon Pro 5700 XT 16 GB VRAM değeri sistem RAM'i değildir. macOS Docker Desktop AMD GPU'yu Linux konteynerlerine doğrudan vermez; önce CPU performansı ve doğruluk ölçülecek. Ayrı yetkiyle macOS yerel GPU denemesi veya uyumlu Linux GPU sunucusu değerlendirilebilir; Metal/AMD uyumluluğu kesin değil.

## NextHuman denetimi

Her iş için amaç, faydalanan insanlar, etkilenebilecek gruplar, işlem/çıktı revizyonu, yetkili kanıtlar, politika sürümü ve değerlendirme ölçütleri alınır. Deterministik kontroller ile model incelemesi birleştirilir; gerekirse yetkili bağımsız teknik/model görüşü istenir. Çıktı: uygun, şartlı uygun, uygun değil veya yetersiz kanıt nedeniyle erteleme/yetkili insana yönlendirme; gerekçe, fayda/zarar, belirsizlik, düzeltme, kanıt referansı ve model/politika sürümü. Ciddi hak ve güvenlik ihlalleri puanla geçiştirilemez, insan faydası model kanaatiyle kanıtlanmaz, yetkisiz dış veri aktarımı olmaz. İtiraz, düzeltme ve durdurma olanağı korunur. İngilizce ana/varsayılan dil; yerelleştirilmiş arayüzde Türkçe, Almanca ve Arapça (RTL) desteklenir.

## Uzun vadeli yol haritası

1. iMac RAM, CPU, disk, işletim sistemi, Docker durumunu ve kullanılabilecek yetkili sağlayıcı erişimini belirle; masaüstü abonelikleri otomatik API hakkı değildir. Model hash ve imaj sürümlerini doğrula.
2. Ayrı uygulama yetkisi sonrası iMac'te sentetik veriyle yerel CPU pilotu; RAM, açılış, hız, gecikme, enerji ve çıktı doğruluğunu ölç; GPU'yu ancak doğruluk ve performans testiyle değerlendir.
3. İnsan merkezli ölçütleri, kanıt sözleşmesini, rapor şemasını ve otomatik kuralları oluştur. Manuel denetim ve kurallar-only temel çizgisiyle yerel modelleri karşılaştır. Kritik kusur/zarar, eksik kanıt, yanlış iddia, gizlilik, önyargı, erişilebilirlik ve zararlı talimatlar içeren sentetik senaryolarla ölç; kritik engeller tespit edilmeli veya insana yönlendirilmeli.
4. NextDeveloper ve NextAI ile sağlayıcıdan bağımsız entegrasyon; önce sahte adaptör, sonra izinli sağlayıcılar. Teknik inceleme, katkı kanıtı, insan onayı ve revizyona bağlı denetim korunur. ND-01 ve mevcut sıra için uygulama yetkisi verilmiş sayılmaz.
5. Ayrı yetkiyle aynı Compose sözleşmesini sunucuda doğrula; yedek/geri yükleme, güncelleme, geri alma, kaynak profili ve bağımsız güvenlik incelemesi. Model değişiminde yeniden kabul testi; yerel/manuel alternatif korunur.
6. NextResult ile gerçekleşen insan faydasını, zararları, inceleme süresini, hataları, maliyeti ve yükü bağımsız ölç. Beklenen, gözlenen ve doğrulanmış faydayı ayır.

Kaynaklar ve ayrıntılı kabul ölçütleri [İngilizce ana planda](LOCAL-AI-PILOT.md). Henüz kurulum, kod geliştirme, model indirme, test, ücretli API çağrısı veya gerçek fayda ölçümü yapılmadı.


## Uygulanabilir iş listesi (NH-P02)

[İş listesi](IMPLEMENTATION-BACKLOG.tr.md): 14 planlı iş, sorumlular, bağımlılıklar, sentetik denetim karşılaştırması ve üç kabul kapısı. NH-P01 korunur; uygulama yetkisi değildir.

## Fabrika önceliği

[ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.tr.md) kararıyla önce bağımsız test edilmiş asgari NextDeveloper (FA), sonra NextHuman pilotu ve insan değeri modülleri. Teknoloji seçimleri ve NH-P02 kabul ölçütleri değişmez.

## Ortak çalışma motoru sahipliği (01.12.2026)

Ortak yerel model/motor (llama.cpp üzerinden Qwen3-8B) ve harici sağlayıcı adaptörleri NextHuman değil NextAI sorumluluğundadır. NextHuman kendi politika/kanıt/rapor verileri ve kimlik bilgileriyle ayrı Docker Compose değerlendirme servisi olarak çalışır, kapsamı sınırlı sürümlü NextAI API'sini kullanır. İsteğe bağlı AnythingLLM değiştirilebilir arayüz/bilgi erişimi aracıdır, denetim yetkisi değildir. NH-P02-03 NextAI çalışma motoru Compose'u ve NextHuman değerlendirme Compose'u arasında bölünür; özgün güvenlik ve yeniden üretilebilirlik ölçütleri ikisine de uygulanır. NH-P02-04 ortak CPU motorunu ölçer; NextHuman'a özgü kalite kapıları değişmez. Daha önce doğrulanmış NextAI bileşenleri çoğaltılmadan kullanılır. FA kapısı önceliğini, bağımsız inceleme, aktör ayrımı ve kanıt zorunluluğu geçerliliğini korur. Bkz. [NextAI](../NextAI/ANALYSIS.tr.md) ve [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.tr.md). Uygulama yetkisi verilmemektedir.

## 02.12.2026 — taşınabilir kurulum ve donanım güncellemesi

[NLF-A04](../NextLife-Framework/DOCKER-FIRST-INFRASTRUCTURE.tr.md): kurucu iMac i9-10910 (10/20), 128 GB RAM, AMD 5700 XT 16 GB VRAM, yaklaşık 228 GB boş SSD bildirdi. OS/runtime, Docker VM kaynakları ve hız ölçümleri henüz doğrulanmadı. CPU Docker varsayılan, native GPU yalnız doğrulanırsa API istisnası; Qwen3-8B ilk model ve factory-first sırası korunur. Sunucu kapasitesi doğrulanmadı; kurulum veya benchmark yapılmadı.
