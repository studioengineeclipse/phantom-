# Supply-Chain & Provenance

Phantom's core advice includes: *never run random scripts from the internet, no "ultimate
debloat" one-liners, no driver boosters, no registry cleaners, no unofficial firmware.* A tool
that gives that advice has to hold itself to the same standard. This document explains Phantom's
supply-chain stance and how you can verify a Phantom release before trusting it.

## Why Phantom avoids random scripts and "optimizer" tools

- **Random internet scripts** run with your privileges and are usually unreadable, unsigned, and
  unaccountable. Phantom's answer is the opposite: a short, human-readable, read-only audit script
  you are expected to review (see [`PUBLIC_RUN_GUIDE.md`](PUBLIC_RUN_GUIDE.md)).
- **Driver boosters / "all-in-one driver packs"** install mismatched or repackaged drivers from
  uncontrolled sources, a classic stability and malware vector. Phantom routes you to official
  Microsoft/OEM/vendor channels instead.
- **Registry cleaners** make broad, opaque edits with little real benefit and real breakage risk.
  Phantom does not touch the registry to "clean" it.
- **"Ultimate debloat" scripts** disable/delete services and apps by name without identifying
  what they are — exactly the identity-unknown deletion Phantom's DENY list forbids.

In short: Phantom is auditable by design, and it refuses the tooling categories that are not.

## Dependency stance

- **Runtime dependencies: none.** The Phase 1 audit agent is plain Windows PowerShell 5.1+
  (`Get-*` / CIM reads + `powercfg`). It pulls in **no** third-party packages, modules, or
  network downloads to do its job.
- **Repository contents: docs, prompts, schemas, examples, and one PowerShell script.** There is
  no compiled artifact and no package manifest to resolve.
- **CI tooling is minimal and pinned by major action version.** The `verify` workflow uses
  `actions/checkout` and `actions/setup-python` and runs `scripts/verify_repo.py`, which itself
  uses **only the Python standard library** (`json`, `re`, `subprocess`, `pathlib`, etc.) — no
  pip install step.

This "minimal/no runtime dependency" posture is deliberate: the smaller the dependency surface,
the less supply-chain trust a user has to extend to run Phantom.

## Future SBOM / checksum / signature plan

As Phantom grows toward tagged releases (see [`RELEASE_PROCESS.md`](RELEASE_PROCESS.md)), the
provenance bar rises with it. Planned, in rough order:

1. **Checksums.** Every published release artifact ships with a `SHA256SUMS` file.
2. **Signatures.** Release tags and artifacts are signed (e.g. Sigstore/cosign or GPG) so the
   PowerShell you run is verifiable — directly echoing "no unknown scripts."
3. **SBOM.** If/when any real dependency is introduced (a platform component, a build step), a
   Software Bill of Materials is generated and published with the release.
4. **Pinned, reviewed CI.** GitHub Actions pinned by commit SHA, dependency review / secret
   scanning enabled, least-privileged `GITHUB_TOKEN`.

Until those land, treat the latest green `main` as the trusted baseline and verify it as below.

## Release provenance expectations

- Releases are cut only from a reviewed PR that merged to `main` with a green `verify` check.
- A human approves publication; the approver and date are recorded
  (see [`RELEASE_PROCESS.md`](RELEASE_PROCESS.md)).
- A given version is published exactly once; problems are handled by yanking + a new version,
  never by overwriting a tag.

## How to verify a release before running it

1. **Get it from the canonical source** — this repository's Releases page or `main`, not a
   third-party mirror, forum, or chat paste.
2. **Check provenance** — once checksums/signatures exist, verify them:
   - Compare the artifact's SHA-256 against the published `SHA256SUMS`.
   - Verify the signature against the project's published key/identity.
3. **Read the script** — open
   [`../agents/phantom_audit_agent.ps1`](../agents/phantom_audit_agent.ps1) and confirm it does
   only what this repo documents (read-only `Get-*`/CIM + a battery report). It is short by design.
4. **Run it read-only and non-admin**, scoped to the `-Control` folder, per
   [`PUBLIC_RUN_GUIDE.md`](PUBLIC_RUN_GUIDE.md).
5. **When in doubt, don't run it.** That is the same rule Phantom applies to everything else.
