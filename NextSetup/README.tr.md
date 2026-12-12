# NextSetup: ilk kurulum ve ilk yapılandırma

[Türkçe](README.tr.md) · [English](README.md)

**Hedef:** NextLife ilk kez kurulurken profil, alan adı, ilk kimlik/yetki ayarları ve temel modüllerin dağıtımı tek yerde, NextSetup’ta yönetilir. [Yayımlanan kurucu girişi](https://human-centered-computing.github.io/NextSetup/) yalnızca Docker hazırlığını anlatır ve geçici yerel NextSetup’ı açar; profil sorularını tekrarlamaz.

## Kurulum akışı

1. **Profil ve alan adı seç.** Kurumsuz Default profili `muratdelen.com` önerir; kullanıcı yetkili olduğu başka bir alan adı yazabilir. Yetkili NextConfig profilleri, kurumun alan adını ve ilk ayarlarını yetkili kaynaktan getirir; yeniden yazdırılmaz. Kullanılabilir profil listesi yetkili kaynağa dayanır; erişilemeyen veya pasif profil kurulum başlatmaz ve sessizce Default’a düşmez.
2. **Temel paket seçili gelir.** İlk kurulum [ortak 16 temel modülü](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) kapsar. Kurum seçimi paket ile profil kavramlarını karıştırmaz: Kurum profili aynı temel paketi kendi onaylı ayarlarıyla kurar. Gateway ve PostgreSQL altyapıdır; modül sayısına dahil değildir. Katalogdaki ek modüller ilk kurulumda seçilmez veya indirilmez; çalışan sisteme daha sonra yetkili NextMonitor işlemiyle eklenir.
3. **İlk ayarları doğrula ve uygula.** NextSetup; hedef Docker ve mimariyi, kurulum çakışmalarını, yayımlanmış sabit imajlara erişimi, DNS/TLS ve kimlik dönüş adreslerini doğrular. Kurum ayarları ve sırlar özel kalır. Benzersiz başlangıç yönetici bilgisi kullanılır; varsayılan parola olmaz. Modülün tanımları NextID ve NextRole’a kaydedilir; tanım kaydı kullanıcıya otomatik rol ataması değildir. Tekrar çalıştırmak mevcut veriyi silmez ve aynı rolü çoğaltmaz. DNS/TLS otomasyonu yalnızca doğrulanmış yetki ve desteklenen sağlayıcıyla yapılır.
4. **Kuruluma geç.** Kullanıcı önizlemeyi görüp onaylar. NextSetup, izinli dağıtım aracıyla yalnızca seçilmiş ve doğrulanmış yayımlanmış imajları çeker, gerekli sırayla başlatır ve sonuçları gösterir. İzin/kaynak eksikse mevcut servisler değişmez. Kurucuya sınırsız Docker soketi verilmez.
5. **Teslim et.** Sağlık, giriş, modül erişimi ve rol sınırları geçerse adresi gösterir; geçici kurucu kapanır, modüller çalışmayı sürdürür. Bir hata varsa kurulum bitmiş gibi görünmez. Sonraki sürümlerde ilk modül ayarları NextSetup üzerinden genişletilir; çalışma zamanı işlemleri ilgili modülde veya NextMonitor’da kalır.

## Kabul ölçütleri

- Docker hazırken önce yalnızca NextSetup başlar; uygulama modüllerini onaydan önce çekmez.
- Default boş alan adı, özel alan adı, yetkili kurum, erişilemeyen kurum ve pasif profil ayrı sınanır.
- Kurulum planında 16 temel modül seçili, ek modüller hariçtir. Her modülün bağımsız NextID/NextRole testi ile temiz kurulumdan sonraki tarayıcı testi ayrıdır.
- Tamam sinyali, 16 modülün kurulduğu ve temel işlevlerinin çalıştığı gerçek temiz kurulum kabulüyle verilir; test verisi kullanılır. Kurucu durduğunda modüllerin çalıştığı ayrıca doğrulanır.

**Bugünkü durum:** Yerel profil ekranı ve tek kurucu konteyneri doğrulandı. Daha önceki çekirdek pilot, tam 16 modüllü kurulum değildir. Tarayıcıdan başlatma adayı ve tam profil kabulü ayrı işlerdir.
