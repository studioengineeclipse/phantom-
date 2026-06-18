# Optimization Plan — HP Pavilion 15-eg0xxx — 2026-06-18

> SAMPLE / SYNTHETIC. Built by filtering the runbook §4 Bloatware Matrix against the installed-app
> list in `sample_system_AUDIT.md`. Every Remove/Disable item carries a risk + exact rollback.
> Device class: **personal** (managed devices keep HP Wolf / policy items as Investigate).

## Keep
- Windows Security — built-in protection; never disabled (Never Touch for the service).
- HP System Event Utility — hotkeys / hardware buttons / OEM events.
- Realtek Audio Driver + Realtek Audio Service — audio stack.
- HP Support Assistant — keep until driver/update phase is done, then set to manual launch.
- 7-Zip, Microsoft Edge — in active use.

## Disable (startup/background)
- Microsoft Teams (personal) — rollback: re-enable in Task Manager → Startup apps.
- Spotify — rollback: re-enable in Spotify settings or Task Manager → Startup apps.
- OneDrive startup (kept installed; sync not used daily) — rollback: re-enable OneDrive startup.

## Remove (uninstall, GATE)
- McAfee LiveSafe (trial) — risk: low/medium — rollback: reinstall from vendor if actually licensed.
- WildTangent Games — risk: low — rollback: reinstall from vendor/Store if wanted.

## Investigate
- Realtek HD Audio Manager startup entry — confirm whether mic/audio features break without the
  tray app before disabling (default Keep until proven; matches runbook §5.4).

## Never Touch
- Windows Audio (Audiosrv), Windows Update (wuauserv), and all core OS / security platform services.

## Ordered execution queue
1. Disable Spotify startup (low risk, reversible) — verify idle RAM after 5 min.
2. Disable Microsoft Teams startup (low risk, reversible) — verify idle RAM after 5 min.
3. Uninstall McAfee LiveSafe trial via vendor uninstaller (GATE) — verify Windows Security is the
   sole active AV afterward.
4. Uninstall WildTangent Games via vendor uninstaller (GATE).
5. Disable OneDrive startup (reversible) — verify idle RAM / network after 5 min.
6. Re-check C: free space against the 20% target; tune temp files / Storage Sense if still low.

---

### Example risk record (queue item 1)

```
ITEM:            Spotify
TAG:             Disable
ACTION:          Disable startup entry (Task Manager → Startup apps)
RISK:            low
REASON:          Not needed at boot; idle drag on an 8 GB machine at 67% idle RAM
EXPECTED GAIN:   Lower boot load + idle RAM
ROLLBACK:        Re-enable in Spotify settings or Task Manager → Startup apps
APPROVAL:        REQUIRED  → [ ] approved by ____  on ____
ADMIN NEEDED:    no
```
