# NextHuman, NextHumanAI ve NextAI: Görev sınırları ve çalışma akışı

[English](COLLABORATION-INTERFACES.md) · [Türkçe](COLLABORATION-INTERFACES.tr.md) · [Deutsch](COLLABORATION-INTERFACES.de.md) · [العربية](COLLABORATION-INTERFACES.ar.md) · [Kurmancî](COLLABORATION-INTERFACES.ku.md) · [Español](COLLABORATION-INTERFACES.es.md) · [简体中文](COLLABORATION-INTERFACES.zh-CN.md) · [日本語](COLLABORATION-INTERFACES.ja.md)

**Ana soru:** İnsan ve yapay zekâ, insanı merkeze alarak nasıl birlikte çalışmalı? [Next Agora’daki 13 ölçüt](https://github.com/human-centered-computing/nextagora/blob/main/NextDiscussion/human-centered-transformation-architecture/governance/digital-and-ai-governance/human-ai-oversight/NEXT-HUMAN-CRITERIA.tr.md).

| Yapı | Sorumluluğu | Üstlenmediği iş |
| --- | --- | --- |
| [NextHuman](ANALYSIS.tr.md) | İhtiyaç, haklar, insan/yapay zekâ iş bölümü, başarı kanıtı ve gerçek insan etkisi için ölçüt koyar. | Model veya araç işletmez; kurul adına karar vermez. |
| [NextHumanAI](../NextHumanAI/ANALYSIS.tr.md) | Dayanak, belirsizlik, gerekçeli itiraz ve seçenekleri sunar. NextCouncil’a inceleme desteği verebilir. | Yetki vermez; kanıtı bağımsız doğrulamış veya kararı onaylamış sayılmaz. |
| [NextAI](../NextAI/ANALYSIS.tr.md) | Model ve araç erişimini yönetir. Yetki, onay ve geçerli kuralları işlemin önünde, modelin dışında denetler. | İnsan ihtiyacını tanımlamaz, insan etkisini tek başına hükme bağlamaz. |

## Bir örnek: Kişisel veri içermeyen bir belge değişikliği

1. **İhtiyaç ve ölçüt:** NextHuman, etkilenen kişilerin ihtiyacını ve “Bu değişiklik ne işe yararsa başarılı sayacağız?” sorusunu kayda bağlar.
2. **Öneri ve dayanak:** NextHumanAI mevcut metni ve kaynaklarını karşılaştırır; öneriyi, dayanağı, riski, karşı görüşü ve doğrulanamayan kısmı ayırır.
3. **Bağımsız inceleme ve karar:** Gerektiğinde NextAudit dayanakları doğrular. NextCouncil akışında yetkili insan onaylar, reddeder veya ek bilgi ister. Bu karar NextHumanAI’ın önerisinden ayrı kaydedilir.
4. **İşlem sınırı ve makbuz:** Bir işlem gerçekleştirilecekse NextAI, NextRole yetkisini ve gereken NextApproval kaydını işlemden önce kontrol eder. Belirsizlik veya eksik onay işlemi başlatmaz. Sonuç ya da engelleme NextLog’a; sonuç doğrulaması ise etkilenen kayda bağlanır.
5. **Gerçek etki:** NextResult, işlemin tamamlanmasını faydayla karıştırmaz. Belgenin anlaşılabilirliği ve olası yan etkiler ayrı değerlendirilir; gerektiğinde NextReport bulguları açıklar.

## Uygulamadan önce cevaplanacak sorular

- Yetkisiz ya da reddedilmiş işlemde hedef gerçekten değişmeden kalıyor mu?
- Bağımsız inceleyici kaynakları ve işlem kaydını anlayabiliyor mu? Yardımcı model devre dışıyken denetim devam ediyor mu?
- Yapay zekâ önerisinden insan kararı ve gerçek işlem sonucu ayırt edilebiliyor mu?
- İyileşme iddiası gerçek kullanıcı sonuçlarıyla ölçülebiliyor mu; olumsuz etkiler de görülebiliyor mu?

Bu belge **tasarım ve analizdir**. Çalışan entegrasyon, uygulama yetkisi, otomatik yayımlama veya canlıya alma onayı değildir.

[İlgili çalışmalar](README.tr.md)
