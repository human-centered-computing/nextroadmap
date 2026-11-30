# NextLedger — Açık kaynak temelli uygulama yol haritası

[English](COMETBFT-ROADMAP.md) · [Türkçe](COMETBFT-ROADMAP.tr.md) · [Analiz](ANALYSIS.tr.md)

**Plan NLEDGER-R01 · 30 Kasım 2026 · Öneri.** Kurucu açık kaynak referansına dayalı planlama yönünü, ilk dört kurum adayını ve bağımsız çalışmayı onayladı. Gerçek kurum katılımı, kurulmuş pilot veya test sonucu yoktur. Uygulama/yayın ayrı kapsam, yetki ve incelemeye tabidir.

## 1. Doğrulanan açık kaynak çekirdeği

[NextLedger-Core aktarım önerisi](https://github.com/human-centered-computing/nextopensource/pull/5): CometBFT v0.40.0, `0880b4d378f347ab16e54ec677ff50d803f37d62`, Apache-2.0. Sabit sürüm temiz yerel kopyada incelendi; bu derleme, güvenlik denetimi veya çalışma testi değildir.

| CometBFT'den hazır kullanılacak | Sabit kaynak kanıtı |
|---|---|
| Eşit oy ağırlıklı test ağı, ortak genesis, ayrı test anahtarları | [testnet.go](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/cmd/cometbft/commands/testnet.go) — `cometbft testnet --v 4 --o ./testnet` |
| P2P düğümler ve kalıcı eş bağlantıları | [Yapılandırma](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/configuration.md), [config](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/config/toml.go) |
| Önerici rotasyonu, imzalı oy, quorum ve blok kesinleşmesi | [Önerici seçimi](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/consensus/proposer-selection.md), [uzlaşma](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/consensus/consensus.md) |
| Zincir depolama, blok eşitleme, kurtarma ve uygulama destekliyse durum görüntüsü eşitleme | [İşletim](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/running-in-production.md), [blok eşitleme](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/block-sync.md), [durum eşitleme](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/docs/core/state-sync.md) |
| Uygulama arayüzü ve işlem iletimi | [ABCI yöntemleri](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/abci/abci++_methods.md), [uygulama kuralları](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/spec/abci/abci++_app_requirements.md), [örnek uygulama](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/abci/example/kvstore/kvstore.go), [RPC](https://github.com/cometbft/cometbft/blob/0880b4d378f347ab16e54ec677ff50d803f37d62/rpc/core/routes.go) |

Yeni blok zinciri, lider jetonu, uzlaşma protokolü, P2P ağı veya doğrulayıcı imza sistemi yazılmaz. Üst kaynak ayrı inceleme olmadan değiştirilmez. Kendi iş kurallarımız ABCI++ arayüzüyle geliştirilir; upstream RPC iç servistir, genel kaynak verisi API'si değildir.

## 2. NextLedger'da geliştireceğimiz katman

- **Uygulama kayıt tablosu:** yetkili Application ID, izinli şema/sürüm, taahhüt politikası, imzalayan açık anahtar referansı ve durum; asgari, hassas olmayan üstveri. Önce katkı ve izinli log örnekleri.
- **Kanıt işlemi:** istemci olay/idempotency ID'si, yetkili Application ID, kaynak imzası, izinli kaynak olay zamanı, korunacak izinli içeriğin deterministik kodlamasından ve kurumda saklanan yeni gizli nonce'dan oluşturulan sürümlü hash taahhüdü. Gerçek kaynak ID'si ve ham veri zincir dışında. NextID/NextRole ile sunum yetkisi; çoğaltılan uygulamada deterministik imza/politika doğrulaması.
- **Kesin işlem kimliği:** NextLedger'ın sıralı Transaction ID'si her kurumun yerel veritabanından bağımsız ayrı ayrı değil, tutarlı blok yürütmesinde atanır. Application ID, Transaction ID, izinli kesinleşme zaman anlamı ve giriş taahhüdü son sürümlü makbuzda bağlanır. Kaynağın bildirdiği zaman ile blok zamanı ayrılır; hukuken tanınmış zaman damgası iddia edilmez. Henüz atanmamış ID'yi istemciden imzalaması istenmez; kaynak imzası ile kesinleşme kanıtı farklıdır.
- **ABCI++ adaptörü:** `CheckTx` ön kontrol; `PrepareProposal`/`ProcessProposal` geçerli öneri; `FinalizeBlock` deterministik işlem ve sonuçlar; `Commit` kalıcı uygulama durumu. Dört düğüm aynı girdiden aynı durum/app hash üretir. Konsensüs yürütmesinde merkezî SQL'e, harici API'ye, yerel saate veya her düğümde ayrı üretilen rastgele sayıya bağımlılık olmaz.
- **API ve kalıcı kuyruk:** önerilen `registerApplication`, `submitEvidence`, `getReceipt`, `verifyReceipt`, `supersede` semantik işlemleri için OpenAPI sözleşmesi; kurum başına yetkili API ve dayanıklı yerel bekleyen işlem deposu, tekrar ve uzlaştırma. CometBFT mempool kalıcı teslim garantisi vermez. Sunum başarısı kesinleşme değildir; makbuz, başarılı commit, dahil olma ve güvenilir blok/imza kanıtı doğrulanmadan kesin gösterilmez. Beklemede, kesin-geçerli, geçersiz/çakışma, erişilemiyor durumları ayrılır.
- **Güvenlik/mahremiyet:** bağımsız anahtar saklama, ham kayıt yerine sürümlü kanıt, gizli oy/kimlik/anahtar zincirde yok, kaynak düzeltmesi bağlı yeni kayıt, bağımsız kontrol noktaları. NextConfig özel uç noktalar/güvenli anahtar referansları; NextAudit bağımsız doğrulama; NextSecurity test; NextMonitor quorum, gecikme, kuyruk, önerici değişimi ve kurtarma izleme; NextResult insan faydası.

## 3. Aşamalar ve kabul ölçütleri

| Aşama | İş | Önerilen ölçülebilir tamamlanma şartı |
|---|---|---|
| P0 · Core hazırlığı | NextOpenSource/NextSecurity: sabit sürüm, LICENSE/NOTICE, bağımlılık/SBOM, destek ve yeniden üretilebilir derleme | Commit/tree ve derleme çıktısı özeti kayıtlı, güvenlik bulguları incelenmiş, PR hazır |
| P1 · Dört tarafsız test düğümü | NextLedger/NextDevOps: hazır testnet komutu, dört ayrı node home, 1 oy, ortak genesis, geçici benzersiz anahtarlar, P2P bağlantı, ayrı API; yalnız sentetik örnek | Dördünde aynı kesinleşmiş yükseklik/hash; merkezi tek düğüme bağımlılık yok; tekrar kurulabilir |
| P2 · Uygulama çekirdeği | ABCI ile uygulama kayıtları, kanıt, makbuz, bağlı sürüm, durum deposu | Aynı app hash, sıralı benzersiz ID, hash değişiklik kontrolü; yetkisiz/tekrar/çakışma reddi |
| P3 · API ve bekleyen kayıtlar | NextID/NextRole, bağımsız kurum API'si, kalıcı kuyruk, idempotent yeniden gönderim ve makbuz | Sağlıklı herhangi API ile sunum; süreç yeniden başlasa kuyruk kaybolmaz; sahte kesin makbuz yok, tekrar tek kayıt |
| P4 · Kesinti/güvenlik | Her kurum kesintisi, önerici devri, iki çevrim içi kurum, ağ bölünmesi, geri dönüş, eşitleme, anahtar iptali, yedek | Dörtte üç onayla quorum; iki kurumda bekleyen alım ve eski kanıt doğrulama, yeni kesinleşme yok; dönüşte aynı zincir ve her ID bir kez. Altı ikili kesinti test edilir, gecikme/kurtarma hedefleri önceden belirlenir |
| P5 · Kurumsal hazırlık | NextApproval/NextConfig/NextDevOps: bağımsız yönetim, izin, mahremiyet, saklama, yargı alanı, destek | Her kurum ayrı katılım/rol/veri yetkisi, anahtar saklama, denetim ve insan faydası değerlendirmesi; onay olmadan canlıya geçilmez |

İlk adaylar: Harran Üniversitesi (koordinasyon; zorunlu lider değil), Hacettepe Üniversitesi, Şanlıurfa Büyükşehir Belediyesi ve **Almanya Üniversitesi** (geçici etiket). Gerçek bağlantı öncesi tarafsız test yuvaları kullanılır.

## 4. Sınırlar ve değerlendirme

Dört eşit doğrulayıcıda üç oy gerekir. Mevcut önerici çevrim dışı kaldığında hazır uzlaşma mekanizması sonraki önericiye geçer. Diğer üç sağlıklı ve birbirine erişen kurum yeni blok kesinleştirir. İki kurum kaldığında mevcut kanıt sorgusu ve kalıcı bekleyen işlem alımı sürer; quorum dönene kadar yeni kesin blok oluşmaz. Dönen düğüm eksik blokları veya doğrulanmış desteklenen durum görüntüsünü eşitler; yeterli eşitlenme ve yetkiyle oylamaya döner. İmza durumu korunur, çift imzalama ve dörtte iki otomatik quorum yasaktır. İki kurum kesintisinde kesintisiz yeni kesinleşme zorunlu olursa yedi bağımsız eşit doğrulayıcı ve beş oy seçeneği ayrıca incelenir.

Basit imzalı yalnız eklemeli kayıtla karşılaştır; tartışmalı kayıt inceleme süresi, insanın doğrulama için harcadığı zaman, düzeltme/itiraz hakkı, mahremiyet etkileri ve işletim maliyeti ölçülür. Kanıt bütünlüğü, kaynak girdisinin doğruluğu veya insan faydası demek değildir. Kurulum ve test sonucu iddia edilmez.

## 5. Uygulama ilerlemesi ve yerel test kararı — 30 Kasım 2026

Kurucu dört düğümlü sentetik test ortamının hazırlanmasını, kalan kesinti ve kurtarma doğrulamalarının ise **yerelde** yapılmasını istedi. Önceki plan ve kabul kriterleri korunur.

| Çalışma | Durum ve kanıt |
|---|---|
| Core kaydı | **Tamamlandı:** [NextOpenSource/Core/NextLedger-Core](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core), [PR #5](https://github.com/human-centered-computing/nextopensource/pull/5) birleştirildi, CometBFT v0.40.0 sabitlendi. Bağımsız lisans/bağımlılık ve güvenlik kabulü bekliyor. |
| Ürün pilot hazırlığı | **Ana dala alındı; yerel kabul bekliyor:** [NextLedger PR #2](https://github.com/human-centered-computing/nextledger/pull/2). Docker Compose, dört ayrı doğrulayıcı dizini, sentetik anahtarlar, eşit oy, kaynak sabitleme ve test betikleri hazır. Dört dil README güncellendi; eski Fabric tasarımı geçmiş olarak korunuyor. Ana dal birleştirme commit'i: `f1d296616f30105be75a9e8f1b6d866e6d29f77b`. |
| Kurum ayarları | **İncelemeye hazır:** [NextConfig PR #3](https://github.com/human-centered-computing/nextconfig/pull/3). Kullanıma kapalı Harran şablonu ve Almanya Üniversitesi dahil dört aday; gerçek uç nokta/anahtar yok. |
| Framework tanımı | **İncelemeye hazır:** [NextLife Framework PR #12](https://github.com/human-centered-computing/nextlife-framework/pull/12); dört dilde yeni planla uyumlu. |
| Gözlenen CI sonucu | [İlk çalışma](https://github.com/human-centered-computing/nextledger/actions/runs/46426265014) kaynak derlemesini geçti; başlangıç dizini izin hatası düzeltildi. [İkinci çalışma](https://github.com/human-centered-computing/nextledger/actions/runs/46426720666) derleme, dört farklı doğrulayıcı ve anahtar, ortak genesis, eşit oy ve konteyner başlatma adımlarını geçti; loglarda ortak blok kesinleşmesi gözlendi. İç ağ nedeniyle test betiği RPC'ye erişemedi. Loopback RPC yayınlayan ayrı Docker bridge ve daha iyi hata tanısı eklendi; düzeltme sonrası çalışma **henüz doğrulanmadı**. GitHub testleri yalnız manuel tetiklenir. |
| Sıradaki adım | **Yerel test bekliyor:** yetkili Docker sunucusunda [test kılavuzu](https://github.com/human-centered-computing/nextledger/tree/main/deploy/testnet) ile `bash lab.sh init`, `bash lab.sh up`, `bash lab.sh test`, `bash lab.sh status`, `bash lab.sh stop` komutları. Dört tekli ve altı ikili kurum kesintisi, dönüşte zincir eşitlemesi ve örnek işlem doğrulanır. P1 kabulünden önce kaynak revizyonu, sonuçlar ve bulgular kaydedilir. |

Bu pilot CometBFT'nin sentetik örnek uygulamasını kullanır; canlı NextLedger değildir. P2 (ABCI uygulama kayıtları, işlem ID'leri, hash taahhüdü ve makbuz), P3 (API, yetki, kalıcı kuyruk), bağımsız güvenlik testleri ve kurumların gerçek katılım onayları sonraki çalışmalardır.

## 6. Onaylanan P2 iş planı — 30 Kasım 2026

**Karar:** P2 uygulama çekirdeği geliştirilmeye başlanacak; P1 yerel kesinti ve geri dönüş kabulü açık kalacak. P2, P1'in geçtiği veya gerçek kurumların katıldığı anlamına gelmez. CometBFT v0.40.0 değiştirilmez. Ürün kodu NextLedger'da, plan ve kabul kanıtı NextRoadmap'te tutulur.

| Sıra | İş paketi | Teslim ve doğrulama |
|---|---|---|
| P2.1 | Uygulama kayıt defteri | Yönetici imzalı kayıt, benzersiz ve artan Application ID, uygulama açık anahtarı; katkı ve log sentetik örnekleri. Yetkisiz kayıt ve isim çakışması reddedilir. |
| P2.2 | Kanıt ve imza | Sürüm, zincir kimliği, opak olay kimliği, Application ID, gizli nonce ile SHA-256 içerik taahhüdü ve Ed25519 imzalı deterministik kodlama. Ham kaynak veri/ID ve nonce zincir dışı kalır. İmza, içerik taahhüdü, yanlış uygulama ve başka zincirde tekrar sınanır. |
| P2.3 | Kesin işlem ve makbuz | Artan Transaction ID, blok yüksekliği ve ortak UTC blok zamanı, uygulama kimliği, taahhüt ve makbuz hash'i blok sırasına göre bağlanır. Aynı imzalı olay tekrarı aynı makbuzu döndürür; çakışan olay reddedilir. Düzeltme önceki ID'ye bağlı yeni kayıt; eski kayıt silinmez. |
| P2.4 | ABCI++ ve durum deposu | CheckTx, PrepareProposal, ProcessProposal, FinalizeBlock, Commit ve sorgu adaptörü; aynı işlemler aynı app hash üretir. Her düğüm bağımsız kalıcı durum tutar; yeniden başlatmada commit edilmiş durumu açar. |
| P2.5 | Yerel kabul testleri | Birim ve deterministik tekrar testleri, geçersiz imza/kimlik/çakışma/düzeltme testleri, yeniden başlatma; ardından dört düğümde aynı ID, makbuz ve app hash. Bir ve iki düğüm kesintisi ile geri dönüş P1/P4 kabulüne bağlı olarak yerelde sınanır. |
| P2.6 | İnceleme ve sonraki aşama | Kod, test komutları, sürüm ve gerçek sonuçlar PR'da kaydedilir. P2 kabulünden sonra P3 kayıt API'si, NextID/NextRole, dayanıklı bekleyen kuyruk ve bağımsız NextAudit doğrulaması. |

**Sınırlar:** P2 bir uygulama çekirdeği, üretim API'si veya bağımsız güvenli dahil olma kanıtı değildir. Uygulama makbuzu CometBFT'nin doğrulayıcı imzalarının yerini tutmaz. İki çevrim içi doğrulayıcı yeni blok kesinleştiremez; kalıcı bekleyen kayıt hizmeti P3 kapsamındadır. Canlı kurum bağlantısı ve gerçek anahtar yoktur. GitHub otomatik test başlatılmaz; yerel test sonuçları kaydedilir. **Durum: P2 onaylandı, geliştirme başladı; kabul testleri henüz tamamlanmadı.**

### P2 uygulama ilerlemesi — 30 Kasım 2026

[NextLedger PR #3](https://github.com/human-centered-computing/nextledger/pull/3) P1 PR #2 ana dala alındıktan sonra ana dala birleştirildi (`c9b737ff1b5ec71f00147d39012cf136a5336d94`). İlk sürüm uygulama kayıtları, Ed25519 imzası, sıralı kimlikler, SHA-256 içerik taahhüdü, bağlı düzeltme, makbuz, ABCI++ adaptörü ve atomik yerel durum deposunu içerir. Go 1.25.0 ile bağımlılık hash doğrulaması, üç isimli test (deterministik kayıt, taahhüt, iki bağımsız ABCI örneği ve yeniden başlatma), `go vet ./...` ve sunucu derlemesi geçti. Otomatik GitHub testi başlatılmadı. Sentetik dört düğüme yeni ABCI uygulamasını bağlama, yerel kesinti ve eşitleme kabul testleri ile bağımsız güvenlik incelemesi **bekliyor**. P2 kabulü ve P3 API henüz tamamlanmadı.
