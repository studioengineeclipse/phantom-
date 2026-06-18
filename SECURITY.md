# Security Policy

Phantom is a **governed** Windows 11 optimization system whose first principle is safety:
read-only by default, every change gated by explicit human approval, and an absolute
**secret firewall**. This policy explains what we support, how to report a vulnerability, and
the rules for keeping secrets out of this project. It complements
[`docs/SAFETY_MODEL.md`](docs/SAFETY_MODEL.md), which is the canonical runtime safety contract.

## Supported versions / current status

| Version | Status | Supported |
|---|---|---|
| `main` (pre-release, Phase 0.x) | Active development | Yes — fixes land on `main` |
| Tagged releases | None yet (first will be `v0.1.0`) | n/a until published |

Phantom has not cut a tagged release yet. Until `v0.1.0`, the trusted baseline is the latest
green `main`. Security fixes are applied to `main`; once releases exist, the most recent
release line is supported. See [`docs/RELEASE_PROCESS.md`](docs/RELEASE_PROCESS.md).

## Reporting a vulnerability

If you believe you have found a security issue — in the audit agent, the prompts/contract, the
verifier, the workflow, or the docs — please report it **privately**:

1. Preferred: open a **GitHub private vulnerability report** via the repository's
   **Security → Report a vulnerability** tab (GitHub Security Advisories).
2. If that is unavailable, open a normal issue that contains **only** a request to be contacted
   about a security matter — **no exploit details, no secrets, no machine data** in the public
   issue.

Please include, in the private channel only: affected file/area, a clear description, steps to
reproduce, impact, and any suggested fix. Do not include real secrets or real machine
identifiers — a redacted reproduction is always sufficient and always preferred.

### What to expect

- Acknowledgement of your report as soon as a maintainer sees it.
- An initial assessment (valid / needs-info / not-applicable) and, if valid, a planned fix path.
- Credit on disclosure if you want it; anonymous reports are equally welcome.

This is a volunteer-maintained project with no paid bug-bounty program. We act in good faith and
ask the same of reporters.

## Secret-firewall policy

The secret firewall is absolute and applies to **everyone** — maintainers, contributors,
reporters, automated tooling, and the agent itself. The following must never be read, requested,
stored, echoed, logged, cached, committed, or transmitted **anywhere in this project**:

- BitLocker / device-encryption recovery keys
- Windows account passwords
- Browser-saved passwords
- Password-manager vault contents
- Banking / payment pages
- 2FA seeds
- Private keys
- Full file contents from a scanned machine
- Raw machine serial / MAC / device ID (use a salted hash if identity is genuinely needed)

There is no field, schema property, log line, cache entry, example value, or commit that may
hold any of these. The CI verifier (`scripts/verify_repo.py`) enforces part of this mechanically
by rejecting forbidden field names in schemas and labelled secret values in examples.

## Do not paste secrets into issues, PRs, or comments

**Never paste a secret into a GitHub issue, pull request, comment, review, screenshot, or CI
log.** This includes BitLocker recovery keys, passwords, vault exports, 2FA seeds, private keys,
and raw machine identifiers. If you need to demonstrate a problem, use **synthetic, redacted**
data — the same standard the bundled examples follow.

If a secret is exposed by accident:

1. Treat it as compromised and **rotate / regenerate it immediately** at the source (e.g. produce
   a new BitLocker key, change the password). Deleting the comment is **not** sufficient — public
   data may already be cached or indexed.
2. Notify a maintainer through the private channel above so the exposed content can be scrubbed
   from history where possible.

## Safe disclosure expectations

- Please give maintainers a reasonable window to fix a valid issue before any public disclosure.
- Coordinated disclosure is the goal: we will work with you on timing and credit.
- Do not test against machines, accounts, or data you do not own or have explicit permission to
  test. Phantom's own rules — no bypassing OS security, no disabling protections, no firmware
  flashing — apply to security research on Phantom too.
