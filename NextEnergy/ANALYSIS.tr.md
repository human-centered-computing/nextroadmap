# NextEnergy — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NENERGY-A01, revizyon 1, 2026-12-06.**

## Amaç
İlk olarak fotovoltaik izlemeye başlayan, kampüs binaları ve çiftlikler için ortak enerji yönetimi ve araştırma hizmeti.

## Alt bölümler ve kapsam
GES ve sayaç varlıkları; üretim, şebeke alış/verişi, tüketim, depolama durumu; enerji dengesi ve özgül üretim; tahmin, anomali, bakım ve maliyet senaryoları.

## Tartışma ve araştırma soruları
- İnverter/sayaç ölçümleri PVGIS, hava durumu ve belirsizlikle nasıl karşılaştırılır?
- Güvenilirliği bozmadan öz tüketimi ve faydalı çıktı başına enerji verimini hangi müdahaleler artırır?
- Kirlenme, gölge, hava koşulu ve ekipman arızasını hangi kanıtlar ayırır?

## Sınırlar ve sorumluluklar
Enerji metrik ve senaryoları NextEnergy'ye aittir; NextIoT ölçüm ve güvenli komut kanalı, NextGeo konum, NextVision izinli görsel kanıt, NextAI API ile model sağlar. Onaysız şebeke/akü kontrolü, tarife garantisi veya elektrik mühendisliği onayı yoktur.

## Önerilen ilk aşama
Bir kampüs ve bir çiftlik için sentetik GES ve sayaç; kW, kWh, günlük enerji dengesi, simüle alarm; ölçüm ve tahmini ayrı gösteren salt okunur panel.

## Önerilen etki ve kabul ölçütleri
Öneri: sentetik kWh dengesi %1 yuvarlama toleransında; eksik ölçüm sıfır sayılmadan işaretlensin; ayrılmış günlerde tahmin MAE'si basit kalıcılık tahminine karşı ölçülsün; kWh/birim ve tasarruf gerçek başlangıç düzeyiyle kıyaslansın.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole)

**Beklenen tüketici modüller:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextWater](https://github.com/human-centered-computing/nextwater)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextEnergy](https://github.com/human-centered-computing/nextenergy)
- Kanonik analiz: [NENERGY-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextEnergy/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextEnergy](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-energy)
- Framework tanımı: [NextEnergy](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextEnergy)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [SunSpec Modbus](https://sunspec.org/modbus/)
- [SunSpec specifications](https://sunspec.org/specifications/)
- [JRC PVGIS user manual](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.
