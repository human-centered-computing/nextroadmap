# Üniversite–çiftçi referans mimarisi (öneri)

Tarih: 06.12.2026 · [Kanonik İngilizce mimari](INTEGRATION.md) · [NextAgro analizi](ANALYSIS.tr.md).

- **NextIoT:** cihaz kimliği, ham ölçüm ve güvenli komut sınırı.
- **NextEnergy:** enerji üretim/tüketim, denge, tahmin.
- **NextVision:** RetinexTapetum, Tapetum Sentinel dahil görüntü çıkarım iş akışları.
- **NextGeo:** izinli haritalar, konum, parsel ve mekânsal analiz.
- **NextWater:** su varlıkları, hacim dengesi, dağıtım önerileri ve kalite kaydı.
- **NextAgro:** çiftlik/ürün bağlamı, üniversite ve çiftçi çalışma alanları, uzman danışmanlığı, resmi destekler ve fayda sonuçları.

NextAI API, NextData veri kataloğu, NextStorage izinli nesneler, NextID/NextRole/NextOrg/NextConfig kimlik/izin/kurum, NextFlow/NextNotify/NextLog/NextMonitor/NextAudit süreç ve kayıt, NextVoice/NextApproval/NextTask başvuru/inceleme/görev, NextReport/NextResult etki, NextArticle araştırma, NextEthics/NextHuman denetim. Mümkünse sürümlü API ve olaylarla paylaşım; modüller ortak veri tabanı kullanmaz. NextVision çıktılarının NextGeo ile eşleşmesi veya NextWater'ın NextEnergy tahminini kullanması isteğe bağlıdır, döngüsel başlatma bağımlılığı değildir.

## İki çalışma alanı

Üniversite: kampüs varlıkları, deney, izinli araştırma verisi, kendisine atanmış danışmanlık dosyaları, uzman onayı, etki ölçümü.

Çiftçi: kendi arazi/üretim kaydı, IoT veya elle/laboratuvardan ölçüm, uzman talebi, kaynaklı ve tarihli öneri, resmî hibe bilgisi, takip ve geri bildirim. Üniversiteye veri erişimi amaca bağlı ve gerektiğinde geri çekilebilir; araştırmacı bütün çiftçi kayıtlarını göremez. Otomatik başvuru veya destek garantisi yoktur.

## Aşamalar

1. Ortak veri sözleşmeleri ve iki ayrı sentetik kurum/çiftlik hesabı.
2. Beş ortak altyapı: IoT, enerji, coğrafya, su, görüntü. İlk sürümde fiziksel komut yok.
3. NextAgro iki panel ve uzmanlı danışmanlık/destek iş akışı; izin, veri kalite, erişilebilirlik testleri.
4. Gerekli kurumsal/etik izinlerden sonra Harran Üniversitesi pilotu, sonra gönüllü çiftçiler. Yerinde donanım ve gerçek veri henüz doğrulanmadı.

Yapay zekâ doğrudan pompa/valf/elektrik komutu vermez; yerel interlock ve manuel kontrol gerekir. Her gerçek/tahmin/simülasyon ayrımı görünür olmalı. Yanıt süresi, kWh/çıktı, m³/çıktı, kg/m², girdi maliyeti, erişilebilirlik ve olumsuz etkiler önceden tanımlanmış başlangıca göre ölçülür; bağımsız doğrulama olmadan fayda veya nedensellik iddia edilmez.
