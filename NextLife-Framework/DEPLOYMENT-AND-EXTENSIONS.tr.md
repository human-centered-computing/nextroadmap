# NextLife: ilk kurulum ve topluluk modülleri

[Türkçe](DEPLOYMENT-AND-EXTENSIONS.tr.md) · [English](DEPLOYMENT-AND-EXTENSIONS.md)

## 1. Öncelik: 16 modülü çalışır ve dağıtılabilir hâle getirmek

Kullanıcı GitHub'daki [Setup](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/SETUP.md) komutunu kendi bilgisayarında veya sunucusunda çalıştırır. Docker ve Compose hazırsa her modülün sabitlenmiş, yayımlanmış Docker imajı GHCR'den indirilir; kaynak kod yerelde derlenmez. Özel imajlar için yetkili erişim gerekir.

- **Hazır kurum profili seçilirse:** İlk kurulum, o profilin alan adı ve yapılandırmasıyla otomatik hazırlanır. Kurum ayarları ve verileri genel paketle paylaşılmaz. Eksik veya yetkisiz profilden habersizce Default'a geçilmez.
- **Kurum profili seçilmezse:** Kurumdan bağımsız Default kullanılır. Alan adı boş bırakılırsa `muratdelen.com` kullanılır. Başka bir alan adı girilirse NextLife ve NextID adresleri ile kimlik doğrulama dönüş adresleri birlikte ayarlanır. Bu işlem DNS kaydı veya sertifika oluşturulduğu anlamına gelmez; alan adı, DNS ve TLS ön koşulları ayrıca doğrulanır.

Default ve Harran aynı [16 temel modülü](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) hedefler; kurum ayarları ve verileri ayrıdır. Gateway ve PostgreSQL altyapıdır, modül sayısına dahil değildir.

**Kabul ölçütü:** Her modül tek başına çalışmalı ve yayımlanmış imajından yeniden kurulabilmeli. Ardından temiz bir ortamda Setup komutuyla profil seçimi, giriş ve yetkili menü erişimi ile 16 modülün birlikte çalışması doğrulanmalı. Yalnızca giriş ekranının açılması tam kurulum sayılmaz.

### Otomatik rol kaydı ve geçiş koşulu

Her modül, rollerini sürümlü kurulum bildiriminde taşır. Setup veya NextMonitor etkinleştirmesi bu rol tanımlarını ilgili kurum ve modül kapsamında NextID ile NextRole'a otomatik kaydeder. NextID kimliği doğrular ve gereken rol bilgisini sağlar; NextRole izinleri ve atamaları yönetir. Rol tanımının kaydı bir kişiye yetki vermez. Yeniden kurulum kayıtları çoğaltmaz, mevcut atamaları korur. Kayıt çakışırsa veya iki sistemden birine tamamlanamazsa modül etkinleşmez ve mevcut erişimler değişmez.

Her uygulama modülünü diğer uygulama modülleri olmadan, NextID ve NextRole ile test et: iki sistemde otomatik rol kaydı, yetkili erişim ve yetkisiz erişimin reddi. İlk aşamanın geçiş şartı, temiz Setup kurulumunun ardından Chrome'da yetkili kullanıcıyla oturum açmak, 16 modülün her birini açmak ve temel işlevlerini doğrulamaktır.

### Modül bazlı test hesapları

Yalnızca yalıtılmış test kurulumunda her modül için bir hesap oluştur: görünen ad `Test User <Modül>`, kullanıcı adı `test-user-<modül-kimliği>`. Örneğin `Test User Rıza`, NextLife'a giriş yapabilir ancak uygulama modüllerinden yalnızca Rıza'ya, kendisine verilen test rolleriyle erişebilir. Başka modüller menüde görünmez; bağlantısı doğrudan açıldığında ve API çağrısında erişim reddedilir. Bu hesaplara yönetici yetkisi verilmez; üretimde ve gerçek kurum profillerinde test hesabı oluşturulmaz.

İlk kurulumda tek bir platform süper yöneticisi (`admin`) tanımlanır. Bu hesap tüm modülleri yönetebilir, ancak test hesaplarından ayrıdır. Hazır veya ortak parola kullanılmaz: yönetici ilk kurulumda benzersiz parola belirler ya da tek kullanımlık kurulum bilgisi alır. Normal rol kayıtları ve test hesapları mevcut yönetici parolalarını değiştirmez.

[Güncel modül test ve dağıtım listesi](MODULE-TEST-STATUS.tr.md).

## 2. Sonraki aşama: NextMonitor'dan tek adımla ek modül

Ekipler kendi modüllerini geliştirip kaynak kodu, lisansı, kurulum bildirimi ve test edilmiş imajıyla GitHub'da paylaşabilir. Kataloğa kabul edilen uyumlu sürüm [NextMonitor](../NextMonitor/README.tr.md) ekranında **Pasif** görünür. Pasif görünmek indirme veya kurulum başlatmaz ve modülü varsayılan 16'ya eklemez.

Yetkili kullanıcı **Etkinleştir** dediğinde NextMonitor seçilen sabit sürümün imajını doğrular, indirir, kurar, başlatır ve çalışmasını kontrol eder. Kontroller geçerse **Aktif** görünür; kurulamazsa **Pasif** kalır ve nedenini gösterir. Diğer çalışan modüller ve verileri değişmez. Devre dışı bırakmak diğer modülleri kapatmaz; yalnızca bu modüle bağlı işlevler kontrollü biçimde kısıtlanabilir.

**Durum:** Bu bir yol haritası ve kabul ölçütüdür. Tam 16 modüllü kurulum ve topluluk modüllerini etkinleştirme henüz tamamlanmış değildir.
