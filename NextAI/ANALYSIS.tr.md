# NextAI — mevcut durum ve gelecek analizi

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- NAI-A01 ve NA-01/NA-02 korunur; 27 Kasım ilk analiz, 29 Kasım 2026 ek analiz.
- Murat Delen'in 29 Kasım kararı: **NextAI bütün NextLife sisteminin ortak yapay zekâ katmanıdır.** Yalnız sohbet ekranı veya tek sağlayıcı değildir.
- Durum: Öneri/analiz, P0. İnsan sorumlusu, bağımsız inceleme ve ayrı uygulama onayı gereklidir.

## Geçmiş kararlar ve mevcut durum

8–12 Haziran 2026 önceki çalışmalar: veri, log, belge ve süreçleri analiz eden ortak AI. V1 belge/log özeti, tablo analizi, dashboard açıklaması ve doğal dilde rapor; V2 anomali, tahmin, uyarı, görev önerisi ve kurumsal asistan. Ollama yerel çalışma, Open WebUI, RAG, GHCR imajı ve kalıcı veri konuşuldu. 11 Eylül kurumsal ekosistem kararı: tüm uygulamalara arama, soru-cevap, özet, içerik üretimi, analiz, süreç önerisi; NextRole yetki sınırı, insanın son kararı; NextAI oy kullanamaz, sonucu değiştiremez, yetki üretemez. NextVoice insanın geri bildirimini alır, NextAI analiz eder; NextVote ve NextApproval insan kararını yürütür.

- [NextAI-Core](https://github.com/muratdelen/NextAI-Core) Open WebUI'dan türemiş; [README](https://github.com/muratdelen/NextAI-Core/blob/HEAD/README.md) Ollama/OpenAI uyumlu API'leri, sohbet, araçlar ve RAG'i tanımlar. Python paket adı Open WebUI. [Lisans](https://github.com/muratdelen/NextAI-Core/blob/HEAD/LICENSE) markalama koşullarına ve sınırlı istisnalara sahip; [lisans geçmişi](https://github.com/muratdelen/NextAI-Core/blob/HEAD/LICENSE_HISTORY) korunmalıdır. Kurumsal yeniden markalama serbest varsayılmaz; gerçek revizyon, koşullar ve gerekli izin bağımsız incelenir. Lisansa uygun ayrı arayüz veya özgün NextAI arayüzü değerlendirilir. Kaynak veya lisans değiştirilmedi.
- [NextLife compose](https://github.com/muratdelen/NextLife/blob/HEAD/docker-compose.yml) GHCR NextAI-Core (varsayılan latest), Ollama latest, varsayılan çevrimdışı çalışma, yerel Ollama bağlantısı ve kalıcı hacimler tanımlar. Bu çalışan üretim veya dış bağlantı izolasyonu kanıtı değildir. Sabit imaj özeti, model lisansları, yayın, güvenlik ve entegrasyon doğrulanmalı.
- [Framework](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAI) ve [kişisel uygulama](https://github.com/muratdelen/NextLife/tree/main/apps/NextAI) ortak hizmet tasarımını içeriyor; kaynak aktarımı/çalışan HCC ürünü doğrulanmadı. NextDeveloper'ın başlangıçta kendi sağlayıcı sözleşmesi vardır; ortak sözleşmeye uyumlu, ayrı onaylı geçiş yapılır. Tam kaynak blob kimlikleri İngilizce analizde kayıtlıdır. Eski modül adlandırma kararları bu analizle değiştirilmez.

## Ortak yapay zekâ merkezi

Tüm yetkili modüller NextAI'nin ortak sürümlü API/SDK veya olay sözleşmesini kullanır. NextAI görev, istem/şablon ve sürüm, sağlayıcı/model yetenek kaydı, izin ve maliyet politikası, model seçimi, RAG/araç erişimi, çıkarım, yapılandırılmış sonuç, kaynak ve belirsizlik, kullanım ölçümü sağlar. Tek mantıksal merkez, birden fazla yerel/bulut/hibrit model ve fiziksel kurulum olabilir. Merkezi kurum yalıtımlı ve kuruma özel bağımsız çalışma desteklenir. Dil, yetenek, kalite, veri sınıfı, gecikme, maliyet ve erişilebilirliğe göre izinli modeller kullanılır. Yetkisiz sağlayıcıya otomatik geçiş yapılmaz; insan ve deterministik alternatifler korunur.

**Yetki ve veri:** NextID kişi/grup/servis kimliğini, NextRole kurum/kaynak/işlem yetkisini, NextConfig kurum ayarı ve gizli değer referansını yönetir. Her çağrı kimlik, kurum, amaç, yetki, veri sınıfı ve bütçeyi sunucuda denetler. İstem üzerinden yetki üretilemez; RAG, önbellek, ajan ve canlı akış dahil kurum yalıtımı. NextKnowledge/NextDocs/NextSearch/NextData/NextStorage kendi verisine sahip kalır; yalnız yetkili kaynak erişilir; kaynak/sürüm ve belirsizlik görünür. Kaynak kaldırılınca izinli türev kopyaların silinmesi; veri minimizasyonu, redaksiyon, izinsiz dış aktarım/eğitim yok. Model sağlayıcısının veri kullanımı, saklama ve maliyet politikası onaylanır. İstem enjeksiyonu, sahte kimlik ve güvenilmeyen içerik araç yetkisi veremez. İzole araç çalıştırma, hedef serviste kontrol, sonuç doğuran işlem için insan onayı. Model ve kurum erişimleri gerektiğinde iptal; gizli değerler veya ham kişisel veri günlüklere yazılmaz.

**Modüllerle ilişki:** NextVoice geri bildirimleri analiz ettirir; NextTask/NextProject görev ve proje önerileri; NextDocs/NextKnowledge/NextSearch kanıtlı cevap; NextData/NextView tablo ve gösterge açıklaması; NextLog/NextMonitor hata analizi ve çözüm önerisi; NextFlow/NextIntegration onaylı adımlarda AI kullanır. NextVote görüşleri özetletebilir, oy ve karar insanda kalır. NextApproval inceleme desteği alabilir, AI onay veremez. Diğer tüm modüller ortak sözleşmeden faydalanabilir; modülün iş kuralı ve veri sahipliği değişmez.

NextDeveloper insan/yapay zekâ yazılım üretimi ve güvenli çalışma ortamını yönetir. NextCode kaynak kodun sahibidir. **Next Human AI** ise insan faydasını ve zararı değerlendiren ayrı uzman araştırma/denetim işlevi; NextAI altyapısını izinle kullanabilir ama değerlendirme politikası ve bağımsız kanıt yolunu korur. Üreten yapay zekâ kendini onaylayamaz; ikinci model kullanmak tek başına bağımsızlık kanıtı değildir. NextAudit/NextSecurity bağımsız teknik/kanıt kontrolleri, NextCouncil/insan yetkililer karar, NextResult gerçekleşen insan faydasını ölçer.

**Sözleşme:** görev/kurum/modül/aktör, amaç/yetenek, izinli kaynaklar, veri sınıfı ve bütçe, zaman aşımı, sonuç şeması, kaynak ve model sürümü/belirsizlik. İnsan düzeltme, reddetme, durdurma ve iptal yapabilir; sınırlı yeniden deneme/idempotency, kesinti ve kısıtlı durum açık gösterilir. Yerel kısıtlı veri buluta gönderilmez. İngilizce varsayılan, Türkçe/Almanca/Arapça, erişilebilir arayüz.

## Yol haritası ve kabul

1. P0: Core sürüm/lisans/markalama, imaj özeti, SBOM, sağlayıcı yetenekleri, güvenlik ve kurum veri akışlarını incele. Lisansa uygun Open WebUI arayüzünü, özgün NextAI API/arayüzünü, Spring AI/minimal adaptör ve Ollama/diğer yerel runtime seçeneklerini karşılaştır. Model bazında lisans, veri kullanımı, kalite, maliyet, GPU/bellek/enerji, bakım. Son seçim veya abonelik yok.
2. P0: ayrı geliştirme yetkisi sonrası mock ve iki farklı izinli model adaptörüyle ortak sözleşme testi; kurum izolasyonu, dış aktarım yok, izin atlama/prompt enjeksiyonu/araç kötüye kullanımı, model yetenek farkı, timeout/bütçe, iptal, güvenli fallback ve insan onayı. AI oy veya onay veremez. Gerçek veri önce bağımsız hak/güvenlik incelemesi.
3. V1 önce: belge/log özeti, tablo ve dashboard açıklama, kaynaklı arama/cevap ve rapor. V2 sonra: güvenilirlik testinden geçen anomali/tahmin/uyarı/görev önerisi/asistan. Elle veya deterministik çözümle karşılaştır, kaynak doğruluğu, uydurma bilgi, yanlış alarm, insan düzeltmesi ve işlem tamamlama, dil/erişilebilirlik, offline dayanıklılık, maliyet ve kaynak tüketimi.
4. NextResult ile insan faydası: kullanıcı ve personelin kazandığı zaman, doğru tamamlanan iş, hata ve yeniden çalışma azalması, karar/denetim yükü, gizlilik ve hak riskleri. Başlangıç değeri, ölçüm penceresi, kesin eşik ve bağımsız inceleyici önceden belirlenir. Üretilen cevap veya token sayısı insan faydası sayılmaz; zararı ve belirsizliği kaydet, çözülememiş güvenlik/hak ihlali kabul etme.

**Sonuç:** Eski kararlar ve mevcut Core korunarak tüm sistemin ortak AI katmanı tanımlanmıştır. Yalnız analiz; hiçbir model indirilmedi, sağlayıcı seçilmedi, hizmet/abonelik açılmadı, kod/izin/kurulum değişmedi; çalışma ve fayda doğrulanmadı.

## 01.12.2026 — NV-A02 sorumlu geri bildirim otomasyonu

[NextVoice NV-A02](../NextVoice/LIFECYCLE-AND-BENEFIT.tr.md), merkez/temsilci desteğinden açıkça devredilmiş düşük riskli rutin otomasyona geçişi planlar; insanın sorumluluk, etik, istisna ve iyileştirmeye odaklanmasını amaçlar. Ortak NextAI API'si, kurum onaylı NextConfig politikası ve hedef modüllerde aktör/işlem/kaynak kontrolleri kullanılır. Önce sınıflandırma, benzer kayıt, birim/proje önerisi ve kaynaklı taslaklar; sonra doğruluk, fayda, inceleme yükü, itiraz, maliyet ve zarar ölçümlerine göre sınırlı yürütme değerlendirilir.

Güvenilmeyen geri bildirim/ek/iç not araç kullanımı veya dış veri aktarımı yetkisi vermez. Hak/güvenlik riski, hassasiyet, belirsizlik, itiraz ve politika hataları sorumlu insana yükseltilir. Model yetki veremez, proje bütçesi/başlangıcını onaylayamaz, kullanıcı kapatma onayını taklit edemez, kullanıcı adına puan üretemez veya kendi faydasını doğrulayamaz. Rutin işlemlerde örneklem denetimi, insanın durdurma/değiştirme yetkisi, manuel geri dönüş ve bağımsız sonuç incelemesi gerekir. Kaynak/model/politika sürümü ve insan/AI/karma yöntem izlenir. Bu belge sağlayıcı, sayısal otonomi eşiği veya otomatik canlı işletim yetkisi değildir; ortak katman ve NextDeveloper geçiş sınırları korunur.

## 01.12.2026 — yetkilendirilmiş yerel uygulama

[Uygulanan alt kapsam, kaynaklar ve gerçek testler](../NextVoice/LIFECYCLE-IMPLEMENTATION.md). Proje adayı bağlantısı, kullanıcı kapatma/fayda beyanı ve NextResult aktarımı yerel pilot olarak çalışıyor. NextAI yalnız öneri/insan onayı modunda; model bağlantısı kullanıcının kararıyla sonra yapılacak. Önceki analiz kayıtları tarihsel planları korur; ileri aşamalar uygulama kanıtında açıkça ayrılmıştır.

## 2026-12-01 — NH-P01

ChatGPT/Codex, Gemini ve yerel llama.cpp/Qwen erişimi ortak NextAI sözleşmesinde değiştirilebilir sağlayıcılar olarak planlanır. Masaüstü uygulama erişimi otomatik API yetkisi değildir. NextHuman bağımsız denetim politikalarını ve raporlarını korur. Compose profilleri ve isteğe bağlı AnythingLLM için [NH-P01](../NextHuman/LOCAL-AI-PILOT.tr.md). Mevcut Core ve adaylar korunur; uygulama yetkisi verilmez.

## 02.12.2026 — Docker öncelikli sağlayıcı altyapısı

[NLF-A04](../NextLife-Framework/DOCKER-FIRST-INFRASTRUCTURE.tr.md): NextAI ortak sağlayıcı bağımsız API'dir; Intel iMac 128 GB RAM ve AMD 16 GB VRAM bildirilmiş, Docker CPU varsayılan; native Metal yalnız doğrulanırsa API istisnası. Model, RAG, belge ve izole Jupyter adayları merkezi analizde; NH-P01 Qwen3-8B ilk benchmark korunur. Sunucu envanteri ve lisans incelemesi bekliyor; model bağlantısı açılmadı, izinsiz bulut fallback yok.
