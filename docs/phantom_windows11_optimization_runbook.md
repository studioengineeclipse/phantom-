# Phantom Windows 11 Agentic Performance Build

**Mission:** optimize a Windows 11 laptop/PC like a real production machine: safer recovery, cleaner drivers, less idle drag, faster boot, better thermals, better battery health, tighter browser/workflow stack, and sharper micro-latency responsiveness.

**Operating rule:** start with diagnostics only. Do not remove, disable, uninstall, edit registry, modify services, change startup entries, run admin commands, or touch BIOS/firmware until the action has a reason, risk level, rollback path, and explicit approval.

**Hard boundaries:** no cracked tools, no activation bypass, no random debloat one-click scripts, no registry cleaners, no “driver booster” apps, no unofficial BIOS flashers, no disabling Windows Security entirely, no deleting unknown HP/system services, no full C:\ drive MCP/file access, no saved passwords or recovery keys shared with an agent.

---

## 0. Control Folder Setup

Create a controlled workspace first. This keeps logs, reports, and command plans in one place instead of scattering files across the machine.

Open **PowerShell** as a normal user, not admin:

```powershell
$Control = Join-Path $env:USERPROFILE '-Control'
New-Item -ItemType Directory -Path $Control -Force
Set-Location $Control
```

Folder policy:

- Give any AI/MCP/file tool access only to `C:\Users\YOURNAME\-Control`.
- Do **not** give full `C:\` access.
- Do **not** provide BitLocker recovery keys, Windows passwords, banking pages, browser saved passwords, or personal vault folders.
- Every command plan gets written before execution.
- Every change gets logged with date, action, risk, rollback, and result.

---

# 1. Recovery & Safety Lock

## 1.1 Restore point

Create this before optimization:

1. Start → search **Create a restore point**.
2. Select the system drive, usually `C:`.
3. If protection is off, enable it with a sane max usage limit.
4. Click **Create**.
5. Name it: `Before Phantom Optimization - YYYY-MM-DD`.

Rollback: search **rstrui.exe** or use Control Panel → Recovery → Open System Restore.

Risk level: **low**. Reason: gives a rollback point for driver/app/startup changes. It does not replace a real file backup.

## 1.2 BitLocker / Device Encryption lock

Before firmware, BIOS, Secure Boot, TPM, or major driver work:

1. Settings → Privacy & security → Device encryption / BitLocker.
2. Confirm whether encryption is on.
3. Back up the recovery key to your Microsoft account, USB, or printed/offline storage.
4. Do **not** paste the recovery key into chat, AI tools, screenshots, or shared notes.

For BIOS/firmware work only, if official HP/Microsoft instructions require it, use a **temporary BitLocker suspend**, not decryption. Do this only after the key is backed up and only for the update window.

Risk level: **medium** if ignored. Reason: firmware/Secure Boot/TPM changes can trigger BitLocker recovery.

## 1.3 Backup checklist

Minimum backup before changes:

- Desktop, Documents, Downloads, Pictures, Videos.
- Browser bookmarks/exported favorites.
- Project folders and code repositories.
- App installers/license info that you actually own.
- Wi-Fi passwords only if needed and stored securely.
- A Windows recovery USB if the laptop is mission-critical.

Do not store the BitLocker recovery key on the same laptop only.

## 1.4 BIOS / firmware safety rules

BIOS updates can matter for stability, security, battery behavior, and hardware compatibility, but they are not a casual speed tweak.

Only update BIOS/firmware when:

- It comes from Windows Update, HP Support Assistant, or the exact official support page for your model/serial.
- The release notes matter: security fix, stability fix, battery/thermal fix, device compatibility fix, or current issue fix.
- Battery is charged and AC power is connected.
- BitLocker recovery key is saved.
- Apps are closed.
- You will not force shutdown during the update.

Never update BIOS from random driver sites, third-party booster apps, ZIPs from forums, or model-mismatched pages.

---

# 2. Hardware & System Audit

Collect evidence before touching the machine. The goal is to find what is actually stealing responsiveness.

## 2.1 Screenshots / values to collect

### Settings → System → About

Capture:

- Device name.
- Processor.
- Installed RAM.
- Device ID hidden/blurred if sharing publicly.
- System type.
- Windows edition.
- Version.
- OS build.
- Experience pack.

### Task Manager → Performance

Capture:

- CPU tab: CPU model, utilization at idle, base speed, current speed, cores/logical processors, virtualization status, uptime.
- Memory tab: total RAM, speed, slots used, cached, committed, available.
- Disk tab: SSD/HDD type, active time, read/write speed during idle.
- Wi-Fi tab if network lag matters.
- GPU tab if gaming/rendering/AI/video work matters.

### Task Manager → Startup apps

Capture:

- Name.
- Publisher.
- Status.
- Startup impact.
- Suspicious unknown entries.

### Settings → Apps → Installed apps

Capture top section and search for:

- HP.
- McAfee/Norton/antivirus.
- Xbox.
- Teams.
- Adobe.
- VPNs.
- WildTangent/games.
- printer utilities.
- launchers.
- OEM utilities.

### Storage

Settings → System → Storage:

- Total drive size.
- Free space.
- Temporary files.
- Apps & features size.
- Downloads size.
- Recycle Bin size.
- Storage Sense status.

### Windows Update history

Settings → Windows Update → Update history:

- Latest cumulative update.
- Driver updates.
- Firmware updates.
- Failed updates.
- Repeated retry loops.

### HP Support Assistant

Capture:

- Product name / serial hidden if sharing publicly.
- Available updates.
- BIOS/firmware update offered or not.
- Battery/thermal recommendations.
- Hardware diagnostics warnings.

### Device Manager warning icons

Open Device Manager and check for:

- Yellow triangle warning devices.
- Unknown devices.
- Disabled devices.
- Duplicate devices after hardware changes.

Do not uninstall devices blindly.

### Battery report

Suggested command, normal PowerShell:

```powershell
powercfg /batteryreport /output "$env:USERPROFILE\-Control\battery-report.html"
```

Review:

- Design capacity.
- Full charge capacity.
- Cycle count if exposed.
- Battery life estimates.
- Recent usage drain.

### Reliability Monitor

Start → search **Reliability Monitor** → View reliability history.

Capture:

- Red X days.
- Windows failures.
- App failures.
- Hardware errors.
- Driver install failures.
- Pattern: same app crashing repeatedly.

---

# 3. Update & Driver Plan

Correct order matters. Do not throw random drivers at the machine.

## 3.1 Order of operations

1. **Recovery lock first**
   - Restore point.
   - Backup.
   - BitLocker key saved.

2. **Windows Update**
   - Settings → Windows Update → Check for updates.
   - Install regular security/cumulative updates first.
   - Restart.
   - Check again until no core updates remain.

3. **Optional Windows driver updates**
   - Settings → Windows Update → Advanced options → Optional updates → Driver updates.
   - Install only official Microsoft/OEM/Intel/AMD/Qualcomm/Realtek/HP items that match the device.
   - Skip optional drivers if the system is stable and the driver is older than what HP/Intel already installed.

4. **HP Support Assistant**
   - Run HP diagnostics/update scan.
   - Prefer chipset, hotkey, touchpad, audio, battery/thermal, firmware utilities.
   - Treat BIOS separately with the firmware safety rules.

5. **Official HP driver page**
   - Use exact model or serial.
   - Compare versions against installed versions.
   - Install only relevant drivers.

6. **Component drivers**
   - Chipset/platform first.
   - Graphics next.
   - Wi-Fi/Bluetooth.
   - Audio.
   - Touchpad/hotkey/system event utility.
   - Card reader/fingerprint/camera if used.

7. **BIOS/firmware last**
   - Only if needed, official, and safe.
   - Plugged in.
   - BitLocker key saved.
   - No forced shutdown.

## 3.2 Driver rules

Keep:

- Intel/AMD/Qualcomm chipset/platform drivers.
- GPU control software if it manages real hardware features.
- Realtek/Intel audio components needed for sound stack.
- HP System Event Utility / Hotkey Support.
- Touchpad driver/control utility.
- HP Support Assistant until driver work is finished.

Avoid:

- Driver Booster / Driver Easy / random driver sites.
- “All-in-one debloat + driver pack” scripts.
- Model-mismatched BIOS.
- Deleting OEM driver folders before the system is stable.

---

# 4. Bloatware Removal Matrix

Use this as a first-pass matrix. Final decisions should be based on the actual installed app list.

| App / service name | Action | Reason | Risk | Rollback |
|---|---:|---|---:|---|
| Windows Security | Keep | Built-in protection with low overhead compared with stacked AV | High if removed/disabled | Re-enable in Windows Security; repair Windows if damaged |
| McAfee trial | Uninstall | Trial AV often adds background scanning, popups, web extensions | Low/Medium | Reinstall from vendor if you truly paid for it |
| Norton trial | Uninstall | Same issue: duplicate AV drag and upsell services | Low/Medium | Reinstall from vendor if licensed |
| ExpressVPN trial | Uninstall if unused | Background service and network hooks | Low | Reinstall app; reset network if needed |
| Booking / promo apps | Uninstall | No system value | Low | Microsoft Store/vendor reinstall |
| WildTangent/game trials | Uninstall | Startup/tasks/promos; no system value | Low | Reinstall if wanted |
| Dropbox promo | Uninstall if unused | Sync clients add startup and network/background load | Low | Reinstall Dropbox |
| OneDrive | Keep only if used; disable startup if not | Useful sync, but can consume startup/network/disk | Medium if files are cloud-only | Re-enable startup; reinstall OneDrive; check cloud files |
| Microsoft Teams personal | Uninstall or disable startup if unused | Common startup drag | Low | Store reinstall |
| Phone Link | Disable background or uninstall if unused | Background service/notifications | Low | Store reinstall |
| Xbox app / Game Bar | Depends | Keep for Game Pass/captures/controller; remove if never gaming | Low/Medium | Store reinstall; re-enable Game Bar |
| Spotify | Disable startup | Not needed at boot | Low | Re-enable in app settings or Task Manager |
| Discord | Disable startup | Not needed at boot | Low | Re-enable in app settings or Task Manager |
| Steam/Epic launchers | Disable startup | Launch when gaming only | Low | Re-enable startup in launcher |
| Adobe Creative Cloud | Depends | Required for Adobe workflow; heavy if unused | Medium | Reinstall from Adobe; keep if active paid workflow |
| Adobe updaters | Disable startup, not service deletion | Updates are useful, startup auto-run is not always needed | Medium | Re-enable in Adobe CC |
| Clipchamp | Uninstall if unused | Store app, no core system need | Low | Store reinstall |
| News / Weather | Uninstall or disable background | Widgets/feed drag if unused | Low | Store reinstall |
| Microsoft Solitaire | Uninstall if unused | No system value | Low | Store reinstall |
| Copilot app | Keep if used; uninstall if not | User preference; not core Windows security | Low | Store reinstall |
| HP Support Assistant | Keep until driver/update phase done; then manual only | Useful for HP updates/diagnostics | Low/Medium | Reinstall from HP |
| HP System Event Utility | Keep | Hotkeys, hardware buttons, OEM events | Medium/High | Reinstall HP driver package |
| HP Hotkey Support | Keep | Function keys/brightness/airplane mode behavior | Medium | Reinstall HP package |
| HP Audio / Bang & Olufsen controls | Keep if audio depends on it | Audio tuning/mic/noise controls | Medium | Reinstall HP/Realtek audio package |
| HP Wolf Security | Investigate | Business endpoint protection; may be required on managed/business laptops | Medium/High | Reinstall/enable if required; check work policy |
| HP Smart | Uninstall if you do not print | Printer utility can run background tasks | Low | Store reinstall |
| Intel Graphics Command Center | Keep | Display controls, updates, troubleshooting | Low | Store reinstall |
| AMD Software / Adrenalin | Keep if AMD GPU/APU | Graphics controls and driver stack | Medium | Reinstall from AMD/HP |
| Qualcomm utilities | Keep if Qualcomm platform | Platform/network/modem support | Medium | Reinstall OEM drivers |
| Realtek audio driver components | Keep | Audio stack | Medium/High | Reinstall OEM audio driver |
| Touchpad utility | Keep | Gestures/palm rejection | Medium | Reinstall OEM touchpad driver |
| Unknown publisher startup item | Investigate | Could be driver helper, malware, or junk | Unknown | Disable only after identifying path/signature |

Rule: uninstall apps; do **not** delete services, drivers, or folders manually unless the vendor uninstaller fails and there is a controlled cleanup plan.

---

# 5. Startup & Background Control

## 5.1 Startup app steps

1. Press `Ctrl + Shift + Esc`.
2. Task Manager → Startup apps.
3. Sort by **Startup impact**.
4. Disable nonessential user apps.
5. Restart.
6. Wait 5 minutes after login.
7. Check idle CPU/RAM/Disk.
8. Log what changed.

## 5.2 Keep at startup

- Windows Security notifications.
- Touchpad/hotkey utility if present.
- Required audio utility only if sound/mic features break without it.
- OneDrive only if you actively use sync.
- GPU utility only if needed for display profiles or performance modes.
- OEM battery/thermal utility if it controls real hardware behavior.

## 5.3 Disable at startup

- Teams.
- Spotify.
- Discord.
- Steam/Epic/EA/Ubisoft launchers.
- Adobe quick launchers/updaters if not needed every boot.
- Phone Link.
- Widgets/feed helpers.
- Xbox apps unless gaming workflow needs them.
- Printer launchers.
- VPN clients if not used every boot.
- Cloud drives you do not actively use.

## 5.4 Leave alone until identified

- Anything with Intel/AMD/Qualcomm/Realtek/NVIDIA in the name.
- Anything HP hotkey/system/event/touch/audio/battery related.
- Unknown entries with weird names.
- Security software until you know whether Windows Security is fully active.

---

# 6. Services Optimization

This is conservative. Services are not where you “speedrun debloat.” Most fake optimization guides break Windows here.

## 6.1 Safe to set manual / disable only through app settings

Prefer the app’s own setting first. Only use Services if needed and logged.

- Third-party game launcher services when not gaming.
- Third-party updater services for apps you rarely use.
- Printer vendor services if you never print.
- VPN services if you removed the VPN.
- Cloud sync services if the sync app is disabled/uninstalled.
- Adobe background services if Adobe is not part of daily workflow.

Risk: **low to medium**. Rollback: set back to Automatic/Manual or reinstall app.

## 6.2 Leave alone

- Windows Update.
- Windows Security / Defender services.
- Windows Audio.
- WLAN AutoConfig.
- Bluetooth Support Service if you use Bluetooth.
- DHCP Client.
- DNS Client.
- Plug and Play.
- Power.
- User Profile Service.
- Windows Event Log.
- Task Scheduler.
- Storage Service.
- Device Association Service.
- Windows Management Instrumentation.
- Microsoft Store Install Service unless troubleshooting.

## 6.3 Depends on use case

- Xbox services: keep for Game Pass/controller/captures; otherwise disable app startup first.
- Print Spooler: keep if you print; disable only if you never print and understand PDF/print workflows.
- Remote Desktop services: keep if you remote in; otherwise leave default.
- Hyper-V / WSL / Virtual Machine Platform: keep if using Linux, Docker, emulators, Android tools, or dev stacks.
- Search indexing: tune scope before disabling service.
- SysMain: usually leave alone on SSD systems unless a specific disk-thrashing diagnosis points to it.

## 6.4 Never touch unless troubleshooting

- RPC.
- DCOM.
- Cryptographic Services.
- BITS.
- Windows Installer.
- TPM Base Services.
- Secure Boot / security platform services.
- Network stack services.
- Core driver services.
- Anything you cannot identify.

---

# 7. Power, Battery & Thermal Profile

## 7.1 Plugged-in performance profile

Settings → System → Power & battery:

- Power mode: **Best performance** when plugged in.
- Screen/sleep: your preference.

Advanced power settings:

- Processor minimum: **5%**, not 100%.
- Processor maximum plugged in: **100%**.
- Wireless adapter plugged in: **Maximum Performance**.
- PCI Express Link State Power Management: off or moderate savings if stability requires.

Reason: maximum boost responsiveness without forcing constant heat at idle.

## 7.2 Battery balanced profile

- Power mode: **Balanced**.
- Processor minimum: 5%.
- Processor maximum: 80–100% depending on heat and battery drain.
- Brightness: reduce manually.
- Keep browser Sleeping Tabs / Memory Saver on.
- Background apps locked down.

## 7.3 Battery saver profile

- Enable Battery Saver around 20–30% or manually when traveling.
- Lower brightness.
- Disable RGB/peripheral utilities if present.
- Use one browser window/profile.
- Avoid updates, scans, and large downloads on battery.

## 7.4 Cooling / thermal stability

- Use hard surface, not bed/blanket.
- Raise rear slightly for airflow.
- Keep vents clear.
- Do not stack updates + virus scan + downloads + gaming at once.
- Install HWiNFO64 and watch CPU Package temp, GPU temp, SSD temp, package power, and thermal throttling flags.

If it throttles constantly:

1. Confirm vents/fans are not blocked.
2. Confirm BIOS/firmware and chipset are current.
3. Test Balanced vs Best Performance.
4. Reduce max processor state on battery or thermally constrained plugged-in use.
5. Consider cooling stand or service cleaning if dust-heavy.

## 7.5 HP battery health settings

For HP systems that support it, check BIOS/HP utilities for:

- Battery Health Manager.
- Adaptive Battery Optimizer.
- Battery Care Function.
- HP Power Manager.

Best daily plugged-in setting:

- **Maximize My Battery Health** or **Let HP Manage My Battery Charging**.

Best travel setting:

- **Maximize My Battery Duration** before a trip, then switch back for desk use.

Do not obsess over staying at 100% all day if HP provides an 80%/health mode.

---

# 8. Micro-T Responsiveness Pass

This is the feel layer: click speed, app launch speed, low input delay, cleaner animations, browser snap, file search speed, and low idle usage.

## 8.1 Visual effects

Settings → Accessibility → Visual effects:

- Transparency effects: **Off**.
- Animation effects: **Off**.

Then:

1. Start → search **Adjust the appearance and performance of Windows**.
2. Choose **Adjust for best performance**.
3. Re-enable only:
   - Smooth edges of screen fonts.
   - Show thumbnails instead of icons.

Risk: **low**. Rollback: choose “Let Windows choose” or manually re-enable effects.

## 8.2 Browser memory settings

Edge/Chrome:

- Enable Sleeping Tabs / Memory Saver.
- Enable Efficiency Mode if it does not hurt active work.
- Keep hardware acceleration enabled unless it causes flicker/crashes.
- Remove coupon/shopping/theme/download-helper/PDF extensions.
- Keep one main profile.
- Close tab hoards or use tab groups/sleeping tabs.

## 8.3 Search indexing strategy

Do not nuke indexing first. Tune it:

- Index user folders you actually search.
- Exclude giant build folders, `node_modules`, game folders, VM folders, cache folders, and old downloads dumps.
- Install Everything for instant filename search.
- Let Windows Search handle Start menu/app/system search.

## 8.4 Notifications

Settings → System → Notifications:

Disable noisy sources:

- News.
- Weather.
- Store promos.
- Game launchers.
- Shopping/coupon apps.
- Unused social apps.
- Printer promos.

Keep:

- Windows Security.
- Calendar/reminders you use.
- Work-critical apps.

## 8.5 Widgets

If unused:

- Right-click taskbar → Taskbar settings → Widgets: Off.
- Also remove News/Weather background permissions if present.

## 8.6 Background permissions

Settings → Apps → Installed apps → app → Advanced options → Background app permissions:

Set to **Never** for unused:

- Teams.
- Spotify.
- Xbox.
- Phone Link.
- Weather.
- News.
- Clipchamp.
- TikTok/CapCut helpers if installed and unused.
- Launchers.

## 8.7 File Explorer settings

- Open File Explorer to **This PC** or **Home**, whichever is faster on your system.
- Clear Quick Access clutter.
- Keep Downloads clean.
- Sort Downloads by Date modified and purge old installers.
- Avoid huge Desktop icon dumps.
- Keep at least 20% SSD free.

## 8.8 Toolkit

Install clean tools only from official sources:

- Everything: instant filename search.
- 7-Zip: archive tool.
- Notepad++: text/code notes.
- SumatraPDF: fast PDF reader.
- VLC or MPV: media playback.
- HWiNFO64: sensors/thermal monitoring.
- CrystalDiskInfo: SSD/HDD health.
- Autoruns: advanced startup review; disable, don’t delete.
- Revo Uninstaller: careful app uninstall cleanup.
- Microsoft PowerToys: workflow tools.
- ShareX: screenshots.
- BleachBit: optional; conservative only.

---

# 9. Browser & Daily Workflow Stack

## 9.1 Browser recommendation

Use Edge or Chrome. The browser should not become the laptop.

Clean baseline:

- One primary profile.
- One work/project profile only if needed.
- Sleeping tabs on.
- Memory Saver on.
- Hardware acceleration on unless unstable.
- Downloads always go to Downloads, then clean weekly.
- PDFs open in SumatraPDF if speed matters.
- Video files open in VLC/MPV.
- Archives open in 7-Zip.

## 9.2 Extensions to keep

- uBlock Origin Lite / uBlock Origin where supported and allowed.
- Dark Reader only if needed.
- Password manager extension if you actually use it.
- One screenshot or clipping extension only if ShareX/PowerToys does not cover it.

## 9.3 Extensions to avoid

- Coupon extensions.
- Shopping extensions.
- Random PDF converters.
- Unknown download helpers.
- Theme packs.
- “Free VPN” extensions.
- Crypto/trading extensions you do not need.
- Extensions with broad site access and unclear publisher.

## 9.4 Privacy and speed balance

- Use built-in tracking prevention / safe browsing.
- Keep Windows Security active.
- Avoid stacking multiple web shields from multiple AV apps.
- Remove browser notifications from sites you do not trust.
- Disable site permissions you do not need: camera, mic, location.

---

# 10. Monitoring Dashboard

Check after restart, then wait 5 minutes doing nothing.

## 10.1 Good idle targets

| Metric | Good target | Investigate if |
|---|---:|---:|
| CPU | 1–5% at idle | Sustained above 10% |
| RAM | Under 45–55% depending on installed RAM | 70%+ at idle on 8–16 GB |
| Disk active time | 0–2% at idle | Sustained 20%+ with no task |
| SSD free space | 20%+ free | Under 10–15% free |
| CPU temp | Often 35–60°C idle depending on laptop | 75°C+ idle or constant spikes |
| SSD temp | Usually under 50°C | 60°C+ sustained |
| Fan | Off/low after idle | Constant high fan at idle |
| Startup apps | Minimal | Long list of launchers/updaters |
| Reliability Monitor | Few/no red X events | Repeating driver/app failures |
| Battery wear | Full charge close to design capacity | Large gap, swelling, rapid drain |

## 10.2 What to log

Create `optimization_CHANGELOG.md`:

```markdown
# Optimization Changelog

## YYYY-MM-DD HH:MM
- Action:
- Reason:
- Risk:
- Rollback:
- Result after restart:
- Idle CPU/RAM/Disk after 5 min:
- Notes:
```

---

# 11. Optional Advanced Optimization

Only do these after Phase 1 audit.

## 11.1 Autoruns review

Use Microsoft Sysinternals Autoruns.

Rules:

- Run as normal user first.
- Hide Microsoft entries for review.
- Disable entries before deleting anything.
- Export Autoruns snapshot before changes.
- Only disable entries with known publisher/path and no driver dependency.

Risk: **medium**. Rollback: re-check disabled entry or import previous snapshot.

## 11.2 Scheduled tasks review

Look for third-party tasks:

- Updaters for apps you removed.
- Trialware tasks.
- Launchers.
- Telemetry from removed apps.
- Printer/VPN tasks after uninstall.

Do not delete Microsoft/Windows tasks blindly.

## 11.3 Event Viewer / Reliability Monitor diagnosis

Use Reliability Monitor first. It is clearer.

Pattern to look for:

- Same app crashing daily.
- Driver install failures.
- Windows update failures.
- Hardware error codes.
- Display driver resets.

Event Viewer is for confirming a pattern, not doom-scrolling errors.

## 11.4 Clean boot troubleshooting

Use only when idle CPU/disk/fan stays bad after normal cleanup.

- Hide all Microsoft services.
- Disable third-party services in controlled groups.
- Restart and test.
- Re-enable half at a time to find offender.
- Restore normal boot after diagnosis.

Risk: **medium**. Rollback: System Configuration → normal startup / re-enable services.

## 11.5 Battery report command

Normal PowerShell:

```powershell
powercfg /batteryreport /output "$env:USERPROFILE\-Control\battery-report.html"
```

This writes an HTML report. It does not change battery settings.

## 11.6 System file repair commands

Only after updates and only if there are corruption symptoms, broken Settings app, failed updates, or system instability. Run in **Admin Terminal** only after approval:

```powershell
DISM.exe /Online /Cleanup-image /Restorehealth
sfc /scannow
```

Risk: **low/medium**. Rollback: usually not needed; use restore point if repair causes unexpected issue.

## 11.7 Storage health checks

- CrystalDiskInfo: SMART health, temperature, reallocated sectors, percentage used.
- Windows Settings → Storage → Temporary files.
- Keep 20% SSD free.
- Do not defrag SSD manually; Windows Optimize Drives handles SSD trim.

---

# 12. Final Upgrade Path

## 12.1 RAM

Most important if:

- 8 GB RAM and idle already uses 50–70%.
- Browser tabs + Teams/Discord + coding tools cause stutter.
- Integrated graphics steals shared memory.

Target:

- 16 GB minimum for smooth modern Windows 11.
- 32 GB for dev, VMs, heavy browser, creative apps, local AI tooling.

Check whether RAM is soldered before buying.

## 12.2 SSD

Most important if:

- Drive is under 20% free.
- Old SATA/HDD system.
- SSD health is degraded.
- App launches and updates feel stuck.

Target:

- NVMe SSD if supported.
- 1 TB if project/media/download heavy.
- Keep 20% free.

## 12.3 External monitor / dock

Upgrade if:

- You multitask heavily.
- Laptop ports are limited.
- You need Ethernet, HDMI/DP, USB-A, SD card, or charging through one cable.

Use correct USB-C/Thunderbolt/USB4 compatibility for the model.

## 12.4 Cooling stand

Upgrade if:

- Temps stay high under normal work.
- Fan constantly ramps.
- Laptop sits flat and vents downward.

A simple rear lift often helps more than flashy fan pads.

## 12.5 Wi-Fi / Bluetooth

Upgrade if:

- Card is replaceable.
- Wi-Fi drops, Bluetooth stutters, or latency is bad.
- Router supports newer standards.

Do not buy until you confirm whitelist/compatibility for the exact laptop model.

## 12.6 Charger wattage

Upgrade if:

- Laptop throttles or drains battery while plugged under load.
- USB-C charger is underpowered.
- OEM spec requires higher wattage.

Use official/spec-matching charger. Cheap wrong-wattage chargers cause instability.

## 12.7 Backup drive

Must-have for a production machine:

- External SSD/HDD for image/file backups.
- Separate USB for recovery media.
- Cloud sync only for selected folders, not as the only backup.

---

# 13. Phase Execution Model

## Phase 1 — Diagnostics only

Allowed:

- Read-only PowerShell queries.
- Screenshots.
- Report creation in `-Control`.
- Battery report suggestion.
- Installed app/startup inventory.
- Driver/update history inventory.

Not allowed:

- Uninstalling.
- Disabling startup.
- Service changes.
- Registry edits.
- Admin commands.
- BIOS updates.

Deliverable: `system_AUDIT.md`.

## Phase 2 — Decision table

Create:

- Keep / Disable / Remove / Investigate table.
- Risk + rollback per item.
- Exact command or UI path for each approved change.

## Phase 3 — Reversible optimization

Allowed after approval:

- Disable startup entries.
- Uninstall obvious trialware.
- Turn off animations/transparency.
- Enable Storage Sense.
- Clean temp files.
- Tune browser memory settings.
- Lock background permissions.
- Set power profiles.

Every step logs before/after idle metrics.

## Phase 4 — Advanced diagnosis only if needed

Use only if idle CPU/RAM/Disk/fan remains bad:

- Autoruns snapshot.
- Scheduled tasks review.
- Reliability Monitor pattern analysis.
- Clean boot troubleshooting.
- DISM/SFC if system corruption signs exist.

---

# 14. Non-Negotiable “Do Not Do” List

Do not give an AI agent or helper:

- Full `C:\` access.
- Admin PowerShell from the start.
- BitLocker recovery key.
- Windows password.
- Browser saved passwords.
- Banking pages.
- Cracked driver tools.
- Random debloat scripts.
- BIOS flashing permission.
- Permission to delete services blindly.

Do not run:

- Registry cleaner.
- Driver booster.
- “Ultimate debloat” scripts.
- Unknown GitHub PowerShell scripts.
- Unofficial BIOS/firmware packages.
- Antivirus stackers.
- Commands that delete services/drivers without identification.

---

# 15. Source Notes

Use current official documentation for safety-sensitive parts: Microsoft System Restore/System Protection, BitLocker recovery key backup, Windows Update driver behavior, Windows battery report, DISM/SFC, clean boot, HP Battery Health Manager, HP BIOS update precautions, and MCP controlled local resources/tools.
