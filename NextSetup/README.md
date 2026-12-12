# NextSetup: initial installation and configuration

[English](README.md) · [Türkçe](README.tr.md)

[The published entry](https://human-centered-computing.github.io/NextSetup/) prepares Docker and starts only the temporary local installer. Choose the profile once, in NextSetup.

- The independent Default profile suggests `muratdelen.com`; its owner can enter an authorized custom domain. Enabled institutional profiles load their domain and first-run configuration from authorized NextConfig access. Missing, inaccessible or inactive profiles fail closed, without falling back to Default.
- Preselect the same [16 baseline modules](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) for initial installation with the selected profile settings. Gateway and PostgreSQL are infrastructure. Optional modules are added later by an authorized NextMonitor action, not downloaded by the initial installer.
- NextSetup owns first-run configuration: Docker, architecture and conflict checks; pinned published image access; endpoint, TLS and identity callbacks; unique initial admin credentials; role registration in NextID and NextRole without granting user permissions automatically. DNS automation requires verified authority. Do not share private configuration or secrets, duplicate definitions, or delete existing data on retries.
- Only after explicit approval, an authorized deployment runner starts the validated profile in dependency order. Do not expose the unrestricted Docker socket to the installer UI. Failed preflight must leave existing services untouched.
- Once health, sign-in, module functions and access boundaries pass, show where to open NextLife and exit the temporary installer, leaving the modules running. Later versions can expand first-run module settings through NextSetup.

**Acceptance:** Verify bootstrap-only startup, blank/custom domain and authorized/inactive profile behavior, preset baseline without extras, standalone module tests with NextID/NextRole, and browser acceptance with all 16 modules after clean installation. Verify that modules continue working after the installer stops.

**Status:** The local profile screen and one-container bootstrap were verified. The earlier core pilot is not a full profile deployment; browser-triggered installation and full acceptance are separate gates.
