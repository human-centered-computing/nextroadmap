# NextVision — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NVISION-A01, revizyon 1, 2026-12-06.**

## Amaç
Tarım alt sistemi veya NextView kopyası değil; bağımsız, yeniden kullanılabilir görüntü/video işleme altyapısı.

## Alt bölümler ve kapsam
Görüntü iyileştirme (RetinexTapetum), nesne tespiti, segmentasyon, sınıflandırma, takip, video analizi (Tapetum Sentinel), OCR, veri seti/model eğitimi, değerlendirme ve sürümlü çıkarım API'leri.

## Tartışma ve araştırma soruları
- Düşük ışık iyileştirme görünümün yanı sıra sonraki nesne tespit ve takibini iyileştiriyor mu?
- Modeller laboratuvar, sera, kampüs, mevsimsel ışık ve drone görüntülerine veri sızıntısı olmadan genellenebilir mi?
- Uç cihaz ve merkezi çıkarımın doğruluk, gecikme, kaynak, gizlilik ve yanlış alarm dengesi nedir?

## Sınırlar ve sorumluluklar
Görsel iş, model/pipeline sürümü ve uzamsal çıktı NextVision'a ait; NextAI API üzerinden model erişim katmanı; NextIoT kamera kaydı/üst veri, NextStorage izinli medya, NextGeo coğrafi referans sağlar. Tapetum projelerinin kimliği, geçmişi ve lisansları korunur; yalnızca değerlendirilmiş adaptörlerle yeniden kullanım. Biyometrik gözetim veya uzman onaysız hastalık teşhisi yok.

## Önerilen ilk aşama
Sentetik veya lisanslı görselde tekrarlanabilir ham/iyileştirilmiş karşılaştırma ve nesne tespiti, isteğe bağlı takip; iş durumu, model/eşik bilgisi ve incelenebilir çıktı. İlk önce batch; video/edge sonra.

## Önerilen etki ve kabul ölçütleri
Öneri: eşit ayrılmış test kümesi ile taban ve iyileştirme karşılaştırması; referans varsa PSNR/SSIM/LPIPS; mAP, precision/recall, yanlış alarm, uygunsa IDF1, p95 gecikme ve görsel başına kaynak. Kurumlar arası medya erişimi reddedilsin; ölçülmeyen başarı iddia edilmesin.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextStorage](https://github.com/human-centered-computing/nextstorage) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextEthics](https://github.com/human-centered-computing/nextethics) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextNotify](https://github.com/human-centered-computing/nextnotify)

**Beklenen tüketici modüller:** [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextVision](https://github.com/human-centered-computing/nextvision)
- Kanonik analiz: [NVISION-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextVision/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextVision](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-vision)
- Framework tanımı: [NextVision](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextVision)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [RetinexTapetum / tapetum-framework](https://github.com/human-centered-computing/tapetum-framework)
- [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel)
- [OpenCV](https://opencv.org/about/)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.
