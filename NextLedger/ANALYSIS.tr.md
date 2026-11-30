# NextLedger — Blockchain & Record Integrity Analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

- Analiz: NLEDGER-A01 — 30 Kasım 2026.
- Karar: Kurucu kayıt bütünlüğü için bağımsız NextLedger modülü ve izinli blok zinciri yönünü onayladı. Öncelikli pilot adayı Hyperledger Fabric. Canlı teknoloji/sürüm, düğüm yöneticileri, hukuki veri politikası, anahtar ve dağıtım yetkisi verilmedi.
- Sorumlu: HCC insan yöneticisi; kaynak/kurum sahipleri, bağımsız yönetilen doğrulayıcı alanlar, etkilenen kişiler ve inceleyiciler belirlenecek.
- Kanıt: [NextLedger](https://github.com/human-centered-computing/nextledger) · [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextLedger) · [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance) · [NextContribution](../NextContribution/ANALYSIS.md) · [NextAudit](../NextAudit/ANALYSIS.md) · [NLF-A02](../NextLife-Framework/MODULE-RESPONSIBILITIES.tr.md) · [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final) · [Fabric endorsement](https://hyperledger-fabric.readthedocs.io/en/latest/endorsement-policies.html).
- Kurucu yönü; AI destekli analiz. Depo ve dokümantasyon temeli, çalışan sistem ya da doğrulanmış gerçek kayıt kanıtı değil.

## Human Need & Scope

Kurum kayıtları, emek/katkı, onaylar, periyodik toplanmış veriler ve yayımlanmış sonuçların gizlice değiştirilmesine/silinmesine karşı korunması; anlaşılabilir düzeltme ve itiraz hakkı. Bütünlük ilk girdinin doğruluğunu, hukuka uygunluğu, insan onayını, adaleti veya insan faydasını tek başına kanıtlamaz. Zincire her logu veya ham oyu yazmayız; amaç, veri sınıfı, saklama ve bağımsız incelemeyle uygun kanıtı seçeriz.

## Alternatives & Proposed Architecture

(A) Yetki, yalnız eklemeli denetim ve korumalı yedek; (B) Merkle toplu kanıtları ve bağımsız tanıklı imzalı kayıt; (C) bağımsız organizasyonların izinli Fabric ağı. A/B daha basit başlangıç ve karşılaştırma; bağımsız güven alanları maliyeti haklı çıkarıyorsa C öncelikli pilot yönüdür. Yeni protokol/kripto para/token geliştirilmez. NextArchitecture ve NextOpenSource gerçek upstream sürüm/lisans, kapasite, bakım, güvenlik, kurtarma, maliyet, erişilebilirlik, mahremiyet ve alternatifleri inceleyerek insan onaylı ADR'ye taşır.

Kaynak modül yetkili sürümü ve outbox kaydını atomik kaydeder. NextLedger sürümlü rastgeleleştirilmiş taahhüt, imza, asgari üstveri ve makbuz üretir; yalnız uygun kanıt zincire yazılır. Asıl kayıtlar ve nonce/eşlemeler şifreli/yetkili olarak zincir dışında kalır; tahmin edilebilir verinin düz hash'i ve kişiyle bağ kurulabilen üstveri kullanılmaz. Düzeltme bağlı yeni sürümdür, zincir dışı hukuka uygun silme mümkün kalır. Bağımsız düğümler ve ayrı yönetilen kontrol noktaları tanımlanan hata varsayımları altında geçmiş değişikliği/kesilmeyi tespit etmeyi sağlar. Endorsement politikası ve ordering consensus ayrıdır; mantıksal başlangıç üyeleri Harran Üniversitesi ve HCC; gerçek işletimsel katılım iddiası yok. NextAudit bağımsız inceler, NextSecurity test eder, NextApproval gerekli insan kararını kaydeder, NextConfig güvenli ayar/anahtar referanslarını tutar. NextVote yalnız izinli toplu veya ilişkilendirilemez oy kanıtı kullanır; gizli oy ile seçmen bağlantısı yazılmaz.

## Pilot, Acceptance & Human Benefit

Yalnız sentetik veri ve geçici test anahtarlarıyla [mimari](https://github.com/human-centered-computing/nextledger/blob/main/docs/ARCHITECTURE.md), [pilot kabul planı](https://github.com/human-centered-computing/nextledger/blob/main/docs/SYNTHETIC-PILOT.md) izlenir. Bütünlük, doğrulanabilirlik, erişilebilirlik, tehdit varsayımları, başlangıç yükü, örneklem, gecikme/kaynak maliyeti üst sınırı, kurtarma ve bağımsız inceleyici önceden tanımlanır. Basit imzalı kayıt Fabric sandbox ile karşılaştırılır. Kayıt değişikliği, eksik/kesilmiş zincir, tekrar, düzeltme, hatalı commit, anahtar rotasyonu, izolasyon, mahremiyet ve oy gizliliği test edilir. Tüm yöneticiler birlikte kötü niyetliyse dağıtık zincir de bağımsız güven sağlamaz. İnsan faydası; örneğin tartışmalı kayıt inceleme süresi, erişim ve düzeltme haklarının anlaşılması ile bağımsız değerlendirilir; işlem sayısı fayda kanıtı değildir.

Bu analiz ürün ve pilot yönünü belirler; kapsamı yetkilendirilmiş geliştirme/test NextLedger'da yapılır; gerçek veri ve canlıya geçiş için ayrı karar ve kanıt incelemesi gerekir. Çalışan zincir iddiası yoktur.

## Initial Consortium & Expansion

Kurucu kararı: Harran Üniversitesi ve Human-Centered Computing ile başlayıp diğer kurumları sürümlü, onaylı üyelik yönetişimiyle dahil etmek. [Network Topology](https://github.com/human-centered-computing/nextledger/blob/main/docs/NETWORK-TOPOLOGY.md) önerisi: kurum başına iki olmak üzere dört SmartBFT orderer, sentetik pilotta üye başına bir peer, bağımsız MSP/anahtar yönetimi ve iki kurumun endorsement'ı. Dört orderer için quorum üçtür; varsayımlar altında bir orderer hatası tolere edilir, bir kurucu kurumun bütünüyle kaybı veya ele geçirilmesi tolere edilmez. Yeni üyeler açık rol onayı, kanal geçmişi erişiminin değerlendirilmesi, MSP, geçerli konfigürasyon onayları ve senkronizasyon doğrulamasıyla katılır. Bir bağımsız kurumun kaybına dayanıklı hedef dört ayrı ordering yönetim alanıdır; gerçek bağımsızlık ayrıca doğrulanmalıdır. NextApproval üyelik/yönetişim kararlarını, NextAudit ve NextSecurity kontrol doğrulamasını, NextConfig özel ayar referanslarını yönetir. Gerçek kurum taahhüdü, anahtar, dağıtım veya gerçek veri yetkisi/iddiası yoktur.
