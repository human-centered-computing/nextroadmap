# NextDeveloper → NextCode → GitHub: institutional workspace and release boundary

[English](INSTITUTIONAL-WORKSPACE-RELEASE.md) · [Türkçe](INSTITUTIONAL-WORKSPACE-RELEASE.tr.md)

Status: **proposed pilot contract**, not evidence of deployment, a merged PR, or published attribution. See [ND-P02](PROJECT-DRIVEN-FACTORY.md), [NextCode analysis](../NextCode/ANALYSIS.md), and [NextContribution analysis](../NextContribution/ANALYSIS.md).

| Component | Responsibility |
| --- | --- |
| NextProject | Validates the project and institutional scope. Project content remains inside the institution. |
| NextDeveloper | Opens a local work request for the project and shows analysis, tests, and human decisions. |
| NextCode | Holds the institution's repositories and team branches. Separates uncommitted work, local commits, verified GitHub state, and cached observations. |
| NextApproval | Records authorized human approval of the exact candidate and destination. A changed revision or destination invalidates approval. |
| GitHub | Records the shareable PR and verified merge, then the release tag and optionally the image digest. Private branches and institutional configuration are not mirrored. |
| NextContribution | Distinguishes contributors or teams, authorized public institutional attribution, uploader, and AI assistance. Unverified attribution is only a candidate. |

## Pilot algorithm

1. Open a local workspace using the authorized project ID and institution. Validate the target repository and base commit server-side; do not fall back to another repository or a different destination if validation fails.
2. Develop and test on the local branch. Checking GitHub is read-only. When offline, show the cache and the time of last verification, not a fabricated live status.
3. On a specific sharing request, prepare an exact candidate: repository, base branch, source revision, test evidence and a public-safe contribution summary. Exclude private settings, credentials, and institutional data.
4. Once an authorized human approves that candidate and target, the release operator can use the existing GitHub PR rules. Opening a PR, merging it, and publishing a release are separate verified events.
5. After verification of the merge, record institutional attribution with the PR and merged commit. Reprocessing the same evidence is idempotent. Attribution does not prove deployment or human benefit.
6. A stable release is a separate decision. Installers use the selected immutable image digest when a container is provided.

## NextDeveloper publication screen: existing or new module

NextCode is the institutional source of branches and commits. The **Publish on GitHub** control belongs in NextDeveloper and first shows a preview: destination, candidate commit, test evidence, license, visibility and public attribution. It performs no GitHub write without authorized approval.

- **Existing module:** Use the configured repository and base branch. Push the approved candidate to a publication branch, open a pull request and present its URL. This control does not directly write to `main` or merge the PR automatically. A release tag requires a verified merge and a separate release decision.
- **New module:** First use **Propose new module**. Review its name, owner, license, catalog fit and shareable content. An institution may publish under its own GitHub namespace and submit a link; that does not automatically add the module to the NextLife catalog. For an HCC-owned repository, an authorized human separately approves the repository name, organization and visibility. An authorized identity creates the repository and protects its default branch before the candidate arrives in a separate PR. If the name is already taken, revalidate before targeting any existing repository.
- **Missing permission:** Keep the candidate in NextCode and show which authorized step is missing, without falling back to a personal account, alternate repository, or different visibility.

**Permission observation, 11 December 2026:** HCC members may create public repositories; private repository creation is disabled for members. Owners have separate authority. The connected Antigravity GitHub app has repository `administration:write`; the ChatGPT/Codex connector does not. The calling identity and current GitHub policy must still be checked; no repository creation was tested. This draft grants no automatic creation authority. [GitHub repository-creation policy](https://docs.github.com/en/organizations/managing-organization-settings/restricting-repository-creation-in-your-organization)

## First acceptance checks

- Two synthetic institutions use two projects; neither can see the other institution's Git workspace.
- A local commit is created, but neither GitHub nor NextContribution is written automatically.
- Wrong targets, dirty or changed candidates, missing tests, and invalid approval block publication.
- Processing one synthetic merge proof twice creates one verified contribution.
- An unavailable module stops the affected step visibly without stopping unrelated modules.

The first slice is opening a local project workspace and starting development. Public release and the institutional contribution record require separate end-to-end evidence.
