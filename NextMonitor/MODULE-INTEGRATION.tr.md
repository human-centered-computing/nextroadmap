# NextLife: bağımsız modül, ortak portal

[English](MODULE-INTEGRATION.md) · [Türkçe](MODULE-INTEGRATION.tr.md)

Durum: **uygulama ve kabul standardı taslağı**. Menü kaydı, kurulumun veya bütün ürün işlevlerinin doğrulandığı anlamına gelmez.

| Katman | Kural |
| --- | --- |
| Modül | Kendi deposunda geliştirilir, sürümlenir, test edilir ve ayrı servis olarak çalıştırılır. Modülün kendi veri sahipliği vardır. Başka modülün iç kodu ve veritabanı doğrudan kullanılmaz. |
| Portal | NextLife tek menü ve giriş noktasıdır. NextDesign ortak görünüm ve erişilebilirliği sağlar. Menü tıklaması modülün gerçek ekranını açar; demo, sahte başarı veya kurulum yapıyormuş gibi göstermez. |
| Kimlik ve API | NextID kimliği, NextRole yetkiyi belirler. Her modül kendi API uçlarında rol ve kurum kapsamını denetler. İletişim sürümlü web servisleriyle yapılır. |
| Durum | Modül varsa çalışır/kapalı/sağlıksız olarak kendi sağlık sinyaline göre görünür. Eksik kurulum ile geçici doğrulama hatası aynı şey değildir. Bir modülün sağlık kontrolü, ilgisiz başka modülü kapatmaz. |
| Kurulum | NextMonitor yetkili kullanıcıdan ayrı bir **Kur ve başlat** işlemi alır. Yalnızca onaylı kayıt ve sabit GHCR imaj özeti kullanılır. Sağlık testinden önce “çalışıyor” gösterilmez. Kapatma diğer modülleri ve veri hacimlerini değiştirmez. |

## Menüde tıklama

1. Kullanıcının geçerli oturumunu ve görüntüleme yetkisini doğrula.
2. Modül çalışıyorsa kendi giriş yolunu aç; geçici hata varsa nedenini ve yeniden denemeyi göster.
3. Modül kapalı veya kurulu değilse NextMonitor’daki durumuna yönlendir. Menü tıklaması tek başına kurumda Docker işlemi başlatmaz; gerçek değişiklik açık ve yetkili işlem gerektirir.
4. Yardımcı servis (örneğin depolama) kullanılamıyorsa yalnızca onu kullanan işlev sınırlanır. NextMonitor’un ana ekranı ve diğer bağımsız modüller çalışmaya devam eder.

## Kabul ölçütü

- Normal NextLife adresinde oturum açılmışken menüden modül seçilir; gerçek ekran veya açıklamalı hata görünür.
- Zorunlu olmayan bir bağımlılık kapatıldığında ana menü ve diğer modüller çalışır. Hiçbir veri silinmez.
- Yetkisiz hesabın API ve kurulum çağrıları reddedilir.
- Alternatif modül kurulumunda onaylı imaj özeti ve sağlık kaydı doğrulanır; canlı sistemdeki diğer modüller yeniden başlatılmaz.

## Yetki kataloğu ve yönetici sınırı

Her modül tesliminde kararlı yetki adları ve kapsamları tanımlanıp NextRole kataloğuna eklenir. Görüntüleme, işlem yapma ve rol atama ayrı izinlerdir. İzin tanımının eklenmesi hiç kimseye otomatik atama yapmaz. Yönetici yetkileri hesap ve ortam bazında doğrulanır; üretim, yayın ve yıkıcı işlemler varsa kendi onay koşullarını korur. NextMonitor ilk yerel testinde `nextmonitor.view` açma-kapama yetkisi değildir; işlem ayrı ve yalnızca onaylı sentetik hedefle sınırlıdır.

**Geliştirme ortamı yönetici grubu:** `/system/superadmins`, yerel NextLife geliştirme ortamındaki modüllerin tanımlı yönetim izinlerini alabilen gruptur. Modül, izin anahtarlarını ve kapsamlarını kataloğa ekler; NextRole ortam, kurum ve hedef kısıtlarını uygular. Gelecekteki tüm yetkileri sessizce veren joker izin yoktur. Yayın, yıkıcı işlemler ve başka ortamlara erişim kendi güvenlik ve onay koşullarını korur. İlk NextMonitor açma-kapama denemesi yalnız sentetik hedefe bağlı özel izinle yapılır.
