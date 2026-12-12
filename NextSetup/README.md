# NextSetup: initial installation and configuration

[English](README.md) · [Türkçe](README.tr.md)

[The published entry](https://human-centered-computing.github.io/NextSetup/) prepares Docker and starts only the temporary local installer. Choose the profile once, in NextSetup.

- The independent Default profile suggests `muratdelen.com`; its owner can enter an authorized custom domain. Enabled institutional profiles load their domain and first-run configuration from authorized NextConfig access. Missing, inaccessible or inactive profiles fail closed, without falling back to Default.
- **Stage 1: minimum usable system.** Start NextLife with its required NextDesign frontend, NextID, NextRole, NextLog and NextMonitor with Gateway and PostgreSQL infrastructure. Acceptance requires the portal to open at the selected domain and expose only installed, authorized modules. Show the portal as soon as this stage passes. Do not pull the subsequent stages’ images early.
- **Stage 2: remaining baseline.** Hand off to NextMonitor after Stage 1. From NextMonitor, ask whether to install the other 12 of the [16 baseline modules](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json); allow skip.
- **Stage 3: optional modules.** From NextMonitor install only compatible, authorized catalog modules explicitly selected by the user. No selection is the default. The user can skip and add them later in NextMonitor. Later stages do not stop the working core if skipped or unsuccessful. Use the selected profile's settings across all three stages.
- NextSetup owns first-run configuration: Docker, architecture and conflict checks; pinned published image access; endpoint, TLS and identity callbacks; direct first-password enrollment for the initial `admin` in NextID, with no password shown by NextSetup; role registration in NextID and NextRole without granting user permissions automatically. DNS automation requires verified authority. Do not share private configuration or secrets, duplicate definitions, or delete existing data on retries.
- Only after explicit approval, an authorized deployment runner starts the validated profile in dependency order. Do not expose the unrestricted Docker socket to the installer UI. Failed preflight must leave existing services untouched.
- Show where to open NextLife as soon as core health, sign-in and authorization pass. Exit the temporary installer when the operator completes or skips the remaining stages, leaving modules running. Later versions can expand first-run module settings through NextSetup.

**Acceptance:** Verify bootstrap-only startup, blank/custom domain and authorized/inactive profile behavior, that the core is usable before fetching later images, each optional stage waits for user choice, and installed services remain available when Setup ends. Verify resume via authorized NextMonitor without reinstalling the core. Report core, baseline and optional-module acceptance separately.

**Status:** The local profile screen and one-container bootstrap were verified. The earlier pilot covered NextLife/Gateway, NextID and PostgreSQL; the consolidated core with NextRole and NextLog is not yet verified; browser-triggered installation and full acceptance are separate gates.

## First superadmin password (design)

- On a new installation only, the locally approved setup session redirects to NextID with short-lived, single-use enrollment authority bound to that installation. It permits password enrollment only; it is not a superadmin session.
- The operator chooses their password directly in NextID and then proceeds through normal sign-in. The password never goes back to the installer or into logs or the handoff receipt. Expired or used authorization is rejected; retrying never resets an existing admin.
- Acceptance: no administrative access before enrollment; normal sign-in and authorized NextMonitor access afterward; replay rejected. This is not a shipped flow yet.
