# NextDeveloper → NextCode → GitHub: kurum çalışma alanı ve yayın sınırı

[English](INSTITUTIONAL-WORKSPACE-RELEASE.md) · [Türkçe](INSTITUTIONAL-WORKSPACE-RELEASE.tr.md)

Durum: **pilot uygulama sözleşmesi / öneri**. Bu belge bir dağıtım, PR birleştirmesi veya yayımlanmış katkı kanıtı değildir.

Esas akış: [ND-P02](PROJECT-DRIVEN-FACTORY.tr.md), [NextCode analizi](../NextCode/ANALYSIS.md), [NextContribution analizi](../NextContribution/ANALYSIS.md).

## Sorumluluk ve veri sınırı

| Bileşen | Sorumluluk |
| --- | --- |
| NextProject | Yetkili proje ve kurum kapsamını doğrular. Proje içeriği kurumda kalır. |
| NextDeveloper | Proje kimliğiyle yerel çalışma isteğini açar; analiz, test ve insan kararını görünür kılar. |
| NextCode | Kurumun yerel Git depoları ve ekiplerin dalları. Kirli çalışma ağacı, yerel commit, doğrulanmış GitHub commit’i ve önbellek ayrı gösterilir. |
| NextApproval | Paylaşılacak tam değişiklik ve hedefe bağlı yetkili insan kararı. Kaynak revizyonu veya hedef değişirse eski onay kullanılmaz. |
| GitHub | Paylaşılabilir kaynak kodunun PR ve doğrulanmış birleştirme kaydı; tüketilecek sürümün etiket ve varsa imaj özeti. Kurum çalışma alanı, ayarları ve özel dalları GitHub’a aynalanmaz. |
| NextContribution | Geliştiren kişi veya ekibi, yetkili kamuya açık kurum adını, yükleyeni ve varsa AI desteğini ayırır. Doğrulanmamış atıf yalnızca adaydır. |

## Pilot algoritması

1. Yetkili `project_id` ve kurum kapsamıyla yerel çalışma aç. Hedef depo ve taban commit’i sunucu tarafında doğrula; başka kurumun deposuna veya dosya yoluna geçme. Başarısızsa yerelde dur.
2. Yerel dalda geliştir ve test et. GitHub durumunu okumak yerel sunucuya veya GitHub’a yazmaz. Çevrimdışı durumda son doğrulama zamanı ve önbellek etiketi görünür kalır.
3. Paylaşım istenirse sadece seçili kaynak revizyonu için yayımlama adayı hazırla. Hedef depo/dal, test kanıtı, kamuya açık katkı özeti ve incelenecek değişiklik ayrı gösterilir. Özel ayar, anahtar ve kurum verisi yayımlama paketine girmez.
4. Yetkili insan tam aday ve hedefi onaylarsa yayın yetkilisi mevcut GitHub PR kurallarına göre işlem yapar. PR açılması, birleştirme ve sürüm yayımı ayrı durumlardır. Başarısız veya yarım adım “yayımlandı” sayılmaz.
5. Birleştirme doğrulandıktan sonra PR bağlantısı ve birleştirme commit’iyle kurum katkısını kaydet. Aynı kanıt tekrar işlendiğinde yeni katkı oluşturma. Bu kayıt dağıtım ve insan faydası kanıtı değildir.
6. Kararlı sürümü yayımlama kararı ayrıca verilir. Docker imajı varsa kurum kurulumları yalnızca açıkça seçilmiş, değişmez imaj özetini çeker.

## İlk kabul sınaması

- Kurgusal iki kurum ve iki proje ile yetkili yerel çalışma açılır; kurumlar birbirinin depolarını veya çalışma durumunu göremez.
- Yerel commit oluşur; GitHub’a veya NextContribution’a kendiliğinden yazılmaz.
- Yanlış hedef, kirli veya değişen aday, eksik test ve geçersiz onay yayını durdurur.
- Bir kurgusal PR birleştirme kanıtı iki kez işlenir; yalnızca bir doğrulanmış katkı kaydı oluşur.
- Aynı senaryo bir modül devre dışıyken tekrarlanır; süreç anlaşılır biçimde durur ve diğer modüller çalışmaya devam eder.

Bu pilotun ilk hedefi **yerelde proje açıp kod geliştirebilmek**. Kamuya açık yayın ve katkı kaydı, sentetik uçtan uca test geçmeden çalışıyor kabul edilmez.
