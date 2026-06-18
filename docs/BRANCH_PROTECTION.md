# Branch Protection (recommended)

These are the recommended GitHub settings to protect `main` so the trusted baseline stays
trusted: every change is reviewed, the `verify` gate must pass, history can't be rewritten, and
automation runs with least privilege. They mirror Phantom's own discipline — nothing lands
unverified, and changes are reversible and attributable.

> These settings are configured in the GitHub repository UI/API by a maintainer; this document is
> the spec, not an automated action. Apply them under **Settings → Branches → Branch protection
> rules** (or a ruleset) for `main`.

## Recommended rule for `main`

| Setting | Recommended | Why |
|---|---|---|
| Require a pull request before merging | **On** | No direct pushes to `main`; every change is reviewable. |
| Require approvals | **On, ≥ 1 review** | A human other than the author signs off (attributable). |
| Dismiss stale approvals on new commits | **On** | Re-review after the diff changes. |
| Require status checks to pass | **On** | Gate on green CI. |
| Required check: **`verify`** | **On** | The repository verifier must pass before merge. |
| Require branches to be up to date before merging | **On** | The check runs against the post-merge state. |
| Require conversation resolution before merging | **On** | No unresolved review threads slip through. |
| Require linear history | Optional | Keeps `main` history simple if you prefer squash/rebase. |
| Require signed commits | Recommended | Provenance for what lands on `main` (see SUPPLY_CHAIN.md). |
| Block force pushes | **On** | History on `main` cannot be rewritten. |
| Restrict deletions | **On** | `main` cannot be deleted. |
| Include administrators | **On** | The rules apply to maintainers too. |

## Require PRs

Disallow direct pushes to `main`. All changes — including documentation — arrive through a pull
request from a feature branch (e.g. `claude/<topic>`), exactly as Phase 0/0.1/0.2 did.

## Require the `verify` check

Mark the `verify` job from [`../.github/workflows/verify.yml`](../.github/workflows/verify.yml)
as a **required status check**. Because it runs on `pull_request` to `main`, it executes on every
PR; requiring it means a red verifier blocks merge. The check is read-only and fast.

## Require review before merge

Require at least one approving review, and dismiss stale approvals when new commits are pushed, so
approval always reflects the final diff. Enable "require conversation resolution" so open review
threads must be addressed first.

## Prevent force pushes

Block force pushes and branch deletion on `main`. The history that release provenance and audit
depend on must be append-only and tamper-evident.

## Keep Actions permissions least-privileged

- In **Settings → Actions → General**, set the default workflow token permissions to
  **read-only**, and grant any extra scope per-workflow only when needed.
- The `verify` workflow already declares `permissions: contents: read` — keep it that way; it
  only needs to read the repo.
- Prefer pinning third-party actions and enabling Dependabot/dependency review and secret
  scanning + push protection (see [`SUPPLY_CHAIN.md`](SUPPLY_CHAIN.md)).
- Do not store long-lived cloud credentials in the repo; if cloud is ever added, use OIDC with
  least-privilege roles.
