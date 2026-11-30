# NextLedger — Blockchain & Record Integrity Analysis

[English](ANALYSIS.md) · [Türkçe](ANALYSIS.tr.md)

> **Güncel yön (NLEDGER-D02, 30 Kasım 2026):** Aşağıdaki dört bağımsız kurum önerisi, bir sonraki sentetik pilot için önceki iki organizasyonlu topoloji ve Fabric önceliğinin yerini alır. Önceki analiz karar geçmişi olarak korunmuştur. Canlı teknoloji seçimi ve gerçek kurum katılımı henüz onaylanmamıştır.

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

## NLEDGER-D02 — Dört bağımsız kurumlu doğrulayıcı ağı (öneri, 30 Kasım 2026)

Kurucu yönü: dört doğrulayıcı yuvasını kurumdan bağımsız biçimde hazırlamak; aşağıdaki kurumları sonradan seçim ve ayrı onay için **aday** olarak kaydetmek.

| Yuva | Önerilen kurum | Önerilen rol |
|---|---|---|
| Doğrulayıcı 1 | Harran Üniversitesi | Pilot koordinasyon merkezi; bir bağımsız doğrulayıcı oyu |
| Doğrulayıcı 2 | Hacettepe Üniversitesi | Bir bağımsız doğrulayıcı oyu |
| Doğrulayıcı 3 | Şanlıurfa Büyükşehir Belediyesi | Bir bağımsız doğrulayıcı oyu |
| Doğrulayıcı 4 | Almanya Üniversitesi | Bir bağımsız doğrulayıcı oyu; geçici kurum etiketi |

Harran Üniversitesi'nin merkez/koordinasyon rolü tek taraflı zincir kontrolü, diğer kurumların özel anahtarlarına erişim veya kaynak verilere ayrıcalıklı erişim anlamına gelmez. Dört doğrulayıcı eşit oy ağırlığına sahiptir. Bunlar önerilen adaylardır; kesinleşmiş işbirliği veya kurum taahhüdü değildir.

### Teknik yön

- Bu sentetik pilot için CometBFT öncelikli adaydır; [NextLedger-Core aktarım önerisi](https://github.com/human-centered-computing/nextopensource/pull/5) (v0.40.0, sabit upstream sürümü) kullanılır. Fabric önceki değerlendirilmiş alternatif olarak korunur; nihai seçim mimari, lisans, güvenlik, bakım ve maliyet incelemesinden sonra yapılır.
- Her bağımsız kurum kendi özel anahtarını ve açık doğrulayıcı kimliğini yönetir. Ortak incelenmiş genesis yapılandırması açık anahtarları ve oy ağırlıklarını içerir; doğrulanmış P2P iletişimi blok önerileri ve imzalı oyları dağıtır. NextLedger, kanıt sunumu ve doğrulama API'lerini sağlar. Konsensüs sıfırdan yazılmaz, özel anahtar paylaşılmaz.
- Üçte ikiden fazla oy gücü gerekir: dört eşit doğrulayıcıdan en az üçü. Protokol varsayımları altında bir hatalı/kapalı doğrulayıcı tolere edilebilir; iki doğrulayıcı kaybında yeni kayıt kesinleşmez. Quorum azaltılmaz. Tek yöneticinin dört test süreci gerçek bağımsız kurum güveni göstermez.
- **Kurumsal işletim bağımsızlığı (kurucunun onayladığı gereksinim):** Harran Üniversitesi dâhil dört kurumdan herhangi biri cevap vermezse, bağlantısı kesilirse veya bütünüyle çökerse diğer üç kurum yeni uygun işlemleri kesinleştirmeye devam etmelidir. Harran koordinasyon merkezi olsa da zorunlu çalışma bağımlılığı değildir. Her kurum kendi doğrulayıcısını, NextLedger API/servisini, zincir veritabanını, anahtar saklama ve yerel işletim bileşenlerini yönetir. Doğrudan yedekli P2P bağlantıları ve bağımsız erişilebilir API uçları kullanılır. Uzlaşma ve normal yetkili kayıt sunma/doğrulama; tek kurumdaki merkezî veritabanına, proxy'ye, kimlik/yapılandırma servisine, DNS'e veya keşif düğümüne zorunlu biçimde bağlı olmaz. Onaylı yapılandırma önceden güvenli dağıtılır; kesintide yetkilendirme atlanmaz. Diğer üç kurum kendi hizmetlerinden uygun yeni işlemleri sunabilir ve kesinleşmiş kanıtı doğrulayabilir. Çöken kurumun yalnız kendisinde bulunan asıl kaynak verileri erişilemeyebilir; ağ bağımsızlığı gizli kaynak verilerin kopyalanması anlamına gelmez.
- **Kabul kriteri:** Harran dâhil her kurumun ağ ve hizmetleri sırayla tamamen izole edilir. Kalan üçü quorum değiştirmeden ve devre dışı kuruma erişmeden kendi API'lerinden yetkili sentetik kayıtları kesinleştirebilmeli ve geçmiş makbuzları doğrulayabilmelidir. Kurum geri geldiğinde zincire yetişmesi ve aynı kesinleşmiş geçmişi edinmesi doğrulanır. İki kurum kaybedilirse kesinleşme güvenli biçimde bekler; geri dönüşte yinelenen veya sahte kesin makbuz üretilmeden uzlaşılır.
- Önce kurumdan bağımsız dört test yuvası, sentetik veri ve geçici anahtarlarla hazırlanır; gelecekte kurum uç noktaları özel NextConfig içinde yapılandırılır. Tek düğümlü başlangıç yerel işleyişi gösterebilir, bağımsız güven sağlamaz. Gerçek kurum bağlantısı için ayrı kurumsal izin, yönetişim, güvenlik ve veri paylaşımı incelemesi gerekir.
- Uygulama kaydı uygulama ID'si üretir; NextLedger sıralı işlem ID'si ve onaylı zaman damgası atar. İçerik taahhüdü, ID'ler, zaman damgası ve izinli alanların deterministik sürümlü kodlaması ile yeni bir gizli nonce üzerinden hesaplanır. Nonce ve asıl veri kurumda zincir dışında kalır; kaynak ID ve kişisel veri zincire taşınmaz. Teknik kayıt bütünlüğü, ilk girdinin doğruluğu veya insan faydası demek değildir.
- Kabul: imza ve taahhüt doğrulama, deterministik uygulama işleme, tekrar/çakışma reddi, dörtte üç onayla kesinleşme, bir doğrulayıcı kesintisinde ilerleme, iki kesintide güvenli durma, kurtarma, zincir yakınsaması ve mahremiyet. Testten önce gecikme, maliyet ve bağımsız inceleme ölçütleri belirlenir.

Kaynak: [CometBFT uzlaşma protokolü](https://github.com/cometbft/cometbft/blob/main/spec/consensus/consensus.md) · [Ağ ve dört düğüm hata toleransı](https://github.com/cometbft/cometbft/blob/main/docs/core/using-cometbft.md).

Durum: **Öneri.** Kurumsal katılım, canlı kurulum, test, anahtar, hukuki/güvenlik kabulü iddiası yoktur. NextArchitecture, NextSecurity ve NextApproval uygulama/yayından önce inceleme yapar; NextResult insanların zamanı, hakları ve güveni üzerindeki etkileri ayrıca ölçer.
