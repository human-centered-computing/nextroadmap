# ND-A03 — NextDeveloper GitHub incelemesi ve ChatGPT masaüstü geliştirme planı

> **En güncel durum:** Bölüm 5 (ND-A04, PR #14 / NextProject PR #2). Bölüm 1–4, önceki main sürümünün tarihsel analizidir.

[English](GITHUB-REVIEW-CHATGPT-DESKTOP-2026-12-03.md) · [Türkçe](GITHUB-REVIEW-CHATGPT-DESKTOP-2026-12-03.tr.md)

- **İnceleme:** 03.12.2026 (TRT).
- **Durum:** Analiz / önerilen geliştirme işleri. Kod değiştirme veya canlı dağıtım onayı değildir.
- **Kaynak:** [NextDeveloper](https://github.com/human-centered-computing/nextdeveloper) özel deposu, `main` dalı.
- **Son doğrulanan commit:** [`18efb27f0145fd8ceab959835fda719915e7176d`](https://github.com/human-centered-computing/nextdeveloper/commit/18efb27f0145fd8ceab959835fda719915e7176d); 3 Aralık 2026, saat 04.01 (TRT), PR #13 birleşmesi.
- **Hedef:** NextDeveloper'ı **yeni ChatGPT masaüstü uygulamasının Codex bölümü** üzerinden, izinli yerel Git çalışma alanında geliştirmek. ChatGPT Work analiz ve dokümantasyon için destek olabilir. Masaüstü aboneliği, NextAI için programatik API/arka plan servisi veya kendiliğinden üretim onayı sağlamaz.
- **Mevcut kararlar korunur:** ND-01–ND-10, ND-P01/ND-P02, 12 rolün sırası, bağımsız ürün repoları, insan denetimi ve nihai insan onayı.

## 1. GitHub'da doğrulanan durum

| Bileşen | Kanıt ve değerlendirme |
|---|---|
| Çalışan kaynak | Java 21 çekirdek, Spring Boot 3.4.5, PostgreSQL/Flyway (V6 dâhil), web arayüzü, Docker/Compose, Java/Python testleri mevcut; yalnızca tasarım belgesi değil |
| Son commit | Gerçek ürün reposundan sürüme bağlı teslim; 12 aşamalı uzman iş akışı, insan rapor kararları, test edilen commit'in yayınlanması, tanımlı Docker doğrulama/geri alma mekanizması. `ND_REAL_DELIVERY_ENABLED` varsayılanı `false` |
| Testler | [Doğrulama raporu](https://github.com/human-centered-computing/nextdeveloper/blob/18efb27/docs/DELIVERY-VALIDATION.md): 54 Java, 31 Python testi ve yerel izole Docker dağıtım/rollback smoke. Son commit için [Java CI](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47008059068) ile [repository guard](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47008059115) başarılı. İsteğe bağlı CI Docker smoke çalıştırılmamış |
| NextAI | Merkezi gateway adaptörü ve insan-only akışı var; gerçek kimlik, sağlayıcı ve veri sınıflandırma testleri ayrıca gerekli |
| NextRoadmap | `MockNextRoadmapAdapter` yalnızca örnek referans okuyor; **uygulamanın kendisi henüz NextRoadmap'e canlı analiz yazmıyor** |
| NextCouncil / NextHuman | HCTA sonrası bağımsız Council kararı kurumsal hedef; kodda uçtan uca entegrasyon doğrulanmadı. NextHuman sözleşmesi var; tamamlanmış insan faydası kanıtı yok |
| Güvenlik | JWT/OIDC temeli ve rol yetkileri var; pilot hesap/token seçenekleri halen kodda. GitHub güvenlik denetimi tavsiye niteliğinde; kurumsal dağıtımda gerçek zorlayıcı kapılar gerekli |
| Ölçek sınırı | Gerçek depo aktarımı en fazla **200 UTF-8 metin dosyası**, 64 KiB/dosya, toplam 256 KiB, en fazla 8 MiB Git bundle; değişiklik 20 dosya/256 KiB; AI bağlamı 16.000 karakter. NextDeveloper ana dalında **270 blob** var; mevcut mekanizmanın tüm projeyi kendi içinde geliştirebildiği söylenemez |
| Dağıtım | Örnek güvenilir Docker sürücüsü tek konteynerli, durumsuz ürünlerle sınırlı. Kurumsal SSO/ingress, kalıcı veritabanı, migration ve kurtarma ayrı doğrulama ister |

**Önemli ayrım:** İnceleme GitHub kaynak koduna, belgelere ve CI sonuçlarına dayalıdır. Bu analiz kapsamında kullanıcının Mac cihazında test veya Harran Üniversitesi canlı ortamına dağıtım yapılmamıştır. [Mimari](https://github.com/human-centered-computing/nextdeveloper/blob/18efb27/docs/ARCHITECTURE.md) · [Gerçek teslim kılavuzu](https://github.com/human-centered-computing/nextdeveloper/blob/18efb27/docs/END-TO-END-DELIVERY.md) · [Güvenlik](https://github.com/human-centered-computing/nextdeveloper/blob/18efb27/security/CONTROL-STATUS.md).

## 2. ChatGPT masaüstü ile çalışma yöntemi

1. Mac'te yeni **ChatGPT → Codex** bölümünü yazılım geliştirici olarak kullan. **ChatGPT → Work** analiz ve belge için kullanılır. Klasik ChatGPT uygulamasındaki “Uygulamalarla Çalış” özellikleri IDE desteğidir; başlı başına depo otomasyon altyapısı değildir. [Yeni uygulama](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app) · [Mac gereksinimleri](https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app).
2. Yetkili Mac'te repoyu `git clone` ile aç; `AGENTS.md`, kurum ilkeleri ve güvenlik kurallarını incele. Sabit başlangıç commit'inden `codex/nd-<görev>` dalı veya izole worktree oluştur. `main` dalına doğrudan yazma.
3. Codex'e onaylı iş kapsamını, hedef dosyaları, kaynak SHA'sını, testleri, kabul ölçütlerini ve yasak işlemleri ver. Gizli anahtar, gerçek kişisel veri veya yetkisiz kurumsal içerik gönderme.
4. Kod ve test kanıtını kaydet: `mvn -B verify`, `python3 -m unittest discover -s tests -v`, `node --check ui/public/app.js`; gerektiğinde kaynak SHA'sına bağlı güvenlik kontrolü ve **izole** Docker smoke.
5. Ayrı insan incelemesiyle PR aç; eski onayları yeni sürüme taşımadan doğrula. Kendini onaylama, otomatik main merge veya üretim dağıtımı yok.
6. NextDeveloper'ın çalışma zamanındaki modelleri **NextAI** sözleşmesiyle veya HUMAN modunda yürütülür. Masaüstü Codex'in kendisi görünmez bir API adaptörü veya `mock-codex` yerine geçen servis olarak tanımlanmaz; otomasyon köprüsü ayrı tasarım ve yetki çalışması ister.

## 3. Öncelikli iş listesi

| Kimlik | Öncelik | İş ve kabul ölçütü |
|---|---|---|
| ND-D01 | P0 | Codex masaüstü geliştirme ortamı, branch/worktree, proje ilkeleri ve izlenebilir ilk dokümantasyon PR'ı |
| ND-D02 | P0 | CI/korumalı dal, bağımsız inceleyici, NextID/NextRole proje üyeliği, pilot tokenların devre dışı bırakılması ve yetkisiz işlem senaryoları |
| ND-D03 | P0 | Küçük ve yetkilendirilmiş gerçek bir ürünle 12 aşamalı iş akışı; gerçek test edilmiş SHA, insan kararları ve incelemeye açık PR. **Merge/deploy yapılmadan** kanıt |
| ND-D04 | P1 | NextRoadmap gerçek okuma/yazma adaptörü; var olan proje klasörünü koruma, giriş kanıtları, çakışan revizyonu reddetme, NextVoice/NextProject izinli bağlamı |
| ND-D05 | P1 | HCTA sonrası NextCouncil bağımsız insan kararı: onay/düzeltme/red; güncel HCTA revizyonu olmadan NextOpenSource'a ilerlememe |
| ND-D06 | P1 | Gerçek NextAI yetkisi ve sağlayıcı seçimi; veri sınıflandırması, token, kota, hata ve tamamen insan çalışma modu |
| ND-D07 | P1 | 200 dosya sınırını aşan gerçek depolar için güvenli, ölçülü kaynak aktarımı ve kapsam yönetimi; tüm NextDeveloper üzerinden gerçek değişiklik + regresyon ispatı |
| ND-D08 | P1 | İzole işçi, PostgreSQL yedek/geri yükleme, migration, kurumsal SSO/ingress, güvenilir dağıtım/rollback için staging testleri |
| ND-D09 | P2 | NextContribution/NextLedger kanıtları, NextHuman bağımsız denetimi, NextResult ile başlangıç/sonuç insan faydası ölçümü; sahte puanlama olmadan |
| ND-D10 | P2 | Yeniden başlatılabilir görevler, iptal/yeniden deneme, toplam maliyet-zaman bütçesi, erişilebilirlik ve dört dil testi |

**Sıra:** ND-D01/02 güvenlik temeli → ND-D03 küçük gerçek uçtan uca kanıt → ND-D04/05 planlama/kurul → ND-D06/07 sağlayıcı/ölçek → ND-D08 operasyon → ND-D09/10 ölçüm ve dayanıklılık.

## 4. Karar

İlk başarı ölçütü, ChatGPT masaüstü Codex ile *gerçek bir çalışma dalında* geliştirilen, test çıktıları kayıtlı, bağımsız insan tarafından incelenen ve üretime izinsiz dokunmayan PR'dır. NextDeveloper'ın kendi 12 aşamalı fabrika motorunun gerçek ürün teslimi ayrı bir kabul testidir.

**Durum: Analiz kaydı ve planlama.** Bu metin uygulama, yayınlama veya canlı ortam yetkilendirmesi değildir.

## 5. ND-A04 — 03.12.2026 güncellemesi: proje çalışma alanı onarımı (taslak PR)

**Güncel durum:** NextDeveloper `main` hâlâ [18efb27](https://github.com/human-centered-computing/nextdeveloper/commit/18efb27f0145fd8ceab959835fda719915e7176d) sürümünde. Yeni kod [PR #14](https://github.com/human-centered-computing/nextdeveloper/pull/14) **açık taslak**, [cd7843e2](https://github.com/human-centered-computing/nextdeveloper/commit/cd7843e2a49cd22b38e3f69c083a834f1d6cab23); 1 commit ileride, 37 dosya (+1.202/-101), 05.38 TRT'de açılmış. Eşlik eden NextProject [taslak PR #2](https://github.com/human-centered-computing/nextproject/pull/2), [d1c2f744](https://github.com/human-centered-computing/nextproject/commit/d1c2f74451f2667dd69ec4e22fd000ba8c4bc116). İkisi de birleşmemiştir. Kaynak rapora göre kurum konteynerleri yeniden başlatılmamıştır. Yukarıdaki önceki analiz tarihsel kayıt olarak korunur; güncel iş durumları aşağıdadır.

### Yeni uygulama ve kalan işler

| Alan | Taslak kodda görülen ilerleme | Kalan doğrulama |
|---|---|---|
| NextProject → NextDeveloper | Yetkili sunucudan version/digest ile factory-export, kurum kapsamı, sahte NextVoice bağlantısı oluşturmadan manuel proje; özgün ihtiyaç ve operatör açıklamasının ayrı saklanması, tekrar istek anahtarı, kuyruk girişinde güncellik kontrolü, V7 tabloları | Gerçek proje üyeliği ve hedef repo yetkisi; gecikmeli iş başlarken ve karar aşamalarında kaynak/yetki güncelliği; manuel proje UI hâlâ eski geri bildirim akışında |
| Arka plan işleri | HTTP 202, PostgreSQL iş kaydı, durum sorgulama, tekrar engelleme, kısa süreli delege yetkisi, kullanıcı bearer tokenı saklanmıyor; kesilen iş INTERRUPTED | Proje bazlı grant'in yalnızca ilgili iş/revizyonla sınırlanması, iş sürerken yetki iptali/süre bitimi, iptal API'si ve gerçek durdurma, çoklu sunucu lease ve yeniden başlatma, toplam bütçe. Başka owner'a ait RUNNING işleri INTERRUPTED yapan recovery için rolling restart testi gerekli. SUCCEEDED iş işleminin sonucudur, yayın başarısı değildir. |
| Gerçek ürün | CODE_ONLY ile dağıtım profili olmadan geliştirme; seçili uygulama dizininden sınırlı metin aktarımı, artımlı Git bundle; kardeş ürünleri koruma, path/symlink engeli, gerçek adayda dış test | Dizindeki eski dosya/boyut sınırları devam ediyor; büyük/binary ürünler ve NextDeveloper'ın kendi kendisini geliştirmesi kanıtlanmadı. Kardeş ürün ve ortak build bağımlılıkları regresyonuyla test edilmeli. |
| Yetki ve entegrasyon | Kapalı AI sağlayıcısı başlamadan reddediliyor; insan JWT yetkisi AI'ya taşınmıyor; salt-okuma yetkisi ayrıldı; kurum kontrolü; NextHuman okumalarda cache; NextLog sözleşmesi düzeltildi | NextID/NextRole gerçek proje üyeliği, pilot hesaplarının kapatılması, canlı sağlayıcı politikaları, NextLog/NextSupport bakım girişleri, gerçek NextHuman denetimi |
| Yönetişim/teslim | Sürüme bağlı mevcut kapılar korunuyor; operatör release profili olmadan CODE_ONLY, profil değişikliği DevOps kanıtını geçersiz kılıyor | NextRoadmap `<Modül>/<proje UUID>.md` kanonik yazımı, HCTA sonrası ayrı NextCouncil insan kararı, son 5 aşama ve canlı kurumsal dağıtım/kalıcı veri rollback'i tamamlanmadı |

Kaynak: [onarım belgesi](https://github.com/human-centered-computing/nextdeveloper/blob/cd7843e2a49cd22b38e3f69c083a834f1d6cab23/docs/PROJECT-WORKSPACE-REPAIR.md) · [proje alımı](https://github.com/human-centered-computing/nextdeveloper/blob/cd7843e2a49cd22b38e3f69c083a834f1d6cab23/service/src/main/java/org/hcc/nextdeveloper/service/application/ProjectIntakeService.java) · [iş kuyruğu](https://github.com/human-centered-computing/nextdeveloper/blob/cd7843e2a49cd22b38e3f69c083a834f1d6cab23/service/src/main/java/org/hcc/nextdeveloper/service/application/PipelineJobService.java) · [kabul düzeneği](https://github.com/human-centered-computing/nextdeveloper/blob/cd7843e2a49cd22b38e3f69c083a834f1d6cab23/tests/acceptance/project_workspace.py).

**Test kanıtı:** Yeni taslak için [Java CI](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47021300122) ve [repository guard](https://github.com/human-centered-computing/nextdeveloper/actions/runs/47021300185) başarılı; isteğe bağlı Docker CI atlanmış. Kaynak belge 61 NextDeveloper Java, 33 Python, örnek HTTP, JS syntax ve 5 NextProject API testinin yerelde geçtiğini bildiriyor. NextProject aday SHA'sı için Actions çalışması bulunamadı; yerel test/guard beyanı ayrı CI doğrulaması değildir. İzole PostgreSQL/Java/Docker kabulünde ilk 7 aşamanın insan kararlarıyla ilerlediği, gerçek onaylı yerel NextAI modelinin hesap makinesi adayı `72c27383524f1fea15b4556b53d3a513c84100f4` oluşturduğu ve unittest'in geçtiği raporlandı. Diğer planlama ve denetim çıktıları fixture'dır. **Bu, geçici test reposunda proje alımından testli adaya kadarki kanıttır; 12 aşamanın tamamı, canlı Council/NextHuman, yayın veya gerçek insan faydası kanıtı değildir.** Bu analizde test veya dağıtım yeniden çalıştırılmadı.

### Güncel ChatGPT masaüstü Codex iş sırası

| Kimlik | Öncelik ve güncel durum |
|---|---|
| ND-D01 | P0 — İlerliyor: Codex dalı/taslak PR mevcut. Yetkili çalışma ortamını ve bağımsız incelemeyi doğrula; main'e doğrudan yazma. |
| ND-D02 | P0 — Kısmi: proje/repo yetkisi, işe/revizyona özel kısa yetki, iptal/süre, kurumlar arası erişim ve view/AI negatif testleri; pilot kimlikleri lab dışında kapat, zorunlu CI/inceleme. |
| ND-D03 | P0 — Kısmi: ilk 7 aşama ve testli aday raporlandı; iki taslağı birlikte inceleyip kabulü tekrarla. 8–12. aşamayı aynı SHA ve bağımsız insan kararlarıyla tamamla; hedef üründe yalnız inceleme dalı/PR, merge/deploy yok. |
| ND-D04 | **P0 — Bir sonraki geliştirme:** NextRoadmap gerçek broker, proje UUID'si ile kanonik Markdown, izinli okuma/yazma, sürüm/çakışma koruması ve analizin kesin revizyonla devri; NextVoice bağlantıları ve özgün proje kaynağını koru. |
| ND-D05 | **P0 — Açık:** HCTA → NextCouncil, aynı rapor digest'ine bağlı ayrı insan kararı. Eksik/eski/red/düzeltme durumunda 4. aşamaya geçme. |
| ND-D06 | P1 — Kısmi: gerçek yerel NextAI üretici kanıtı var; canlı politika, workload kimliği, kota, HUMAN/offline ve bağımsız sağlayıcı doğrulaması. |
| ND-D07 | P1 — Kısmi: uygulama dizini kapsamı düzeltildi; büyük/binary/karmaşık projeler, NextDeveloper self-change ve kapsam dışı dosyalar için regresyon. |
| ND-D08 | P1 — Ayrı staging: DB yedek/geri yükleme; önce uyumlu NextProject backend, sonra NextDeveloper API/UI ve güvenilir host bridge; V5–V7, health/integration status, project-workspace-v1 kontrolü. CODE_ONLY ile dağıtımı ayır; yetkisiz kurum restart/deploy yok. |
| ND-D09 | P2 — NextHuman okuma yan etkisi düzeltildi; gerçek bağımsız ölçüm, NextContribution/NextLedger kanıtı ve NextResult açık. |
| ND-D10 | P1 — Kısmi: kalıcı iş kuyruğu mevcut, çoklu-instance lease, iptal, gecikmiş/eski yetki/kaynak, kurtarma, toplam bütçe ve erişilebilirlik/dört dil testleri gerekli. |

**Codex çalışma emri:** (1) #14 ve #2 için bağımsız kod incelemesi ve CODE_ONLY kabulü/negatif güvenlik-iş testlerini tekrarla; (2) taslakların insan kararını, kabul edilen kesin SHA'ları kaydet; (3) ND-D04 ve ND-D05'i ayrı inceleme dallarında geliştir; (4) kalan kalite/yayın kanıtlarını ayrı tamamla, sonra yedek/rollback planıyla yetkili staging. Fabrikayı küçük gerçek proje ile ispatla; kod üretimini canlı yayınla karıştırma. Masaüstü Codex geliştirme aracıdır; çalışma zamanı AI sağlayıcıları NextAI üzerinden kalır. **Analiz güncellemesi; bu işlem ürün reposuna kod yazma, merge veya deploy yetkisi değildir.**
