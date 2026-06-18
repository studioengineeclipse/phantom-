# Future Control Plane (forward-looking design)

> **Status: design intent, not built.** This document records the shape of an *optional* cloud
> control plane for Phantom and — more importantly — the boundary it must never cross. It exists
> so that if/when team or fleet features are built, they inherit the same contract as the local
> agent. Nothing here ships today; today Phantom is local-first and single-machine.

---

## 1. The one boundary that shapes everything

The optimization work happens **locally** on the user's Windows machine — the `-Control` folder,
the read-only audit, the LLM reasoning, and the human-approval gate all live on the machine. The
optional cloud control plane does **coordination, a redacted-evidence archive, and team/fleet
management only**. It **never executes a change on a remote machine.**

That single rule (PHANTOM-CORE: *no remote execution*) forces the topology below: the agent
initiates outbound only, has no inbound listener, and redaction happens at the machine boundary
before anything leaves.

---

## 2. Topology

```
  ┌─────────────────────── user's Windows machine ───────────────────────┐
  │  -Control/  (audit, plan, logs, evidence)                            │
  │  local agent  ──[redact at boundary]──►  outbound HTTPS only         │
  │  human-approval gate (local)                                         │
  │  NO inbound listener                                                 │
  └───────────────────────────────┬──────────────────────────────────────┘
                                   │  (redacted coordination data only)
                                   ▼
  ┌──────────────────────── optional cloud control plane ────────────────┐
  │  coordination API   redacted-evidence archive   fleet/team mgmt       │
  │  append-only, tamper-evident audit log                                │
  │  NO remote-execution endpoint, job, or queue — anywhere               │
  └───────────────────────────────────────────────────────────────────────┘
```

## 3. What may cross the boundary

| Data | Leaves the machine? | Form |
|---|---|---|
| Audit findings (app/service/startup inventory) | yes | redacted: machine identifiers hashed, no full file contents |
| Plans, risk records, approvals, action logs | yes | redacted; approvals record *intent*, never a remote command |
| Evidence blobs (before/after metrics, snapshots) | yes | encrypted at rest, access-scoped |
| Secrets (keys, passwords, vaults, banking, 2FA seeds, private keys) | **never** | no field exists for these anywhere |
| Raw serial / MAC / device ID | **never** | a salted hash may stand in if identity is needed |

## 4. Roles (least privilege)

- **Operator** — run missions on machines they own; view their own data.
- **Approver** — approve GATE actions; approval binds to their authenticated identity + a
  specific risk-record id (attributable, non-repudiable, non-bulk). MFA required.
- **Auditor** — read-only access to logs/evidence; no approve, no config.
- **Admin** — platform config only; **no** machine execution, **no** secret access.

No role can read a firewalled secret; Admin cannot trigger machine changes; approvals cannot be
delegated to a service account.

## 5. Phased path

1. **MVP — local-first, single machine.** What exists today: the `-Control` folder, the
   read-only audit agent, the local approval gate. No cloud required.
2. **Team — optional control plane.** A thin, bursty coordination API (audit upload, plan/risk
   record/approval records, redacted evidence archive). Monolith first; serverless fits the
   bursty shape. Split into services only at proven seams (evidence archive, fleet management).
3. **Fleet — scale.** Fleet-wide dashboards mirroring the runbook §10.1 idle targets; cross-run
   "evolution" learnings (honest only). Adopt heavier infrastructure (orchestration, write-heavy
   stores) only when real load or team-ownership pressure justifies it — never in anticipation.

## 6. Invariants the split must preserve

Every future component inherits PHANTOM-CORE: least privilege + read-only default; the secret
firewall at every layer; **no remote execution** surviving the split; reversibility + an
append-only, tamper-evident audit log; and ingested machine data treated as untrusted. Reject any
design that adds a remote-exec edge or hides the human-approval gate. See `docs/SAFETY_MODEL.md`.
