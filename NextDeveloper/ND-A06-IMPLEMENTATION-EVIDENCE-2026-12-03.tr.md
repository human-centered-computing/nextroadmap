# ND-A06 — Güvenlik düzeltmeleri, NextRoadmap aktarımı ve kurul pilotu

[English](ND-A06-IMPLEMENTATION-EVIDENCE-2026-12-03.md) · [Türkçe](ND-A06-IMPLEMENTATION-EVIDENCE-2026-12-03.tr.md)

**03.12.2026 TRT.** ND-A05 sonrasında kurucunun geliştirme talebiyle hazırlanan taslak kodlardır. Bağımsız insan onayı, birleştirme veya canlı dağıtım değildir.

| Proje | Kesin sürüm ve test kanıtı |
|---|---|
| NextDeveloper | [PR #14](https://github.com/human-centered-computing/nextdeveloper/pull/14), güvenlik [a76b376](https://github.com/human-centered-computing/nextdeveloper/commit/a76b376f59ce1c23dd796c447e148e23a4af7ce1), NextRoadmap [b8775eac](https://github.com/human-centered-computing/nextdeveloper/commit/b8775eac1ccbf0500c101d0f83142fc47df22458). [CI](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47114015170): **66 Java (14 core + 52 service), 35 Python, 1 örnek HTTP testi** ve JS syntax başarılı; [repo guard](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47114014952) başarılı; isteğe bağlı Docker smoke atlandı. İki yeni broker testi geçici yerel Git deposunda ayrıca geçti. |
| NextProject | [PR #2](https://github.com/human-centered-computing/nextproject/pull/2), [03bb777](https://github.com/human-centered-computing/nextproject/commit/03bb7771ce9bd1b4019a456e9925e95810f26412). [Backend CI](https://github.com/human-centered-computing/nextproject/actions/runs/47113055291) 5 test başarılı. |
| NextCouncil | [PR #4](https://github.com/human-centered-computing/nextcouncil/pull/4), [4d05f10](https://github.com/human-centered-computing/nextcouncil/commit/4d05f103801a6c365a0f0926ae977cd8e08e677b). Kurmaca kimliklerle 8 Python/SQLite testi yerelde geçti; CI eklendi, kayıt anında uzak sonuç gelmedi. Bağlayıcı karar değil. |

## Durum

- **A05-01/02:** V8'de iş yetkisi normal yetki sorgusundan ayrıldı; orijinal kısa ömürlü oturum yalnız süreç belleğinde, kaynak sürümü/digest/kurum ve gerçek yetki yeniden kontrol ediliyor. Doğrudan ilerletme, yayın ve aşama onayı yolları kaynak güncelliğini kontrol ediyor. Gerçek NextRole proje/repo kapsamı, anlık JWT iptali ve süreç kaybında güvenli servis delegasyonu açık.
- **A05-03:** İş lease/heartbeat, süresi dolan işi koşullu kesme ve eski iş sahibinin sonuç yazmasını engelleme eklendi. Çalışmakta olan dış çağrının gerçek zamanlı iptali, teslim işlerinin çoklu-instance uzlaştırması ve gerçek PostgreSQL kurtarma testi açık.
- **A05-04:** Rapor işlemleri kurum kapsamlı ortak yetki kontrolüne bağlandı. Gerçek proje üyeliği ve hedef depo yetkisi ayrı doğrulanmalı; salt kurum/rol yetkisi yeterli değil.
- **A05-05:** NextProject V2, manuel gerekçe/köken kayıtları, tek sorguda tutarlı kaynak snapshot'ı ve eksik link ID doğrulaması. Eski bilinmeyen gerekçeler uydurulmadı; kaynak digest değişebileceğinden eski binding'ler tekrar alım gerektirir.
- **ND-D04:** Açıkça etkinleştirilen NextRoadmap API/broker, mevcut modül altında proje UUID'siyle Markdown okuma ve yalnız inceleme dalında yazmayı destekliyor. Beklenen Git commit/blob SHA uyuşmazsa reddediyor, eski içerik korunuyor; insan onayı ve güncel onaylı Analyst raporu gerekli. Bağımsız incelenip birleşmiş kesin analiz revizyonunun kalıcı kaydı ve HCTA aşamasına zorunlu devri ile UI/live kabul açık.
- **ND-D05:** NextCouncil bağımsız insan karar çekirdeği sentetik pilotta geliştirildi. Yetkisiz/AI/kendi işi/kurucu override reddi, süre/itiraz/çıkar çatışması, revizyon ve ciddi risk kontrolü test edildi. Gerçek üyeler, onaylı yetki kayıtları, kimlik/evidence ve bağımsız NextDeveloper kurul kapısı yok; gerçek bağlayıcı karar verilmedi.
- **ND-D03:** Mevcut CI'da 11 uzman aşaması ve nihai insan onayı dahil 12 aşama sentetik altyapı ile test edildi; gerçek NextAI + PostgreSQL + Docker yeniden çalıştırılmadı. Üretim ve gerçek 8–12 aşama kabulü tamamlandı sayılmaz.

**İlerleme sırası:** Bağımsız insan kod incelemesi → proje/repoya özel NextRole ve açık güvenlik/kurtarma maddeleri → gerçek kanonik analiz revizyonunu bağlayan teslimat kapısı → gerçek kurul yönetişimi/onayı → izole gerçek ürün kabulü. Ayrı yetkili staging için DB yedeği, eski işçiler durdurulduktan sonra önce NextProject V2, sonra NextDeveloper V8; kesilen işler yeniden yetkilendirilmeli ve güncel proje kaynağı yeniden alınmalıdır. Ana dal, canlı sistem veya üretim değiştirilmedi.
