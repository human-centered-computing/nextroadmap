# NextSetup: ilk kurulum ve ilk yapılandırma

[Türkçe](README.tr.md) · [English](README.md)

**Hedef:** NextLife ilk kez kurulurken profil, alan adı, ilk kimlik/yetki ayarları ve aşamalı modül dağıtımı tek yerde, NextSetup’ta yönetilir. [Yayımlanan kurucu girişi](https://human-centered-computing.github.io/NextSetup/) yalnızca Docker hazırlığını anlatır ve geçici yerel NextSetup’ı açar; profil sorularını tekrarlamaz.

## Kurulum akışı

1. **Profil ve alan adı seç.** Kurumsuz Default profili `muratdelen.com` önerir; kullanıcı yetkili olduğu başka bir alan adı yazabilir. Yetkili NextConfig profilleri, kurumun alan adını ve ilk ayarlarını yetkili kaynaktan getirir; yeniden yazdırılmaz. Kullanılabilir profil listesi yayımla birlikte paketlenen NextConfig kataloğuna dayanır; erişilemeyen veya pasif profil kurulum başlatmaz ve sessizce Default’a düşmez.
2. **Kurulum üç aşamalıdır.**
   - **Aşama 1 — En küçük çalışan sistem:** NextDesign’ın sağladığı hazır NextLife arayüzü ile NextID, NextRole, NextLog ve NextMonitor; ağ yönlendirmesi için Gateway, veri için PostgreSQL. NextDesign zorunlu arayüz bileşenidir. NextMonitor zorunlu işletim ve kurulum yönetim bileşenidir. İkisi de 16 varsayılan kullanıcı modülünün sayısını değiştirmez. Önce bu paket kurulur, NextSetup’ın seçilen alan adından ürettiği NextLife adresinde sayfa, NextID girişi ve yalnızca kurulu ve yetkili modüllerin menüsü doğrulanır. İkinci veya üçüncü aşamanın imajları önceden indirilmez.
   - **Aşama 2 — Varsayılan modüller:** Çekirdek hazır olduğunda NextSetup yetkili kullanıcıyı NextMonitor’a yönlendirir. NextMonitor kullanıcıya “Kalan varsayılan modülleri kurmak ister misiniz?” sorulur. Bu seçim [ortak 16 modüllük paketin](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) çekirdek dışındaki 12 modülüne uygulanır; atlanabilir.
   - **Aşama 3 — Ek modüller:** NextMonitor’da yalnızca kullanıcının seçtiği, uyumlu ve yetkili katalog modülleri ayrı onayla kurulur; hiçbiri otomatik seçilmez. Kullanıcı bu aşamayı atlayıp daha sonra aynı yerden devam edebilir.
   - Profil her üç aşamanın alan adı ve ayarlarını belirler; kurum ve Default arasındaki fark modül paketinin kapsamı değil, yapılandırmadır. Başarısız ya da atlanan sonraki aşamalar çalışan çekirdeği kapatmaz.
3. **İlk ayarları doğrula ve uygula.** NextSetup; hedef Docker ve mimariyi, kurulum çakışmalarını, yayımlanmış sabit imajlara erişimi, DNS/TLS ve kimlik dönüş adreslerini doğrular. Kurum ayarları ve sırlar özel kalır. Operatör, süper admin kullanıcı adını ve son parolasını yerel NextSetup ekranında, kurulumu onaylamadan önce belirler. Modülün tanımları NextID ve NextRole’a kaydedilir; tanım kaydı kullanıcıya otomatik rol ataması değildir. Tekrar çalıştırmak mevcut veriyi silmez ve aynı rolü çoğaltmaz. DNS/TLS otomasyonu yalnızca doğrulanmış yetki ve desteklenen sağlayıcıyla yapılır.
4. **Kuruluma geç.** Kullanıcı önizlemeyi görüp onaylar. NextSetup, izinli dağıtım aracıyla yalnızca seçilmiş ve doğrulanmış yayımlanmış imajları çeker, gerekli sırayla başlatır ve sonuçları gösterir. İzin/kaynak eksikse mevcut servisler değişmez. Kurucuya sınırsız Docker soketi verilmez.
5. **Teslim et.** Çekirdeğin sağlık, giriş ve rol kontrolleri geçer geçmez adresi gösterir. Aşama 1 kaydı ve seçilen profil kalıcı kurulum durumuna yazılır, yetkili kullanıcıya NextMonitor adresi gösterilir ve NextSetup kapanır. Aşama 2 ve 3, NextSetup tekrar açılmadan aynı profil ve doğrulanmış sürüm listesiyle NextMonitor’dan devam eder. Kurulum yönetimi rolü olmayanlar bu işlemleri yapamaz. Bir hata varsa kurulum bitmiş gibi görünmez. Sonraki sürümlerde ilk modül ayarları NextSetup üzerinden genişletilir; çalışma zamanı işlemleri ilgili modülde veya NextMonitor’da kalır.

## Kabul ölçütleri

- Docker hazırken önce yalnızca NextSetup başlar; uygulama modüllerini onaydan önce çekmez.
- Default boş alan adı, özel alan adı, yetkili kurum, erişilemeyen kurum ve pasif profil ayrı sınanır.
- İlk aşama yalnız çekirdek imajlarını çeker; NextID girişi, NextRole yetki sınırı ve NextLog kaydı doğrulanır. NextMonitor yetkili oturumda açılır; NextSetup kapandıktan sonra Aşama 2 ve 3 yalnız NextMonitor’daki ayrı seçimden sonra başlar. Kaldığı yerden devam etme ve mükerrer yüklemeyi engelleme ayrıca sınanır.
- Başarı durumu aşama bazlıdır: “Çekirdek hazır”, “16 varsayılan modül hazır” ve “Seçilen ek modüller hazır” aynı şey değildir. Kurucu durduğunda modüllerin çalıştığı ayrıca doğrulanır.

**Bugünkü durum:** Yerel profil ekranı ve tek kurucu konteyneri doğrulandı. Daha önceki çekirdek pilot yalnız NextLife/Gateway, NextID ve PostgreSQL içerir; NextRole ve NextLog’un aynı çekirdekte kabulü de henüz tamamlanmamıştır. Tarayıcıdan başlatma adayı ve tam profil kabulü ayrı işlerdir.

## İlk süper admin ve yerel metin yedeği

- Yerel, yetkili NextSetup oturumunda kullanıcı adı, parola ve parola teyidi alınır. NextID parola politikasını doğrula; geçersiz girişte kurulumu veya indirmeyi başlatma. Sabit kullanıcı adı, geçici parola, doğrulanmamış yönetici oturumu ve zorunlu ilk parola değişikliği yoktur.
- Onay ekranı indirilecek dosyanın şifrelenmediğini, İndirilenler klasörüne erişen ya da bu klasörü eşitleyen kişilerin parolayı okuyabileceğini belirtir. Kullanıcı kurulumu onayladığında tarayıcı kullanıcı adı ve parolayı içeren `nextlife-yonetici.txt` dosyasını otomatik olarak bir kez indirir. Onay iptalinde veya doğrulama hatasında indirme yoktur. Dosya tarayıcı belleğinde üretilir; GitHub Pages, URL, log, kurulum kaydı, devir kaydı ve tarayıcı depolarına parola yazılmaz.
- Başarılı kurulumdan sonra NextID standart, doğrulanmış giriş akışıyla tarayıcıda oturum oluşturur ve NextLife üzerinden NextMonitor’a yönlendirir. Oturum doğrulanamazsa NextID giriş ekranı gösterilir; kurucu kendi başına yönetici oturumu üretmez. Tekrar çalıştırmak mevcut hesabın parolasını değiştirmez.
- Kabul testi: örnek kimlik bilgileriyle doğrulama ve tek indirme, iptal ve geçersiz girişte sıfır indirme, başarılı ilk giriş, tekrar denemede mevcut hesabın korunması. Henüz yayımlanmış işlev değildir.

[Module role format / Modül rol standardı](../Roles/README.md).

## NextLife ana sayfası: kurulumdan bağımsız ortak yüz

[Harran kurulumunun kök adresi](https://nextlife.harran.edu.tr/) rota referansıdır: her kurulumun `/` adresi, giriş gerektirmeden NextLife’ı anlatan ortak ürün sayfasını açar. Bu sayfa NextHome’dan ve herkese açık `/home` modül kataloğundan ayrıdır. Default, Harran ve diğer kurum profilleri seçilen alan adında aynı NextLife ana sayfa şablonunu, ürün anlatımını ve giriş yolunu sunar. Sayfa, NextLife’ın amacını, modüllerin bağımsız çalışıp birlikte nasıl işlediğini, kimlik ve yetki modelini ve kurulumdan sonra nasıl başlanacağını açıklar. Profil alan adını ve ayarları belirler; kurum içeriği ortak ürün anlatımının yerine geçmez. Kurum ve kullanıcıya özel bilgiler, yetkili girişten sonraki çalışma alanında kalır.

Kabul: Default ve bir kurum profiliyle iki ayrı test adresi açılır; aynı dilde ürün başlığı, ana anlatım ve giriş yolu aynıdır. Girişten sonra yalnız kurulu ve oturumun yetkili olduğu modüller gösterilir.

İlk kurulum, önce NextDesign’dan iki herkese açık sayfayı ayağa kaldırır: kök adres NextLife ekosistemini, işleyişi, katılımı ve doğrulanmış GitHub/sosyal medya bağlantılarını anlatır; `/home` modüllerin ne işe yaradığını gösterir. Her iki sayfa da platformun dil seçimini destekler. Ardından NextID ve diğer zorunlu servisler başlar. Katalog görünürlüğü modül erişimi vermez; özel kurulum durumu, çalışma alanı ve modül işlemleri NextID/NextRole ile korunur.

Kaynak: [NextDesign rotaları](https://github.com/human-centered-computing/nextdesign/blob/771e130e5dd21a5d233887c111fcb0019af35a7a/src/app/app.routes.ts#L28-L36), [modül ana sayfa bileşeni](https://github.com/human-centered-computing/nextdesign/blob/771e130e5dd21a5d233887c111fcb0019af35a7a/src/app/pages/home/home.page.ts). İncelenen sürümde `/home` oturum korumasının altında; herkese açık katalog ayrımı bu kararın uygulama işidir.

## NextConfig kataloğunun sürümle güncellenmesi

NextSetup çalışma sırasında GitHub’dan kurum listesi çekmez. NextConfig’e bir kurum eklendiğinde veya onaylı katalog bilgisi değiştiğinde NextSetup’ın birlikte dağıtılan katalog dosyası aynı yayın işinde güncellenip doğrulanır. Yalnız yayımlanması onaylanmış alan adları listelenir; özel profil ayarları bu pakete girmez. Default’ta alan adı düzenlenebilir, boş bırakılırsa `muratdelen.com` kullanılır. Sentetik katalog girdileri yalnız test paketinde kalır.
