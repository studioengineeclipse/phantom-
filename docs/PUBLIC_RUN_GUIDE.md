# Public Run Guide — Phase 1 Audit (read-only)

This is the public-safe guide to running Phantom's **Phase 1 audit** on your own Windows 11
machine. Phase 1 is **read-only**: it inventories the system and writes a report. It changes
nothing — no uninstalls, no service/startup/registry edits, no admin actions, no BIOS, no full
`C:\` access.

If you only do one thing from this guide, do this: **read the script before you run it.** Phantom
tells everyone never to run random scripts from the internet, and that includes Phantom's own
script. It is short and human-readable on purpose.

---

## Before you run

- **Use a normal, non-admin PowerShell window.** Do not "Run as administrator." Phase 1 needs no
  elevation; if something asks for admin to run the audit, stop.
- **Review the script first.** Open
  [`../agents/phantom_audit_agent.ps1`](../agents/phantom_audit_agent.ps1) and read it. It uses
  only `Get-*` / CIM reads plus a `powercfg /batteryreport` (which writes a report and changes
  nothing). Confirm that for yourself before running.
- **Get it from a trusted source.** Use the file from this repository (or a verified release —
  see [`SUPPLY_CHAIN.md`](SUPPLY_CHAIN.md)), not a copy pasted from a forum or chat.

## Steps

1. Create the control workspace and open **PowerShell as a normal user** (not admin):

   ```powershell
   $Control = Join-Path $env:USERPROFILE '-Control'
   New-Item -ItemType Directory -Path $Control -Force
   Set-Location $Control
   ```

   This creates `C:\Users\<YOU>\-Control`, the single folder Phantom works in.

2. From the repository, run the read-only audit agent:

   ```powershell
   .\agents\phantom_audit_agent.ps1
   ```

3. Review the output in `-Control` (see below). Pair it with a 5-minute idle reading from
   Task Manager → Performance and the Startup-impact ratings from Task Manager → Startup apps,
   then move to Phase 2 (the decision table) using
   [`PHANTOM_CONTROL_RUNTIME.md`](PHANTOM_CONTROL_RUNTIME.md).

## Hard rules while running Phantom

- **Never grant full `C:\` access** to an AI assistant, MCP server, or file tool. Scope any tool
  to the `-Control` folder **only**.
- **Never paste secrets** — BitLocker / device-encryption recovery keys, Windows or browser
  passwords, password-manager vaults, banking pages, 2FA seeds, or private keys — into the agent,
  a chat, an issue, a screenshot, or any shared note. Back a recovery key up to your Microsoft
  account / USB / printed copy, offline, outside any agent.
- **Stay non-admin** until a specific, approved action needs elevation — and then only for that
  one action.
- **No standing admin, no debloat scripts, no driver boosters, no registry cleaners, no firmware
  flashing.** See [`SAFETY_MODEL.md`](SAFETY_MODEL.md) for the full DENY list.

## What files Phase 1 produces

All inside `C:\Users\<YOU>\-Control`:

- `system_AUDIT.md` — the read-only inventory: system/OS, memory, storage, startup items,
  installed apps, running services, problem devices, recent updates, reliability records, a
  battery summary, and a single idle snapshot.
- `battery-report.html` — the standard Windows `powercfg` battery report (design vs full-charge
  capacity, cycle count). Generating it changes nothing.

A filled, synthetic example is in
[`../examples/sample_system_AUDIT.md`](../examples/sample_system_AUDIT.md).

## What the audit agent does **not** do

- It does **not** uninstall apps, disable startup entries, or stop/disable services.
- It does **not** edit the registry, change power/visual settings, or run Storage Sense.
- It does **not** require or request admin rights.
- It does **not** touch BIOS/firmware, Secure Boot, or TPM.
- It does **not** read, request, store, or transmit any secret (see the secret firewall in
  [`SAFETY_MODEL.md`](SAFETY_MODEL.md)).
- It does **not** access anything outside what its read-only queries return, and it writes only
  into `-Control`.
- It does **not** send your data anywhere — everything stays local on your machine.

If you ever see the agent (or an assistant using it) attempt anything on this list, stop and
treat it as a problem — that is a contract violation, not an optimization.
