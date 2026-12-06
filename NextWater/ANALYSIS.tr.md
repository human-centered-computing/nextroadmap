# NextWater — İlk ürün ve araştırma analizi (Türkçe özet)

[Kanonik ayrıntılı İngilizce analiz](ANALYSIS.md) · [Türkçe çalışma alanı](README.tr.md)

**NWATER-A01, revizyon 1, 2026-12-06.**

## Amaç
Üniversite ve çiftlik için kuyu, depo, sulama ve su tasarrufunu kapsayan ortak su yönetim altyapısı.

## Alt bölümler ve kapsam
Kaynaklar, depolar, sayaçlar, seviye, basınç, debi, kalite ölçümleri; su dengesi, kaçak/anomali, su dağıtım çizelgesi ve pompa enerjisi.

## Tartışma ve araştırma soruları
- Seviye/debi ve kütle dengesi kaçağı planlı sulama ve sensör hatasından ayırabilir mi?
- GES üretimine göre pompa planlanırken su erişimi korunarak su-enerji dengesi nasıl iyileştirilir?
- Bitki su ihtiyacı ve kalite tahminleri saha ve laboratuvar verisine karşı nasıl doğrulanır?

## Sınırlar ve sorumluluklar
Su varlıkları, hacim dengesi ve dağıtım önerisi NextWater'a aittir; ham sinyal/güvenli aktüasyon NextIoT, enerji NextEnergy, konum NextGeo, ürüne özel tarımsal gereksinim NextAgro. Su güvenliği belgesi, doğrudan kimyasal dozlama, denetimsiz pompa/valf veya içme/yüzme/balık/sulama devrelerinin karıştırılması yok.

## Önerilen ilk aşama
Sentetik kuyu, depo, giriş/çıkış ve sulama bölgeleri; su dengesi, düşük seviye ve kaçak uyarıları; manuel/GES uyumlu çizelgeyi simülasyonda kıyasla. Ölçüm/tahmin/laboratuvar kaynakları ayrılır.

## Önerilen etki ve kabul ölçütleri
Öneri: sentetik su dengesi %2 toleransta; tanımlı kaçak/düşük seviye olayları algılansın; ölçüm eksik veya geçersizse komut engeli, yerel manuel müdahale testi; suyu veya güvenliği azaltmadan m³ ve kWh/m³ başlangıçla kıyaslansın.

## Tasarım bağımlılıkları (canlı entegrasyon değil)
[NextIoT](https://github.com/human-centered-computing/nextiot) · [NextGeo](https://github.com/human-centered-computing/nextgeo) · [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextAI](https://github.com/human-centered-computing/nextai) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextRole](https://github.com/human-centered-computing/nextrole)

**Beklenen tüketici modüller:** [NextAgro](https://github.com/human-centered-computing/nextagro)

## İlgili çalışmalar ve kaynaklar
- Bağımsız ürün deposu: [NextWater](https://github.com/human-centered-computing/nextwater)
- Kanonik analiz: [NWATER-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextWater/ANALYSIS.md)
- Araştırma tartışması: [NextAgora / NextWater](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-water)
- Framework tanımı: [NextWater](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextWater)

Kanonik main bağlantıları birlikte hazırlanan dokümantasyon PR'ları incelenip birleştirildiğinde kullanılabilir.

**Kaynaklar (06.12.2026 kontrolü; aday, onaylı sürüm değil):**
- [EPA EPANET](https://www.epa.gov/water-research/epanet)
- [FAO CROPWAT](https://www.fao.org/land-water/land/land-governance-and-planning/land-resources-planning-toolbox/detail/crop-water-and-irrigation-requirements-program-of-fao-%28cropwat%29/en)
- [FAO WaPOR](https://www.fao.org/land-water/resources/tools/databases/wapor/en)

Uygulama öncesi sorumlu kişi ve bağımsız inceleyici kaydedilecektir. Yapay zekâ desteğiyle hazırlandı; araştırma soruları ve kabul hedefleri öneridir, sonuç değildir.

HCC varsayılan yazılım lisansı: AGPL-3.0. Model, veri seti ve aktarılan varlıklar ayrı lisans/izin gerektirebilir. Üçüncü taraf kod/veri kopyalanmamıştır.


Ayrıntılı veri modeli, sürümlü API taslağı, alternatifler, güvenlik ve aşamalar için kanonik İngilizce analize bakınız. Bu dosya yerelleştirilmiş kapsam ve araştırma özetidir; teknik analizin tam çevirisi olduğu iddia edilmez.
