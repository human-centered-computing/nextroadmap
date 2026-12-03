# NV-A02 — Yanıttan dönüşüme, kapatma ve insan faydası

**Tarih:** 01.12.2026. **Durum:** Proje adayı bağlantısı, kullanıcı onaylı kapatma/fayda beyanı ve NextResult aktarımının yerel pilotu uygulandı. NextAI yalnız öneri/insan onayı kapısıdır; kullanıcının kararıyla model bağlantısı sonraya bırakıldı. Gerçek kapsam ve ileri aşamalar [uygulama kanıtındadır](LIFECYCLE-IMPLEMENTATION.md). Önceki kilometre taşlarını değiştirmez. [English](LIFECYCLE-AND-BENEFIT.md).

Yerelde çalışan gönderim, kişisel takip, merkez yanıtı/birim yönlendirmesi ve NextVoiceResponse temsilci desteği [uygulama kanıtlarında](RESPONSE.md) kayıtlıdır. Mevcut doğrudan çözme işlemi, aşağıdaki yeni kullanıcı onaylı kapatma akışının tamamlandığı anlamına gelmez. Bu metnin başlangıcı analiz/dokümantasyon kaydıdır; daha sonra kullanıcı uygulamayı yetkilendirdi. Güncel uygulama alt kapsamı, testler ve kalan planlar ayrı kanıt belgesinde izlenir.

## 1. Merkezde değerlendirme ve yanıt seçenekleri

| Yol | İşleyiş | Sorumluluk |
|---|---|---|
| Doğrudan yanıt | NextVoiceCenter, kullanıcıya gerekçeli yanıt verir ve gerekiyorsa çözüm kanıtını ekler. | Merkez yanıtın doğruluğundan ve kullanıcıya uygunluğundan sorumludur. |
| Birim desteğiyle yanıt | Merkez mevcut/ilk birimi kullanır veya değiştirir; birime özel mesajla destek ister. Temsilciler NextVoiceResponse üzerinden çözüm notu iletir. Merkez bu bilgiyi değerlendirerek kullanıcıya nihai yanıt verir. | Temsilci kendi birimine atanmış kayıtla sınırlıdır. İç mesaj ve destek notu kendiliğinden kullanıcıya gönderilmez. |
| Dönüşüm projesi | Merkez, uygun geri bildirimi yeni proje adayına veya mevcut yetkili projeye bağlar. Bireysel yanıta ve takibe devam eder. | NextProject proje kaydının, merkez bireysel geri bildirimin sahibidir. Proje kaydı açılması, projenin başlaması/onaylanması veya geri bildirimin çözülmesi değildir. |

Yanıt, operasyonel görev ve dönüşüm projesi değerlendirmeleri korunur; her kayıt için üç ayrı iş açılmaz. Birim desteği istemek NextTask görevi oluşturmaz. Tek ciddi yapısal sorun da proje adayı olabilir; sayısal popülerlik eşiği gerekmez. Takdir/teşekkür bildirimleri uygun olduğunda öğrenme ve iyileştirme girdisidir.

## 2. NextProject'e yeni proje / mevcut proje bağlantısı

Merkezde iki açık işlem planlanır: **Yeni dönüşüm projesi adayı oluştur** ve **Mevcut dönüşüm projesine ekle**. Bir geri bildirim birden fazla projeyle, bir proje birden fazla geri bildirimle ilişkilendirilebilir. Kaynak kayıtlar birleştirme sırasında silinmez.

- Yeni aday: ihtiyaç/kök neden, ilgili geri bildirimler, etkilenen insanlar/birimler, mevcut durum, beklenen insan faydası, alternatifler, ilk risk/kaynak ihtiyacı ve önerilen sorumlu kaydedilir. Eksik bilgiler açıkça işaretlenir. NextProject, kurumun proje açma/onay kurallarıyla ilerler; merkez veya AI onaylanmış proje başlatmış sayılmaz.
- Mevcut proje: yalnızca kullanıcının görme ve geri bildirim bağlama yetkisi olan aynı kurumdaki projeler aranır. Bağlantı gerekçesi, ilişki türü ve hedef proje durumu doğrulanır. Kayda erişim, tüm proje dosyalarına erişim vermez; proje erişimi de tüm kaynak geri bildirimleri açmaz.
- Asgari bağlantı: `institutionId`, `feedbackId`, `projectId/candidateId`, bağlantı kimliği, gerekçe, ilişki türü, kaynak sürümü, oluşturan aktör, zaman ve doğrulama durumu. Kişisel içerik yerine gerekli özet ve yetkili kaynak referansı aktarılır; iç temsilci notları varsayılan olarak dışa aktarılmaz.
- Bağlantı önce beklemede tutulur; NextProject hedefi doğrulayıp kendi kaydını ve kimliğini kabul edince doğrulanmış gösterilir. Hizmet kapalıysa sessiz başarı yerine bekleyen aktarım ve tekrar deneme görünür. İmzalı/yetkilendirilmiş servis kimliği, sürümlü sözleşme, outbox ve idempotent tüketim öngörülür.
- Proje ilerleme/sonuç bilgisi yetkili kapsamda NextVoice'a geri döner. Bireysel kayıt ve proje farklı zamanlarda kapanabilir. Bağlantıyı kaldırma/düzeltme gerekçeli ve denetlenebilir olmalıdır.

## 3. Kullanıcıya kapatma isteği

Merkez çözümü ve gerekçeli yanıtı kaydettikten sonra **Kapatma isteği gönder** işlemiyle geri bildirim sahibine NextVoice içinden istekte bulunur. Başkası adına açılan kayıtta muhatap, kaydı açan merkez görevlisi değil kayıtlı hak sahibi kullanıcıdır.

Önerilen kullanıcı metni: “Sunulan yanıt/çözüm ihtiyacınızı karşıladı mı? Bu bildirimin kapatılmasını onaylıyor musunuz? Sunulan çözüm size ne kadar yarar sağladı? 1–10 arasında puanlayabilirsiniz.” Ölçek tasarım kararı: 1 = hiç yarar sağlamadı, 10 = çok yüksek yarar sağladı; sürümü kayıtlıdır. “Değerlendiremiyorum” ve “Puan vermek istemiyorum” ayrı seçeneklerdir, sayısal sıfır değildir.

Kullanıcı kapatmayı onaylayabilir, gerekçesiyle yeniden inceleme isteyebilir veya değerlendirmeyi yanıtlamayabilir. Yanıtsızlık kapatma onayı veya olumlu puan sayılmaz. Puan vermek hizmet almanın/kapatma onayının zorunlu koşulu olmaz. Düşük puan otomatik olarak silinmez, yükseltilmez veya olumlu kapanışa çevrilmez; merkez için yeniden değerlendirme işareti olabilir. Eşik ve bekleme süreleri bu analizde sayısal olarak belirlenmez.

**Ayrı kayıtlar:** iş durumu, kapatma isteği ve fayda değerlendirmesi birbirinden ayrıdır. Kapatma isteğinde `REQUESTED`, `CONFIRMED`, `REJECTED`, `WITHDRAWN`; değerlendirmede `INVITED`, `RESPONDED`, `DECLINED`, `NOT_APPLICABLE`, `NO_RESPONSE` gibi ayrı durumlar önerilir. Yanıt beklerken `NO_RESPONSE` kesin sonuç olarak yazılmaz. Ret, kaydı yeniden incelemeye alır; yetkili aktör ve gerekçe izlenir. Yeni yanıt/çözüm sonrası yeni, sürümlü değerlendirme isteği oluşturulabilir; geçmiş korunur. Kurumsal zaman aşımı/istisnai kapatma ancak ayrıca onaylanmış NextConfig politikasıyla ve kullanıcı onayı bulunmadığı açıkça belirtilerek tasarlanır; burada varsayılan otomatik kapatma yoktur.

Eski `RESOLVED` kayıtları için kullanıcı onayı veya puan uydurulmaz; “eski çözülmüş kayıt / fayda değerlendirmesi toplanmadı” şeklinde korunacak geçiş tasarımı gerekir. E-posta/SMS/push kanalı ayrıca NextMessage/NextNotify yetki ve teslim sözleşmesi gerektirir; ilk plan NextVoice içi istektir.

## 4. 10 üzerinden fayda verisi ve NextResult

NextVoice bireysel beyanın kaynağıdır. Asgari değerlendirme: değerlendirme/istek kimliği, kurum ve geri bildirim referansı, çözüm/yanıt sürümü, bağlantılı proje referansları, hak sahibi özne referansı, davet/yanıt zamanı, ölçek sürümü, 1–10 tam sayı veya puanlamama nedeni, isteğe bağlı açıklama/zarar bildirimi, beyanın yöntemi ve düzeltme sürümü. Merkez veya temsilci kullanıcı adına puan veremez. Aynı isteğin tekrar gönderimi ikinci puan kaydı üretmez; düzeltme eski beyanı denetlenebilir biçimde sürümler.

NextResult'a amaçla sınırlı ve yetkili aktarım yapılır; gereksiz ad, iletişim bilgisi veya iç not gönderilmez. Düzeltme/geri çekme, saklama ve silme politikaları alıcı değerlendirmelere de sürümlü olarak yansıtılır. Birden fazla projeye bağlı tek beyan, toplam insan faydasında birden fazla insan veya bağımsız ölçüm sayılmaz.

Bu puan **kullanıcının bildirdiği fayda**dır; genel memnuniyet, nesnel etki veya bağımsız doğrulanmış insan faydasıyla eşit değildir. NextResult; uygun olduğunda başlangıç durumu, beklenen sonuç, takip zamanı, gerçek sorun tekrarı, zaman/maliyet/erişilebilirlik etkisi, zararlar ve bağımsız kanıtla birlikte değerlendirir. Puan dağılımı, yanıt sayısı ve oranı, puanlamama/yanıtsızlık, belirsizlik ve seçilim etkisi gösterilir. Yanıtsızlar 0 veya 10 kabul edilmez; salt ortalamayla kurum/birim/insan başarısı veya nedensel etki ilan edilmez. Yüksek ortalama ciddi zararı örtemez; puanlar kişileri cezalandırma veya otomatik sıralama aracına dönüşmez.

## 5. Sonraki aşama: NextAI ile insan gözetiminde otomasyon

Amaç, insanın tekrarlı iş yükünü azaltırken sorumluluk, etik değerlendirme ve itiraz yollarını güçlendirmektir. Tüm model erişimi ortak NextAI üzerinden, kurumun NextConfig politikası ve NextID/NextRole yetkileriyle yürür. Geri bildirim, ekler ve birim notları güvenilmeyen girdidir; içerik içindeki talimatlar işlem yetkisi vermez. Kısıtlı veriler onaysız sağlayıcıya/model eğitimine aktarılmaz.

1. **Destek modu:** sınıflandırma, özet, benzer kayıt, uygun birim/proje adayı, kaynaklı yanıt taslağı ve eksik kanıt önerisi. İnsan kabul eder, düzenler veya reddeder.
2. **Sınırları belirlenmiş otomasyon:** önceki aşama ölçümleri yeterli olduğunda, yetkili insanın önceden onayladığı düşük riskli rutin işlemler uygulanabilir. Kurum/işlem/veri sınırı, kaynak doğrulama, güvenilirlik ve maliyet limitleri, kayıt, durdurma ve geri alma kuralları işlem sahibi modülde de denetlenir. Model kendisine yetki veremez.
3. **İnsan sorumluluğu ve etik gözetim:** hak/güvenlik riski, hassas içerik, belirsizlik, çelişkili kaynak, itiraz, beklenmedik zarar veya politika ihlali insan incelemesine gider. Proje onayı/bütçe, yeni yetki verme ve kullanıcının kapatma onayı AI tarafından taklit edilmez. Rutin işlemler için örneklem denetimi; yüksek riskli kararlar için ayrı yetkili insan incelemesi ve bağımsız değerlendirme gerekir.

Her öneri/işlemde ilgili kaynak sürümleri, model/politika sürümü, aktör, gerekçe, insan müdahalesi ve sonuç güvenli denetim izine bağlanır. İnsan/AI/karma işlem yöntemi NextResult'a değerlendirme bağlamı olarak gider; AI kendi başarısını onaylayan veya kullanıcı adına fayda puanı üreten taraf olamaz. Kalite, doğruluk, kullanıcı faydası, düzeltme/itiraz, insan inceleme yükü ve zarar birlikte ölçülür; uygunsuz durumda manuel akış sürer. Model/sağlayıcı ve sayısal otonomi eşikleri bu belgeyle seçilmez.

## 6. Planlanan teslimatlar ve kabul kanıtı

| Plan | Teslimat | Beklenen testler — henüz çalıştırılmadı |
|---|---|---|
| NV-PR01 | Yeni/mevcut NextProject bağlantısı | Yetkisiz/başka kurum hedefi reddi; proje adayı onaylanmış proje sayılmaz; kesinti/tekrar/düzeltme; iki yönlü yetki; çoklu bağlantıda mükerrer saymama. |
| NV-CL01 | Kullanıcı onaylı kapatma isteği | Yalnız hak sahibi yanıtlar; ret/yeniden inceleme; onaysız veya yanıtsız kapatmama; eski kayıt uyumu; eşzamanlı yanıt ve idempotency. |
| NV-HB01 | 1–10 fayda beyanı ve NextResult aktarımı | Aralık/tür doğrulama; puanlamama ayrımı; merkez/AI vekâleten puan veremez; sürüm/düzeltme; gizlilik; alıcı kapalıyken kayıp/mükerrer olmaması; yanıtsızlık ve proje çift sayımı. |
| NV-AUTO01 | NextAI destek modu, sonra sınırlandırılmış otomasyon | Yetki/kurum sınırı, prompt injection, kaynak doğruluğu, model kesintisi, güvenli geri dönüş, insan durdurması, yüksek riskte eskalasyon ve bağımsız fayda değerlendirmesi. |

NextProject aday/bağlantı sözleşmesi ve NextResult ölçüm sözleşmesi ilgili modüllerle birlikte sürümlenir. Her teslimatın analizi, kaynak değişikliği ve gerçek test kanıtı NextRoadmap'e bağlanır. Test planı test sonucu değildir; bu ek Docker'da yeni işlevlerin açıldığı anlamına gelmez.

## Uygulama başlangıcı — 01.12.2026

Kullanıcı “Uygulamaya al” diyerek geliştirmeyi yetkilendirdi. İlk çalışma kapatma isteği, hak sahibi değerlendirmesi ve kalıcı fayda aktarım kaydıdır. Yerel çalışma alanında NextProject/NextResult/NextAI çalıştırılabilir servisi bulunamadı; uzak depo durumu ayrıca denetleniyor. Entegrasyonun karşı tarafta kabul edildiği veya AI çalıştığı kanıtsız gösterilmeyecek. Her teslimatın gerçek kapsamı ve testleri ayrıca kaydedilecek.

### Canlı doğrulama bulgusu

Yeni NextProject/NextResult/NextAI servislerinde hata yanıtının Spring hata yönlendirmesinde yanlışlıkla 403 görünmesi canlı HTTP testinde bulundu; uygulama içi MockMvc testi bu ikinci yönlendirmeyi göstermemişti. NextVoice’un sınırlı ProblemDetail hata işleyicisi bu servislere de taşınıyor. Böylece model bağlı değilken doğru 503 ve geçersiz girdide doğru 400 korunacak; yetki kuralları gevşetilmeyecek. Proje, kapatma, puan ve gerçek kesinti sonrası sonuç aktarımı bu bulgudan önceki canlı adımlarda doğrulandı; son sürümle tüm akış yeniden koşulacak.

## Yerel uygulama sonucu

[Çalışan pilot ve test kanıtları](LIFECYCLE-IMPLEMENTATION.md): 47 servis/veri geçişi testi, 65 arayüz testi ve gerçek HTTPS yaşam döngüsü kontrolü geçti. Yeni/mevcut taslak proje bağlantısı, hak sahibi kapatma/puan/yeniden inceleme ve kesinti sonrası NextResult aktarımı uygulandı. [Kullanıcı akışının tamamlanması](COMPLETION.md) ile puan düzeltme/geri çekme, özel sürüm geçmişi, ek bilgi ve yeniden inceleme uygulanıp doğrulandı. Tam proje yürütme, saklama/silme politikası ve otonom AI ileri aşamalardır. NextAI model bağlantısı kullanıcı seçimiyle bekliyor.


## 03.12.2026 — Kurumsal işlem ve proje bağlamı

[NV-A03](INSTITUTIONAL-PARTICIPATION.md) kişiyi bilgilendirme, kurum iş süreçlerinde yardımcı olma, dönüşüm projesi oluşturma ve mevcut projeye ilişkin geri bildirim alma bağlamlarını ayrıntılandırır. Üç etki değerlendirmesi, kullanıcı onaylı kapatma ve cevabın/çözümün gönüllü 1–10 fayda beyanı değişmez. Proje bağlamı, kapatma veya proje yetkisi anlamına gelmez. Yazılım kullanımı ve teknik destek NextSupport'a aittir; kurumsal işlemlere yönelik ihtiyaç NextVoice'ta değerlendirilir. Yeni kapsam analiz önerisidir.
