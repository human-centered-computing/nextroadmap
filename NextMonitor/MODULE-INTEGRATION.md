# NextLife: independent modules, one portal

[English](MODULE-INTEGRATION.md) · [Türkçe](MODULE-INTEGRATION.tr.md)

Status: **draft implementation and acceptance standard**. A navigation entry is not proof of installation or complete functionality.

- Each module has an independently developed, tested and versioned repository and an independent service and data owner. Other modules do not directly read its source internals or database.
- NextLife provides one entrance and menu; NextDesign provides the common visual and accessibility conventions. A menu link opens the actual authorized module interface, not a standalone demo.
- NextID authenticates and NextRole supplies authority. Each module enforces role and institutional scope on its own versioned web APIs.
- Distinguish not installed, stopped, unhealthy, and unavailable evidence. A module uses its own health signals; an unrelated service's failure must not hide or stop it.
- NextMonitor accepts an explicit authorized **Install and start** action using an approved registry entry and immutable GHCR digest. Health must pass before an active label is shown. Stopping a module neither stops unrelated modules nor deletes data.

## Click flow and acceptance

After sign-in and authorization, a running module opens from the standard NextLife URL. A stopped or missing module opens its truthful state in NextMonitor. A click does not silently perform an infrastructure mutation; starting or installing is explicit. An optional dependency outage disables only the affected feature, not the portal or monitoring view.

Validate real authenticated menu navigation, independent operation during an optional dependency outage, denied unauthorized API/actions, and image-digest/health verification on a clean install. Distinguish checked infrastructure from verified business functionality.

## Permission catalog and administrator boundary

Every module documents stable permission names and scopes and registers them in the NextRole catalog. Viewing, operating, and assigning roles are separate permissions. Registering a permission does not grant it to anyone. Administrator authority is verified per account and environment; any release, destructive action, or production approval remains explicit. In the first local NextMonitor test, `nextmonitor.view` does not grant start/stop; the operation is separate and confined to the approved synthetic target.

**Development administrator group:** `/system/superadmins` is eligible for the declared administration permissions of modules in the local NextLife development environment. Each module registers its permission keys and scopes; NextRole enforces environment, institution, and target boundaries. Do not use a wildcard that silently grants future capabilities. Release, destructive operations, and other environments retain their own safeguards and approvals. The first NextMonitor lifecycle action uses an explicit permission limited to the synthetic target.
