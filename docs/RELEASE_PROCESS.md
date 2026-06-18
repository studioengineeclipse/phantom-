# Release Process

Phantom warns its users never to run random scripts from the internet. A Phantom release must
therefore be at least as trustworthy as the advice it gives: verifiable, provenance-clear, and
human-approved before it is published. This document defines how a release is cut.

> Status: no release has been published yet. The first will be `v0.1.0`. Until then the trusted
> baseline is the latest green `main`.

## Versioning policy

Phantom follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`):

- **MAJOR** — incompatible changes to the safety contract, the schemas, or the agent interface.
- **MINOR** — backward-compatible additions (new docs, new schema fields with defaults, new
  optional checks).
- **PATCH** — backward-compatible fixes (doc corrections, verifier bug fixes).

Pre-`1.0.0`, the project is explicitly pre-stable: `0.x` minor bumps may still adjust surfaces,
but the **safety invariants in [`docs/SAFETY_MODEL.md`](SAFETY_MODEL.md) never regress** — they
only get stricter.

## Tag naming convention

- Release tags are `vMAJOR.MINOR.PATCH`, e.g. `v0.1.0`, `v0.2.0`, `v1.0.0`.
- Pre-releases append a dash suffix: `v0.1.0-rc.1`, `v0.1.0-beta.1`.
- Tags are annotated and, once signing is in place (see
  [`docs/SUPPLY_CHAIN.md`](SUPPLY_CHAIN.md)), **signed**. Tags are never moved or reused.

## Release checklist

Run through this list for every release. Do not skip steps; do not batch them behind a single
approval.

1. **Green `main`.** The `verify` workflow is green on the exact commit being released.
2. **Local verification.** `python3 scripts/verify_repo.py` passes on a clean checkout of that
   commit.
3. **Schemas parse.** All `schemas/*.json` parse (covered by the verifier).
4. **Secret firewall.** Verifier's forbidden-field / forbidden-value checks pass; no secret
   appears anywhere in the tree or history being shipped.
5. **Zero-change proof.** The audit-agent zero-change proof in
   [`../tests/zero-change-proof.md`](../tests/zero-change-proof.md) has been exercised for any
   change touching `agents/phantom_audit_agent.ps1`.
6. **CHANGELOG updated.** Move the relevant `Unreleased` notes under the new version heading with
   a date (see [`../CHANGELOG.md`](../CHANGELOG.md)).
7. **Docs consistent.** README and the trust docs reference the release; version numbers match.
8. **Provenance prepared.** Checksums (and signatures once available) are generated for any
   published artifacts per [`docs/SUPPLY_CHAIN.md`](SUPPLY_CHAIN.md).

## Required checks before release

A release **must not** be published unless, on the exact release commit:

- the `verify` GitHub Actions check concluded **success**, and
- the change reached `main` through a reviewed pull request (see
  [`docs/BRANCH_PROTECTION.md`](BRANCH_PROTECTION.md)).

These are gating, not advisory.

## Manual human approval before publishing

Publishing is a **human-approved, one-action step** — consistent with Phantom's gate model:

- A maintainer reviews the checklist above and explicitly approves the release.
- Tag creation and release publication are performed (or confirmed) by that human; no automation
  publishes a release without that approval.
- The approver and date are recorded in the release notes / CHANGELOG.

## Rollback / yanked release procedure

If a published release is found to be unsafe or broken:

1. **Mark it yanked.** Edit the GitHub Release to prepend `[YANKED — <reason>]` to its title and
   add a notice in the body pointing to the safe version. Do **not** delete the tag (deleting
   history hides what happened); mark it clearly instead.
2. **Announce.** Note the yank in [`../CHANGELOG.md`](../CHANGELOG.md) under the affected version.
3. **Fix forward.** Land the fix on `main` through the normal reviewed-PR + green-`verify` path,
   then cut a new PATCH/MINOR release.
4. **Never silently overwrite.** A given version number is published once; a replacement always
   gets a new version.
5. If the yank is security-related, follow [`../SECURITY.md`](../SECURITY.md) for coordinated
   disclosure and credit.
