# Human-Centered Computing — durum, eksikler ve gelecek planı raporu

[English](PORTFOLIO-REVIEW-2026-11-27.md) · [Türkçe](PORTFOLIO-REVIEW-2026-11-27.tr.md)

**Değerlendirme tarihi:** 27 Kasım 2026 · **Durum:** Analiz ve planlama; önerilen öncelikler insan onayına tabidir. Bu rapor portföy düzeyindedir, proje bazlı analizlerin yerine geçmez.

## Yönetici özeti

Ekosistem kavramsal mimariden tanımlı bir yazılım üretim modeline ve ilk test edilmiş yeniden kullanılabilir ürün temeline ilerledi. En kritik eksik yeni modül adı değil, **modüllerin birlikte çalışması ve insana sağlanan faydanın kanıtlanmasıdır**.

Doğrulanan envanter: **18 organizasyon deposu** (7 açık, 11 gizli), **31 NextLife modül/çalışma alanı klasörü**, incelenen NextRoadmap ana dalında **46 proje analiz kaydı ve bir analiz şablonu**. Bu güncellemede NextConfig için 47. ayrı proje analizi önerilmiştir. Depo ve belge sayıları uygulamaların çalıştığını göstermez.

## Olgunluk değerlendirmesi

| Alan | Doğrulanan durum | Eksikler |
|---|---|---|
| [HCC yönetişim](https://github.com/human-centered-computing/.github) | Politikalar, mühendislik ve katkı standartları, yapay zekâ yönetişimi, iki dilli README standardı | Sorumlu kişiler, bağımsız inceleyiciler, zorunlu inceleme kontrolleri, lisans/görünürlük gerekçeleri ve uygulama kanıtı |
| [NextRoadmap](https://github.com/human-centered-computing/nextroadmap) | Gizli ve merkezi analiz alanı, proje bazlı klasörler | Planların güncelliği, kararlar, sürümler, alternatifler, bağımlılıklar ve kabul ölçütleri; çalışan uygulama yok |
| [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) | 12 insan/yapay zekâ/hibrit rolü, başarılı danışman nitelikli depo kontrolü çalıştırmaları, yerel Git şablonları | Çalışan orkestratör, görev durumları, uzman roller arası aktarım, sınırlı yetkiler, kalıcı kanıt ve bağımsız onay |
| [NextArchitecture](https://github.com/human-centered-computing/nextarchitecture), [NextDesign](https://github.com/human-centered-computing/nextdesign), [NextSecurity](https://github.com/human-centered-computing/nextsecurity), [NextDevOps](https://github.com/human-centered-computing/nextdevops), [İnsan Merkezli Dönüşüm Mimarı](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) | Bağımsız gizli çalışma alanları ve şablonlar | Proje başına mimari kararlar, arayüz/erişilebilirlik çıktıları, test/güvenlik kanıtları, sürüm/geri dönüş ve insan faydası baz ölçümü |
| [NextOpenSource](https://github.com/human-centered-computing/nextopensource) | Açık ortak Core kütüphanesi; NextID-Core kaynak sürümü sabitlenmiş ve doğrulanmış | Diğer bileşenler için kaynak kökeni, lisans, bakım, bağımlılık, güvenlik ve güncelleme incelemesi; gelişigüzel kod aktarımı yapılmaması |
| [NextID](https://github.com/human-centered-computing/nextid) | Açık ürün, iki dilli kaynak ve README, PostgreSQL/Docker derlemesi; son aday derleme ve sentetik realm testi başarılı; PR #1 birleştirildi | Rapor anında ana dal imaj yayını sürüyor. İmaj etiketi/digest, paket görünürlüğü, tam yerelleştirme, güvenlik, erişilebilirlik, yedek/geri yükleme ve kimlik yaşam döngüsü doğrulanmalı |
| [NextConfig](https://github.com/human-centered-computing/nextconfig) | Gizli kurum/alan adı/modül hiyerarşisi; Harran altında NextLife, NextID, NextRole klasörleri ve README'ler | Gerçek onaylı yapılandırma şeması, sır yönetimi, kurum izolasyonu, kuru çalıştırma, onay, geri dönüş ve ortam ayrımı; gerçek kurum kurulumu yok |
| [NextLife Framework](https://github.com/human-centered-computing/nextlife-framework) | 31 modül/çalışma alanı; ağırlıklı olarak tanımlar | NextRole, NextApproval, kimlik/kurum/kişi ve görev akışı sözleşmeleri; HCC'de çoğu servis ve entegrasyon henüz yok |
| [Bağımsız İnsan Merkezli İnceleme Kurulu](https://github.com/human-centered-computing/human-centered-review-council) / [NextCouncil](https://github.com/human-centered-computing/nextcouncil) | Kurul tüzüğü, inceleme usulleri ve vaka yönetimi tanımı | Gerçek bağımsız insan üyelerinin atanması, yetki, rıza, çıkar çatışması, itiraz, kanıt ve çalışan servis |
| [Tapetum Framework](https://github.com/human-centered-computing/tapetum-framework) | Araştırma kaynakları, deney protokolleri ve sonuçlar | Deneylerin yeniden üretimi, sınırlılıklar ve insan etkisinin bağımsız değerlendirilmesi |
| [Tapetum Sentinel](https://github.com/human-centered-computing/tapetum-sentinel) | Mimari temel, API ve yer tutucu servis/testler | Çalışan görüntü iş hattı, veri kökeni, model değerlendirmesi, çevrimdışı çalışma, gizlilik ve kullanım örneği |
| [PII-Shield](https://github.com/human-centered-computing/pii-shield) | README/lisans, kavramsal mimari | Çalışan tespit/maskeleme hattı, doğruluk, veri sızıntısı ve hata testleri |
| [Human-Centered Universe](https://github.com/human-centered-computing/human-centered-universe) | Anlatı, çeviri, web ve deney varlıkları | Etkileşimli deneyim, erişilebilirlik, yeniden üretilebilirlik ve kanıt sınırlarının doğrulanması |

## Öncelikli gelecek planı

Öncelikler öneridir; takvim veya canlı kurulum yetkisi değildir.

| Öncelik | Yapılacak çalışma | İlgili çalışma alanları | Tamamlanma kanıtı |
|---|---|---|---|
| P0.1 | İlk ürün dağıtımını bitir | NextID, NextDevOps, NextSecurity | İmajın doğrulanmış digest ile çekilmesi, sentetik realm'in çalışması, giriş/çıkış, süresi dolan ve iptal edilen yetkiler, tema/dil, lisans ve güvenlik kontrolleri |
| P0.2 | Kimlik, rol ve kurum yapılandırmasını bütünleştir | NextRole, NextID, NextConfig, NextArchitecture | Onaylı rol/grup politikası, ayrı kimlikler ve kurum sınırları, varsayılan reddetme, kurum izolasyonu, kendi yetkisini verememe, iptal ve ayar geri dönüşü |
| P0.3 | Tek bir sınırlandırılmış sentetik görevle yazılım fabrikasının uçtan uca çalışmasını kanıtla | NextDeveloper, NextRoadmap, NextArchitecture, NextDesign, NextOpenSource, NextSecurity, NextDevOps | Kalıcı görev/sürüm kimliği, rol başına girdi/çıktı, kapsamlı yetki sınırları, test kanıtı, insan onayı, sürüm ve geri dönüş kaydı. Kendi işini onaylama yok |
| P0.4 | İnsan faydası ve katkının bağımsız incelemesini kur | İnsan Merkezli Dönüşüm Mimarı, NextResult, NextContribution, NextAudit, İnceleme Kurulu | Başlangıç ölçümü, gerçek sonuç ve olumsuz etkiler, belirsizlik, bağımsız katkı kanıtı, gerekçeli insan kararı ve gerçek inceleyici ataması |
| P1 | Ortak yürütme temelleri | NextTask, NextFlow, NextIntegration, NextLog, NextMonitor, NextStorage, NextApproval | Sürümlenmiş API/olay sözleşmeleri, kalıcı iş akışı ve kurtarma, gizlilik gözeten kayıtlar, yedek ve geri yükleme testleri; yetki tekrarı yok |
| P2 | Pilot kanıtına göre genişlet | Diğer NextLife modülleri ve bağımsız araştırma projeleri | Proje bazlı yeniden kullanım/özgün geliştirme kararı, insan ihtiyacı, kaynak/lisans incelemesi, uygulanabilir kabul ölçütleri ve bağımsız sonuç kanıtı |

## İlk kabul pilotu ve ölçüm

Gerçek kurum kimlikleri yerine sentetik hesaplar ve izole ortam kullanılır. Giriş süresi, görev tamamlama ve hata oranı; erişilebilirlik ve dil kapsamı; yetkisiz, süresi dolmuş ve iptal edilmiş erişimin reddi; yapılandırma süresi ve geri dönüş/kurtarma ölçülür. Gerçek değerler, yöntem, koşullar, belirsizlik ve zararlar kaydedilir. Pilot öncesinde başlangıç ve hedef değer insan inceleyicilerle belirlenir. Docker derlemesinin başarısı, depo veya commit sayısı tek başına insan faydası değildir.

## Öncelikle alınması gereken kararlar

1. Pilot ve sürüm için sorumlu insan ve bağımsız inceleyiciler.
2. NextID özgün ürün lisansı, güvenlik kabulü, imaj görünürlüğü ve sürüm etiketi.
3. NextID–NextRole modeli ve NextConfig sır/kurum izolasyonu sözleşmesi.
4. Onaylı sentetik fabrika görevi ve sonuç ölçütleri; gerçek kurum kurulumu ayrıca yetkilendirilir.

## Kanıtlar ve takip

- [NextID PR #1](https://github.com/human-centered-computing/nextid/pull/1) — [aday derleme ve test](https://github.com/human-centered-computing/nextid/actions/runs/45969099667) başarılı, ana dala birleştirildi.
- [Ana dal derleme/yayın işi](https://github.com/human-centered-computing/nextid/actions/runs/45969852612) — değerlendirme anında devam ediyor; yayın veya üretim ortamı hazır iddiası yok.
- [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextConfig analizi](../NextConfig/ANALYSIS.md) · [NextLife temel analizi](../NextLife-Framework/ANALYSIS.md).
- [Portföy analizi](ANALYSIS.md) · [NextID analizi](../NextID/ANALYSIS.md) · [NextRole analizi](../NextRole/ANALYSIS.md) · [NextDeveloper analizi](../NextDeveloper/ANALYSIS.md) · [NextResult analizi](../NextResult/ANALYSIS.md) · [NextContribution analizi](../NextContribution/ANALYSIS.md) · [NextAudit analizi](../NextAudit/ANALYSIS.md).

Raporda kurum sırları ve kişisel veri yoktur. NextRoadmap gizli kalır. Uygulama, hassas bilgilerin yayını ve canlı kurulum ayrı yetkilendirme gerektirir.
