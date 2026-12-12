# NextSetup: initial installation and configuration

[English](README.md) · [Türkçe](README.tr.md)

[The published entry](https://human-centered-computing.github.io/NextSetup/) prepares Docker and starts only the temporary local installer. Choose the profile once, in NextSetup.

- The independent Default profile suggests `muratdelen.com`; its owner can enter an authorized custom domain. Enabled institutional profiles load their domain and first-run configuration from authorized NextConfig access. Missing, inaccessible or inactive profiles fail closed, without falling back to Default.
- **Stage 1: minimum usable system.** Start NextLife with its required NextDesign frontend, NextID, NextRole, NextLog and NextMonitor with Gateway and PostgreSQL infrastructure. Acceptance requires the portal to open at the selected domain and expose only installed, authorized modules. Show the portal as soon as this stage passes. Do not pull the subsequent stages’ images early.
- **Stage 2: remaining baseline.** Hand off to NextMonitor after Stage 1. From NextMonitor, ask whether to install the other 12 of the [16 baseline modules](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json); allow skip.
- **Stage 3: optional modules.** From NextMonitor install only compatible, authorized catalog modules explicitly selected by the user. No selection is the default. The user can skip and add them later in NextMonitor. Later stages do not stop the working core if skipped or unsuccessful. Use the selected profile's settings across all three stages.
- NextSetup owns first-run configuration: Docker, architecture and conflict checks; pinned published image access; endpoint, TLS and identity callbacks; operator-chosen initial superadmin username and permanent password entered in the local installer; role registration in NextID and NextRole without granting user permissions automatically. DNS automation requires verified authority. Do not share private configuration or secrets, duplicate definitions, or delete existing data on retries.
- Only after explicit approval, an authorized deployment runner starts the validated profile in dependency order. Do not expose the unrestricted Docker socket to the installer UI. Failed preflight must leave existing services untouched.
- Show where to open NextLife as soon as core health, sign-in and authorization pass. Exit the temporary installer after verified handoff to NextMonitor, leaving modules running. Later versions can expand first-run module settings through NextSetup.

**Acceptance:** Verify bootstrap-only startup, blank/custom domain and authorized/inactive profile behavior, that the core is usable before fetching later images, each optional stage waits for user choice, and installed services remain available when Setup ends. Verify resume via authorized NextMonitor without reinstalling the core. Report core, baseline and optional-module acceptance separately.

**Status:** The local profile screen and one-container bootstrap were verified. The earlier pilot covered NextLife/Gateway, NextID and PostgreSQL; the consolidated core with NextRole and NextLog is not yet verified; browser-triggered installation and full acceptance are separate gates.

## First superadmin and local text backup

- In the authorized local NextSetup session, collect and confirm the operator-chosen username and permanent password before installation. Enforce NextID password policy and do not start installation or download on validation failure. No fixed username, temporary password, unsigned administrator session, or forced first-login reset.
- Confirm that the text file is unencrypted and that others with access to Downloads or its synced copies can read it. On installation approval, initiate one automatic browser download of `nextlife-yonetici.txt` containing the chosen username and password. Do not download on cancellation or validation failure. Produce the file in browser memory only; do not put the password in GitHub Pages, URLs, logs, install state, handoff receipts, or browser storage.
- After a successful installation, establish a verified NextID browser session via the standard identity flow, then hand off through NextLife to NextMonitor. If the session cannot be verified, show the NextID sign-in page; never let Setup mint an administrator session. Retrying does not change an existing administrator's password.
- Acceptance: use synthetic credentials to verify validation, a single download, no downloads on invalid input or cancellation, first login, and preservation of an existing account on retry. This behavior is not shipped yet.

[Module role format / Modül rol standardı](../Roles/README.md).

## NextLife landing page: one product face across installations

Use the [Harran installation root](https://nextlife.harran.edu.tr/) as the route reference: every installation serves the shared public NextLife product page at `/`, without requiring sign-in. This is separate from NextHome and the public module catalog at `/home`. Default, Harran, and other institutional profiles serve the same NextLife landing template, product explanation, and sign-in path at their configured domain. The page explains what NextLife does, how independent modules work together, how identity and authorization work, and how to get started. The profile sets the domain and deployment settings; institution-specific content does not replace the product explanation. Institution and user data remain in the authenticated workspace.

Acceptance: open separate Default and institutional test domains. In the same locale, verify identical product titles and core explanatory content, equivalent sign-in entry points, and a post-login menu restricted to installed, authorized modules.

On the first install, serve both public NextDesign pages first: the root explains the ecosystem, how it works, participation, and verified GitHub/social links; `/home` explains each module. Both support the platform language selector. NextID and the other mandatory services then start. Catalog visibility is not authorization; private deployment state, workspace and module actions remain protected by NextID/NextRole.

Source: [NextDesign routes](https://github.com/human-centered-computing/nextdesign/blob/771e130e5dd21a5d233887c111fcb0019af35a7a/src/app/app.routes.ts#L28-L36) and [module home component](https://github.com/human-centered-computing/nextdesign/blob/771e130e5dd21a5d233887c111fcb0019af35a7a/src/app/pages/home/home.page.ts). In the inspected revision, `/home` sits behind authentication; separating its public catalog is implementation work.

## Release-bundled NextConfig catalog

NextSetup does not fetch the institution catalog from GitHub at runtime. When a NextConfig institution or approved catalog entry changes, refresh and validate the catalog bundled with the NextSetup release. Only approved domain names are listed; private institutional configuration is excluded. The Default domain is editable and falls back to `muratdelen.com` when blank. Synthetic catalog rows belong only in isolated test bundles.
