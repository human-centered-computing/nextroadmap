# Module role manifests / Modül rol dosyaları

Each release ships its own `roles.json` with the module name, stable role IDs and EN/TR descriptions. [Schema](schema.json) · [Inventory](inventory.json). Examples use IDs observed in pilot tests, not complete module inventories. Next Roadmap copies document behavior; only the reviewed manifest associated with the pinned release can be installed.

Her modülün sürümü kendi `roles.json` dosyasını taşır. Kimlik modül adıyla başlamalı ve aynı dosyada tekrarlanmamalıdır. Dosyada kullanıcı, grup, rol ataması, wildcard, başka modül yetkisi ya da sistem geneli yetki olmaz. NextSetup ilk aşamada, NextMonitor sonraki aşamalarda doğrulanmış sürümle ilişkili dosyayı dar yetkili kurucu üzerinden NextRole ve NextID’ye kaydeder. Uygulama konteyneri genel yönetici yetkisi almaz. Kayıt iki tarafta doğrulanana kadar modül etkin kabul edilmez. Yeniden deneme kayıt çoğaltmaz, mevcut atamaları değiştirmez; çakışma varsa durur.

Kabul: yanlış modül kimliği, yinelenen rol, bilinmeyen alan ve yetki yükselten tanım reddedilir. Kendi modül rolü atanan sentetik test kullanıcısı yalnız o modülün menüsüne ve korunan uçlarına erişir. Diğer modüller menüde gizlenir ve sunucu doğrudan isteği reddeder. Bu standart henüz canlı kurulum kaydı değildir.
