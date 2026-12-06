# NextAgro — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NAGRO-A01, revizyon 1, 2026-12-06.**

## Amaç
Üniversite–çiftçi arasında bilimsel bilgi ve izinli saha kanıtıyla pratik üretim ve ölçülebilir insan faydası sağlayan platform. İlk pilot Harran Üniversitesi (kurumsal izin koşuluyla); sonra dış çiftçi kullanıcıları.

## Alt bölümler ve kapsam
Üniversite paneli (araştırma sahaları, uzman onaylı danışmanlık, izinli veri, deney ve etki değerlendirmesi); çiftçi paneli (Farm, Soil, Water, Climate, Vision, Energy, Advisor, Support, Market, Performance); akademik araştırma ve erişilebilir çok dilli, düşük bağlantıyla çalışabilen mobil deneyim.

## Tartışma ve araştırma soruları
- Üniversitece incelenmiş açıklanabilir öneriler mevcut uygulamaya göre verimi artırıp su/enerji/girdi israfını azaltabilir mi?
- Sensörü olan ve olmayan çiftçilere metin/ses, düşük bağlantı ve insan desteğiyle eşit erişim nasıl sağlanır?
- Çiftçinin veri kontrolü korunurken öneri, resmî hibe koşulları ve sonuç nasıl izlenebilir; nedensellik nasıl abartılmaz?

## Sınırlar ve sorumluluklar
Çiftlik/parsel, ürün/sezon, görev, danışmanlık, destek dosyası ve sonuç NextAgro'nun alanıdır; diğer beş modülü API ile kullanır, kopyalamaz. NextAI danışmanlık sağlar; sensör tahmini laboratuvar (toprak) analizi değildir. Otomatik ilaç/gübre dozlama, hibe garantisi/başvuru gönderimi ve izinsiz paylaşım yok. Üniversite ve çiftçi kayıtları ayrılır; araştırma için izinli veri, geri çekme ve minimum ifşa uygulanır.

## Önerilen ilk aşama
Sentetik Harran kampüs serası ve çiftçi örneği; yetkili iki panel; toprak/su/enerji/görüntü verisi ve kaynağı; NextVoice talebi, uzman incelemesi, çiftçi önerisi, takip ve NextResult değerlendirmesi; tarihli resmi destek linki. Gerçek cihaz, kişi verisi veya hibe başvurusu yok.

## Önerilen etki ve kabul ölçütleri
Öneri: kısıtlı üniversite/çiftçi verisi birbirine açılmasın; örnek danışmanlık isteğinden bağımsız incelenmiş sonuca gitsin; her öneri kanıt/güven, her hibe tarihli resmi kaynak taşısın. Yanıt süresi, kg/m², m³/kg, kWh/kg ve net girdi maliyeti önceden kaydedilmiş başlangıçla belirsizlikli kıyaslansın; erişilebilirlik, yanlış alarm, eşitsizlik ve ek yük ölçülsün.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextID](https://github.com/human-centered-computing/nextid) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextOrg](https://github.com/human-centered-computing/nextorg) · [NextVoice](https://github.com/human-centered-computing/nextvoice) · [NextApproval](https://github.com/human-centered-computing/nextapproval) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextReport](https://github.com/human-centered-computing/nextreport) · [NextResult](https://github.com/human-centered-computing/nextresult) · [NextArticle](https://github.com/human-centered-computing/nextarticle) · [NextEthics](https://github.com/human-centered-computing/nextethics)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextAgro](https://github.com/human-centered-computing/nextagro)
- Kanonik analiz: [NAGRO-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextAgro/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextAgro](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-agro)
- Framework tanımı: [NextAgro](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextAgro)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [FAO WaPOR agricultural productivity](https://www.fao.org/land-water/resources/tools/databases/wapor/en)
- [FAO Crop Water Requirements](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [Türkiye Ministry of Agriculture rural development portal](https://kirsalkalkinma.tarimorman.gov.tr/)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.

[Üniversite–çiftçi ortak mimarisi](INTEGRATION.tr.md)
