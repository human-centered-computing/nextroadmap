# ND-P02 — projeden başlayan yazılım fabrikası ve bakım süreci

[English](PROJECT-DRIVEN-FACTORY.md) · [Türkçe](PROJECT-DRIVEN-FACTORY.tr.md)

Tarih: 2026-12-02. Durum: **Uygulama tasarımı / öneri**. Murat’ın istediği akışın analizi;
çalışan bir uçtan uca entegrasyon iddiası değildir. Mevcut kararlar, kodlar ve geçmiş korunur.
İngilizce belge teknik sözleşmenin esas sürümüdür. Hazırlama AI desteklidir; bağımsız tasarım
incelemesi ve uygulama kabul kararı henüz kaydedilmedi.

## İstenen kullanıcı akışı

1. NextProject’te ihtiyaç için proje oluşturulur. Proje kimliği, problem, başlangıç durumu,
   beklenen fayda ve yetkili kapsam burada tutulur.
2. NextDeveloper’da yetkili projeler arasından seçim yapılır. “İhtiyacınızı Doğal Dille Belirtin”
   alanı seçilen projenin detayından gelir; kullanıcı aynı ihtiyacı tekrar yazmak zorunda kalmaz.
3. Hedef modül/ürün deposu, mevcut ürün değişikliği veya yeni modül, kaynak sürüm, çalışma
   profili ve kapsam seçilir. Seçim sunucu tarafından doğrulanır; arayüz yetki vermez.
4. Analizden başlayan 12 rol, her aşamanın kanıtını kaydederek sırayla ilerler.
5. Analiz gerçek proje kimliğiyle NextRoadmap’e yazılır. Kod hedef ürünün kendi deposunda üretilir.
6. Tam kaynak sürümünden Docker imajı hazırlanır, yerelde başlatılır ve NextLife ile gerçek
   oturum, yetki, veri ve kullanıcı akışı üzerinden denetlenir.
7. NextLog hata kayıtları ve NextSupport bildirimleri aynı projenin bakım/geliştirme işlerine
   bağlanır; doğrulanmış düzeltme sonrası ilgili kayıtlara sonuç bildirilir.

## Mevcut durumda ne var, ne eksik?

NextProject’in proje listeleme/detay/oluşturma API’si, NextDeveloper’ın görev/rol çekirdeği,
kalıcı iş akışı, doğal dil alanı, AI sağlayıcıları ve sınırlı düzeltme döngüsü mevcut. Ancak
NextDeveloper’daki proje kimliği şu an elle giriliyor. NextProject seçimi ve otomatik ihtiyaç
aktarımı henüz yok. NextRoadmap adaptörü örnek referans okuyor; GitHub’a proje analizi yazmıyor.
Kod işçisi gerçek hedef deponun istenen sürümünü almak yerine sentetik geçici Git tabanıyla çalışıyor.
12 rolün tanımlı olması, 12 aşamalı gerçek ürün tesliminin çalıştığı anlamına gelmiyor.

NextProject’te mevcut proje oluşturma doğrulanmış NextVoice geri bildirim kimliği istiyor.
Genel ihtiyaç, NextLog hatası ve NextSupport talebi için sahte geri bildirim kimliği üretmek yerine
sunucuda doğrulanan tipli kaynaklar eklenmeli. Kaynak sürümü/dışa aktarım özeti de tanımlanmalı.

NextLog’a fabrika denetim kaydı gönderimi var; bu, NextLog’dan fabrikaya hata alımının çalıştığı
anlamına gelmiyor. NextSupport’ta ticket/SLA/kaynak bağlantısı ve outbox var; bunların yazılım
fabrikasına teslimi henüz uygulanmış değil. Mevcut Docker ve ortak NextLife arayüzü, yeni modül
üretiminin otomatik olarak doğrulandığı anlamına gelmez. Tam kaynak bağlantıları İngilizce belgede.

## Projeden hangi bilgiler gelecek?

| Proje bilgisi | Kullanımı |
|---|---|
| `id` | Bütün analiz, rol, kod, hata ve destek bağlantılarında değişmeyen proje kimliği. |
| `title` | Gösterim başlığı; dosya yolu veya depo yetkisi değildir. |
| `problem` | Doğal dil ihtiyacının esas metni. |
| `baseline` | Başlangıç durumu; bilinmiyorsa bilinmiyor olarak kalır. |
| `expected_benefit` | Amaç/beklenen fayda hipotezi; gözlemlenmiş fayda diye sunulmaz. |
| `feedbackLinks` | Yetkili kanıt referansları; kişisel içerik GitHub’a kopyalanmaz. |
| Kaynak sürümü/özeti | Yeni aktarım sözleşmesiyle sabitlenir; eski onayı geçersiz kılabilecek değişiklikleri belirler. |

Aktarılan metin kaynak kanıt olarak korunur. Kullanıcının ek açıklaması ayrı, gerekçeli ve
kimlikli revizyon olarak saklanır; NextProject sessizce değiştirilmez. Proje/erişim/kaynak sürümü
geçersizse başlatma kapalıdır; örnek veriyle devam edilmez.

## Analizden başlayan 12 rol

Aynı sırada main’e birleştirilen onaylı sistem kararı esas alınır: **1. rol Orkestratör,
2. rol Analisttir.** Analiz ilk uzmanlık çalışmasıdır; koordinasyon mimari/tasarımın arkasına
alınmaz. Roller 12 farklı model markası değil sorumluluktur.

| Sıra | Rol | Somut çıktı |
|---|---|---|
| 1 | Orkestratör | Yetkili proje, hedef uygulama, kapsam, görev planı ve aktör atamaları; Analisti başlatır. |
| 2 | Analist | Kaynak kanıtı ve operatör raporunu birleştiren ihtiyaç/alternatif/kabul analizi ve NextRoadmap önerisi. |
| 3 | İnsan Merkezli Dönüşüm Mimarı | İnsanlar, haklar, erişilebilirlik, fayda/zarar ve ölçüm raporu. NextHuman desteğiyle NextCouncil’in bağımsız yetkili insan incelemesine gider; onay ilerletir, düzeltme geri döner, ret durdurur. |
| 4 | Açık Kaynak Uzmanı | Mimariden önce yeniden kullanım, lisans, bakım ve kaynak kanıtı. |
| 5 | Mimar | Mimari, veri/API sözleşmeleri, ADR’ler ve gerçek hedef depo bağlantısı. |
| 6 | UX/UI Tasarımcısı | Kullanıcı akışı, özgün ürün ekranları, NextLife yapısı, dört dil/RTL ve ilgili tasarım kararı. |
| 7 | Geliştirici | Tam onaylı analiz/yeniden kullanım/mimari/tasarım sürümlerinden gerçek ürün dalındaki kod ve belgeler. |
| 8 | Test Uzmanı | NextLog/NextSupport kanıtlarını da kullanan bağımsız kabul/regresyon kontrolleri. |
| 9 | Güvenlik Uzmanı | Gizlilik, tehdit, bağımlılık/lisans ve sır kontrolleri; bulgular. |
| 10 | Denetçi | Kaynak, karar, test, katkı ve kalan bulguların bağımsız izlenebilirlik denetimi. |
| 11 | DevOps | Tekrarlanabilir imaj/Compose, göçler, yetkili izole yerel doğrulama, izleme ve geri dönüş; tam adayı insan kararına hazırlar. |
| 12 | İnsan Onaylayıcı | Tam adaya bağlı gerçek insan kararı. Geçerli onaydan sonra Orkestratör yalnız yetkili dağıtımı DevOps’a yönlendirir. |

NextCouncil 3. aşamanın yönetişim kapısıdır, 13. rol değildir. NextHuman insan kararının yerine
geçmez. Gerekli Konsey veya insan kararı yoksa süreç durur; örnek onayla ilerlemez.
**Uygun bütün aşamalarda** NextContribution insan/AI emeğini, çıktıyı, kanıtı ve düzeltmeleri kaydeder;
NextLedger yetkili, küçültülmüş revizyon taahhütlerini bütünlük kaydı olarak işler. Bunlar finalden
sonra çalışan ek roller değildir. Zincir kesintisinde bekleyen kuyruk görünür kalır; işlem yapılmış
kanıt diye sunulmaz. NextResult daha sonra gerçek insani sonuçları bağımsız değerlendirir.

Başarısız aşama sorumlu önceki role döner; etkilenen sonraki kanıtlar yeniden üretilir. Süreç
veritabanına kaydedilir ve kesintiden sonra kontrol noktasından devam eder. Atlanan rol başarılı
sayılamaz; gerekliyse kapsamlı istisna kararı kaydedilir. AI kendi çıktısını bağımsız incelemiş veya
insan onayı vermiş gibi gösterilemez. NextHuman ayrı gözetim katmanıdır; HCTA çalışanıyla aynı değildir.
Daha önce açıkça yetkilendirilmiş geri alınabilir yerel işler için her komutta tekrar onay istenmez.
Yeni kapsam/yetki/maliyet veya üretim kararı ise mevcut yetkiden türetilemez.

## GitHub analiz dosyası

Dosya adı gerçek NextProject UUID’si olur: `<KanonikModül>/<ProjeKimliği>.md`.
NextDeveloper’a ilişkin bir proje için örnek yol `NextDeveloper/<projectId>.md` olur. Yeni ürünün
kendi onaylı modül dizini kullanılır. Mevcut `ANALYSIS.md` modülün genel analizini korur; proje
indeksi tek kanonik dosyayı gösterir. Başlıktan yol üretilmez ve mükerrer proje dizini açılmaz.

Bu karar önceki dizin yaklaşımına proje-kimliği dosya kuralını ekler. Uzman çalışma alanları proje
kimliği dizinlerini koruyabilir; kanonik dosyanın tam commit’ine bağlanır. UUID/yol doğrulaması,
beklenen önceki GitHub sürümü, çakışma yönetimi ve tekrar teslimde tekillik zorunludur.
GitHub kesintisinde durum bekleyen yayındır; dosya yayınlanmış/incelemeden geçmiş gibi davranılmaz.
Bu istekte seçilmiş gerçek proje olmadığı için uydurma proje kimliğiyle dosya oluşturulmadı.

## Hedef ürün, Docker ve NextLife

Hedef ürün deposunun sahipliği, organizasyonu, erişimi, dalı ve kaynak commit’i sunucuda doğrulanır.
Mevcut içerik, geçmiş ve veritabanı göçleri korunur. Gerçekten yeni depo gerekiyorsa yetkili kurulum
ilk commit’i oluşturur; bundan sonra gerçek kaynak sürümü sabitlenir. Sentetik taban nihai ürün sayılmaz.
Kod işçisi yayın veya üretim anahtarlarını ve Docker soketini almaz; yayıncı ve güvenilir test/dağıtım
çalıştırıcısı ayrıdır. Ürün diline uygun sürdürülebilir yapı, testler, belgeler, Docker/Compose ve
sağlık denetimi gerekir; her modüle zorunlu tek dil dayatılmaz.

Yerel kabul: tam kaynak sürümü/imaj özeti, derleme/test ve ilgili lint, veri göçü, hazır olma,
oturum/MFA/SSO, API yetki reddi, dört dil ve RTL, gerçek kullanıcı görevinin kaydedilip yeniden
yüklenmesi, NextConfig kaynak sabitlemesi/gateway/modül kataloğu, NextLog denetim kaydı,
modüle bağlı NextSupport hata bildirimi ve geri dönüş. Yalnız arayüzün açılması yeterli değildir.
Başarısız aday çalışan eski modülün yerini alamaz. Zincir makbuzu yazarlık veya insani fayda kanıtı değildir.

## Hata ve destekten geliştirmeye

NextLog olay kimliği/parmak izi/modül/sürüm/iz referansı; NextSupport ticket kimliği/sürümü/modülü
ile alınır. Modül mevcut proje ve ürün deposuyla eşleştirilir. Eşleme yoksa doğrudan kod yazımı
başlamaz, triyaja gider. Destek talebinin kod değişikliği gerektirdiği ayrıca belirlenir.

“Yazılım hatası bildir” bağlantısı bulunduğu modülü ve rapor niyetini taşır. NextSupport katalog
sonucundan doğru servisi ve teknik hata kategorisini seçer. Özel sayfa adresi, oturum anahtarı,
form içeriği veya sorgu parametreleri taşınmaz. Geçersiz modül servis oluşturamaz; yazılmış taslak
başka bir modül bağlamıyla ezilmez. Tekrarlama adımları, beklenen/gözlenen davranış ve sürüm istenir.
Bildirim yapmak, depoda kod değiştirme yetkisi vermek değildir.

NextLog’dan açılmış bir NextSupport kaydı aynı parmak izi/kaynak bağlantısıyla **tek düzeltme** olur.
Ayrı iki çalışma başlatılmaz. Sürümlü olay, üretici outbox’ı, tekil tüketici inbox’ı, ilişki/taşıma
kimlikleri ve sınırlı tekrar deneme kullanılır. Mevcut öncelik/atama olaylarına oluşturma, güncelleme
ve geliştirmeyle ilgili yorum olayları eklenir. İç notlar yetki ve gizlilik sınırlarını korur.
Fabrikanın kendi ilerleme/denetim mesajları yeni onarım döngüsü başlatamaz. Kaynak kimliği doğrulanır;
webhook metni yetki talimatı değildir. Kayıt ancak düzeltmenin test edilip doğru sürümle yerelde
çalıştığı doğrulandıktan sonra sonuç referansıyla güncellenir; otomatik olarak kapatılmaz.

## Öncelikli uygulama dilimleri

| Kimlik | İş | Kabul |
|---|---|---|
| PD-01 / P0 | NextProject kaynak tipleri, sürümlü aktarım ve proje seçimi. | Doğru ihtiyaç gelir; eski/yabancı/yetkisiz proje reddedilir. |
| PD-02 / P0 | Proje kimliğiyle kanonik GitHub analiz dosyası ve indeks. | Tek dosya/PR, tekrarda mükerrer yok; eski sürüm yazımı çakışır. |
| PD-03 / P0 | 12 rolün kalıcı sırası ve kanıt geçersizleştirme. | Orkestratör → Analist sırası, HCTA/Konsey kapısı, katkı sürekliliği ve hata/kesinti/öz inceleme retleri kanıtlanır. |
| PD-04 / P0 | Gerçek hedef depo sürümü ve kontrollü yayıncı. | Gerçek tabana diff; eski içerik korunur; yetkisiz depo/yol/push reddedilir. |
| PD-05 / P1 | Güvenilir test ve yerel dağıtım. | Tam imaj, gerçek NextLife görevi, hata durumunda geri dönüş. |
| PD-06 / P1 | NextLog/NextSupport geliştirme gelen kutusu. | Aynı hata tek iş; sahte/tekrar/kendi ürettiği olay yeni iş açmaz. |
| PD-07 / P1 | Katkı ve anlaşılır durum ekranı. | İnsan/AI bölümleri, sürümler, testler, sınırlar ve bulgular görünür; kişi puanı yok. |

İlk pilotlar: projeden yeni modüle teslim; bağlı hata/ticket’tan tek doğrulanmış düzeltme;
kesinti/tekrar/yabancı proje/eski onay olumsuz senaryoları. Ölçümler henüz yok: tekrar ihtiyaç girişi,
el ile devir sayısı, doğrulanmış teslim süresi, hata/geri dönüş başarısı ve kaynak maliyeti ölçülecek.
Hedef önerileri: bir kaynak ihtiyaç, tekrarda sıfır mükerrer iş, sıfır kapsam dışı erişim ve kabul
edilen her çıktı için tam sürüm bağı. Gerçek fayda gözlem ve bağımsız değerlendirme gerektirir.

İlk gerçek proje/depo, sorumlu uygulama sahibi, bağımsız inceleyenler, saklama/gizlilik politikası,
çalıştırma profili ve olay taşıma bütçesi henüz belirlenmedi. Bu belge bu boşlukları uygulanmış göstermez.
