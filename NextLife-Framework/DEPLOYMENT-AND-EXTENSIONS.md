# NextLife: initial installation and community modules

[English](DEPLOYMENT-AND-EXTENSIONS.md) · [Türkçe](DEPLOYMENT-AND-EXTENSIONS.tr.md)

## 1. Current priority: make the 16 baseline modules runnable and distributable

The user runs the GitHub [Setup](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/SETUP.md) command on their computer or server. With Docker and Compose available, Setup pulls pinned, published Docker images from GHCR rather than rebuilding source locally. Private images require authorized access.

- **An available institution profile is selected:** The initial installation automatically uses that profile's domain and configuration. Institutional settings and data are not shared in the public package. An incomplete or unauthorized profile must not silently fall back to Default.
- **No institution profile is selected:** Use the institution-independent Default. A blank domain resolves to `muratdelen.com`. A different base domain updates the NextLife and NextID hosts and identity callback URLs together. This does not provision DNS records or certificates; domain, DNS and TLS prerequisites are checked separately.

Default and Harran target the same [16 baseline modules](https://github.com/human-centered-computing/nextlife/blob/docs/setup-entrypoint/examples/default/modules.target.json) with separate institutional settings and data. Gateway and PostgreSQL are infrastructure, not counted as modules.

**Acceptance:** Each module runs on its own and can be reinstalled from its published image. Then verify profile selection from the Setup command, sign-in, authorized menu access and operation of all 16 modules together in a fresh environment. A working sign-in page alone does not count as a full installation.

### Automatic role registration and Phase 1 exit gate

Each module declares its roles in its versioned installation manifest. Setup or NextMonitor activation automatically registers these definitions in NextID and NextRole, scoped to the institution and module. NextID authenticates and supplies required role information; NextRole manages permissions and assignments. Registering definitions does not grant access to a person. Reinstallation does not duplicate entries or alter current assignments. If definitions conflict or either registration fails, the module stays inactive and existing access does not change.

Test each application module with NextID and NextRole but without other application modules: verify automatic registration in both systems, authorized access and unauthorized denial. The Phase 1 exit gate is a fresh Setup installation, sign-in in Chrome with an authorized account, and successful access and basic functional checks for all 16 modules.

### Module-scoped test accounts

Create one account per module only in isolated test installations: display name `Test User <Module>`, username `test-user-<module-id>`. For example, `Test User Rıza` can sign in to NextLife but can use only the Rıza application module, with its assigned test roles. Other modules are hidden in the menu and deny access through direct links and API requests. Test accounts have no admin privileges and are not created in production or real institution profiles.

Create one initial platform superadmin (`admin`) during bootstrap. The account can manage all modules and is separate from test accounts. Do not use a shared or preset password: the admin chooses a unique password at setup or receives a one-time bootstrap credential. Routine role registration and test-account provisioning do not change existing admin passwords.

## 2. Later stage: one-click module installation in NextMonitor

Teams can develop and share their own modules on GitHub with source, license, an installation manifest and a tested image. A compatible release admitted to the catalog appears as **Inactive** in [NextMonitor](../NextMonitor/README.md). Listing the module neither downloads nor installs it and does not add it to the baseline 16.

When an authorized user selects **Activate**, NextMonitor verifies and pulls the selected pinned image, installs and starts the module, and checks that it works. It marks the module **Active** only after checks pass. Otherwise the module stays **Inactive** with an explanation, while existing modules and their data remain untouched. Disabling a module does not stop other modules; only features depending on it may degrade in a controlled way.

**Status:** This is the roadmap and acceptance criteria, not a claim that the full 16-module installation or community activation is complete.
