# NextHome — proposed architecture
```mermaid
flowchart LR
  H[Resident / manual entry] --> L[Local household workspace]
  M[Utility meters / local gateway] -->|read only| L
  L --> R[Resource and inventory ledger]
  R --> S[Scenario balance / recommendation]
  S --> H
  R --> P[Consent and disclosure gate]
  P -->|screened aggregate only| C[NextCity neighborhood view]
  C -->|service availability / options| H
```

## Boundary and contracts
- Own household profile (opaque ID, consent choices, dwelling class, climate region); resource observations (resource/type, meter/source ID, timestamp, unit, quantity, measured/estimated, quality, idempotency key); stock items (category, quantity, unit, expiry, availability), scenario (assumptions, horizon, result ranges), sharing grant and aggregation record.
- Resource domains use kWh/kW, liters, kg, item counts and currency with separate dimensions; avoid aggregating incompatible units. Separate flow and stock, meter cumulative readings and interval deltas, generation/import/export, and distinguish planned vs measured. Use calibrated meter reading and reset handling.
- Proposed versioned REST read-only ingestion/query endpoints, scoped access and audit; allow manual import. No endpoints for electrical switch, valve, purchases, identity tracking or utility disconnection.
- NextLife roles: NextID/NextRole, NextConfig, NextIntegration/NextCollect, NextData/NextStorage, NextLog/NextAudit, NextReport/NextView/NextResult, NextVoice, optional NextAI. Integration availability not verified. Keep device gateway independently usable, local store and owner access when network/NextCity unavailable; do not make safety systems dependent on cloud, dashboard or AI.
- Encryption, retention limited to purpose, least privilege, auditable exports, data minimization; telemetry can reveal occupancy, so no shared time series. Aggregate only opt-in household resource statistics after privacy review, suppress small or identifying cohorts, no identifiable profiles/presence/stock. Manual opt-out and local corrections.
- Evaluate [Home Assistant energy dashboard](https://www.home-assistant.io/docs/energy/) as read-only adapter before creating duplicate device integrations. No release/license selection yet. Follow [platform standards](../../SOFTWARE-STANDARDS.md) after authorized product decision; no version or API compatibility asserted.

## Physical systems
Keep certified electricity/battery, potable water/plumbing, food safety and emergency service controls independently engineered. Professional sign-off precedes real hardware. Failure/stale signals shown as unknown; display suggestions only and no unattended actuation.
