# Next Human AI — insan faydası denetim analizi

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- Analiz ID: NHAI-A01, revizyon 1 — 29.11.2026.
- Durum: analiz fikri kullanıcı tarafından dokümantasyon için kabul edildi; mimari ve araştırma öneridir, uygulama yetkisi değildir.
- Proje klasörü: NextHumanAI, özel NextRoadmap. Bağımsız uygulama deposu, model seçimi, sorumlu araştırmacı ve bağımsız inceleyici henüz belirlenmedi.
- İlgili: [HCC-R01](../Human-Centered-Computing/HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.tr.md), [NextRoadmap yönetişimi](../NextRoadmap/ANALYSIS.md), [analiz şablonu](../templates/ANALYSIS.md).
- Atıf: isim, amaç ve analiz kararı kullanıcıya aittir; dokümantasyon ve aday değerlendirme tasarımı yapay zekâ desteklidir.

## 1. İnsan ihtiyacı ve amaç

Next Human AI; insan, yapay zekâ, otomatik sistem veya hibrit ekip tarafından yapılan herhangi bir işin gerçekten insan merkezli olup olmadığını değerlendirecek uzmanlaşmış yapay zekâ önerisidir. Birincil araştırma amacı **insan faydasıdır**; yapay zekâ verimliliği, tek başına uygunluk veya teknik doğruluk değildir. Kim faydalanıyor, ne kadar, hangi koşullarda, kim zarar görebilir ve iddia hangi kanıtla destekleniyor? Tasarımda beklenen fayda ile kullanım sonrasında gözlemlenen ve bağımsız doğrulanan fayda karşılaştırılır. Bilinmeyen fayda, kanıtlanmış fayda değildir.

## 2. Doğrulanmış mevcut durum ve boşluk

[NextAI](../NextAI/ANALYSIS.md) (blob 0793f56a0860a213ef57fbf7bed43a917038e7a3) sağlayıcıdan bağımsız genel yapay zekâ entegrasyonudur. [NextCouncil](../NextCouncil/ANALYSIS.md) (blob 46af8e94224716aba490632ef37d8406a2718d7a) önerilen insan inceleme ve karar iş akışıdır. HCC-R01 (blob 208fb7d7c72107e4f5fb4496229f934253e93980) çok disiplinli kanıt doğrulama ve denetim hızı deneylerini önerir. Next Human AI, bu araştırmanın yerine geçmeyen, yeni isimlendirilmiş uzman analiz konusudur. Çalışan bağımsız sistem, eğitilmiş model, doğrulanmış ölçütler veya kanıtlanmış insan faydası henüz yoktur.

## 3. Alternatifler ve yeniden kullanım

Manuel uzman incelemesi, deterministik kanıt ve hak kontrolleri, ayrıca yetkin insan gözetiminde bağımsız yapay zekâ destekli inceleme karşılaştırılır. Önce NextAI sağlayıcı bağlantıları, izinli modeller, bilgi getirme ve tekrarlanabilir kontroller incelenir; kanıta dayalı ihtiyaç doğarsa ince ayar ve özel model seçenekleri değerlendirilir. Kesin model sürümü, kullanım şartları/lisans, kaynak, maliyet, kaynak tüketimi, mahremiyet, erişilebilirlik ve bakım incelenmeden seçim yapılmaz. Belirli model veya sağlayıcı onaylanmamıştır.

## 4. Mimari ve sorumluluk

- NextAI: uygun yetkiyle yerel ve uzak modeller dahil genel yapay zekâ araçlarına erişim.
- Next Human AI: insan faydası araştırması, denetim politikası, risk sınıflaması, değerlendirme ve kanıta bağlı rapor oluşturma. Üretici insan, yapay zekâ veya sistem olabilir.
- NextAudit / NextSecurity: bağımsız teknik doğrulama, tekrarlanabilir test ve kaynak izleme.
- NextCouncil / İnsan Merkezli İnceleme Kurulu: yetkin bağımsız insan kararı, üst inceleme, düzeltme ve itiraz; Next Human AI kendi çıktısını onaylayamaz, yetkili insan yerine karar veremez.
- NextResult / NextVoice: gerçek sonuçlar ve etkilenen kişilerin geri bildirimi (zararlar dahil); HCTA ihtiyaç ve katılımcı alternatifleri; NextRoadmap plan ve karar ölçütlerini yönetir.

Akış: iş/çıktı + hedef yararlanıcılar + izinli kanıt → uzmanlık/risk ayrıştırması → insan faydası/zarar değerlendirmesi → bağımsız kontroller → denetim raporu → riske göre insan incelemesi → gerçek sonuç, düzeltme ve itiraz.

**Zorunlu rapor alanları** (sürüme özgü, izinli kanıt bağlantılarıyla):

1. İnsan ihtiyacı, fayda iddiası, yararlanıcı gruplar, başlangıç durumu, ölçülebilir beklenen fayda, gözlemlenen sonuç ve bağımsız doğrulama durumu.
2. Olası veya gerçekleşmiş zararlar, başka gruplara kayan yük, haklar, mahremiyet, güvenlik, adalet, erişilebilirlik, etkilenen gruplar ve önlemler; ciddi hak/güvenlik ihlalleri toplam fayda ile telafi edilemez.
3. Kanıt, kaynak, varsayım, eksik kanıt, ölçüm yöntemi, belirsizlik ve alternatif yorum; modelin ürettiği açıklama kanıt yerine geçmez.
4. İzlenebilirlik: çıktı sürümü, denetçi/sürümü, girdi ve kanıt referansları, deterministik kontrol sonuçları, süreler, karar gerekçesi, sonraki adım, sorumlu insan, inceleme/itiraz durumu.

Öneri sınıfları: **uygun**, **şartlı uygun** (somut düzeltme, sorumlu, doğrulama ve yeniden inceleme), **uygun değil** (engelleyici zarar veya karşılanmayan koşullar). Kanıt veya uzmanlık yetersizse ertele/üst incelemeye yönlendir; varsayılan olumlu öneri verme. Öneri insan onayı değildir. İnsan onaylı politika altında düşük riskli, geri alınabilir hazırlık otomatikleşebilir; önemli sonuç veya çözümlenmemiş orta/yüksek riskte yetkin bağımsız insan incelemesi gerekir. Geri alma, düzeltme ve itiraz korunur. Üretici ve denetçi ayrılır; modeller aynı fikirde olsa da bağımsız kanıt ve insan kontrolü gerekir. En az yetki, kanıt erişim kontrolü, veri minimizasyonu, saklama, erişilebilir rapor, yerelleştirme (İngilizce esas, Türkçe/Almanca/Arapça desteği araştırılacak) ve manipüle kanıt/otomasyon yanlılığına karşı kontroller uygulanır.

## 5. Önerilen iş sırası

1. Etkilenen kişiler ve bağımsız inceleyicilerle insan faydası rubriği/risk sınıflaması, göstergeler, başlangıç ölçümü, ölçüm dönemi, hak sınırları ve örnekler tanımlanır.
2. İnsan, sistem ve yapay zekâ çıktılarından sentetik test kümesi hazırlanır; görünürde faydalı ama gizli zararlı işler, kanıtsız iddialar, çatışan yararlanıcı çıkarları ve çok disiplinli hatalar bulunur.
3. Kör referans etiketleri, sabit model sürümleri ve önceden belirlenen ölçütlerle manuel, deterministik ve bağımsız yapay zekâ destekli inceleme karşılaştırılır; rapor anlaşılabilirliği ve düzeltme sınanır.
4. Ayrı uygulama yetkisinden sonra rapor arayüzü prototipi ve izinli NextAI, NextAudit, NextCouncil, NextResult entegrasyonları; yinelenen kanıt deposu yok.
5. Ayrıca yetkilendirilmiş pilotta gerçek fayda ve geri bildirim ölçülür, olumsuz bulgular kaydedilir ve rubrik düzeltilir. Bağımsız incelemeden önce yaygınlaştırma veya genelleme yapılmaz.

## 6. Kabul ve insan etkisi

Yararlanıcı sonuçları (ör. görev tamamlama, zaman yükü, erişim, güvenlik, itiraz edebilme), fayda/zarar dağılımı, kanıt geçerliliği, önemli hata tespiti, rapor anlaşılabilirliği, süre ve maliyet ölçülür. Beklenen, gözlemlenen ve doğrulanan fayda ayrılır. Onaylı sentetik örneklerde tüm yerleştirilmiş kritik engellerin tespiti/üst incelemeye aktarılması, kanıtsız doğrulanmış fayda iddiasının olmaması, tek başına yapay zekâdan önemli karar onayının çıkmaması, eksik kanıtın doğru ele alınması, izlenebilir düzeltme ve manuel başlangıç ölçümüne kıyasla önceden belirlenen marj içinde önemli hata tespitinin kötüleşmemesi gerekir. Denetçi zamanındaki düşüş hipotezdir, insan faydasının kanıtı değildir. Eşikler, örneklem ve belirsizlik deney öncesi tanımlanır. Gerçek fayda henüz ölçülmedi.

## 7. İnceleme ve karar

Kullanıcı Next Human AI adını verdi ve yapay zekâ veya sistem tarafından yürütülen işlerin insan faydasını denetlemeyi ana amaç olarak belirledi; analiz fikri yol haritasına yazılması için kabul edildi. İnsan tarafından üretilen işler de aynı ölçütlerle değerlendirilir. Model/mimari ayrıntısı, bağımsızlık düzeni, ölçüm eşikleri, bağımsız depo oluşturma ve uygulama ayrıca incelenecek/yetkilendirilecek. Bağımsız inceleyici ve depo sorumlusu henüz atanmadı. HCC-R01 ve eski proje kararları korunur.

## 29.11.2026 mimari açıklaması — NextHuman ile önerilen ilişki

Kurucu bağımsız insan merkezli yapay zekâ yapısı istedi. [NextHuman](../NextHuman/ANALYSIS.tr.md) üst mimari ve koordinasyonu önerir; NHAI-A01 uzman insan faydası araştırma/değerlendirme yönteminin esas kaydıdır. Bu ilişki incelemeye sunulan öneridir; isim değiştirme, yerine geçme veya ikinci rakip uygulama değildir. NextAI ortak teknik yapay zekâ katmanı olarak kalır; karar yetkisi yetkin bağımsız insanlardadır. Mevcut araştırma kararları ve ayrı uygulama yetkisi gereksinimleri değişmez.


## 2026-12-01 — NH-P01

Uzmanlık araştırması korunarak [NextHuman NH-P01](../NextHuman/LOCAL-AI-PILOT.tr.md) Docker pilotuna uygulanır. İlk model Qwen3-8B-GGUF, motor llama.cpp; AnythingLLM isteğe bağlı arayüz/bilgi getirme adayıdır. Etkililik kanıtlanmadı; kabul ölçütleri değişmedi. Manuel ve deterministik kontrollerle kıyaslanır, eksik kanıt insana yönlendirilir.

## 2026-12-01 — NC-NH-01: Kurul raporlarının hedefi

Uzman değerlendirme yöntemi, NextCouncil’ı destekleyen yapay zekâ sistemi NextHuman tarafından kullanılır. Üretilen her denetim raporu ve uzman bulgusu ilgili NextCouncil vakasında tutulur ve yetkili insan kurul üyelerine sunulan tek, sürümlenmiş, kanıt bağlantılı rapora katkı sağlar. Kaynak bulgular, belirsizlik, karşı kanıtlar ve aşama geçmişi korunur; insan kurulunun kendi raporu ve kararı yapay zekâ önerilerinden ayrıdır. Yapay zekânın tek başına onayı veya uygulama yetkisi yoktur. Bkz. [NC-NH-01](../NextCouncil/ANALYSIS.md).

## 09.12.2026 — Açıklanabilir Human AI yapım yol haritası

Öneridir; geliştirme onayı değildir. [Next Agora tartışması](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/governance/digital-and-ai-governance/human-ai-oversight/README.tr.md). NextHuman üst yapı, NextAI sağlayıcı bağlantısı, NHAI-A01 ise uzman denetim ve insan faydası yöntemi olarak kalır.

1. **Amacı ve sınırları belirle.** Belge inceleme gibi düşük riskli bir akış seç. Kim etkileniyor, başlangıç durumu ne, hangi faydayı bekliyoruz, hangi zarar ve veri paylaşımı kabul edilemez? Sorumlu insanı belirle.
2. **Dil modeline ihtiyaç duymayan açıklanabilir çekirdeği kur.** Sürümlü kurallar ve işlem durumları kullan: öneri → kanıt kontrolü → gerekiyorsa onay → uygulama → bağımsız doğrulama → etki ölçümü. Hangi kuralın ve kanıtın kararı değiştirdiğini kayda geçir. Durdurma, düzeltme ve geri alma yolları olsun.
3. **Yetkiyi uygula, bilinçli onayı mümkün kıl.** İşlem araçlarına yalnız yürütücü erişsin. Onay, belirli işleme, hedefe, sürüme ve süreye bağlı olsun. Önemli değişiklikte yeni onay al. İnsan kısa bir gerekçe, etki, belirsizlik ve seçenekler görsün; onaylayabilsin, reddedebilsin veya erteleyebilsin. NextCouncil ve NextAudit ile bağlantılar tasarım önerisidir.
4. **Yardımcı modelleri sonradan bağla.** NextAI üzerinden önce bir sağlayıcı ekle. Yardımcı, yetki veya onay değil, yapılandırılmış öneri üretsin. Kaynakları ve işlem sonucunu bağımsız kontrol et. Kanıt eksikse dur ya da insana ilet. Sağlayıcı kapandığında çekirdek çalışmaya devam etsin.
5. **İnsan faydasını NextResult ile ölç.** Önce başlangıç durumunu kaydet, sonra insanların deneyimiyle birlikte neyin değiştiğini ölç. Kimin yükü arttı, kim fayda gördü, etkiyi ne kadar bu işe bağlayabiliyoruz? Bulgulara göre iyileştir, durdur veya ayrı onayla yaygınlaştır.

### Açık kaynak: neyi alır, neyi kendimiz yaparız?

- [Open Policy Agent](https://github.com/open-policy-agent/opa): sürümlü yetki kuralları ve karar kayıtları için ilk aday. Yetkiyi fiilen uygulama ve doğru onayı arama sorumluluğu yürütücüde kalır.
- [OpenTelemetry](https://opentelemetry.io/docs/): olayları birbirine bağlamak için aday. İz kaydı, iddianın doğruluğunu veya insana faydayı kanıtlamaz. Hassas telemetriyi toplamamayı veya maskelemeyi planla.
- [InterpretML EBM](https://interpret.ml/docs/ebm.html): öğrenme gereken dar ve yapılandırılmış bir görev için açıklanabilir model adayı. Kendi özellik katkılarını gösterir; başka bir dil modelini açıklamaz ve nedensellik kanıtı değildir.

**Bizim geliştireceğimiz:** İnsan faydası ölçütleri, kanıt ve işlem kaydı şeması, erişilebilir onay ekranı ve itiraz/düzeltme akışı. Adayların lisansı, sürümü ve maliyeti seçilmeden önce incelenir. Sınama, geliştirme adımlarının yerine geçmez; her adımın bir sonraki aşamaya geçiş koşuludur.

## Ortak çalışma: İtiraz edebilmek ve fikir önermek

Human AI yalnızca emirleri yerine getirmez. Önemli bir hata, kanıtsız varsayım veya daha iyi bir seçenek görürse kendiliğinden söyleyebilir. Neye itiraz ettiğini, kanıtını, belirsizliği ve varsa alternatifini açıklar. İnsan ve yapay zekâ önerileri aynı kanıt ölçütüyle tartılır; bir fikri kimin söylediği onu doğru veya değersiz yapmaz. Anlaşmazlık çözülmezse görünür kalır. Önemli eylemi onaylama yetkisi insandadır; bu, insanın görüşünün kendiliğinden doğru sayılması değildir. Kararı değiştirecek noktayı öne çıkar; diğer öneriler insanı bölmeden incelenebilsin. Araştırma için başlangıç: [Buçinca ve arkadaşları, yapay zekâya aşırı güven](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml).

[Ücretsiz yapay zekâ, API ve araştırma kredisi seçenekleri](ZERO-SPEND-OPTIONS.md). İlk sürümün zorunlu ücretli bağımlılığı olmamalı.

## 10.12.2026 — İnsan gelişimi ölçütü

İlk sürüm önerisine isteğe bağlı öğrenme akışı ekle: kişi önce dener, yapay zekâ ipucu, farklı açıklama veya görsel sunar, kişi sonra öğrendiğini kendi cümlesiyle anlatır ya da yeni bir örneğe uygular. Doğrudan görev desteğiyle öğrenme modu arasında seçim olsun. Birlikte bitirilen işi, bağımsız beceri gelişiminden ayrı ölç. Başlangıç düzeyi, aynı yeterliğe ulaşma süresi, gecikmeli hatırlama ve desteksiz yeni görev karşılaştırılsın. Hız artışını hipotez, erişilebilirlik ile bağımlılığı ayrıca izlenecek sonuçlar olarak ele al. [Next Education](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/human-centered-education/README.tr.md). Bu öneri uygulama onayı değildir.

### Murat’ın ifadesi

> “İnsan yapay zeka birlikte çalışıp insan da insan öğrenimi de gerçekleşiyorsa, bu bir insan merkezli yapay zeka olarak değerlendirilebilir, değerlendirilebilir. Çünkü diğer ölçütler de var. Ama sadece yapay zeka kullanılıyor ve insan gelişimi yoksa burada yapay zeka sadece bir araçtır. İnsan merkezli bir yapay zeka değildir.”

Bu görüş, öğrenme hedeflenen ortak çalışma için bir sınama önerisidir; insan gelişimi diğer ölçütlerin yerine geçmez.
