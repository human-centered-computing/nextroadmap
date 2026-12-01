# NextLife — module responsibilities and integration boundary analysis

[English](MODULE-RESPONSIBILITIES.md) · [Türkçe](MODULE-RESPONSIBILITIES.tr.md)

- Analiz kimliği: NLF-A02 — 30 Kasım 2026. [NLF-A01](ANALYSIS.md) ekidir; önceki proje analizleri ve kararlarının yerine geçmez.
- **Durum:** İnceleme için önerilen sistem geneli sorumluluk haritası. Geliştirme, gerçek veri erişimi, kaynak kod aktarımı, servis aktivasyonu, yeni yetki, bütçe veya yayın yetkisi vermez.
- Kapsam: Framework kataloğunda 35 doğrulanmış bağımsız ürün deposu; 9 ilişkili HCC temel/yönetişim/uzmanlık çalışma alanı; kuruluşta toplam 51 depo. Kalan yedi depo Framework, .github yönetişim, Human-Centered Review Council, Human-Centered Universe, Tapetum Framework, Tapetum Sentinel ve PII Shield'dır; yedi ek NextLife uygulama modülü değildir.
- Kanıt: [Framework kataloğu a63026e](https://github.com/human-centered-computing/nextlife-framework/blob/a63026e06d61367a2a2a37b6b8f2f9d75186ef79/README.md), [NextRoadmap 3e8e66e](https://github.com/human-centered-computing/nextroadmap/tree/3e8e66e200840879cbbf8b2b483d87cefac3c200); 35 modül README'si, 33 modül analiz kaydı, dokuz destek çalışma alanının README ve analiz kayıtları, NextHumanAI analizi ve kurul dokümantasyonu okundu. Canlı sistem doğrulaması yapılmadı; mevcut ürün ve taşıma belgelerindeki durumlar bildiriliyor. Yeni test çalıştırılmadı.
- Sorumluluk: HCC insan yöneticisi; geliştirme öncesinde yetkili ürün/veri sahipleri, etkilenen kişi temsilcileri ve bağımsız inceleyici belirlenecek. Yapay zekâ destekli sentez, kaynak bağlantıları korunmuştur. İngilizce esas, Türkçe çeviri.

## Design principles

Her ürün kendi alan verisi, sözleşmesi, kodu, sürümü ve yetki uygulamasının sahibidir. Gerekçesi varsa ortak kimlik, bağlayıcı, depolama, yürütme motoru ve denetim arayüzleri paylaşılır; herkesin veri tabanı paylaşılmaz. Kurumsal ayar özel NextConfig'te, açık kaynak uyarlaması NextOpenSource'tadır. İngilizce esas; Almanca, Türkçe ve Arapça kullanıcı dili gereksinimleridir. Kaynak bağlantılı, yetki kontrollü API/olay kullanılır; isteğe bağlı diğer servisler kapalıyken bağımsız servisler açılabilmelidir. Çalışma zamanı bağımlılığı, saklama teknolojisi, API, dağıtım ve uygulama ayrıntıları gözden geçirilmiş mimari karar, en az yetki ve ayrı onay gerektirir.

## Identity, institutional structure and user access

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextLife](https://github.com/human-centered-computing/nextlife) | Kişiselleştirilmiş portal; kullanıcıya yetkili uygulamaları, menüleri ve ortak erişilebilir arayüzü sunar. | Modüllerin iş verisini sahiplenmez; tüm servisleri tek uygulamada birleştirmez. |
| [NextID](https://github.com/human-centered-computing/nextid) | Kim, hangi hesap/grup? Kimlik, oturum, SSO ve teknik kullanıcı/grup kayıtları; onaylanan eşlemeleri uygular. | Kurumsal yetki politikasının veya birleşik kişi dosyasının sahibi değildir. |
| [NextRole](https://github.com/human-centered-computing/nextrole) | Kişi ve grup hangi işlemi hangi kapsamda yapabilir? Rol, izin, atama, vekâlet, süre ve iptal yönetimi. | Kimliği ve kurum hiyerarşisini kopyalamaz; her ürün yetkiyi kendi sınırında uygular. |
| [NextOrg](https://github.com/human-centered-computing/nextorg) | Kurum, birim, bölüm, kurumlar arası ilişki ve üyelik geçmişini yönetir. | Kurumsal yapı teknik oturum grubu veya yetki ataması değildir; onaylı eşlemeler kullanılır. |
| [NextPerson](https://github.com/human-centered-computing/next-person) | Yetkili kurum, modül ve servis kaynaklarındaki insanla ilgili tüm bilgileri tek noktada, yetkiye göre bir araya getirir; kişinin kendi bilgilerine erişimi, veri kaynağı ve düzeltme. | İkinci kimlik, parola veya sınırsız ortak kişi veri tabanı oluşturmaz; asıl kaynak otoritesi korunur. |

## Data, knowledge and documents

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextIntegration](https://github.com/human-centered-computing/nextintegration) | API, veri tabanı ve dış sistem bağlantıları; yeniden kullanılabilir bağlayıcı, veri eşleme, güvenli alışveriş. | Periyodik görevlerin, iş verisinin veya kaynak izinlerinin sahibi değildir. |
| [NextCollect](https://github.com/human-centered-computing/nextcollect) | Yetkili kaynaklardan periyodik veri alır; tarihsel/anlık veya artımlı kayıt, kontrol noktası, doğrulama, tekrar önleme ve çalışma geçmişi. | Bağlayıcıları ve onaylı depolamayı kullanır; ikinci genel iş akışı motoru ya da insan form servisi kurmaz. |
| [NextForm](https://github.com/human-centered-computing/nextform) | Çok dilli form tasarımı, alan doğrulama ve yetkili/katılımcı yapılandırılmış veri girişi. | Geri bildirim/oy karar mantığının veya zamanlanmış kaynak alımının sahibi değildir. |
| [NextData](https://github.com/human-centered-computing/nextdata) | Yapılandırılmış veriye erişim, şema, veri sahipliği, üstveri, sınıflandırma, kaynak izi ve kalite/yönetişim. | Tüm modülleri sınırsız veri ambarına dönüştürmez; asıl iş kayıtları sahiplerinde kalır. |
| [NextStorage](https://github.com/human-centered-computing/nextstorage) | Dosya ve nesne depolama, sürümlü içerik referansı, şifreleme, erişim, yedekleme ve kurtarma. | Belge düzenleme, arşiv imha kararı ve iş anlamının sahibi değildir. |
| [NextDocs](https://github.com/human-centered-computing/nextdocs) | Belge üretimi, ortak çalışma, uygun olduğunda OCR, sürümler, belge üstverisi ve iş akışları. | Dosya için NextStorage, uzun dönem politikası için NextArchive; onay NextApproval'da. |
| [NextArchive](https://github.com/human-centered-computing/nextarchive) | Kayıtların saklama süresi, koruma, hukuki saklama, kontrollü erişim, yetkili imha ve bütünlük kanıtı. | Aktif belge ve yedeğin yerine geçmez; politika ve yetki olmadan otomatik silme yapmaz. |
| [NextSearch](https://github.com/human-centered-computing/nextsearch) | Tüm modüllerde yetki filtreli arama, indeksleme, keşif, sonuç bağlantısı ve izin/silme değişikliğinin yansıması. | İndeks türetilmiş ve yeniden oluşturulabilir; asıl veri kaydı veya yetki atlatma aracı değildir. |
| [NextKnowledge](https://github.com/human-centered-computing/nextknowledge) | Doğrulanmış, sürümlü ve kaynaklı kurumsal bilgi, prosedür, sık sorular ve rehberler; düzeltme süreci. | Ham arama sonucu veya AI cevabını incelemesiz onaylı bilgiye dönüştürmez. |

## Work, communication and service delivery

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextTask](https://github.com/human-centered-computing/nexttask) | Günlük işler, sorumlu atama, öncelik, süre, durum ve tamamlanma kanıtı. | Yapısal dönüşüm projesi veya onay kararı değildir. |
| [NextProject](https://github.com/human-centered-computing/nextproject) | Yetkili yapısal dönüşüm projesi: hedef, kilometre taşı, kaynak, risk, sorumlu ve sonuç. | Ham geri bildirim veya günlük görev kuyruğu değildir; bitiş faydayı kanıtlamaz. |
| [NextFlow](https://github.com/human-centered-computing/nextflow) | Sürümlü iş akışı, tetikleyici, süreç yürütme, durum geçişi, hata/telafi ve insan bekleme adımları. | Onay ister/bekler, kendi onay vermez. Uygun ortak motoru tekrar kullanır. |
| [NextApproval](https://github.com/human-centered-computing/nextapproval) | Kapsam ve sürüme bağlı yetkili insan onayı, ret, erteleme, düzeltme ve gerekçeli karar geçmişi. | İşi yürütmez veya kurul incelemesinin yerine geçmez; AI sonuç doğuran kararları onaylayamaz. |
| [NextSupport](https://github.com/human-centered-computing/nextsupport) | Teknik ve operasyonel destek talepleri, kullanıcı yardımı, olay yönlendirme, çözüm ve hizmet geçmişi. | Genel katılım/etki kanalı değildir; Voice/Task ile aynı vakayı tekrar açmak yerine bağlantı kurar. |
| [NextMessage](https://github.com/human-centered-computing/nextmessage) | İnsanlar ve yetkili ekipler arasında platform içi mesajlaşma ve konuşmalar. | Sistem bildirim dağıtımı veya asıl karar kaydı değildir. |
| [NextNotify](https://github.com/human-centered-computing/nextnotify) | Olay bazlı bildirim, kanal/öncelik/tercih, tekrarsız gönderim ve teslim durumu. | Mesajlaşma konuşmalarını sahiplenmez; olay ve iş kaydı kaynak modülde kalır. |

## Human participation, research and measured outcomes

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextVoice](https://github.com/human-centered-computing/nextvoice) | Bireysel sorun, öneri, itiraz ve insan merkezli ölçüm verisi. Her bildirim için üç ayrı değerlendirme: gerekçeli yanıt, gerekirse görev, yapısal ihtiyaç varsa proje. | Toplu oylama, rutin destek veya otomatik proje açma değildir; görev/proje açılmama gerekçesi de kaydedilir. |
| [NextVote](https://github.com/human-centered-computing/nextvote) | Belirli gruptan toplu bilgi, anket/istişare veya yetkili karar/oylama; katılım ve gizlilik kuralları. | Her anket bağlayıcı oylama değildir; oy tek başına rıza, yetki veya insan faydası kanıtı değildir. |
| [NextResult](https://github.com/human-centered-computing/nextresult) | Başlangıç/sonrası kanıtlarıyla gerçek insan faydası, haklar, zararlar, dağılım ve belirsizliği değerlendirir; yetkili anonim sonuç yayımlar. | Faaliyet, tamamlanma, popülerlik veya beklenen faydayı doğrulanmış sonuç saymaz. |
| [NextAgora](https://github.com/human-centered-computing/nextagora) | Fikir, eleştirel tartışma, bilimsel araştırma, makale taslağı ve proje önerileri; Human-Centered Universe düşünce deneyleriyle beslenir. | Kurgu ve öneriler bilimsel kanıt veya onaylı proje değildir. |
| [NextContribution](https://github.com/human-centered-computing/nextcontribution) | Emek, katkı ve insan faydasını kanıtına bağlayarak görünür kılar; gerçek katkı sahibi, yükleyen ve AI desteğini ayırır. İnsan faydası kanıtını NextResult'tan referanslar. | İnsanları otomatik sıralamaz; gerekçesiz tek puan ya da defter kaydını gerçeklik kanıtı saymaz. |

## AI, presentation, observability and audit

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextAI](https://github.com/human-centered-computing/nextai) | Tüm modüller için sağlayıcıdan bağımsız yapay zekâ erişimi, model yönlendirme, istemler, yetki, bütçe ve bağlam kontrolleri. | İnsan faydası hükmü, insan onayı veya ürüne özgü tüm iş mantığının sahibi değildir. |
| [NextHuman](https://github.com/human-centered-computing/nexthuman) | İnsan merkezli bağımsız AI inceleme ve rehberlik; onur, özerklik, haklar, fayda, zarar, belirsizlik ve insan incelemesine taşıma. NextHumanAI uzman araştırmasıyla ilişki öneri aşamasındadır. | Model geçidini kopyalamaz; kişi puanlama, insan oyu, imza veya nihai sonuç doğuran karar yetkisi yoktur. |
| [NextView](https://github.com/human-centered-computing/nextview) | Kişiye/yetkiye göre ekran, gösterge paneli ve erişilebilir görsel sunum. | Asıl veri kümesi, periyodik alım veya rapor/etki hesabının sahibi değildir. |
| [NextReport](https://github.com/human-centered-computing/nextreport) | Sürümlü operasyonel/analitik rapor, toplulaştırma, hesaplanabilir çıktı ve dışa aktarma. | Rapor kanıtı sunar; insan etkisini NextResult bağımsız değerlendirir. |
| [NextLog](https://github.com/human-centered-computing/nextlog) | Erişim kontrollü, hassas verisi maskelenmiş uygulama olayları, hata/güvenlik kayıtları ve inceleme kanıtı. | Ham günlük denetlenmiş hüküm veya sınırsız veri toplama izni değildir. |
| [NextMonitor](https://github.com/human-centered-computing/nextmonitor) | Servis sağlığı, erişilebilirlik, gecikme, veri güncelliği, hizmet hedefleri, alarm ve toparlanma göstergeleri. | İş verisi toplama veya bağımsız denetimin sahibi değildir; bildirim NextNotify'a. |
| [NextAudit](https://github.com/human-centered-computing/nextaudit) | Bağımsız, sürüme bağlı, değişikliği fark edilebilir denetim; kanıt izi, bulgu, çıkar çatışması, düzeltme ve hesap verebilirlik. | İncelenen çıktıyı değiştirmez, öz denetim yapmaz, onayın yerine geçmez, günlükleri kopyalamakla yetinmez. |

## Software delivery and planning

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) | İnsan–AI yazılım fabrikası; yetkili uzman rolleri, geliştirme işi, iş devri, kanıt ve eskalasyon koordinasyonu. | Ürün kodu kendi deposunda; kendi işini onaylamaz veya otonom yayınlamaz. |
| [NextCode](https://github.com/human-centered-computing/nextcode) | Sağlayıcıdan bağımsız Git, depo ve sürüm yönetimi; ilk GitHub, incelenmiş yerel devamlılık. | Teslimat koordinatörü ya da ürün kodu/iş planının sahibi değildir. |

## Supporting foundation, governance and factory specialist workspaces

| Module | Primary responsibility/output | Boundary / non-goal |
|---|---|---|
| [NextConfig](https://github.com/human-centered-computing/nextconfig) | Kuruma/modüle özgü özel yapılandırma ve güvenli çalışma zamanı gizli bilgi referansları; ortak imajlar ürün/Core'da. | Uygulama kaynak kodu burada değildir; gizli bilgiler yayın geçmişine yazılmaz, kurulum yetkisi vermez. |
| [NextRoadmap](https://github.com/human-centered-computing/nextroadmap) | Her proje için kanonik analiz, alternatif, gereksinim, risk, kanıt, kabul ve yol haritası. | Analiz/yol haritası veya birleşmesi geliştirme onayı değildir. |
| [NextHumanCenteredTransformationArchitect](https://github.com/human-centered-computing/nexthumancenteredtransformationarchitect) | İnsan ve topluluk ihtiyacı, katılım, haklar, dijital/dijital olmayan dönüşüm alternatifleri ve ölçülebilir fayda. | Teknik mimarinin, insan onayının veya gözlenen fayda doğrulamasının yerine geçmez. |
| [NextArchitecture](https://github.com/human-centered-computing/nextarchitecture) | Teknik mimari karar, modül sınırı, veri/API/olay sözleşmesi, dayanıklılık ve alternatifler. | Paydaş yetkisi veya bağımsız güvenlik kabulü değildir. |
| [NextDesign](https://github.com/human-centered-computing/nextdesign) | Özgün UX/UI, erişilebilirlik, çok dillilik, kullanıcı araştırması, prototip ve kullanılabilirlik kanıtı. | Tasarım standardı ürün çalışma durumu veya canlıya geçiş onayının sahibi değildir. |
| [NextOpenSource](https://github.com/human-centered-computing/nextopensource) | Açık kaynak ve Core bileşen seçimi, sürüm sabitleme, lisans, kaynak geçmişi, bakım ve uyarlama analizi. | Core'u körlemesine kopyalamaz; yetkisiz lisans değişimi veya kurumsal ürün ayarı yapmaz. |
| [NextSecurity](https://github.com/human-centered-computing/nextsecurity) | Bağımsız fonksiyon, entegrasyon, regresyon, performans, erişilebilirlik ve siber güvenlik testi; kanıt, bulgu ve tekrar test. | Kendi işini onaylamaz veya yayın yetkisi vermez; NextAudit kanıtı bağımsız inceler. |
| [NextDevOps](https://github.com/human-centered-computing/nextdevops) | Tekrarlanabilir derleme, CI/CD hazırlığı, paket, yayın hazırlığı, geri alma, yedek ve operasyon devamlılığı. | Otonom canlı dağıtım ve erişim yok; yayın ayrı yetki gerektirir. |
| [NextCouncil](https://github.com/human-centered-computing/nextcouncil) | Yönetişim vakaları, yetkin bağımsız insan inceleyiciler, kanıt, gerekçeli değerlendirme, itiraz ve eskalasyon. | Human-Centered Review Council insan kurumu/kurallarıdır, uygulama veya AI değildir; olağan onay NextApproval'da. |

## Critical boundary decisions to review

| Intersection | Proposed resolution |
|---|---|
| NextID / NextOrg / NextRole / NextPerson | Bazı belgelerde grup politikası NextRole, bazılarında grup NextID'de görünmektedir. Teknik grup/kimlik dizini NextID, kurumsal üyelik NextOrg, üyeliğin role eşlenmesi ve yetki politikası NextRole, birleşik kişi görünümü NextPerson olmalı. Kesin grup yaşam döngüsü ve API mevcut Keycloak ile birlikte incelenmeli. |
| NextForm / NextCollect / NextIntegration / NextData | Form insan girdisi; Collect periyodik görev ve alım kanıtı; Integration bağlayıcı; Data yönetilen veri/şema/kaynak izi; Storage dosya içeriği. Asıl iş kaydı kaynak sahibinde kalır. |
| NextFlow / NextApproval / NextTask / NextProject | Flow yürütme, Approval bağlayıcı insan kararı, Task günlük iş, Project yapısal dönüşüm. Uygun motor paylaşılabilir; onay otoritesi kopyalanamaz. Collect çalışma altyapısını tekrar kullanabilir ama kendi periyodik görev anlamının sahibidir. |
| NextVoice / NextSupport / NextVote | Voice bireysel katılım ve ölçüm, Support operasyonel hizmet vakası, Vote toplu istişare veya yetkili karar. Tek vaka referansı; izinli yönlendirme, gizli kayıtların gereksiz kopyası yok. |
| NextLog / NextMonitor / NextSecurity / NextAudit | Log teknik olay, Monitor sağlık/metrik, Security bağımsız test, Audit kanıt ve hesap verebilirlik incelemesi. Üreticinin günlüğü tek başına bağımsız doğrulama veya onay değildir. |
| NextAI / NextHuman / NextResult / NextCouncil / NextApproval | AI teknik yetenek; Human insan hakları, kanıt, fayda/zarar değerlendirmesi; Result gerçek etkiyi ölçer; Council yetkin insan incelemesini destekler; Approval yetkili insan kararını kaydeder. NextHumanAI uzman araştırma ilişkisi öneridir. AI kendi işini onaylayamaz ve insan otoritesinin yerine geçemez. |
| NextReport / NextView / NextResult | Report hesaplanabilir rapor/çıktı; View gösterir; Result gözlenen insan etkisini doğrular. Operasyonel KPI doğrulanmış etki değildir. |
| NextDocs / NextStorage / NextArchive / NextKnowledge / NextSearch | Sırasıyla belge yaşam döngüsü, dosya içeriği, uzun dönem koruma, doğrulanmış bilgi, türetilmiş ve yetkiye uygun keşif. |
| NextRoadmap / NextArchitecture / HCTA / NextDeveloper / NextProject / NextCode | Analist ne ve neden sorusunu kaydeder; HCTA insan hedeflerini korur; mimari teknik sözleşmeyi tanımlar; Project yetkili kurumsal dönüşümü yönetir; Developer teslimatı koordine eder; Code sürümleri yönetir, kaynak kod ürün deposundadır. İnceleme ve yayın kapıları ayrıdır. |

## Example cross-module journeys (conceptual, not deployed)

1. **NextCollect veri alımı:** NextConfig kurumun kaynak referansı, periyot, izinli alan, hedef ve saklama politikasını tutar. NextID/NextRole yetkili servis kimliğini ve kapsamlı rolü sağlar. NextIntegration onaylı kaynağa bağlanır. NextCollect doğrular, tekrarları önler, NextData veya NextStorage üzerinden asıl kaynak zamanı, alım zamanı, kaynak/çalışma kimliği, sürüm ve kontrol noktasıyla kaydeder. Yeniden denemede mükerrer kayıt olmaz. NextLog kısıtlı teknik olayları kaydeder; NextMonitor güncellik ve hataları izler; NextNotify uyarır; NextAudit kaynak izi/erişim kanıtını inceler. NextReport/NextView yönetilen veriden yararlanır. NextResult ilgili veriyi tek başına nedensel kanıt değil, kanıt girdisi sayar.
2. **Geri bildirimden insan faydasına:** NextVoice bireysel girdileri ve başlangıç/sonrası ölçümleri, NextVote toplu istişare veya açık yetkili oyları, gerektiğinde NextForm ile alır. NextFlow yönlendirir. Her geri bildirimin gerekçeli yanıt, operasyonel görev ve yapısal proje değerlendirmesi ayrı ve gerekçeli kaydedilir; görev/proje açılmama gerekçesi de kaydedilir. NextTask günlük işi, NextProject onaylı dönüşümü yürütür; NextApproval yetkili kararı, NextNotify durumu bildirir. NextResult başlangıç ve sonrası kanıtları karşılaştırır; NextHuman değerlendirmeyi destekler, NextAudit bağımsız inceler, NextReport/View yetkili anonim sonuçları sunar. Düzeltmeler veri sahiplerine ve etkilenen insanlara döner.
3. **Yazılım fabrikası:** HCTA + NextAgora insan ihtiyacı ve alternatifleri belirler; NextRoadmap planı kaydeder. NextArchitecture, NextDesign ve NextOpenSource incelenebilir uzman kanıtını hazırlar. NextDeveloper yetkili işi atar; NextCode sürüm kontrolünü, bağımsız ürün deposu kodu tutar. NextSecurity test eder, NextAudit kanıtı inceler, NextHuman insan merkezli inceleme sunar ve NextCouncil gerekli yönetişim vakasını destekler; NextApproval kesin sürüme bağlı yetkili insan kararını kaydeder. NextDevOps onaylı yayın hazırlığı ve geri alma planını sağlar; NextLog/Monitor işletimi izler. NextContribution emek ve katkı kanıtını kaydeder, NextResult daha sonra gerçek insan faydasını doğrular.

## Observed status and open questions

- 51 depo doğrulandı; 35 katalog ürününün deposu var. Bu, kurulum veya entegrasyon kanıtı değildir. NextID açık ürün temelinde Core sürüm kilidi, Compose, tema ve derleme betikleri var; önceki sentetik testler başarılı raporlandı, güncel sürüm/yayın ve bağımsız doğrulama bekliyor.
- Framework'te NextLife uygulama kabuğu ile NextRole, NextLog ve NextSupport servis kodu taşınmış; bağımsız ürün köklerinde inceleme anında sadece README/LICENSE var. 30 Kasım yerel kontrolleri başarıyla raporlanmış; bağımsız kaynak aktarım, bağımlılık çözümü, tekrar edilebilir doğrulama ve canlı kabul bekliyor. Kurumsal ayarlar NextConfig'te.
- NextAgora'da araştırma/tartışma belgeleri, NextDeveloper'da fabrika mimarisi ve şablonları bulunuyor; çalışan fabrika iddiası yok. NextCollect dört dilli tanım ve NCOLLECT-A01 analizi içeriyor; çalışan zamanlayıcı veya bağlı kaynak yok. Diğer modüllerin çoğu öneri/dokümantasyon düzeyinde; her ürünün hazır oluşu ayrı doğrulanmalı.
- NextHumanAI ayrı doğrulanmış bağımsız ürün değil, uzman araştırma kaydıdır; yöntem–servis sınırı incelenmeli. HCRC insan yönetişim kurumu ve kuralları, NextCouncil ise önerilen sayısal destek uygulaması; atanmış kurul veya aktif inceleme kanıtı değildir. Akademik/deneysel HCC projeleri bu modül analizinin dışındadır.
- NextLife ve NextSupport'un modül tanımları var fakat gözlenen NextRoadmap dizinlerinde ayrı proje analizleri yok. Mevcut taşınan kod ve bağımsız ürün sınırları aktarım öncesi ayrıca analiz edilmeli. Tarihsel NLF-A01 başlangıç kaydı korunur; o tarihli katalog ve Core durumundan sonra değişiklik oldu.

## Suggested sequencing (analysis priorities, no deadline or authorization)

- **P0:** Kimlik/grup/kurum/kişi/rol sahipliğini (merkezi veya kuruma özel NextID dahil), yapılandırma, sır yönetimi, asgari onay, güvenlik ve denetimi netleştir. Bağımsız modül yaşam döngüsü ve taşınabilir API/olay sözleşmesi. Test öncesi amaç, yetki, kaynak izi, saklama ve ölçütleri tanımla. Mevcut kod ve aktarım yollarını envanterle; varsayılan olarak yeniden yazma.
- **P1:** Yerelde taşınan dört kabuk/servisi ayır ve doğrula. NextCollect + NextIntegration/Data, uygun olduğunda Storage, günlük/güncellik ve hata yönlendirmesiyle sentetik bir pilot tasarla. NextForm/Voice/Task/Approval ile küçük, bağımsız incelenmiş geri bildirim akışı öner. Sentetik deney için tüm modülleri ya da çalışan fabrikayı zorunlu kılma.
- **P2:** NextProject/Vote/Result, Docs/Storage/Archive/Search/Knowledge, iletişim, View/Report. İnsan faydası ve kanıt ölçütlerini baştan belirle.
- **Sürekli:** NextDeveloper uzmanları, NextRoadmap, HCTA, mimari, tasarım, açık kaynak incelemesi, bağımsız test/denetim, yetkili onay ve işletim hazırlığı; NextAI/NextHuman için insan geri dönüşlü sentetik inceleme, otonom sonuç doğuran karar yok. İnsan yetkisi ve kanıt incelemesi olmadan canlıya geçme.

## Acceptance, missing evidence and human benefit

Her ürün için yetkili sahip, kapsam dışı işler, sürümlü yetki kontrollü sözleşme, asıl veri sahibi, asgari bilgi ve saklama, bağımsız incelenebilir test, geri alma, gerçek upstream sürüm/lisans ve maliyet, yerelleştirme/erişilebilirlik ve ölçülebilir insan etkisi gerekir. Pilot ölçüt önerileri: manuel veri alım dakikası, alım güvenilirliği/güncelliği, geri bildirim çözüm süresi ve erişilebilir katılım, hizmet başarısı/hata, zarar ve adalet göstergeleri, hatalı onay, kurum izolasyonu ve denetim kanıtının bulunabilirliği. Etkilenen nüfus, başlangıç, hedef, zaman aralığı, risk ve kısıtlar önceden belirlenir; bireysel kayıt korunur, yalnız uygun toplulaştırılmış yetkili sonuç yayımlanır. Beklenen, gözlenen ve bağımsız doğrulanan fayda ayrı tutulur; ciddi hak/güvenlik sorunları yayını engeller. Depo sayısından teknoloji, maliyet, tarih veya uygulama kararı çıkarılmaz. Sınır önerileri ve eksik ürün planları mimari karar veya geliştirme öncesi yetkili insanla incelenir.

## NLF-A02 Supplement — NextLedger (2026-11-30)

Kurucu kayıt bütünlüğü ve izinli blok zinciri için bağımsız **[NextLedger](https://github.com/human-centered-computing/nextledger)** modülünü onayladı; Security & Governance altında yer alır. Yukarıdaki 44 çalışma alanlı onaylı tarihsel görünüm korunmuştur. Güncel katalog: 36 bağımsız Framework ürünü + dokuz ilişkili alan = 45; kuruluşta 52 depo.

| Module | Responsibility | Boundary / non-goal |
|---|---|---|
| [NextLedger](https://github.com/human-centered-computing/nextledger) | Kayıt sürümleri için kriptografik taahhütler, imzalı makbuzlar ve bağımsız doğrulanabilir izinli blok zinciri kanıtları. | Asıl verinin, insan kararının veya bağımsız denetim sonucunun sahibi değildir; kişisel veri ve gizli bilgi zincir dışında kalır, bütünlük gerçeklik kanıtı değildir. |

[NLEDGER-A01](../NextLedger/ANALYSIS.tr.md) öncelikli Fabric pilot yönü, zincir dışı mahremiyet ve bağımsız doğrulama gereksinimlerini kaydeder; çalışan zincir kurulmamıştır.

## 01.12.2026 — ortak adres ve yerel pilot eki

[NLF-A03](MODULE-ROUTING.md), sonraki açık kullanıcı yetkisini ve yerelde test edilmiş durumu kaydeder. Modül girişleri NextLife adresi altında küçük harfli modül adıyla açılır; servisler bağımsız kalır. NextOrg yönetimi ve [NextVoice yaşam döngüsü/kullanıcı akışı](../NextVoice/COMPLETION.md) yerelde çalışır. Tam görev/proje yürütme ve geniş üyelik/fabrika işleri sonraki aşamalardır. Bu ek eski kapsam/envanter kayıtlarını silmez, bağımsız kabul ya da üretim yayını iddia etmez.

## NLF-A02 eki — NextPerson (01.12.2026)

Kurucu, NextPerson'un insanla ilgili tüm bilgilerin toplandığı bağımsız modül olduğunu teyit etti. [NextPerson güncel analizini](../NextPerson/ANALYSIS.md) esas alın. NextID yalnızca kimlik ve hesap sorumluluğunu, NextRole yetkilendirmeyi, NextOrg kurumsal ilişkileri, kaynak servisler esas alan kayıtlarını korur. Tüm bilgiler kapsam hedefini ifade eder; sınırsız veri depolamaya veya erişime izin verilmez. Bu ek uygulama/dağıtım yetkisi veya doğrulanmış sonuç değildir.
