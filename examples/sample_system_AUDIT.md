# system_AUDIT.md
_Phantom Control Runtime - Phase 1 (read-only). Generated 2026-06-18 09:14._

> This report changed nothing. It is inventory only.
> All actions stay gated until Phase 2/3 approval (see CONTROL_CONTRACT).

> SAMPLE / SYNTHETIC DATA. Hostname and machine identity are redacted by default
> (data minimization — raw serial/MAC/device-ID are never recorded).

## System & OS

- Device name: REDACTED-HOST
- Manufacturer / model: HP Pavilion Laptop 15-eg0xxx
- Windows: Microsoft Windows 11 Home (build 22631)
- Installed RAM: 8 GB
- Processor: 11th Gen Intel(R) Core(TM) i5-1135G7 @ 2.40GHz
- Logical processors: 8
- BIOS: F.18 (date 2024-11-02)
- Uptime: 3 h 41 m

## Memory modules

- Slot DIMM0: 8 GB @ 3200 MHz (Samsung)
- Slot DIMM1: (empty)

## Storage

- WDC PC SN730 | SSD | 477 GB | health: Healthy

- C: 61.4 GB free of 475.3 GB (13% free)

> Note for Phase 2: C: is below the runbook §10.1 20%-free target. Investigate temp files,
> Downloads dump, and Storage Sense before any other change.

## Startup items

- Microsoft Teams | C:\Users\REDACTED\AppData\Local\Microsoft\Teams\Update.exe --processStart
- Spotify | C:\Users\REDACTED\AppData\Roaming\Spotify\Spotify.exe --autostart
- HP System Event Utility | C:\Program Files\HP\HP System Event Utility\HPSystemEventUtilityHost.exe
- OneDrive | C:\Program Files\Microsoft OneDrive\OneDrive.exe /background
- Realtek HD Audio Manager | C:\Program Files\Realtek\Audio\HDA\RtkNGUI64.exe

_Startup IMPACT ratings are only in Task Manager -> Startup apps. Capture those too._

## Installed applications

- 7-Zip 23.01 - Igor Pavlov
- HP Support Assistant 9.13 - HP Inc.
- HP System Event Utility 1.4 - HP Inc.
- McAfee LiveSafe 16.0 (trial) - McAfee, LLC
- Microsoft Edge 126.0 - Microsoft Corporation
- Microsoft Teams 24155 - Microsoft Corporation
- Realtek Audio Driver 6.0.9 - Realtek Semiconductor Corp.
- Spotify 1.2.40 - Spotify AB
- WildTangent Games 2.8 - WildTangent

## Services - running

- HP System Event Utility (HPSysInfoCap) | start: Auto (3rd-party?)
- McAfee Service Controller (mccsvc) | start: Auto (3rd-party?)
- Realtek Audio Service (RtkAudioService) | start: Auto (3rd-party?)
- Windows Audio (Audiosrv) | start: Auto
- Windows Update (wuauserv) | start: Manual

_Services are NOT a speedrun. Default to Keep / Never-Touch unless identified (runbook S6)._

## Device Manager - problem devices

- No problem devices reported.

## Recent updates (last 15)

- 2026-06-11 | KB5039212 | Security Update
- 2026-05-14 | KB5037771 | Cumulative Update
- 2026-04-09 | KB5036893 | Cumulative Update

## Reliability - recent failures (last 10)

- 2026-06-15 09:02 | Application Error | Spotify.exe
- 2026-06-09 18:41 | Windows Update | Installation Failure (retried, later succeeded)

_For the visual timeline: Start -> Reliability Monitor._

## Battery

- Battery report written: C:\Users\REDACTED\-Control\battery-report.html
  Open it for design vs full-charge capacity and cycle count.
- (sample) Design capacity 41,000 mWh; full-charge 34,600 mWh; ~84% of design; 312 cycles.

## Idle snapshot (single sample)

- CPU load (instant): 9%
- RAM in use: 67%

_One sample only. For a real idle reading, sit idle 5 min and capture Task Manager -> Performance (runbook S10.1 targets)._
