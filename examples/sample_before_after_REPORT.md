# Before / After — HP Pavilion 15-eg0xxx — 2026-06-18

> SAMPLE / SYNTHETIC. Each metric captured after restart, then 5 minutes idle (runbook §10.1).
> Changes applied: disabled Spotify + Teams + OneDrive startup; uninstalled McAfee trial and
> WildTangent Games (all GATE-approved, each logged with rollback in `action_LOG.md`).

| Metric | Before | After | Target (runbook §10.1) |
|---|---:|---:|---|
| Boot to idle | 58 s | 39 s | minimal |
| Idle CPU | 9% | 3% | 1–5% |
| Idle RAM | 67% | 48% | <45–55% |
| Idle disk active | 14% | 2% | 0–2% |
| SSD free | 13% | 22% | 20%+ |
| CPU temp idle | 54°C | 49°C | 35–60°C |
| Startup count | 5 | 2 | minimal |
| Reliability red-X (7d) | 2 | 0 | few/none |

## Notes
- Largest idle-RAM win came from removing the McAfee trial (background scanning + web shield)
  and disabling Teams/Spotify startup. Windows Security remained the sole, active AV.
- SSD free crossed the 20% target after Storage Sense + temp-file cleanup; no Phase 4 advanced
  diagnosis was needed because idle CPU/RAM/disk all landed in range after Phase 3.
- Every change above is reversible via `rollback_GUIDE.md`; global fallback is the restore point
  "Before Phantom Optimization - 2026-06-18".
