# İnsan merkezli yapay zekâ: katkı, bağımsız denetim ve hız

[English](HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.md) · [Türkçe](HUMAN-CENTERED-AI-OVERSIGHT-RESEARCH.tr.md)

- Araştırma ID: HCC-R01, revizyon 1, 29.11.2026.
- Durum: Önerilen araştırma ve analiz; önerilen öncelik P0, teslim tarihi ve uygulama yetkisi yok.
- Ana proje: [HCC portföy analizi](ANALYSIS.md). Özel planlama kaydı; yeni proje veya çalışan sistem kurulmuş değildir.
- Karar sahibi: HCC insan sorumlusu. Sorumlu insan araştırmacı ve bağımsız inceleyici belirlenecek. Araştırma soruları kullanıcıya aittir; yapay zekâ destekli sentez ve deney tasarımı insan incelemesi bekler.

## 1. İnsan ihtiyacı ve ana araştırma sorusu

Yapay zekâ destekli üretim, insanın düşünsel ve pratik katkısını görünmez kılabilir, tek bir denetçinin yetkinliğini aşan uzmanlıkları birleştirebilir ve denetim birikimine yol açabilir. İnsanların katkısının tanınmasına, güvenilir ve zamanında denetime, iradelerini, haklarını ve güvenliklerini kaybetmeden gerçek fayda elde etmeye ihtiyacı vardır.

**İnsan merkezli bir yapay zekâ geliştirerek insan katkısını güvenilir kanıtlarla değerlendirebilir, çok disiplinli yapay zekâ çıktılarını yetkin ve bağımsız insanların sürdürülebilir hızda denetlemesini destekleyebilir ve karar yetkisini yapay zekâya devretmeden insana sağlanan faydayı ölçebilir miyiz?**

| Araştırma problemi | Araştırma sorusu | Sınanacak hipotez |
|---|---|---|
| RQ1 — İnsan katkısı | İnsan-yapay zekâ ortak çalışmasında gerçek insan katkısının kanıtlarını toplama, gruplama ve bağlamsal değerlendirmeyi yapay zekâ ile nasıl otomatikleştirebiliriz? | Kanıta dayalı öneriler, yanlış atıf ve gözetimi artırmadan katkı tespitini iyileştirir, inceleme yükünü azaltır. |
| RQ2 — Uzmanlık ve bağımsız denetim | İnsan Merkezli İnceleme Kurulu (Human-Centered Review Council, HCRC), tek bir insanın tüm alanlarda yetkin olmadığı çok disiplinli çıktıları nasıl değerlendirir? | Kanıta bağlı uzmanlık ayrıştırması, tekrarlanabilir kontroller ve nitelikli bağımsız uzmanlara yönlendirme hata tespitini ve karar izlenebilirliğini iyileştirir. |
| RQ3 — Hız | İnsan merkezli yapay zekâ denetim asistanı insan denetimini koruyarak toplam inceleme süresini güvenle azaltabilir mi? | Paralel hazırlık, risk temelli yönlendirme ve bağımsız doğrulama, önemli hata tespitini kötüleştirmeden insan emeğini ve süreyi azaltır. |

İnsan faydası, üç problemin ortak ve birincil sonucudur; dördüncü bir teknik puan değildir. Hız, çıktı sayısı, teknik kalite ve katkı puanları kanıtlanmış faydanın yerini tutmaz.

## 2. Mevcut durum ve eksikler (29.11.2026 belge incelemesi)

- [NextContribution NCT-03](../NextContribution/README.md): commit sayısı yerine anlamlı katkı, insan faydası öncelikli altı ölçüt, bilinmeyen/uygulanamaz değerleri, bağımsız doğrulama ve itiraz tanımlı (incelenen blob: 83645e621434eec64253b829dad94d3050ffc9ed). Çalışan servis veya doğrulanmış otomasyon yok.
- [HCRC kuruluş alanı](https://github.com/human-centered-computing/human-centered-review-council/blob/main/README.md): yetkin, bağımsız ve yetkilendirilmiş üyeler olağan dosyaları eşzamansız inceleyebilir; ciddi risk ve uyuşmazlıklar üst incelemeye gider. Henüz atanmış üyeler veya aktif görev yetkisi yok (blob: 84f8d898f36527d6dd2ebd87948c5b2843ff7e1a).
- [NextCouncil NC-01](../NextCouncil/README.md): mevcut önerilen inceleme uygulaması; kanıt, yetki kapsamı, gerekçeli insan kararı ve itiraz tasarlanmış, aktif servis yok (blob: a76e110faafd23e45b3ca31aef31823e3c14c6a3).
- [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper/blob/main/README.md), [NextAI](../NextAI/ANALYSIS.md), [NextAudit](../NextAudit/ANALYSIS.md) ve [NextResult](../NextResult/ANALYSIS.md) planlanan üretim, yapay zekâ adaptörleri, bağımsız denetim ve sonuç değerlendirmesini tanımlıyor. Bu analizde bütünleşik çalışan sistem, ölçülmüş insan faydası veya karşılaştırmalı inceleme hızı doğrulanmadı.

## 3. Alternatifler ve önerilen mimari

A: tamamen insan incelemesi; B: deterministik kanıt hazırlığı/testler ve insan incelemesi; C: çok disiplinli yapay zekâ destekli hazırlık, deterministik bağımsız kontroller ve insan incelemesi. Uzman heyetine yönlendirme üç alternatifte de yetkinlik açığını giderecek bir süreçtir. Yeni model eğitmeden önce mevcut sağlayıcıdan bağımsız modellerin kanıt erişimi ve kontrollerle yeterli olup olmadığını incele; yerel/onaylı uzak sağlayıcılar, sürüm, lisans, veri koşulları, maliyet, enerji, erişilebilirlik ve bakım karşılaştırılsın. Yeni temel model, sağlayıcı veya Core seçimi onaylanmış değildir. Mevcut GitHub kayıtları ve testler aday kanıttır; bağımlılık lisansı doğrulanmış sayılmaz.

| Mevcut yapı | Önerilen sorumluluk |
|---|---|
| [NextDeveloper](../NextDeveloper/ANALYSIS.md) / NextCode | Yetkili görev kayıtları, sürümler, yapay zekâ beyanları, test referansları; gerçek katkı sahibi ve yükleyici ayrımı. |
| [NextContribution](../NextContribution/ANALYSIS.md) | Anlamlı katkıları grupla, NCT-03 ölçütlerine kanıtlı öneriler/belirsizlik ekle, düzeltme ve bağımsız doğrulamayı sağla. |
| [NextAI](../NextAI/ANALYSIS.md) | Sağlayıcıdan bağımsız insan merkezli denetim asistanı: alan iddialarını ayır, izinli kanıtları getir, desteksiz iddiaları işaretle, karşı örnek ve belirsizlikleri göster. |
| [NextSecurity](../NextSecurity/ANALYSIS.md) / [NextAudit](../NextAudit/ANALYSIS.md) | Tekrarlanabilir testler, bağımsız kaynak ve kanıt denetimi; yapay zekâ açıklaması veya modellerin uzlaşması tek başına kanıt değildir. |
| [NextCouncil](../NextCouncil/ANALYSIS.md) / [HCRC](../Human-Centered-Review-Council/ANALYSIS.md) | Dosya kabulü, alan/risk/yetkinlik/çıkar çatışmasına göre yönlendirme, gerekçeli insan kararı, üst inceleme, itiraz, revizyon ve denetim izi. |
| [Next Human-Centered Transformation Architect](../NextHumanCenteredTransformationArchitect/ANALYSIS.md) | İnsan ihtiyaçları, katılımcı alternatifler, yararlanıcı ve zarar göstergeleri ile sonuç hipotezlerini belirle; incelenen bulguları NextResult'a bağla; kurulun veya teknik denetimin yerini alma. |
| [NextResult](../NextResult/ANALYSIS.md) / [NextVoice](../NextVoice/ANALYSIS.md) | Yararlanıcıların başlangıç ve takip sonuçları, geri bildirim, olumsuz etkiler, belirsizlik. |

Akış: yetkili görev ve rıza → sürüme bağlı kanıt ve katkı adayları → bağımsız risk/uzmanlık ayrıştırması ve paralel kontroller → kaynak, boşluk, çelişki ve sınırlamaları gösteren öncelikli inceleme dosyası → yetkin bağımsız insan incelemesi veya erteleme/üst inceleme → gerekçeli insan kararı → sonuç ölçümü, düzeltme ve itiraz. Sabit dosya/katkı kimliği, aktör/rol, kaynak/sürüm/hash, risk/alan, kontrol sonucu, model/araç sürümü, belirsizlik, süre ve inceleme durumu kaydedilir; korumalı özgün kanıt yetkili sahibinde kalır. Mükerrer kayıt sistemi kurulmaz.

Yapay zekâ üye atamaz, kurul adına onaylayamaz, imzalayamaz, oy kullanamaz; yayını yetkilendiremez, ihtilaflı insan katkısında nihai kararı veremez. Ciddi çözümsüz risk, eksik yetkinlik, eski/sahte/tekrar kullanılan kanıt, çıkar çatışması, bağımsız uzman yokluğu veya bilgi eksiğinde erteleme/üst inceleme gerekir. Çok sayıda yapay zekânın uzlaşması bu engelleri kaldıramaz. Asgari yetki, veri minimizasyonu, erişim/saklama kuralları, rıza/düzeltme, üretici ajandan bağımsızlık, saldırı ve komut enjeksiyonu testleri, bağımsız insan doğrulaması gerekir. Otomatik kişi sıralaması, cezalandırıcı gözetim, ücret kararı ve varsayılan özel prompt kaydı yok. Erişilebilir inceleme dosyası; ana dil İngilizce, Almanca/Türkçe/Arapça yerelleştirme ve Arapça sağdan sola desteği sınanmalıdır.

## 4. Deney tasarımı ve önerilen kabul ölçütleri

Düşük riskli sentetik örneklerle başla; gerçek personel değerlendirmesi veya hassas veri yok. Commit içermeyen fikir, ortak yazarlık, çok commitli tek katkı, belirsiz atıf, içine hata yerleştirilmiş çok disiplinli çıktı, eski/sahte kanıt, çelişkili değerlendirme ve uzman yokluğu örnekleri dahil edilir. Bağımsız yetkin insanlar referans etiketlerini/uyuşmazlıkları değerlendirir. Hazırlık ve değerlendirme ayrılır; A/B/C eşleştirilmiş ve katmanlandırılmış örneklerde, rastgele/dengelenmiş inceleme sırası, sabit sürümler ve gizli referans etiketleriyle karşılaştırılır. Örneklem büyüklüğü, pratik etki, belirsizlik aralıkları, uyuşmazlık çözümü ve kabul edilebilir doğruluk farkı önceden belirlenir. Olumsuz sonuçlar, alt grup/uzmanlık farkları, uç değerler ve sınırlamalar raporlanır; küçük pilot evrensel güvenlik kanıtı değildir.

| Boyut | Başlangıç ve ölçüm | Önerilen kabul (ön kayıt ve insan incelemesine tabi) |
|---|---|---|
| Katkı | Manuel kanıt kapsamı; referansla kesinlik/duyarlılık, yanlış/eksik/tekrar atıf, süre ve düzeltme oranı | Test örneklerinde tekrar katkı yok; bilinmeyen korunur; bağımsız doğruluk manuel yöntemden kötü değil; belirsizlik raporlanır. |
| Denetim kalitesi | Uzmanlık kapsamı, kanıt doğruluğu, ciddiyet ağırlıklı hata tespiti, yanlış alarm, kaçan ciddi hata, inceleyici uyumu/izlenebilirlik | Sentetik testlere bilerek eklenen tüm kritik engeller tespit edilip üst incelemeye gider; genel önemli-hata tespiti önceden belirlenen sınırda manuelden kötü değil. Gerçek dünyada hiç hata kaçmayacağı iddia edilmez. |
| Hız ve sürdürülebilirlik | Kuyruk/yönlendirme/düzeltme dahil toplam süre, aktif insan dakikası, p50/p95, işlem hacmi, hesaplama/maliyet/enerji | Keşifsel hedef: manuel yöntemin medyan aktif insan süresine göre en az %20 azalma, önemli hata tespiti veya hak güvencelerinde kötüleşme yok; toplam süre ve kuyruk uç gecikmeleri ayrı raporlanır. |
| İnsan faydası | Başlangıç/takip iş yükü, kararı anlama/itiraz edebilme, adil katkı ve insan iradesi, yararlanıcı sonuçları ve zararlar | Belirli yararlanıcılar için teknik ölçütlerden ayrı gözlenen iyileşme; beklenen/gözlenen/bağımsız doğrulanan fayda ayrımı; hız için hak ve güvenlik feda edilmez. |

Kanıt zayıfsa, doğruluk düşerse, atıf adaletsizleşirse, yük başka kişilere taşınırsa, otomasyona aşırı güven artarsa, maliyet orantısızsa veya ciddi riskler kalırsa hipotez reddedilir, revize edilir ya da ertelenir. Burada gerçekleşmiş ölçüm veya garantili iyileşme yoktur.

## 5. Araştırma sırası ve yetkilendirme

1. P0: Sorular, mevcut yetki sınırları, uzmanlık matrisi, risk sınıfları ve ölçütler insan incelemesinden geçsin; kararlar ancak inceleme sonrası güncellensin.
2. P0: Sentetik test seti, kör referans etiketleri, ölçüm protokolü ve test örnekleri; mahremiyet, erişilebilirlik, atıf ve eşikler bağımsız incelensin.
3. P1: Ayrı insan geliştirme izninden sonra mevcut ilgili projelerde en küçük prototip; manuel/deterministik/yapay zekâ destekli yöntemleri karşılaştır; maliyet, olgu ve sınırlamaları kaydet.
4. P1: Sonuçlar, insan yükü, insan faydası ve hatalar bağımsız analiz edilsin; sadece uygun biçimde anonimleştirilmiş, izinli, tekrarlanabilir bulgular yayımlansın. Hipotez ve güvenceler güncellensin.
5. P2: Bağımsız inceleme ve ayrı yönetişim, teknik ve mahremiyet izinlerinden sonra geniş alan pilotları düşünülsün. HCRC üyeliği ve faaliyete geçmesi ayrı insan kararlarıdır.

Mevcut proje planlarını tamamlar; kapsam, görünürlük, lisans, kurul yetkisi ve onaylı kilometre taşlarını değiştirmez. Önerilen inceleme uygulaması NextCouncil'dır; yeni uygulama adı oluşturulmadı. Uygulama geliştirilmedi.
