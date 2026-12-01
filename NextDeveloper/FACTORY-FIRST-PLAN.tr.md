# ND-P01 — önce yazılım fabrikası, sonra bağımsız insan merkezli denetim

[English](FACTORY-FIRST-PLAN.md) · [Türkçe](FACTORY-FIRST-PLAN.tr.md)

- Tarih: 01.12.2026. Kurucu kararı: önce NextDeveloper, sonra ayrı NextHuman, NextContribution, NextResult ve diğer insan değeri yapıları.
- Durum: **Planlandı**, uygulama/kurulum/yayın yetkisi değildir. Mevcut ND-01–ND-10, NH-P01 ve NH-P02 planları korunur; bu karar modüller arası önceliği belirler.
- Sorumlu: HCC insan karar sahibi; bağımsız inceleyici belirlenecek. Analiz NextRoadmap'te, uygulama her ürünün kendi deposunda.

## Sistem nasıl çalışacak?

İnsan yalnızca ihtiyacını, hedefini ve varsa sınırlarını doğal dille söyler. Görevleri elle dağıtması, hangi modeli seçeceğini veya test komutlarını belirlemesi gerekmez. NextDeveloper yetkili kapsam içinde süreci uçtan uca yönetir; yalnızca önemli belirsizlik, kapsam/yetki ve kritik kararlar insana gelir.

| Adım | NextDeveloper'ın yapacağı iş | Çıktı |
|---|---|---|
| Talep | İhtiyacı, projeyi, kısıt ve beklenen faydayı kaydet. | Talep, kapsam, yetki ve görev kimliği. |
| Analiz ve plan | Analist, mimar, gerektiğinde HCTA, UX ve açık kaynak uzmanları; mevcut NextRoadmap klasöründen yararlan. | Alternatifler, görev grafiği, kabul ölçütleri. |
| Üretim | Uygun insanlara/yapay zekâlara görev ata; ürünün bağımsız deposunda izole dal/çalışma alanında uygula. | Kod, doküman, iş/aktör ve revizyon kanıtı. |
| Test ve düzeltme | Otomatik test, bağımsız teknik/güvenlik incelemesi; başarısızsa ilgili role geri dön, sınırlı tekrar ve gerekirse insana yönlendirme. | Test kanıtı, düzeltme, engel veya incelemeye hazır PR. |
| Teslim | Doğal dille sonuç, kesin revizyon, testler, belirsizlik ve gerekli insan kararı. | İncelenmiş teslim önerisi; otomatik kritik onay/yayın yok. |

## Aşama A — Önce NextDeveloper

1. **A1 / [ND-01](ND-01-java-task-role-pilot.md):** Java tabanlı görev, rol, durum, yetki, bağımsız inceleme ve kanıt çekirdeği. 12 mevcut sentetik kabul testi; canlı sağlayıcı, ürün deposuna gerçek yazma veya dağıtım yok.
2. **A2 / ND-02, ND-03:** Kalıcı iş akışı, kullanıcı talep/durum arayüzü, kimlik/yetki sınırları, güvenilir otomatik test, bağımsız denetim, izole çalışan, insan durdurma/onay. Gerçek entegrasyonlardan önce sahte veya manuel adaptörlerle doğrulama.
3. **A3 / ND-04, ND-05:** Sağlayıcıdan bağımsız ve NextAI uyumlu adaptörler, önce sahte sonra izinli ChatGPT/Codex ve Gemini veya uygun diğer modeller. GitHub ve otomatik test entegrasyonu, sınırlı düzeltme döngüsü. Masaüstü aboneliği API yetkisi değildir; erişim, veri izni ve bütçe doğrulanır. Tek sentetik yazılım görevini doğal dilden bağımsız incelenmiş PR'a kadar çalıştır.
4. **A4 / ND-05/06/07:** İhtiyacı söyleme, durum ve kanıt görme, durdurma/düzeltme, bağımsız doğrulama ve insan kararını uçtan uca sınama. Gerektiğinde özgün geliştirme, açık kaynak uyarlaması, arayüz ve güvenlik testleri.

**FA kabul kapısı:** NextDeveloper tek bir küçük ve izole işi, talep sahibinin elle orkestrasyonu olmadan, test ve düzeltme dahil yürütebilmeli; tamamlanmamış NextHuman, NextContribution, NextResult ve diğer modüllere çalışma zamanında bağımlı olmamalı. İnsan yetkisi, bağımsız teknik inceleme ve güvenlik başlangıçtan itibaren vardır. Eksik entegrasyon açıkça beklemede gösterilir; geçici adaptörler kalıcı kopya modüllere dönüşmez.

## Aşama B — NextHuman ayrı denetim katmanı

FA sonrasında [NextHuman NH-P01/NH-P02](../NextHuman/IMPLEMENTATION-BACKLOG.tr.md) devreye alınır. İlk model Qwen3-8B, motor llama.cpp, isteğe bağlı AnythingLLM; Docker Compose ile iMac ve sunucu. NextAI sağlayıcı erişimi hem üretime hem denetime sunabilir; aktör kimlikleri/izinleri ve inceleme ayrıdır. NextHuman amaç, insan ihtiyacı, haklar, fayda/zarar, erişilebilirlik, kanıt ve belirsizliği değerlendirir. Üretim yönetmez; kendi raporunu onaylamaz; eksik kanıtı veya kritik riski insana yönlendirir. Önceden planlanan sentetik kabul testiyle denetim yeteneği doğrulanır.

## Aşama C — İnsana ait değer ve sonuç yapıları

- **NextContribution:** Emek, gerçek katkı, insan/yapay zekâ ayrımı ve atıf kanıtlarını yönetir. İlk aşamada yalnızca bağlantı kurulabilecek görev/katkı referansları kaydedilir; fabrika puanlama veya ayrı defter oluşturmaz.
- **NextResult:** Beklenen, gerçekleşen ve bağımsız doğrulanan insan faydası, zararlar, etkilenen gruplar ve belirsizliği ölçer.
- **NextHuman bağımsız olarak NextDeveloper'ın çalışmalarını, NextContribution'ın katkı sürecini ve sonuçlarını, NextResult'ın fayda değerlendirmesini de denetler.** Bunların kayıtlarına sahip olmaz; yetkili kanıt referanslarından ayrı rapor üretir, düzeltme/itiraz ve insan yönlendirmesi sağlar. NextSecurity/NextAudit bağımsız doğrulama yapar; NextCouncil/NextApproval kritik insan kararlarını korur.
- NextID, NextRole, NextLog, NextTask, NextApproval ve NextProject gibi diğer yapılar çalışır hale geldikçe standart sözleşmelerle bağlanabilir. İlk fabrikanın tamamlanması için tüm modüllerin yazılması gerekmez.

## Uzun vadeli arayüz kararı

İlk aşamadan itibaren talep/görev/proje kimliği, revizyon, amaç/beklenen fayda, aktör/rol, insan ve AI çalışma bölümleri, test ve kanıt referansı, karar ve sınırlamalar kaydedilir. Sürümlü görev/sonuç/kanıt ve denetim istek/cevap sözleşmeleri ile sonradan bağımsız NextHuman, NextContribution ve NextResult bağlanır. Değişiklik tüm sistemi yeniden yazmayı gerektirmemeli; eksik entegrasyon doğrulandı gibi gösterilmemeli. Ciddi hak/güvenlik engeli olumlu puanla geçiştirilemez.

**Sıradaki iş:** Ayrı uygulama yetkisinden sonra ilk ND-01 pilotu. NextHuman ve diğer insana ait değer modülleri sonraki aşamada. Bu doküman yalnızca öncelik ve çalışma modelini belirler; henüz kod, test, kurulum veya gerçek fayda ölçümü yok.

## 01.12.2026 — Analist görüşmesi ve yaşayan analiz (kurucu açıklaması)

Analist, NextDeveloper'ın insanla iletişim kuran giriş rolüdür. Talep sahibi yazılımın ne yapması gerektiğini doğal dille söyler; Analistle seçenekleri, kısıtları, riskleri, kanıtları ve tercihleri tartışır. Analist alternatifler önerir ve yalnızca önemli noktaları sorar; insandan teknik iş listesi hazırlamasını beklemez. Yazılı sohbet ve isteğe bağlı çift yönlü ses aynı talep/görüşme kimliği altında desteklenir: düzeltilebilir sesten metne aktarım, açıklama ve ilerleme için metinden sese yanıt, bağlam kaybetmeden yöntem değiştirme. Esas kararların tamamı okunabilir ve düzenlenebilir yazılı kayda dönüşür; kullanıcı düzeltebilir, reddedebilir, duraklatabilir veya iptal edebilir. Varsayılan olarak ses kaydı saklanmaz; saklama yetkili amaç, rıza ve politika gerektirir. Sadece yazarak devam ve klavye erişilebilirliği zorunludur; İngilizce, Türkçe, Almanca ve Arapça (sağdan sola dahil) değerlendirilir. NextAI ortak, sağlayıcıdan bağımsız metin ve ses adaptörlerini sağlar; Analist NextDeveloper sorumluluğundadır.

**Analiz yaşayan belgedir, tek seferlik şartname değildir.** Geliştirme öncesinde birlikte kararlaştırılan amaç, gereksinimler, alternatifler/kararlar ve gerekçeler, varsayımlar, teknik kısıtlar, veri/güvenlik/haklar, kabul ölçütleri ve açık sorular ilgili NextRoadmap proje analizine talep kimliği ve sürüm ile yazılır. Kullanıcı kapsamı ve önemli kararları kabul eder; yetkili kapsam içi rutin teknik tercihler kullanıcıyı bölmeden yürütülebilir. İşler ve testler bu temel analizden türetilir; kod commit ve PR'ları buna bağlanır. Tasarım, geliştirme veya test sırasında ortaya çıkan yeni teknik gerçekler ya da uyuşmazlıklar analiz değişikliği önerisini tetikler: kanıt, önceki/yeni karar, gerekçe, etkilenen görev/arayüz/test, risk ve onay durumu kaydedilir. Kapsam içindeki rutin teknik ayrıntılar sorumlu rol tarafından kaydedilebilir; önemli kapsam, hak, güvenlik, maliyet veya kullanıcıya yansıyan değişiklikler sınır aşılmadan yetkili karar gerektirir. Önceki sürümler korunur, düzeltmeler görev ve commit'lere bağlanır; ilgili işler ve testler güncellenir. Başarısız testi örtmek için kabul ölçütleri sessizce değiştirilmez.

**Tamamlanma koşulu:** Son yazılı analiz, teslim edilen sürümün gerçek davranışını, mimarisini, bilinen kısıtlarını ve kalan farkları doğru yansıtır; izlenebilir test/kabul kanıtını içerir. Yapılmamış/ertelenmiş gereksinimler açıkça işaretlenir, gerçekleşmiş gösterilmez. Bağımsız incelemeci analiz ↔ tasarım/kod ↔ test ↔ teslim sürümü uyumunu kontrol eder; giderilmemiş önemli fark tamamlanmayı engeller. Teslimde analiz sürümü ve değişiklik geçmişi, PR/commit, test kanıtı ve kalan kısıtlar sunulur. FA kapısından sonra NextHuman analiz aşamasında ve geliştirme sonrasında ilgili sürüme bağlı bağımsız insan merkezlilik değerlendirmesini ekleyebilir; üretim kararlarından ayrı tutulur. NextHuman yoksa değerlendirme ertelenmiş görünür, geçmiş sayılmaz.

Sıralama: ND-01 sahte adaptörlü görev/rol çekirdeği değişmez; ND-02/03 kalıcı yazılı Analist görüşmesi ve sürümlü analiz-değişiklik akışını ekler; ND-04/05 gerçek yapay zekâ ve isteğe bağlı ses için NextAI ortak adaptörlerini kullanır. Pilot testleri yazı-ses sürekliliğini, transkript düzeltmeyi, açık onayı, mahremiyeti, kurtarmayı ve analizden sessiz sapma olmadığını doğrular. Ses yokken de ilk fabrika yazıyla kullanılabilir. Her modül bağımsız Docker Compose ile çalışır, sürümlü API'lerle haberleşir; model altyapısı NextAI, iş akışı NextDeveloper, bağımsız değerlendirme NextHuman'a aittir. Bkz. [NextAI ortak altyapı](../NextAI/ANALYSIS.tr.md). Yalnız planlama; geliştirme başlamadı.
