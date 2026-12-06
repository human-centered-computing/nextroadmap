# NextGeo — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NGEO-A01, revizyon 1, 2026-12-06.**

## Amaç
Kampüs, çiftlik ve ileride şehir uygulamaları için ortak coğrafi bilgi ve mekânsal analiz altyapısı.

## Alt bölümler ve kapsam
Saha/parsel, koordinat sistemi, harita katmanları, arazi kotu/eğim, uydu ve drone coğrafi referansı, risk ön taraması, izinler ve veri kaynağı.

## Tartışma ve araştırma soruları
- Lisanslı sayısal yükseklik modeli, ölçülen kot ve görüntüyle eğim ve mekânsal risk ne kadar doğru belirlenebilir?
- Hangi koordinat dönüşümleri ve üst veriler izlenebilirliği korur, sahte hassasiyeti önler?
- Parsel ve tesis konumu korunurken toplulaştırılmış haritalar araştırmayı nasıl destekler?

## Sınırlar ve sorumluluklar
Mekânsal geometri ve harita meta verisini yönetir; tapu, kadastro doğrulaması veya mühendislik taşkın kararı değildir. NextVision görsel özellik üretir, NextGeo haritaya taşır. NextAgro işletme, NextWater hidrolik, NextData katalog/izin; kadastro katmanı sadece izinle alınır.

## Önerilen ilk aşama
Sentetik kampüs/çiftlik poligonları ve yükseklik katmanı; varlık haritası, kaynak çözünürlüğü/CRS ile eğim, belirsiz katman uyarısı, erişim izolasyonu. Canlı tapu sorgu scraping yok.

## Önerilen etki ve kabul ölçütleri
Öneri: geometri testlerinin %100'ü geçsin; CRS dönüşümleri fixture toleransında; izinli ölçümle kot/eğim hatası karşılaştırılsın; kurum dışı sorgu reddi ve her katmanda kaynak/tarih/çözünürlük/lisans; harita hazırlama süresi ve hata oranı ölçülsün.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig)

**Beklenen tüketici modüller:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextGeo](https://github.com/human-centered-computing/nextgeo)
- Kanonik analiz: [NGEO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextGeo/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextGeo](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-geo)
- Framework tanımı: [NextGeo](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextGeo)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [OGC API Features](https://www.ogc.org/standards/ogcapi-features/)
- [PostGIS](https://postgis.net/)
- [TKGM Parsel Sorgu](https://parselsorgu.tkgm.gov.tr/)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.
