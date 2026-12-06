# NextIoT — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NIOT-A01, revizyon 1, 2026-12-06.**

## Amaç
Üniversite, çiftlik ve gelecekteki akıllı ortamlar için yeniden kullanılabilir cihaz, ağ geçidi ve sensör altyapısı.

## Alt bölümler ve kapsam
Cihaz kaydı; ağ geçidi; zaman serisi ölçümler; bağlantı ve cihaz sağlığı; kalibrasyon, kalite ve birimler; kamera üst verisi; onaylı kurallar ve güvenli aktüatör komutları.

## Tartışma ve araştırma soruları
- Açık protokoller ve ağ geçitleri üretici bağımlılığını nasıl azaltır, kırsalda kesintili bağlantıyı nasıl destekler?
- Ölçüm sapması, arıza, eksik veya tekrarlı geç gelen veri gerçek değişimden nasıl ayrılır?
- Yerel güvenlik kilitleri, kullanıcı onayı, denetim ve çevrimdışı yedek çalışma otomasyonla nasıl birleşir?

## Sınırlar ve sorumluluklar
Cihaz kimliği ve ham ölçümlerin sahibi NextIoT'tur. NextIntegration dış sistem adaptörlerini, NextMonitor servis sağlığını, NextData izinli akış kataloğunu yönetir. Alan modülleri ölçümleri yorumlar, görüntü çıkarımı NextVision'a aittir. Yapay zekânın sınırsız fiziksel komut yetkisi yoktur.

## Önerilen ilk aşama
Üniversite ve çiftçi için iki ayrı sentetik cihaz/kurum; sıcaklık, toprak nemi, inverter ölçümü ve kesinti simülasyonu; birimli/kalite işaretli grafikler; NextNotify ile bir simüle uyarı. İlk sürüm fiziksel komut göndermez.

## Önerilen etki ve kabul ölçütleri
Öneri: tüm kurumlar arası yetkisiz erişim ve hatalı birimler reddedilsin; eklenen çevrimdışı olayların %100'ü algılansın; 30 dakikalık kesinti tekrarında mükerrer olay kimliği olmasın. Gecikme p50/p95, veri tamlığı, bakım yükü ve manuel kayıt karşısında görev süresi ölçülsün.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextMonitor](https://github.com/human-centered-computing/nextmonitor) · [NextLog](https://github.com/human-centered-computing/nextlog)

**Beklenen tüketici modüller:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextIoT](https://github.com/human-centered-computing/nextiot)
- Kanonik analiz: [NIOT-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextIoT/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextIoT](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-iot)
- Framework tanımı: [NextIoT](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextIoT)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [OASIS MQTT 5.0](https://www.oasis-open.org/standard/mqtt-v5-0-os/)
- [Eclipse Mosquitto](https://mosquitto.org/)
- [OGC SensorThings API](https://www.ogc.org/standards/sensorthings/)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.
