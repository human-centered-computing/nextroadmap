# NextLife — portal ownership and cross-module navigation

**Status:** initial analysis for the NextLife application itself, distinct from the overall Framework. Preserve the [canonical routing decision and local evidence](MODULE-ROUTING.md). No new portal behavior is approved by this first analysis.

## 1. What the portal owns

| Concern | Responsibility |
| --- | --- |
| Shared entry point and home | NextLife presents the institution's home, module catalog, common navigation and the user's permitted entry points. Announce preparation/unavailable states honestly; do not present a documentation-only module as operational. |
| Shared frontend foundations | NextDesign owns reusable shell/theme, accessible patterns and shared components. NextLife uses them to present the portal; domain modules own their workflows. Keep approved exceptions, such as native NextCode functionality with shared theming where applicable. |
| Session and visible context | NextID authenticates; NextRole defines access; NextOrg owns institution/unit context. The portal presents context and permitted links, but each backend enforces its own access. Consistent sign-in and logout behavior must be verified with actual session types. |
| Institutional catalog and deployment | Reviewed NextConfig controls institution-specific routes and enabled modules. Route health and permissions control availability, not business authority. Separate source merged, release artifact, and verified running build/version. |
| Cross-module links | Use canonical safe links to the source module, retain only required route context, and recheck authorization at the destination. NextLife does not own project, ethics, report, voting, approval or log records. No duplicated work queues or broad grants follow from visiting the portal. |

## 2. First analysis priorities

1. **Home and module discovery:** decide which entries are institution-wide, permission-based or user-selected; distinguish navigation, tools and the user's actual tasks. Keep English the canonical language with Turkish, German and Arabic options and RTL support. Module and menu names should match, including **Next Ethics** when legitimately enabled.
2. **Cross-module journeys:** preserve breadcrumbs and permitted return destinations from portal to a linked report, approval or project, including an unavailable module and rejected access. Keep notifications in NextNotify and decisions in their owning module even when summarized in the portal.
3. **Release and acceptance:** verify the same intended shell and version across representative routes, accessible contrast and language/logout controls, and limited users versus administrators. Check that a not-yet-active module is labeled accurately; do not infer a live rollout from a GitHub merge or release record.

**Open for discussion:** which information and actions belong on Home, catalog grouping and personalization, and which module links should be shown when unavailable. Work through one topic at a time without revisiting the settled module ownership. Do not deploy, change routes or grant access from this note.
