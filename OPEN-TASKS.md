# Açık görevler · NextLife

Bu liste, mevcut modül analizlerinin yerine geçmez; işleri ve insan onay sırasını gösterir. Her işte kapsamı, sonucu, test kanıtlarını ve incelenen sürümü Murat Delen'e sun. Murat o sürümü açıkça onaylamadan sonraki aşamaya geçme. Maddi değişiklikte yeniden onay al. Taslak, test başarısı, PR veya birleştirme tek başına aşama onayı değildir.

## NL-00 · NextMonitor · Birinci öncelik

Durum: **Açık — öncelik 1; yerel pilot.**

[Yol haritası: kurumsal kurulum, modül yönetimi ve otomatik güncelleme](NextMonitor/INSTITUTIONAL-DEPLOYMENT-ROADMAP.tr.md).

- Her modül bağımsız servis ve veri sahibi olarak kalsın. NextMonitor modül ve ortam bazında açık/kapalı isteğini, gerçek sağlık ve kullanılabilirlik durumunu, zorunlu bağımlılıkları ve son işlemi göstersin.
- Yetkili operatör modülü başlatıp durdurabilsin. İşlem veriyi veya Docker hacimlerini silmesin, diğer modülleri otomatik kapatmasın. Durdurmanın bağımlılara etkisini önceden göster; kritik ortak servislerde güvenli duruş ve ayrı onay olmadan ilerleme. İzleme arayüzüne sınırsız Docker yetkisi verme.
- Kabul: Yerelde seçilen bir modülü durdur, ilgili olmayan ikinci modülün çalışmaya devam ettiğini kanıtla, sonra ilk modülü yeniden aç ve sağlık durumunu doğrula. Yetkisiz işlemi reddet ve sonucu denetim kaydına bağla. Murat'ın sürüme bağlı onayı olmadan kapsamı genişletme.

### NextMonitor: modül ayrıntıları ve eksik kurulum

- Kart tıklaması ayrıntıyı açar/kapatır; servis işlemi ayrı düğmededir. NextAI kartında yetkili sağlayıcı/model durumu, son çağrılar ve hata kodları var; Mac'te Chrome üzerinden doğrulandı. Ayrıntılı verisi olmayan modül bunu açıkça söyler. Canlı başlatma/durdurma henüz bağlı değil.
- Hedefte mevcut ve onaylı kurulum varsa **Başlat** yalnızca o modülü çalıştırır. Eksikse **Kur ve başlat**, izinli NextConfig envanterindeki GitHub deposunun onaylı commit'ini ve sabitlenmiş Docker tarifini kullanır. Rastgele URL, keyfî komut veya otomatik `main` çalıştırma yok; depo görünürlüğü değiştirilmez. Kullanıcı tarafından yetki verilen kapsam ve ortam önceden belirlenir; gizli değişkenler GitHub'a gitmez.
- Önkoşul/bağımlılık ve kaynak kontrolünden sonra yalnızca hedefi kur, sağlık kontrolü geçmeden **Açık** gösterme. Arıza nedenini ve son kontrolü kaydet; önceki sürümü ve veri hacimlerini koru. Durdurma veriyi silmez. İlk kabul: veri içermeyen iki yerel test modülüyle eksik kurulum → başlatma → durdurma → yeniden başlatma; ikinci modülün etkilenmediğini ve yetkisiz komutun reddedildiğini doğrula.

## NL-01 · NextAI + NextShield · Kurum dışı veri sınırı

Durum: **Açık — ilk yerel doğrulama.** [NextAI](NextAI/ANALYSIS.md) · [NextShield](NextShield/ANALYSIS.md).

- NextEthics kuralı belirler; NextShield kurum sınırında maskeleme ve kontrollü geri yüklemeyi uygular; NextAI izinli modeli seçen tek kapıdır. Yerel modeller kurum içinde çalışır; Gemini, Anthropic ve OpenAI harici sağlayıcı olarak ayrı ayrı doğrulanır ve yetkilendirilir.
- Harici çıkıştan önce birleştirilmiş istemi, sohbet geçmişini, eklerden çıkarılan metni, getirilen bağlamı, araç çıktılarını ve gerekli üstveriyi denetle. Ham kişisel veri, eşleştirme sözlüğü, anahtar, tanımlayıcı dosya adı ve ham günlükler dışarı çıkmaz. Maskeleme anonimleştirme değildir; bağlamdan kimlik çıkarılabiliyorsa, sınıflandırma belirsizse veya filtre erişilemiyorsa harici istek gönderilmez. Aynı kural tekrar denemeye, geri dönüş sağlayıcısına ve CLI yoluna da uygulanır.
- Harici yanıtı denetle; geçerli yer tutucuları yalnızca aynı işlem bağlamında, yetkili kullanıcı için kurum içinde geri yükle. Bilinmeyen belirteç veya yanlış bağlamda geri yükleme yapılmaz.
- Kabul: Önce sentetik girdiler ve sahte sağlayıcı ile gerçek dışarı giden gövdeyi doğrula; geçerli geri yüklemeyi, yanlış oturumu, dolaylı tanımlanabilirliği, filtre kesintisini, ek/araç içeriğini ve alternatif sağlayıcı yolunu test et. Yetkili insan onayı olmadan harici sağlayıcıyı gerçek kurum trafiğine açma.

### Yerel pilot kanıtı · 2026-12-11

- NextAI: 39/39 Java testi geçti. Sahte harici sağlayıcıya maskeli gövde, yerel geri yükleme ve filtre yokken çağrının bloke edilmesi doğrulandı.
- NextShield: 11/11 ağsız sentetik test geçti. Başka oturumda geri yükleme reddi ve oturum silme doğrulandı.
- NextRole: Katalogdaki `UI_ONLY` durumu eski ayrıştırıcıda yerel servisi durduruyordu. Meta veri uyumluluğu Mac'te düzeltildi; 12/12 test, mevcut 47 modül/239 izin kataloğu ve hizmet sağlığı doğrulandı. Kullanıcı rolleri değiştirilmedi.
- NextAI ekranında Gemini CLI bağlantısı, yalnızca model çağrılarına açık yerel köprüyle yeniden yanıt verdi. Canlı denemede tamamen kurgusal veriler kullanıldı; model maskeli adres belirtecini yansıtmayı reddetti. Bu canlı deneme geri yüklemeyi göstermedi; geri yükleme sahte sağlayıcı testinde doğrulandı. Gerçek kurum verisiyle harici kullanım veya üretim onayı yok.

## NL-02 · NextHuman + NextHumanAI · Gemini pilotu

Durum: **Sırada — NL-01 onayı gerekli.** [NextHuman](NextHuman/README.md) · [NextHumanAI](NextHumanAI/README.md).

- NextHuman insan faydası ve hak ölçütlerini tutar. NextHumanAI yetkili görevi yürütür ve tüm model çağrılarını NextAI üzerinden yapar; pilot model Gemini. Gemini altyapı kurallarını değiştirmez, onay vermez ve NextShield'ı atlamaz.
- Kabul: Sentetik bir NextAgora görevinde kanıt, itiraz, belirsizlik ve insan onayı durumlarını ayrı göster. Maskeleme yolunu ve salt okunur modda yazma olmadığını doğrula. Sonucu Murat'a sun.

## NL-03 · NextDeveloper · Basit proje odaklı analiz akışı

Durum: **Sırada — NL-02 onayı gerekli.** [NextDeveloper](NextDeveloper/ANALYSIS.md) · [Analist sözleşmesi](NextDeveloper/ANALYST-INTEGRATION.md) · [NextProject](NextProject/ANALYSIS.md).

- Tek giriş bir NextProject projesidir: doğrudan açılmış olabilir veya NextVoice'tan doğabilir. Projeyi seç; yetkili ve sürümü belli NextAgora, NextVoice, NextSupport bilgilerini gerektiğinde birleştir. AI sorun, seçenekler, riskler, insan faydası ve kabul ölçütlerini içeren taslak analizi üretir.
- İnsan raporu değerlendirir, düzeltir ve belirli sürümü onaylar. Son analiz NextRoadmap'te mevcut kanonik konumda, proje adı ve sabit proje kimliğiyle görünür; aynı iş için ikinci kayıt açılmaz. Yazılım işi NextDeveloper teslim akışına; yazılım dışı iş NextProject yürütüm akışına yönlenir.
- Kabul: Yerel NextLife ekranında bir kurmaca proje ile taslak → insan düzeltmesi/onayı → NextRoadmap → türüne göre yönlendirme sınanır. Onaysız, eski sürümlü veya erişimi kaldırılmış çıktı ilerlemez.

## NL-04 · NextProject · Tüm proje türlerinin yürütümü

Durum: **Açık — seçenek analizi.** [NextProject analizi](NextProject/ANALYSIS.md).

- Yazılım, sosyal dönüşüm ve saha/doğa projeleri için ortak yaşam döngüsü: amaç, sorumlular, aşamalar, görevler, riskler, onaylar ve NextResult ile gerçek insan etkisi. Yazılım ayrıntılarını NextDeveloper'a bırak.
- Mevcut ürün, açık kaynak uyarlaması (ör. mevcut analizdeki OpenProject adayı) ve özgün geliştirmeyi; lisans, işlev, veri sahipliği, bakım, erişilebilirlik, yerel kurulum ve maliyet yönünden karşılaştır. Seçim yapılmış değildir; insan kararıyla seçilen çözümü en az bir yazılım ve bir yazılım dışı senaryoda dene.

Bu kayıt yerel veya canlı dağıtım, kişisel veri paylaşımı ya da üretim yetkisi vermez. GitHub ve Mac eşitliği incelenen commit ile doğrulanır; yerel değişiklikler korunur, zorla üzerine yazılmaz.
