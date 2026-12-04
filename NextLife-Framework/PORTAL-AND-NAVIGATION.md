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

## 4. Multi-institution NextLife context

**Founder decision:** the product supports more than one institution. NextLife shows the information of the institution used for the current authenticated NextID session. This works with the established shared multi-institution NextID and per-institution NextID options; it does not assume role or organization identifiers are globally unique.

- Use the verified NextID issuer and active institution context for the session, and resolve NextRole's role-to-module/menu mappings and institution scope for that context. NextLife renders the institution's catalog, home, announcements, permitted pending work and approved branding through the applicable NextConfig. Do not infer institution from a URL, user text or an unverified application selector.
- A person may be authorized in more than one institution. If switching is supported, require a verified context transition, refresh permission-dependent menus and data, and clear or isolate prior context caches and in-flight requests. Do not merge roles or records from two institutions merely because the same person can sign into both. Show the active institution clearly.
- Each module keeps its own institution checks on API, link, backend query, export and audit paths. Resolve current roles after revocation/context changes; block or show a safe unavailable state when the active institution cannot be verified. Verify that switching from an authorized institution A to B does not show A's home, permissions, data or cached results in B. Authorization applies regardless of whether one installation or several separate institutional installations are used.
