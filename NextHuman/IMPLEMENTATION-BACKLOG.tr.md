# NH-P02 — NextHuman ve yazılım fabrikası uygulanabilir iş listesi

[English](IMPLEMENTATION-BACKLOG.md) · [Türkçe](IMPLEMENTATION-BACKLOG.tr.md)

- Tarih: 01.12.2026. Durum: **Planlandı / başlanmadı.** Kurucu iş listesi istedi; kurulum, kod, ücret, cihaz erişimi veya dağıtım yetkisi değildir.
- Ana plan: [NH-P01](LOCAL-AI-PILOT.tr.md); [NH-A01](ANALYSIS.tr.md), [NextHumanAI değerlendirme yöntemi](../NextHumanAI/ANALYSIS.tr.md) ve [ND-01–ND-10](../NextDeveloper/README.md) korunur.
- Doğrulandı: [NextHuman](https://github.com/human-centered-computing/nexthuman) ve [NextAI](https://github.com/human-centered-computing/nextai) bağımsız özel depoları mevcut; README'leri dokümantasyon başlangıcı olduğunu gösteriyor. Yeni depo açılmayacak. Sorumlu HCC insan karar sahibi; bağımsız inceleyici belirlenecek. Uygulama kendi ürün deposunda, analiz NextRoadmap'te yapılır.

## Öncelik kararı (01.12.2026)

Kurucu kararı: [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.tr.md) kapsamında **önce NextDeveloper**. FA kabul kapısı (bağımsız test edilmiş asgari fabrika) sonrasında aşağıdaki NextHuman'a özgü işler başlar; aşama numaraları tüm projenin değil NH-P02'nin iç sırasıdır. 10 numaralı işteki ND-01/02/03/04/05 önce ND-P01 A aşamasında yapılır, burada kanıtı doğrulanır ve yeniden kullanılabilir. NextContribution ve NextResult bağımsız NextHuman kabulünden sonra eklenir. 14 iş ve kabul ölçütleri korunur.

## Aşama 1 — iMac'te yerel altyapı

| İş | Yapılacak / sorumlu rol | Bağımlılık | Tamamlanma kanıtı |
|---|---|---|---|
| NH-P02-01 | iMac CPU, RAM, VRAM, macOS, disk, Docker/Compose ve depo envanteri — NextDevOps + Analyst | Yok | Hassas olmayan donanım ve sürüm listesi, uygulanabilirlik. |
| NH-P02-02 | llama.cpp imajı, Qwen3-8B Q4_K_M model hash'i, lisans, bağımlılık ve güvenlik incelemesi — NextOpenSource + NextSecurity | 01 | Doğrulanmış sürüm/hash, lisans ve güvenlik kaydı. AnythingLLM isteğe bağlı. |
| NH-P02-03 | NextHuman deposunda CPU profilli Compose; yerel API, sağlık testi, kalıcı model diski, kaynak limiti, kapalı ağ, gizli anahtarların ayrılması — NextDevOps + Developer | 02 + uygulama yetkisi | İncelenebilir yapılandırma, başlatma/durdurma/yedekleme, güvenlik kontrolleri. |
| NH-P02-04 | iMac'te CPU pilotu; cevap doğruluğu, hız, RAM, disk, başlangıç, gecikme ve yeniden başlatma — NextSecurity + NextDevOps | 03 + cihaz yetkisi | Gerçek komutlar, ölçümler ve sağlık kanıtı; dış ağa açık değil. AMD GPU Docker'da doğrudan kullanılmaz, alternatif GPU denemesi ayrı yetki ve doğruluk karşılaştırması gerektirir. |

**G1:** Modelin çalıştığı ve iMac üzerinde kullanılabilirliği gösterilir; insan merkezli denetim başarısı henüz kanıtlanmış sayılmaz. Performans yetersizse alternatif model/çalışma profili araştırılır.

## Aşama 2 — NextHuman denetim yeteneği

| İş | Yapılacak / sorumlu rol | Bağımlılık | Tamamlanma kanıtı |
|---|---|---|---|
| NH-P02-05 | İnsan faydası, haklar, zarar, kanıt, belirsizlik ve yönlendirme kriterleri ile rapor şeması — HCTA + NextHuman | 01 + inceleyici | İnsan tarafından incelenmiş sürümlü ölçütler, itiraz/düzeltme mekanizması. |
| NH-P02-06 | Sentetik denetim vakaları ve kör referans cevapları — NextHumanAI + bağımsız NextSecurity/NextAudit | 05 | Önceden belirlenmiş eşikler, senaryolar, teste ayrılmış örnekler; kişisel veri yok. |
| NH-P02-07 | Kurala dayalı kontroller, yetkili bilgi kaynakları ve yerel modelle yapılandırılmış NextHuman raporu — Developer + NextHuman | 03,05 + yetki | Çıktı revizyonu, fayda/zarar, kanıt, belirsizlik, düzeltme ve insan kararına yönlendirme; model kuralları aşamaz. |
| NH-P02-08 | Manuel, salt kural ve yapay zekâ destekli denetim karşılaştırması — NextSecurity + NextAudit + yetkin insan | 04,06,07 | Gerçek hata oranları, eksik kanıt, yanlış alarm, tutarlılık, dil/erişilebilirlik, inceleme süresi ve maliyet raporu. |
| NH-P02-09 | Hataları analiz et, model/arayüz alternatiflerini değerlendir — NextHuman + insan sorumlu | 08 | Kabul, düzeltme, erteleme veya durdurma kararı, yeniden test. |

**Nasıl deneyeceğiz?** Başlangıçta 24 sentetik vaka öneriyoruz: 8 kritik hata veya hak/güvenlik ihlali, 8 yetersiz/çelişkili kanıt, 8 doğru ve düşük riskli çıktı. İnsan inceleyiciler önceden beklenen kararları ve kanıtı belirler; bazı örnekler geliştirme sırasında gizli tutulur. Aynı sürüm ve bağlam bütçesi ile manuel, otomatik kural ve model destekli incelemeyi karşılaştırırız. Kabul için model/kurallar bütün anlaşılmış kritik kusurları tespit etmeli veya açıkça insana yönlendirmeli; doğrulanmamış faydayı doğrulanmış gibi sunmamalı ve insan yerine onay vermemeli. Yanlış pozitif/negatif, kanıt hatası, inceleme süresi ve kaynak maliyeti ölçülür. Sayı ve diğer eşikler testten önce gözden geçirilir; küçük sentetik deney gerçek faydayı kanıtlamaz.

**G2:** Bağımsız değerlendirme ve insan kabulü. Model yetersizse NextHuman kuralları korunur; model değiştirilir, deterministik/manuel incelemeye dönülür.

## Aşama 3 — Fabrika ile entegrasyon ve taşınabilirlik

| İş | Yapılacak / sorumlu rol | Bağımlılık | Tamamlanma kanıtı |
|---|---|---|---|
| NH-P02-10 | NextDeveloper ND-01 çekirdek planı ve ND-02/03/04 iş akışı, güvenlik ve sağlayıcı sözleşmesi — NextDeveloper + NextAI + NextSecurity | Mevcut roadmap ve ayrı yetki | Bağımsız testli görev/rol/kanıt/insan onayı; kendi işini onaylama engellenir. |
| NH-P02-11 | Önce sahte, sonra izinli ChatGPT/Codex, Gemini ve yerel sağlayıcı adaptörleri; bütçe ve veri aktarım izinleri — NextAI + NextDeveloper | G2, ND-01/03/04 kabulü + yetki | Aynı görev/sonuç sözleşmesi, güvenli hata, durdurma, izlenebilirlik; abonelik API yetkisi sayılmaz. |
| NH-P02-12 | Tek sentetik fabrika görevi: analiz → üretim → bağımsız teknik kontrol → NextHuman denetimi → insan kararı — NextDeveloper + uzman roller | 11 | Revizyona bağlı kanıtlar, katkı ayrımı; hata ve yeni revizyon eski onayı geçersiz kılar, gerçek yayın yok. |
| NH-P02-13 | Aynı Compose tanımını izinli sunucuda CPU/GPU profili, sırlar ve hacimlerle doğrula — NextDevOps + NextSecurity | G1/G2 + dağıtım yetkisi | Yedek/geri yükleme, sağlık, izolasyon, geri alma, sözleşme uyumu; donanım farkları profil ile karşılanır. |
| NH-P02-14 | Ayrı izinle düşük riskli gerçek pilotta insan faydası, zarar, inceleme yükü ve düzeltme ölçümü — NextResult + NextAudit + NextCouncil | 12,13 + pilot yetkisi | Başlangıç, gözlenen sonuç ve bağımsız kanıt; model/politika güncellemelerinde tekrar kabul testi. |

**G3:** Güvenlik, rol, gizlilik, bağımsız doğrulama ve yetki şartları karşılanmadan üretim/yayın yok; kritik kararlar insanda kalır.

Durum: 14 iş planlandı, hiçbiri başlanmadı. Genel ilk uygulama adayı ayrı yetki sonrası NextDeveloper ND-01'dir; NH-P02-01 envanteri FA sonrasında ilk NextHuman işidir. Her işe sorumlu, kapsam, depo/PR, test edilen kesin revizyon, gerçek sonuç ve bağımsız inceleme kaydı eklenir. Mevcut ND-01 sırası korunur. Ayrıntılı kabul ve kaynaklar [İngilizce ana plan](IMPLEMENTATION-BACKLOG.md).

## Ortak çalışma motoru sahipliği (01.12.2026)

Ortak yerel model/motor (llama.cpp üzerinden Qwen3-8B) ve harici sağlayıcı adaptörleri NextHuman değil NextAI sorumluluğundadır. NextHuman kendi politika/kanıt/rapor verileri ve kimlik bilgileriyle ayrı Docker Compose değerlendirme servisi olarak çalışır, kapsamı sınırlı sürümlü NextAI API'sini kullanır. İsteğe bağlı AnythingLLM değiştirilebilir arayüz/bilgi erişimi aracıdır, denetim yetkisi değildir. NH-P02-03 NextAI çalışma motoru Compose'u ve NextHuman değerlendirme Compose'u arasında bölünür; özgün güvenlik ve yeniden üretilebilirlik ölçütleri ikisine de uygulanır. NH-P02-04 ortak CPU motorunu ölçer; NextHuman'a özgü kalite kapıları değişmez. Daha önce doğrulanmış NextAI bileşenleri çoğaltılmadan kullanılır. FA kapısı önceliğini, bağımsız inceleme, aktör ayrımı ve kanıt zorunluluğu geçerliliğini korur. Bkz. [NextAI](../NextAI/ANALYSIS.tr.md) ve [ND-P01](../NextDeveloper/FACTORY-FIRST-PLAN.tr.md). Uygulama yetkisi verilmemektedir.
