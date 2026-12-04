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

## 3. Personal home and authorization-filtered navigation

**Founder decision:** the personalized home presents the user's own authorized pending work ahead of a separate institutional announcements area. Portal summaries link back to the owning application and do not duplicate source queues. If no authorized work is pending, present an understandable empty state. Show only announcements meant for that audience.

**Navigation invariant:** show a menu entry or visible module card only when the current user is authorized to enter that module in the selected institution/context and the institution's enabled/discovery policy permits it. Apply this consistently to menus, home cards, shortcuts, and module search/suggestions. Remove entries when access ends or context changes; avoid a flash of another context's cached entries while permissions are unresolved. A module's entry permission does not imply rights for every operation, and hidden navigation is not an access control substitute: backend endpoints and direct links independently check current scope. Preserve existing routing/health behavior and show a safe authorized unavailable state only where policy allows.

**Acceptance to design:** two users with different roles see different module catalogs; a revoked role or institution switch removes stale menu/card entries and prevents direct access; a user entitled to a module but not an operation cannot perform it; pending summaries do not expose restricted records or link to unavailable unauthorized pages. Analysis only.

## 4. Institution selection and module entry

The user selects their institution in NextID and signs in with that institution's authorized identity context. NextLife opens only the selected institution's portal and its authorized institution-specific modules. Do not route users into an institution-neutral shared business module or combine different institutions' module records. Institutions may use the same product source and approved images; that is reuse of software, not shared module access. This replaces the earlier shared-module wording for the current design.

## 5. Module availability and maintenance

**Founder direction:** model an explicit **Module Operator** role (TR: **Modül Operatörü**) for institution/module-scoped availability changes. Do not assign this ability to every developer or use a universal super-admin as the routine operating path.

A module in preparation or unpublished remains unavailable. An approved release may become active only under the institution's authorized release policy, after deployment readiness and applicable activation checks. The operator may activate, enter maintenance, end maintenance, or deactivate only explicitly assigned modules. Maintenance blocks ordinary use with a safe maintenance notice; reopening requires the intended approved release and readiness. A portal availability change is distinct from stopping containers, deleting data, changing permissions or approving a release. Any such infrastructure or release action requires its own authorized workflow.

NextConfig provides the approved module catalog and intended release/environment, NextRole maps Module Operator privileges, and the owning deployment/runtime records and enforces observed availability. NextLife renders the result for the institution, and protected backend routes enforce the applicable maintenance/deactivation state; hiding a menu alone is insufficient. NextLog records actor, institution, module, previous/new state, reason, release reference and time. No live module changed.
