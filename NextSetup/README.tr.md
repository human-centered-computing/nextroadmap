# NextSetup: ilk kurulum ve ilk yapılandırma

[Türkçe](README.tr.md) · [English](README.md)

**Hedef:** NextLife ilk kez kurulurken profil, alan adı, ilk kimlik/yetki ayarları ve aşamalı modül dağıtımı tek yerde, NextSetup’ta yönetilir. [Yayımlanan kurucu girişi](https://human-centered-computing.github.io/NextSetup/) yalnızca Docker hazırlığını anlatır ve geçici yerel NextSetup’ı açar; profil sorularını tekrarlamaz.

## Kurulum akışı

1. **Profil ve alan adı seç.** Kurumsuz Default profili `muratdelen.com` önerir; kullanıcı yetkili olduğu başka bir alan adı yazabilir. Yetkili NextConfig profilleri, kurumun alan adını ve ilk ayarlarını yetkili kaynaktan getirir; yeniden yazdırılmaz. Kullanılabilir profil listesi yetkili kaynağa dayanır; erişilemeyen veya pasif profil kurulum başlatmaz ve sessizce Default’a düşmez.
2. **Kurulum üç aşamalıdır.**
   - **Aşama 1 — En küçük çalışan sistem:** NextDesign’ın sağladığı hazır NextLife arayüzü ile NextID, NextRole ve NextLog; ağ yönlendirmesi için Gateway, veri için PostgreSQL. NextDesign zorunlu arayüz bileşenidir, 16 kullanıcı modülüne ek bir modül olarak sayılmaz. Önce bu paket kurulur, NextSetup’ın seçilen alan adından ürettiği NextLife adresinde sayfa, NextID girişi ve yalnızca kurulu ve yetkili modüllerin menüsü doğrulanır. İkinci veya üçüncü aşamanın imajları önceden indirilmez.
   - **Aşama 2 — Varsayılan modüller:** Çekirdek hazır olduğunda kullanıcıya “Kalan varsayılan modülleri kurmak ister misiniz?” sorulur. Bu seçim [ortak 16 modüllük paketin](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) çekirdek dışındaki 12 modülüne uygulanır; atlanabilir.
   - **Aşama 3 — Ek modüller:** Yalnızca kullanıcı tarafından seçilen, uyumlu ve yetkili katalog modülleri ayrı onayla kurulur; hiçbiri otomatik seçilmez. Kullanıcı şimdi atlayabilir ve daha sonra NextMonitor’dan ekleyebilir.
   - Profil her üç aşamanın alan adı ve ayarlarını belirler; kurum ve Default arasındaki fark modül paketinin kapsamı değil, yapılandırmadır. Başarısız ya da atlanan sonraki aşamalar çalışan çekirdeği kapatmaz.
3. **İlk ayarları doğrula ve uygula.** NextSetup; hedef Docker ve mimariyi, kurulum çakışmalarını, yayımlanmış sabit imajlara erişimi, DNS/TLS ve kimlik dönüş adreslerini doğrular. Kurum ayarları ve sırlar özel kalır. Benzersiz başlangıç yönetici bilgisi kullanılır; varsayılan parola olmaz. Modülün tanımları NextID ve NextRole’a kaydedilir; tanım kaydı kullanıcıya otomatik rol ataması değildir. Tekrar çalıştırmak mevcut veriyi silmez ve aynı rolü çoğaltmaz. DNS/TLS otomasyonu yalnızca doğrulanmış yetki ve desteklenen sağlayıcıyla yapılır.
4. **Kuruluma geç.** Kullanıcı önizlemeyi görüp onaylar. NextSetup, izinli dağıtım aracıyla yalnızca seçilmiş ve doğrulanmış yayımlanmış imajları çeker, gerekli sırayla başlatır ve sonuçları gösterir. İzin/kaynak eksikse mevcut servisler değişmez. Kurucuya sınırsız Docker soketi verilmez.
5. **Teslim et.** Çekirdeğin sağlık, giriş ve rol kontrolleri geçer geçmez adresi gösterir. Kullanıcı kalan aşamaları bitirdiğinde veya atlayıp kurucudan çıktığında NextSetup kapanır, çalışan modüller devam eder. Bir hata varsa kurulum bitmiş gibi görünmez. Sonraki sürümlerde ilk modül ayarları NextSetup üzerinden genişletilir; çalışma zamanı işlemleri ilgili modülde veya NextMonitor’da kalır.

## Kabul ölçütleri

- Docker hazırken önce yalnızca NextSetup başlar; uygulama modüllerini onaydan önce çekmez.
- Default boş alan adı, özel alan adı, yetkili kurum, erişilemeyen kurum ve pasif profil ayrı sınanır.
- İlk aşama yalnız çekirdek imajlarını çeker; NextID girişi, NextRole yetki sınırı ve NextLog kaydı doğrulanır. Aşama 2 ve 3 yalnız ayrı seçimden sonra başlar.
- Başarı durumu aşama bazlıdır: “Çekirdek hazır”, “16 varsayılan modül hazır” ve “Seçilen ek modüller hazır” aynı şey değildir. Kurucu durduğunda modüllerin çalıştığı ayrıca doğrulanır.

**Bugünkü durum:** Yerel profil ekranı ve tek kurucu konteyneri doğrulandı. Daha önceki çekirdek pilot yalnız NextLife/Gateway, NextID ve PostgreSQL içerir; NextRole ve NextLog’un aynı çekirdekte kabulü de henüz tamamlanmamıştır. Tarayıcıdan başlatma adayı ve tam profil kabulü ayrı işlerdir.
