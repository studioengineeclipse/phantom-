# Phantom Control Runtime v0.1

> The operating method that turns the Phantom manual runbook into a governed AI-assisted workflow. Not a debloat script. Not autonomy. A **proof-gated optimization cycle**: inspect → classify → plan → approve → execute → verify → log → rollback → preserve.

This document is the bridge. The runbook (`phantom_windows11_optimization_runbook.md`) is the source knowledge. The "agentic" essay defines the 8 modules. This runtime makes those modules executable against that knowledge, inside the runbook's hard safety boundaries.

---

## 0. What this is / is not

**Is:** a contract + schema + template set that lets a human and an AI run the runbook as a staged, reversible, logged upgrade — the same way every time, for any Windows 11 machine.

**Is not:** an autonomous agent. Nothing destructive runs without a written plan, a risk record, a rollback path, and explicit human approval. The agent's default power is **read-only**.

---

## 1. Control workspace layout

Everything lives in one folder. The agent gets access to **this folder only** — never full `C:\`.

```
C:\Users\<NAME>\-Control\
├─ CONTROL_CONTRACT.md        # the allow/deny gate (Section 2, copied in)
├─ system_AUDIT.md            # Phase 1 output  (Audit Agent)
├─ battery-report.html        # Phase 1 output  (powercfg)
├─ optimization_PLAN.md       # Phase 2 output  (Classifier + Risk Engine)
├─ action_LOG.md              # Phase 3 running log (Logger)
├─ rollback_GUIDE.md          # Phase 3 reverse path (Logger)
├─ before_after_REPORT.md     # Phase 3 proof (Verifier)
├─ evolution_LOG.md           # cross-machine learnings (Evolution Layer)
├─ snapshots\                 # Autoruns exports, restore-point names, etc.
└─ agents\
   └─ phantom_audit_agent.ps1 # the read-only Phase 1 runner
```

**Folder policy (from runbook §0):** no full `C:\` access, no BitLocker key, no Windows/browser passwords, no banking pages, no vault folders. Every command is written before it runs. Every change is logged with date, action, risk, rollback, result.

---

## 2. Operating Contract — the Execution Gate

This is the heart of the runtime. It formalizes runbook §0 and §14 into an agent contract. The agent reads this first and refuses anything outside it.

### Default posture
- The agent starts **read-only, non-admin**.
- Admin is requested **per action**, never granted standing.
- One action = one approval. No batching destructive changes behind a single "yes".

### ALLOW (no approval needed — read-only)
| Action | Scope |
|---|---|
| Read system/hardware/app/service/startup inventory | CIM/registry reads, `Get-*` only |
| Generate reports into `-Control` | `system_AUDIT.md`, `battery-report.html` |
| Run `powercfg /batteryreport` | report only, changes nothing |
| Propose plans, classifications, risk records | written to `optimization_PLAN.md` |

### GATE (allowed only with a written record + explicit approval)
| Action | Required before run |
|---|---|
| Disable a startup entry | risk record + rollback + approval |
| Uninstall an app (vendor uninstaller) | risk record + rollback + approval |
| Toggle visual effects / power profile / Storage Sense | risk record + approval |
| Set a service to Manual/Disabled | identify path + dependency check + approval |
| Autoruns disable (never delete) | export snapshot first + approval |
| DISM / SFC | corruption symptom present + approval + admin |

### DENY (never, regardless of request)
- Full `C:\` access to any tool or agent.
- Standing admin PowerShell from the start.
- BitLocker recovery key, Windows password, browser saved passwords, banking pages.
- Registry cleaners, driver boosters, "ultimate debloat" scripts, unknown GitHub scripts.
- BIOS/firmware flashing by the agent; unofficial/model-mismatched firmware.
- Deleting services, drivers, or system folders by identity-unknown commands.
- Disabling Windows Security entirely; stacking multiple AV web shields.

> **Gate rule:** if an action is not in ALLOW, it is GATE or DENY. The agent never escalates a GATE action to autonomous, and never reclassifies a DENY action as safe because of context.

---

## 3. The governed cycle (CPK loop → Phantom phases)

Maps the CPK FINAL main loop onto the runbook's Phase Execution Model so this stacks with your existing framework.

| CPK step | Phantom phase | Module(s) | Output |
|---|---|---|---|
| CAPTURE | Phase 1 — Diagnostics only | Audit | `system_AUDIT.md` |
| COMPRESS | Phase 1 → 2 | Classifier | item list w/ tags |
| SCORE / ROUTE | Phase 2 — Decision table | Risk Engine | `optimization_PLAN.md` |
| ROLE-SPLIT | Phase 2 | Command Builder | exact step per item |
| EXECUTE | Phase 3 — Reversible optimization | Execution Gate | approved changes |
| RETAKE | Phase 3/4 | Verifier | `before_after_REPORT.md` |
| AUDIT | Phase 3 | Logger | `action_LOG.md`, `rollback_GUIDE.md` |
| PRESERVE | post-mission | Evolution Layer | `evolution_LOG.md` |

Phase 4 (Autoruns / clean boot / DISM-SFC) runs **only if** idle CPU/RAM/disk/fan stays bad after Phase 3.

---

## 4. Module contracts

| Module | Role (CPK) | Reads | Produces | May do | Gate condition |
|---|---|---|---|---|---|
| **1 Audit** | Auditor | hardware, OS, apps, services, startup, battery, reliability | `system_AUDIT.md` | read-only queries only | none (read-only) |
| **2 Classifier** | Architect | the audit | tagged item list | assign Keep/Disable/Remove/Investigate/Never-Touch | none (proposal only) |
| **3 Risk Engine** | Auditor | classified items | risk record per item | score risk, gain, rollback | none (proposal only) |
| **4 Command Builder** | Surgeon | approved plan | exact PowerShell/UI step | write the command, **not run it** | none (writes only) |
| **5 Execution Gate** | Builder | approved step | the actual change | run **one** approved action | written record + human "yes" |
| **6 Verifier** | Auditor | before/after metrics | `before_after_REPORT.md` | measure idle CPU/RAM/disk/temps/boot | none (measurement) |
| **7 Logger** | Archivist | every executed action | `action_LOG.md`, `rollback_GUIDE.md` | append-only log | none |
| **8 Evolution** | Archivist | outcomes across runs | `evolution_LOG.md` | record honest learnings | none |

---

## 5. Classification schema

Every app / service / startup item / scheduled task gets exactly one tag.

| Tag | Meaning | Default treatment |
|---|---|---|
| **Keep** | Real hardware/security function | leave untouched |
| **Disable** | Useful app, not needed at boot/background | disable startup/background, keep installed |
| **Remove** | Trialware/promo/no system value | vendor uninstaller (GATE) |
| **Investigate** | Unknown publisher/path, or managed-device dependency | identify before any action |
| **Never Touch** | Core OS / driver / security platform | DENY edits unless troubleshooting |

**Decision rule:** when uncertain → **Investigate**, never Remove. Anything matching Intel/AMD/Qualcomm/Realtek/NVIDIA, or HP hotkey/system-event/audio/battery, defaults to **Keep** until proven otherwise (runbook §5.4, §6.2).

Seed data already exists: the runbook's §4 Bloatware Matrix is the starting Classifier table. Phase 2 just filters it against the actual installed-app list from `system_AUDIT.md`.

---

## 6. Risk record format

The Risk Engine emits one record per gated action. This is what a human approves.

```
ITEM:            <app/service/startup name>
TAG:             Keep | Disable | Remove | Investigate | Never Touch
ACTION:          <e.g. disable startup entry>
RISK:            low | medium | high
REASON:          <why this helps>
EXPECTED GAIN:   <boot / idle CPU / idle RAM / disk / temp / battery>
ROLLBACK:        <exact reverse step>
APPROVAL:        REQUIRED  → [ ] approved by ______  on ______
ADMIN NEEDED:    no | yes
```

Example:
```
ITEM:            Microsoft Teams (personal)
TAG:             Disable
ACTION:          Disable startup entry (Task Manager → Startup apps)
RISK:            low
REASON:          Common boot-time drag; not needed at login
EXPECTED GAIN:   Lower boot load + idle RAM
ROLLBACK:        Re-enable in Task Manager → Startup apps
APPROVAL:        REQUIRED  → [ ] approved by ____  on ____
ADMIN NEEDED:    no
```

---

## 7. Deliverable templates

### `optimization_PLAN.md`
```markdown
# Optimization Plan — <machine> — <date>
## Keep
- <items, one line each>
## Disable (startup/background)
- <item> — rollback: <step>
## Remove (uninstall, GATE)
- <item> — risk: <lvl> — rollback: <step>
## Investigate
- <item> — what to confirm: <path/signature/work-policy>
## Never Touch
- <items>
## Ordered execution queue
1. <lowest-risk reversible first>
```

### `action_LOG.md`
```markdown
## YYYY-MM-DD HH:MM
- Action:
- Risk:
- Approved by:
- Rollback:
- Result after restart:
- Idle CPU/RAM/Disk after 5 min:
- Notes:
```

### `rollback_GUIDE.md`
```markdown
# Rollback Guide — <machine>
| Change made | Reverse step | Notes |
|---|---|---|
| <action> | <exact reverse> | |
- Global fallback: System Restore point "Before Phantom Optimization - <date>" (rstrui.exe)
```

### `before_after_REPORT.md`
```markdown
# Before / After — <machine> — <date>
| Metric | Before | After | Target (runbook §10.1) |
|---|---:|---:|---|
| Boot to idle | | | |
| Idle CPU | | | 1–5% |
| Idle RAM | | | <45–55% |
| Idle disk active | | | 0–2% |
| SSD free | | | 20%+ |
| CPU temp idle | | | 35–60°C |
| Startup count | | | minimal |
| Reliability red-X (7d) | | | few/none |
```

### `evolution_LOG.md`
```markdown
# Evolution Log (cross-machine learnings — honest only)
## YYYY-MM-DD — <machine model>
- Observation: <e.g. "Removing HP Wolf Security broke nothing on this personal device">
- Caveat: <e.g. "On managed/business laptops this may be required — keep Investigate">
- Reusable rule? <yes/no + what it changes in the Classifier defaults>
```

---

## 8. How to run Phase 1 right now

1. Open **PowerShell as a normal user** (not admin).
2. Run `agents\phantom_audit_agent.ps1`.
3. It writes `system_AUDIT.md` and `battery-report.html` into `-Control`. **It changes nothing.**
4. Capture Task Manager → Startup apps impact ratings and a 5-minute idle Performance reading to pair with the report (the script notes where these are needed).
5. Move to Phase 2: filter the runbook §4 matrix against the installed-app list → produce `optimization_PLAN.md`.

---

## 9. Public-facing framing

Phantom turns Windows optimization into a safe AI-assisted systems-engineering workflow. No blind debloat scripts. No security bypass. No firmware gambling. It builds a controlled performance profile through diagnostics, approved reversible actions, rollback paths, and measurable before/after proof — then preserves what worked as reusable machine intelligence the team can re-run.
