# Phase 1 technology inventory (2026-12-04)

Scope: [Harran's committed source selections](https://github.com/human-centered-computing/nextconfig/blob/main/harran.edu.tr/deployment/sources.lock.json) plus independently verified repository and NextCode evidence. This is not running-host or workstation provenance.

## Angular first

[NextDesign](https://github.com/human-centered-computing/nextdesign/blob/d4a25dece1f674f8a3fff6279d118e3fcb7b6703/package-lock.json) locks Angular core **21.2.17**, CLI **21.2.15**. [NextLife's selected frontend](https://github.com/human-centered-computing/nextlife/blob/a79feac57d9cdce23347858b72e976e3a4d85956/frontend/package-lock.json) also locks Angular core **21.2.17**. Latest stable: [Angular 22.3.2](https://github.com/angular/angular/releases/tag/v22.3.2); 21 remains in [LTS](https://angular.dev/reference/releases). Before migrating, identify the UI build actually deployed, align shared Angular, CLI and component packages and check Node/TypeScript against the [official compatibility matrix](https://angular.dev/reference/versions). Verify build, tests, navigation, authentication, localization/RTL and module routes in isolated Docker. No upgrade performed.

## Java 25 LTS migration

| Module | Java target | Evidence | Phase 1 action |
| --- | --- | --- | --- |
| NextID | 21 | [Pinned identity/nextid/Dockerfile](https://github.com/human-centered-computing/nextid/blob/1ed3618e771a33ce0909c5afdd2de516e9205b18/identity/nextid/Dockerfile) | Validate pinned Keycloak/Core and custom listener before rebuilding |
| NextLog | 25 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextlog/blob/76f59d727e176c33bdb443dc973dce3e39e6ad8f/backend/pom.xml) | Already targets 25; verify running image and smoke test |
| NextVoice | 21 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextvoice/blob/e796dee3434ec32e299820d39aed14efdf751ed2/backend/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextOrg | 21 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextorg/blob/6cf8c2656944c60586d80197e7936848ea1815e9/backend/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextProject | 21 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextproject/blob/c2d1bd042175e9dc1edcd9ecfbbeffbd1b3c9a80/backend/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextResult | 21 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextresult/blob/971ba1ba1393bf434d97e9da9191f6333cd63625/backend/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextAI | 21 | [Pinned backend/pom.xml](https://github.com/human-centered-computing/nextai/blob/5e7b1a8c8d3a2b2c8ac399d75968e725ebc42bcf/backend/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextDeveloper | 21 | [Pinned pom.xml](https://github.com/human-centered-computing/nextdeveloper/blob/e93a62d3332f58852a1f8bfc2277993b475e0519/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextContribution | 21 | [Pinned pom.xml](https://github.com/human-centered-computing/nextcontribution/blob/72b6d89ea56ff4abee44cdebdfd72bfabb0f5917/pom.xml) | Update and validate Maven, CI and Docker targets |
| NextHuman | 21 in NextCode copy | [NextCode snapshot POM](https://github.com/human-centered-computing/nextcode/blob/225a5f4b7d583eed268b1c835321629b33076485/NextHuman/pom.xml) | Reconcile source ownership and isolated runtime evidence before upgrading; selected standalone GitHub ref did not resolve in this check |

NextRole, NextSupport and NextLife's own source at the sampled Harran pins had no separate Java source/build manifest. NextDesign is Angular; NextCode's Forgejo service is distinct from Java product snapshots it hosts; NextLedger's sampled source did not expose a Java build. No Java build was identified on the inspected default branches of the other sampled documentation/planning modules; this is not evidence about unpublished work, additional branches or external service runtimes. Confirm outstanding modules, installed Docker image provenance and local-only changes before declaring the inventory complete.


## Local implementation candidates — 2026-12-04

The source inventory above is historical institutional evidence. Later user authorization produced the [local upgrade candidates and tests](TECHNOLOGY-UPGRADE-PLAN.md), including Java 25 runtime smoke for eight products and Angular 22 frontend checks. The current institutional locks were not repointed. Do not replace historical Java 21 observations with candidate versions or infer installed provenance. See [machine-readable candidate references](UPGRADE-CANDIDATES.json).
