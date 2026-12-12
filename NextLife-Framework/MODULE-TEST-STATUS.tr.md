# 16 temel modül: test ve dağıtım durumu

Son güncelleme: 12 Aralık 2026. [İlk kurulum ve geçiş ölçütleri](DEPLOYMENT-AND-EXTENSIONS.tr.md).

**12/16 modül imajı doğrulandı. Tam Default ve Harran kurulumları henüz doğrulanmadı.** İmaj doğrulaması, uygulamanın Chrome'da ve diğer modüllerle çalıştığı anlamına gelmez. Yalıtılmış testlerde gerçek kurum verisi kullanılmadı. Gateway, PostgreSQL ve NextDesign arayüz imajı bu 16'ya sayılmaz.

| Modül | Sabit imaj | Geçen test / hâlâ açık olan |
|---|---|---|
| NextLife | Bekliyor | Temel pilotta Chrome giriş/çıkış geçti. Ayrı ürün imajı ile 16 modüllü temiz kurulum bekliyor. |
| NextID | Doğrulandı | NextLife ile gerçek tarayıcı giriş ve çıkışı, sentetik hesapla geçti. |
| NextRole | Doğrulandı | NextID ile yetkili ve yetkisiz rol/API testleri geçti. Tam menü yetki testi bekliyor. |
| NextLog | Doğrulandı | NextID ve NextRole rol değişikliği olayının NextLog'a yazılıp okunması geçti. Portal kabulü bekliyor. |
| NextSupport | Doğrulandı | Ayrı portal testinde yetkili hesap kılavuzu menüden açtı; yetkisiz erişim reddedildi. |
| NextOrg | Doğrulandı | Bağımsız yetkili okuma ve kurum ayrımı geçti. Portal kabulü bekliyor. |
| NextVoice | Doğrulandı | Bağımsız geri bildirim yazma, yetki ve kalıcılık geçti. Tam profil akışı bekliyor. |
| NextProject | Doğrulandı | Sentetik kaynakla proje taslağı ve tekrar güvenliği geçti. Tam profil akışı bekliyor. |
| NextResult | Doğrulandı | Bağımsız sonuç kaydı, yetki ve geri çekme geçti. Tam profil akışı bekliyor. |
| NextDeveloper | Bekliyor | Aday sürümün sentetik kimlikle HTTP yetki testleri geçti. Gerçek NextID istemci eşlemesi ve imaj doğrulaması bekliyor. |
| NextAI | Doğrulandı | Bağımsız yetki testi geçti. Dış sağlayıcıyla kullanım ve tam profil akışı doğrulanmadı. |
| NextShield | Doğrulandı | Sentetik veride bağımsız maskeleme, geri koyma ve yetki testi geçti. Tam profil akışı bekliyor. |
| NextHuman | Bekliyor | Bu kurulum için sabit imaj ve kabul kanıtı bekliyor. |
| NextNotify | Doğrulandı | Bağımsız bildirim okuma, alıcı sınırı ve alındı kaydı geçti. Uçtan uca akış bekliyor. |
| NextContribution | Bekliyor | Bu kurulum için sabit imaj ve kabul kanıtı bekliyor. |
| NextLedger | Doğrulandı | Yalıtılmış dört doğrulayıcıyla işlem ve kesinti sonrası toparlanma geçti. NextID/NextRole ve portal kabulü bekliyor. |

Her yeni sonuçta ilgili satırı test edilen sürüm, ortam ve kanıtla güncelle. Test yoksa “Bekliyor” yaz; yalnızca somut bir test hatasını “Kaldı” olarak işaretle. Tam kurulum durumunu ancak Chrome'da bütün temel işlevler ve rol sınırları doğrulandığında değiştir.
