# ND-A03 — NextDeveloper GitHub incelemesi ve ChatGPT masaüstü geliştirme planı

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
