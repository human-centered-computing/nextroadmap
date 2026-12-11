# NextLife · Kurumsal kurulum ve NextMonitor yol haritası

[Bağımsız modüllerin ortak menüye entegrasyon standardı](MODULE-INTEGRATION.tr.md)

Durum: **Tasarım / birinci öncelik (NL-00)**. [Açık görevlere dön](../OPEN-TASKS.md). Akış: **Sunucuyu hazırla → Sistemi kur → Kurum bilgilerini gir → Modülleri seç ve kur → Sürümleri yönet.** Bu belge kurulumun yapıldığını veya üretim yetkisi verildiğini göstermez.

## 1. Tek komutla NextLife çekirdeği

- Desteklenen bir sunucuda Docker ve Compose'u önkoşul olarak kur veya hazır olduklarını doğrula. Kurum, NextLife'ın GitHub'daki onaylı kararlı sürümünden tek bir belgelenmiş kurulum komutu çalıştırır; komut çekirdeği, ilk yönetim ekranını ve NextMonitor'u Docker'da ayağa kaldırır. Her modül zorunlu olarak kurulmaz.
- İlk açılışta yönetici **Sistemi kur** ekranında kurum adı/kimliği, alan adı, dil ve yetkili yönetici gibi asgari bilgileri girer. Kuruma ait başlangıç verileri yetkili yönetici tarafından sunucuda girilir veya doğrulanarak içe alınır. Anahtarlar yerel gizli bilgi deposunda, kurum verileri kalıcı hacimlerde kalır; GitHub'a, açık kod paketine veya dış hizmete yüklenmez.
- **Kabul:** Temiz sunucuda kurulumdan ilk girişe kadar tek komut + kurulum ekranı yeterli olur. Aynı komut tekrar çalışınca mevcut kurumu veya veriyi üzerine yazmaz. İkinci örnek kurum aynı kodu ayrı yapılandırma ve veriyle kurabilir.

## 2. NextMonitor'da modül yönetimi

- NextDesign uyumlu **Analiz ve Sistem → NextMonitor**. Modül kartının başlığı ayrıntıları açar; kurulum ya da durdurma başlatmaz. Kartta durum metni, erişilebilirlik, sağlık, kurulu sürüm, son kontrol, bağımlılıklar ve yetkili teşhis bilgileri bulunur. NextAI örneği: sağlayıcı/model durumu ve son çağrı hataları; anahtarlar veya ham kişisel veriler gösterilmez. Sağlıklı kart parlak, kapalı kart soluk; anlam sadece renge bağlı değildir.
- **Kurulu değil:** Onaylı kurulum kaydına ve Docker envanterine dayanarak **Kur ve Başlat** göster. NextConfig'teki izinli GitHub kaynağından yayımlanmış sabit sürümü ve doğrulanabilir Docker paketini/tarifini al. Yayınlanan imaj doğrulanabilir özetiyle sabitlenir; kaynaktan derleme gerekiyorsa sabit commit ve onaylı tarif kullanılır. Tarayıcıya Docker soketi verilmez. Deposu veya kurulum tarifi onaylı olmayan modülde düğme etkin olmaz.
- **Kurulu, kapalı:** **Başlat**. **Çalışıyor:** **Durdur**, yalnızca hedefi etkiler ve veri hacimlerini silmez. Zorunlu bağımlılıkları ve kritik ortak servisleri etkileyen işlem önceden bildirilir, gerektiğinde engellenir. **Doğrulanamadı:** Okuma, ağ veya yetki sorunu; yeniden dene ve nedeni göster, yeniden kurma. Kurulan modül sağlık kontrolünden geçmeden **Açık** gösterilmez.
- **Kabul:** İki yalıtılmış veri içermeyen test modülünden biri soğuk kurulumla kurulur, durdurulur ve yeniden başlatılır; diğeri etkilenmez. Yetkisiz işlem, doğrulanamayan envanter ve bozuk paket reddedilir. Her işlemin sonucu NextLog'a, gerekiyorsa insan kararı NextApproval'a bağlanır.

## 3. Kararlı sürüm takibi ve güvenli otomatik güncelleme

- NextMonitor GitHub'daki onaylı yayınları düzenli kontrol eder. Kurulu ve önerilen sürüm, sürüm notları, uyumluluk ve **Güncelle** seçeneği görünür. Her `main` değişikliği bir yayın değildir. Kodun açık yayımlanması ayrı bir karardır; bu çalışma depo görünürlüğünü değiştirmez.
- Otomatik kurulum **kurum tercihiyle** açılır. Kararlı ve uyumlu güncellemeler bakım penceresinde, ön kontrol ve geri dönüş planıyla uygulanır. Veri tabanı şeması, yetkiler veya kritik ortak servisleri değiştiren güncellemeler otomatik ilerlemez; etki ve yedek gösterilir ve insan onayı beklenir.
- Yeni sürüm başarısızsa eskisini koru veya geri yükle; şema değişikliklerinde geri dönüşü önceden sınamadan otomatik işleme alma. Panelde denenen/etkin sürüm, başarı veya arıza ve geri dönüş kaydı görünür. GitHub erişimi kesilince kurulu modüller çalışmaya devam eder.
- **Kabul:** Onaylı kararlı sürüm, bakım penceresi dışında bekleme, başarısız sağlık kontrolünde geri dönüş, kritik güncellemede onay kapısı ve ağ kesintisi test edilir. Modül, NextMonitor ve çekirdek güncellemeleri ayrı ayrı sınanır.

## Uygulama sırası ve sınırlar

Önce yalıtılmış yerel test ve NextMonitor durumlarının doğrulanması, sonra temiz sunucuda ilk kurulum ve panelden modül kurulumu, en son sürüm takibi ve otomatik güncelleme pilotu. Her aşamanın kanıtı Murat'a sunulur; ilgili sürüm için onayı olmadan sonraki aşamaya veya kurum sunucusuna geçilmez. Bugün doğrulanan mevcut kapsam durum/ayrıntı ekranıdır; gerçek kurulum ve güncelleme henüz devrede değildir.
