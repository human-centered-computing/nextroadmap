# NextVoice completion — owner workspace

Date: 2026-12-01. Authorized by the user's “Nextvoice kısmını tamamla”. Status: implemented and verified in local Docker; no public-server deployment or independent acceptance claimed.

Complete the owner-facing scope: searchable/filterable own tracking ordered by last activity; owner-wide closure invitation counts and direct record links; immutable supplementary information on open cases; owner-requested reopening of resolved/confirmed cases; versioned usefulness correction/withdrawal and history propagated to NextResult. Preserve original submission, idempotency, ownership and internal-message privacy. Center and representatives retain their existing distinct authority. New assessment revisions must never reopen or confirm a case implicitly.

Only the registered owner may amend/withdraw an answered assessment. Maintain private source revision history; NextResult stores the current revision and immutable receipt fingerprints, excludes withdrawn scores from aggregates, handles old and out-of-order events without downgrading evidence, and accepts only the existing dedicated producer. Legacy answers backfill revision 1 without new scores/consent. No new model, external messages, public release or new main merge is implied. The previously chosen AI model deferral remains.

Plan: forward V8 source/V2 receiver migrations, meaningful permission/privacy/concurrency/backward-compatibility tests, four-language UI verification, private backup, fixed GitHub sources, Docker deployment and synthetic HTTPS completion check with scoped cleanup. Add executed results and revisions after validation. Full project execution and autonomous AI remain outside this owner-workspace objective; approved retention/deletion policy must precede destructive lifecycle automation.

## Source verification

- NextVoice `5ff63b7`: 38 API tests + 3 migration tests passed, including owner-only supplement/reopen, replay/stale conflicts, scoped search/counts and private assessment history.
- NextResult `c8b18e8`: 5 API tests + 1 migration test passed, including legacy events, late/out-of-order delivery, correction, withdrawal and restoration.
- NextLife `fa0f3eb`: 70 tests passed and production compilation passed. Owner screens, timeline origin and withdrawal labels cover TR/EN/DE/AR; shared menus remain canonical.
- Source V8 / receiver V2 are forward-only. Original constrained rating columns remain compatibility mirrors (WITHDRAWN mirrors DECLINED with null score); canonical assessment status is authoritative. Legacy answers/history and pending outbox payloads remain intact. History retention is disclosed to the owner.
- Private Voice/Result database backups taken before deployment; GitHub source commits pinned in NextConfig. Docker Java 21 verification passed (Voice 41 / Result 6). Canonical HTTPS completion and regression checks passed; no independent acceptance or full manual accessibility audit claimed.

## Executed local acceptance

- `check-nextvoice-completion.py`: registered human login/PKCE/SSO; owner-only immutable follow-up and replay; exact tracking/text/kind/state filters; pending counts; pending-close reopening rejected in favor of explicit review; owner confirmation; revision correction, stale rejection, withdrawal and private history; canonical NextResult revision 3 withdrawal transfer; confirmed-case reopening. Generated records/client removed after outbox drain. No comments or identity data in result events.
- `check-nextvoice-lifecycle.py`: new/existing project linkage and source verification; owner-only closure/1–10 assessment, decline/review; actual NextResult stop/start with durable recovery; dedicated producer enforcement; unconfigured assistive AI remains human review. Synthetic fixtures cleaned.
- `check-nextvoice-response.py`: registered membership, current-unit access, internal support privacy, reassignment/revocation and Center-only closure passed. Synthetic fixtures cleaned.
- `check-module-routing.py`: canonical menu URLs, module shells, legacy 308 redirects, anonymous API denial and trusted issuer passed.
- Source test coverage includes forward V7→V8 and V1→V2 migration preservation. Real PostgreSQL migrations applied in Docker without resetting volumes. An additional UI regression test verifies that opening a newly submitted record clears the previous assessment history.

Entry: https://nextlife.harran.edu.tr/nextvoice. Center: `/nextvoicecenter`; representatives: `/nextvoiceresponse`. New assessment edits never change historical closure decisions; a separate owner review/reopening action controls work state. WITHDRAWN does not erase private source audit history. No email delivery, autonomous AI, full project execution or independently verified benefit measurement is implied. NextAI model connection remains explicitly deferred. The initial completion left draft PRs unmerged; the subsequent explicit main-merge instruction is recorded below.

## Explicit 1–10 usefulness selection and qualitative explanation

User requested ten selectable scores alongside a benefit explanation for later human-centered evaluation. Both the closure response and assessment amendment expose native radio choices 1 through 10; no score is preselected. Optional explanatory text prompts time/effort, access, quality of life and remaining difficulties. Rating may be declined. Existing score validation, immutable revision history, correction and withdrawal remain in force. Qualitative text stays in the protected source assessment/history; the current minimized NextResult event contains score/status/revision and stable references, not free-text comments. Future authorized human-centered evaluation can use the source explanation with purpose-limited access and appropriate safeguards. A personal usefulness report is not by itself independently verified institutional benefit.

## Main integration authorized by the user (2026-12-01)

The user explicitly requested main integration after asking for visible ten-point usefulness selection and a qualitative explanation. The UI addition passed 71 tests, including selecting score 10 and preserving explanatory text; production compilation passed. The explanation remains in protected NextVoice assessment/history for later purpose-limited human-centered review; receiver events remain minimized. Docker portal and independent Voice UI were rebuilt from the merged NextLife source.

Merged releases: NextVoice `e796dee` (PRs #2 then #1), NextLife `fc647449` (#4), NextOrg `6cf8c26` (#1), NextRole `d3c088c` (#2), NextProject `c2d1bd0` (#1), NextResult `971ba1b` (#1), NextAI `7b6134f` (#1), NextConfig `d09c4a4` (#6). NextConfig pins these seven product main releases. Merge trees for the six unchanged backend/domain products match their previously tested source exactly; no new database migration or credential reset was needed.

NextRoadmap #42 integrates the main branch's NextPerson/NextHuman/factory planning alongside local feedback delivery records. Seven append-section conflicts were resolved by preserving both decisions and correcting stale delivery-status descriptions, not discarding main analysis. This NextRoadmap evidence is included in the same authorized main integration. Local-only deployment and deferred AI provider remain unchanged.

## Visible usefulness form correction

User reported that the usefulness section showed explanatory copy without inputs. Pending closure scoring controls were located in a different section; answered assessments required an undiscoverable edit action. Move pending score/explanation and explicit confirm/review actions into My usefulness assessments, and automatically open the latest answered assessment editor. Before any solution is proposed show the score/text preview with a clear eligibility explanation; do not fabricate a solution, closure consent or outcome assessment. Preserve existing owner-only APIs, optional rating and versioned history.

Verification for the form-visibility correction: NextLife `9380f9c`, 73 UI tests passed; production build passed. Tests cover pending inputs inside the named assessments section, automatic answered-assessment editing without clicking Edit, score 10 plus explanation submission, and explicit pre-solution eligibility without creating an assessment. Existing backend data contracts, migrations and permissions are unchanged.

The corrected UI was deployed locally to both NextLife and the independent Voice UI. Current container-image identity and presence of the corrected form bundle were verified; canonical module routing check passed. No database migration was required.
