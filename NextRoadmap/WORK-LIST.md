# Central work list / Merkezi yapılacak işler

**Updated / Güncelleme:** 2026-12-07  
**Scope:** NextLife portfolio planning; not implementation authorization.  
**Kapsam:** NextLife portföy planlaması; geliştirme yetkisi değildir.

This is the central prioritization and navigation register. Individual module analyses and STATUS.json remain authoritative for scope, completion and evidence; NextProject/NextTask manage authorized execution. / Bu liste merkezi önceliklendirme ve yönlendirme kaydıdır. Kapsam, ilerleme ve kanıt için modül analizleri ve STATUS.json esas kaynaktır. Yetkilendirilmiş icra NextProject/NextTask üzerinden yürütülür.

## Open work / Açık işler

Priorities P0 (critical / kritik), P1 (high / yüksek), P2 (normal). The priorities below are proposed sequencing, not deadlines or assignments. All rows start **Planned / Planlandı** (implementation not verified); confirm current evidence and authorization before starting.

| ID | Priority | Module | Work / Yapılacak iş | Acceptance / Kabul | Source |
|---|---|---|---|---|---|
| WL-001 | P0 | Framework | Align repository, roadmap and module catalog / Depo, yol haritası ve modül kataloğunu eşleştir | Unique canonical IDs and working links / Benzersiz kimlikler, çalışan bağlantılar | [Analysis](../NextLife-Framework/ANALYSIS.md) |
| WL-002 | P0 | NextPerson | Reconcile repository link / Depo bağlantısını doğrula ve tutarsızlığı gider | Verified canonical URL / Doğrulanmış tek URL | [Analysis](../NextPerson/ANALYSIS.md) |
| WL-003 | P0 | Framework / NextMonitor | Define independent module manifest and versioned API/health contract / Bağımsız modül manifesti ve sürümlü API/sağlık standardı | Document API, health and dependency contracts / API, sağlık ve bağımlılık sözleşmeleri | [NMON-02](../NextMonitor/README.md#nmon-02--independent-modules-and-central-operations-2026-12-07) |
| WL-004 | P0 | NextConfig / NextDesign / NextID | Validate integration through APIs / API entegrasyonunu doğrula | Authorized synthetic end-to-end test and isolation evidence / Yetkili sentetik uçtan uca test ve izolasyon kanıtı | [Framework](../NextLife-Framework/MODULE-ROUTING.md) |
| WL-005 | P0 | All modules | Standalone startup/shutdown, contract and failure isolation tests / Tek başına açılma-kapanma, sözleşme ve arıza izolasyon testleri | Peer and NextMonitor shutdown cannot stop unrelated functions / İlgisiz işlevler kapanmaz | [NextMonitor](../NextMonitor/README.md) |
| WL-006 | P1 | NextMonitor | Central read-only dashboard / Merkezi salt okunur izleme paneli | Runtime, APIs, resources, versions, logs and stale/unknown status visible / Çalışma, API, kaynak, sürüm, log ve bilinmeyen durum görünür | [NextMonitor](../NextMonitor/README.md) |
| WL-007 | P1 | NextMonitor | Secure start/stop/restart / Güvenli başlat/durdur/yeniden başlat | Scoped authorization, audit, actual state and rejection tests / Yetki, denetim, gerçek durum ve ret testleri | [NextMonitor](../NextMonitor/README.md) |
| WL-008 | P1 | NextStorage | Verify open-source Core adaptation / Açık kaynak Core uyarlamasını doğrula | Source/license, standalone test and integration evidence / Kaynak, lisans, bağımsız test ve entegrasyon kanıtı | [Analysis](../NextStorage/ANALYSIS.md) |
| WL-009 | P1 | NextReport / NextResult | Validate reporting and result flow / Rapor ve sonuç veri akışını doğrula | API tests, privacy and traceable results / API testleri, gizlilik ve izlenebilir sonuç | [Report](../NextReport/ANALYSIS.md), [Result](../NextResult/ANALYSIS.md) |
| WL-010 | P1 | NextAI / NextDeveloper | Validate agent APIs / Ajan API entegrasyonunu doğrula | Authorized text/voice contracts and failure handling / Yetkili metin/ses sözleşmeleri ve hata yönetimi | [AI](../NextAI/ANALYSIS.md), [Developer](../NextDeveloper/ANALYSIS.md) |
| WL-011 | P1 | All modules | Reconcile CI, release and local/production evidence / CI, sürüm ve yerel/üretim kanıtlarını eşleştir | Evidence links and explicit gaps; no unverified release claim / Kanıt bağlantıları, açık eksikler | [Technology plan](../NextLife-Framework/TECHNOLOGY-UPGRADE-PLAN.md) |
| WL-012 | P2 | NextAgro / NextIoT / NextEnergy / NextWater / NextGeo / NextVision | Review agricultural pilot module scope and common contracts / Tarım pilotu modül kapsamı ve ortak sözleşmeleri incele | Verified project analyses, pilot scope, API/data boundaries / Doğrulanmış analizler, pilot kapsamı ve API/veri sınırları | [NextAgora research PR #15](https://github.com/human-centered-computing/nextagora/pull/15) |
| WL-013 | P2 | NextAgora | Review remaining research PRs / Açık araştırma PR'larını değerlendir | Check current state and record decision / Güncel durumu kontrol et, kararı kaydet | [#24](https://github.com/human-centered-computing/nextagora/pull/24), [#25](https://github.com/human-centered-computing/nextagora/pull/25) |
| WL-014 | P2 | NextLawyer | Validate human-centered legal-workflow requirements and synthetic-only pilot / İnsan merkezli avukatlık analizini ve yalnızca sentetik pilotu doğrula | Lawyer-led review, privacy/ethics threat model, source verification, acceptance criteria / Avukat incelemesi, veri koruma, kaynak doğrulama, kabul ölçütleri | [NLAW-01](../NextLawyer/ANALYSIS.md) |
| WL-015 | P2 | NextCity / NextHome | Review sustainable household and neighborhood resource balance / Sürdürülebilir ev ve mahalle kaynak dengesini incele | P0 safety/privacy gate; verified baseline, synthetic resource balances and resident-approved criteria / P0 güvenlik ve gizlilik kapısı, doğrulanmış temel ölçümler, sentetik kaynak dengeleri ve sakinlerin kabul ölçütleri | [NCITY-HOME-01](../NextCity/NextHome/ANALYSIS.md) |

## Workflow / İş süreci

- Proposed / Öneri → Planned / Planlandı → Authorized / Yetkilendirildi → In progress / Devam ediyor → Verified / Doğrulandı. Blocked / Engelli and Deferred / Ertelendi are explicit alternatives.
- Before execution, reconcile each row with its source, record accountable owner, dependencies (WL-005 after WL-003; WL-006 after WL-003; WL-007 after WL-006), required review and approved scope; no assumed assignments or due dates.
- Record implementation issue/PR, actual test evidence, date and remaining blockers in the relevant module record. Keep stable WL IDs and historical decisions; never mark code complete from analysis alone.
- Reconcile the list during the weekly NextLife status review; new items are proposed, not automatically authorized. The list is a planning index, not a duplicate status database. No live synchronization or portal implementation is claimed.

## Completed / Tamamlanan

- NMON-02 documentation (only / yalnız dokümantasyon): four-language roadmap revision merged in [PR #68](https://github.com/human-centered-computing/nextroadmap/pull/68). Implementation and acceptance tests remain open (WL-003, WL-005–007).

Initial work list uses the 2026-12-07 weekly report and NMON-02 decision; all module runtime status, PR state and evidence not individually rechecked here. AI-assisted preparation; independent review and implementation approval remain separate.
