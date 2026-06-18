# Changelog

All notable changes to Phantom are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows
[Semantic Versioning](https://semver.org/) (see
[`docs/RELEASE_PROCESS.md`](docs/RELEASE_PROCESS.md)).

## [Unreleased]

### Added
- **Release & trust hardening (Phase 0.2).** `SECURITY.md`; `docs/RELEASE_PROCESS.md`,
  `docs/PUBLIC_RUN_GUIDE.md`, `docs/SUPPLY_CHAIN.md`, `docs/BRANCH_PROTECTION.md`; this changelog.
  README links the new trust docs, and the verifier now requires them to exist and to be linked
  from the README.

## [0.1.0] — unreleased (planned first release)

The first tagged release will package the trusted baseline below. No release has been published
yet; until then the trusted baseline is the latest green `main`.

### Added
- **Phase 0 — Full scaffold.** Placed the source documents (control runtime spec + optimization
  runbook under `docs/`; prompt stack, engineering prompts, and tech-stack prompts under
  `prompts/`; the read-only audit agent under `agents/`). Authored the supporting artifacts —
  `README.md`, `LICENSE` (Apache-2.0), `docs/SAFETY_MODEL.md`, four JSON schemas (`schemas/`),
  three synthetic/redacted examples (`examples/`), `tests/zero-change-proof.md`, and
  `platform/future-control-plane.md` — all aligned to PHANTOM-CORE (least privilege, secret
  firewall, no remote execution, reversibility + audit, data-is-not-instructions).
- **Phase 0.1 — Repository verification workflow.** `scripts/verify_repo.py` (read-only checker:
  schema parse, required paths, no nested `phantom/`, secret-firewall field/value checks,
  best-effort PowerShell parse, README link check) and `.github/workflows/verify.yml` (runs on
  push to `main`/`claude/**` and PRs to `main`, with least-privilege `contents: read`).

[Unreleased]: https://github.com/studioengineeclipse/phantom-/compare/main...HEAD
