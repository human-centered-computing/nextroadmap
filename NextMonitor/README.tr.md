# NextMonitor — temel plan

> Çeviri durumu: Yapay zekâ destekli taslak; insan dil incelemesi bekliyor.

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**Plan kimliği:** NMON-01

**Durum:** Öneri / ertelendi — yalnız planlama.

**Tasarım referansı:** [Mevcut çalışma alanı NextMonitor](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextMonitor).

## Ne ve neden
Servis güvenilirliği, hata, kaynak kullanımı ve süreklilik; uptime insan faydası değildir.

## Planlanan çalışma (başlamadı)
1. Sağlık, erişilebilirlik, gecikme, hata, kuyruk, bağımlılık, kaynak göstergeleri ve servis hedefleri; eşikleri insanla incele.
2. Hassas olmayan erişim kontrollü ölçüm, uyarı, olay sınıflama, eskalasyon, kurtarma/geri alma; yerel/GitHub kesintileri.
3. Sınır ve maliyet kaydı; teknik durum NextResult'a ayrı, çalışan performans puanı değil.

## Önkoşullar ve kabul
İnsan yetkilendirmesi, sorumlu, onaylı kapsam, bağımlılık ve gizlilik incelemesi, bağımsız inceleyen ve sentetik test verisi.
- Sentetik arıza eyleme dönük uyarı ve kontrollü kısıtlı durum oluşturur; kurtarma, eksik telemetri, yanlış alarm test.
- Bildirimde hassas veri yok, üretim erişimi/ücret yok; gerçek eşik ve güvenilirlik hedef testi gerektirir.

## Sonuç ve sonraki adım
Mevcut mimari dokümantasyonu incelendi. Bu plan kod, servis, yapılandırma, erişim, dağıtım veya gerçek kabul testi yetkisi ya da gerçekleştiği iddiası değildir. Gelecekteki uygulama ve kanıtları plana bağla. [Temel sıralama](../NextLife-Framework/README.md).

## NMON-02 — Bağımsız modüller ve merkezi operasyon yönetimi (07.12.2026)

Görüşmede onaylanan mimari karar: Her modül bağımsız dağıtılabilmeli, başlatılabilmeli, durdurulabilmeli ve test edilebilmelidir. Modüller arası iletişim kimlik doğrulamalı, sürümlenmiş API sözleşmeleriyle sağlanır; modüller birbirinin veritabanına erişmez. NextMonitor merkezi kontrol düzlemidir, zorunlu çalışma zamanı bağımlılığı veya API geçidi değildir. Arızalar yalnız bağlı işlevleri kısıtlayabilir, zincirleme çökmeye yol açmamalıdır.

- Modül manifesti: kimlik, örnek, sürüm, ortam, sorumlu, bağımlılıklar, API uçları, yaşam döngüsü yetenekleri. Önerilen HTTP standardı: OpenAPI, /health/live, /health/ready, korumalı /metrics; zaman aşımı, sınırlı yeniden deneme, devre kesici.
- Panel: hedef/gözlenen çalışma durumu, son gözlem, çalışma süresi, API erişimi, gecikme, hata, bağımlılık grafiği, CPU/RAM/disk/ağ, konteyner durumu, sürüm, dağıtım ve test kanıtları. Eksik telemetri bilinmiyor olarak gösterilir; uygulama kapalıyken altyapı durumu da gözlenir.
- Yetkili başlat/durdur/yeniden başlat: ayrı, asgari yetkili çalışma zamanı adaptörü (ilk öneri Docker), ortam bazlı NextID/NextRole veya onaylı eşdeğer yetkilendirme, kesintili işlemlerde onay, işlem kimliği, denetim ve gerçek durum doğrulaması. Arayüze sınırsız Docker soketi verilmez; otomatik yeniden başlatma ayrı onay gerektirir. Gerekli yetki/denetim eksikse işlem reddedilir.
- NextLog korelasyonu, NextNotify uyarıları ve NextAudit/NextLedger kayıtları uygun olduğunda API ile sağlanır; isteğe bağlı entegrasyonlar normal çalışmayı engellemez.

Kabul: Her modülü tek başına ve API sözleşmelerini ayrı test et; bir modülü durdur ve kontrollü kısıtlanmayı doğrula; NextMonitor'u kapat ve modüllerin/API çağrılarının sürdüğünü doğrula; yeniden açınca eksik/eski telemetriyi eşitle; sentetik ortamda yetkili işlemleri, yetkisiz işlem reddini, zaman aşımını, adaptör arızasını, kurtarmayı, gizliliği ve denetimi test et. Kanıtları kaydet.

Sıra: manifest/API standardı, bağımsız çalışma ve sözleşme testleri, salt okunur izleme, güvenli operasyon yönetimi. Yalnız analiz; NMON-01 güvenlik koşulları geçerli. Uygulama veya üretim yetkisi verilmemiştir.

## NMON-03 — Topluluk modülünü tek adımda etkinleştirme

Kataloğa kabul edilen modül önce pasif listelenir; indirme ve kurulum ancak yetkili **Etkinleştir** işlemiyle başlar. İlk 16 modülün kurulumu ve etkinleştirme kabul ölçütleri: [NextLife ilk kurulum ve topluluk modülleri](../NextLife-Framework/DEPLOYMENT-AND-EXTENSIONS.tr.md).
