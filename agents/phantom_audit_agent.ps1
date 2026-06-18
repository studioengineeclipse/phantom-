#requires -Version 5.1
<#
  Phantom Control Runtime - Phase 1 Audit Agent
  READ-ONLY. Inventories the system and writes system_AUDIT.md into the -Control folder.

  Makes NO changes: no uninstall, no service/startup/registry edits, no admin actions,
  no BIOS, no full C:\ access. Only Get-* reads + a battery report (report only).

  Run in a NORMAL (non-admin) PowerShell window.
#>

$ErrorActionPreference = 'SilentlyContinue'

# --- workspace ---
$Control   = Join-Path $env:USERPROFILE '-Control'
New-Item -ItemType Directory -Path $Control -Force | Out-Null
$AuditPath = Join-Path $Control 'system_AUDIT.md'
$Stamp     = Get-Date -Format 'yyyy-MM-dd HH:mm'

$sb = [System.Text.StringBuilder]::new()
function Add-Line([string]$t = '') { [void]$sb.AppendLine($t) }
function Section([string]$title)   { Add-Line; Add-Line "## $title"; Add-Line }

Add-Line "# system_AUDIT.md"
Add-Line "_Phantom Control Runtime - Phase 1 (read-only). Generated $Stamp._"
Add-Line
Add-Line "> This report changed nothing. It is inventory only."
Add-Line "> All actions stay gated until Phase 2/3 approval (see CONTROL_CONTRACT)."

# --- System & OS ---
Section "System & OS"
try {
    $os   = Get-CimInstance Win32_OperatingSystem
    $cs   = Get-CimInstance Win32_ComputerSystem
    $cpu  = Get-CimInstance Win32_Processor | Select-Object -First 1
    $bios = Get-CimInstance Win32_BIOS
    Add-Line "- Device name: $($cs.Name)"
    Add-Line "- Manufacturer / model: $($cs.Manufacturer) $($cs.Model)"
    Add-Line "- Windows: $($os.Caption) (build $($os.BuildNumber))"
    Add-Line "- Installed RAM: $([math]::Round($cs.TotalPhysicalMemory/1GB,1)) GB"
    Add-Line "- Processor: $($cpu.Name.Trim())"
    Add-Line "- Logical processors: $($cs.NumberOfLogicalProcessors)"
    $biosDate = if ($bios.ReleaseDate) { $bios.ReleaseDate.ToString('yyyy-MM-dd') } else { '?' }
    Add-Line "- BIOS: $($bios.SMBIOSBIOSVersion) (date $biosDate)"
    $up = (Get-Date) - $os.LastBootUpTime
    Add-Line "- Uptime: $([int]$up.TotalHours) h $($up.Minutes) m"
} catch { Add-Line "- (system info unavailable)" }

# --- Memory modules ---
Section "Memory modules"
try {
    Get-CimInstance Win32_PhysicalMemory | ForEach-Object {
        Add-Line ("- Slot {0}: {1} GB @ {2} MHz ({3})" -f `
            $_.DeviceLocator, [math]::Round($_.Capacity/1GB,0), $_.Speed, $_.Manufacturer)
    }
} catch { Add-Line "- (memory info unavailable)" }

# --- Storage ---
Section "Storage"
try {
    Get-PhysicalDisk | ForEach-Object {
        Add-Line ("- {0} | {1} | {2} GB | health: {3}" -f `
            $_.FriendlyName, $_.MediaType, [math]::Round($_.Size/1GB,0), $_.HealthStatus)
    }
    Add-Line
    Get-Volume | Where-Object { $_.DriveLetter } | Sort-Object DriveLetter | ForEach-Object {
        $free = [math]::Round($_.SizeRemaining/1GB,1)
        $size = [math]::Round($_.Size/1GB,1)
        $pct  = if ($_.Size) { [math]::Round(($_.SizeRemaining/$_.Size)*100,0) } else { 0 }
        Add-Line ("- {0}: {1} GB free of {2} GB ({3}% free)" -f $_.DriveLetter, $free, $size, $pct)
    }
} catch { Add-Line "- (storage info unavailable)" }

# --- Startup items ---
Section "Startup items"
try {
    Get-CimInstance Win32_StartupCommand | Sort-Object Name | ForEach-Object {
        Add-Line ("- {0} | {1}" -f $_.Name, $_.Command)
    }
} catch { Add-Line "- (startup info unavailable)" }
Add-Line
Add-Line "_Startup IMPACT ratings are only in Task Manager -> Startup apps. Capture those too._"

# --- Installed applications (registry, read-only) ---
Section "Installed applications"
try {
    $paths = @(
        'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*',
        'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*',
        'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*'
    )
    $apps = foreach ($p in $paths) {
        Get-ItemProperty $p | Where-Object { $_.DisplayName } |
            Select-Object DisplayName, DisplayVersion, Publisher
    }
    $apps | Sort-Object DisplayName -Unique | ForEach-Object {
        Add-Line ("- {0} {1} - {2}" -f $_.DisplayName, $_.DisplayVersion, $_.Publisher)
    }
} catch { Add-Line "- (app list unavailable)" }

# --- Services (running; third-party flagged) ---
Section "Services - running"
try {
    Get-CimInstance Win32_Service | Where-Object { $_.State -eq 'Running' } |
        Sort-Object DisplayName | ForEach-Object {
            $thirdParty = if ($_.PathName -and $_.PathName -notmatch '\\Windows\\') { ' (3rd-party?)' } else { '' }
            Add-Line ("- {0} ({1}) | start: {2}{3}" -f $_.DisplayName, $_.Name, $_.StartMode, $thirdParty)
        }
} catch { Add-Line "- (services unavailable)" }
Add-Line
Add-Line "_Services are NOT a speedrun. Default to Keep / Never-Touch unless identified (runbook S6)._"

# --- Device Manager problem devices ---
Section "Device Manager - problem devices"
try {
    $bad = Get-PnpDevice | Where-Object { $_.Present -and $_.Status -ne 'OK' -and $_.Status -ne 'Unknown' }
    if ($bad) {
        $bad | Sort-Object Class | ForEach-Object {
            Add-Line ("- [{0}] {1} ({2})" -f $_.Status, $_.FriendlyName, $_.Class)
        }
    } else { Add-Line "- No problem devices reported." }
} catch { Add-Line "- (device status unavailable)" }

# --- Recent updates ---
Section "Recent updates (last 15)"
try {
    Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 15 | ForEach-Object {
        $d = if ($_.InstalledOn) { $_.InstalledOn.ToString('yyyy-MM-dd') } else { '?' }
        Add-Line ("- {0} | {1} | {2}" -f $d, $_.HotFixID, $_.Description)
    }
} catch { Add-Line "- (update history unavailable - see Settings -> Windows Update -> Update history)" }

# --- Reliability ---
Section "Reliability - recent failures (last 10)"
try {
    Get-CimInstance Win32_ReliabilityRecords -ErrorAction Stop |
        Where-Object { $_.EventIdentifier } | Select-Object -First 10 | ForEach-Object {
            Add-Line ("- {0} | {1} | {2}" -f $_.TimeGenerated, $_.SourceName, $_.ProductName)
        }
} catch { Add-Line "- (reliability records unavailable - use Start -> Reliability Monitor)" }
Add-Line
Add-Line "_For the visual timeline: Start -> Reliability Monitor._"

# --- Battery report (report only) ---
Section "Battery"
try {
    $batt = Join-Path $Control 'battery-report.html'
    powercfg /batteryreport /output "$batt" | Out-Null
    if (Test-Path $batt) {
        Add-Line "- Battery report written: $batt"
        Add-Line "  Open it for design vs full-charge capacity and cycle count."
    } else {
        Add-Line "- Battery report not generated (desktop or no battery?)."
    }
} catch { Add-Line "- (battery report failed)" }

# --- Idle snapshot (single sample) ---
Section "Idle snapshot (single sample)"
try {
    $load = (Get-CimInstance Win32_Processor | Measure-Object LoadPercentage -Average).Average
    $os2  = Get-CimInstance Win32_OperatingSystem
    $ramUsedPct = [math]::Round((1 - ($os2.FreePhysicalMemory / $os2.TotalVisibleMemorySize)) * 100, 0)
    Add-Line "- CPU load (instant): $load%"
    Add-Line "- RAM in use: $ramUsedPct%"
} catch { Add-Line "- (idle snapshot unavailable)" }
Add-Line
Add-Line "_One sample only. For a real idle reading, sit idle 5 min and capture Task Manager -> Performance (runbook S10.1 targets)._"

# --- write report ---
Set-Content -Path $AuditPath -Value $sb.ToString() -Encoding UTF8

Write-Host ""
Write-Host "Phantom Phase 1 audit complete (read-only). No changes were made." -ForegroundColor Green
Write-Host "Report:  $AuditPath" -ForegroundColor Cyan
Write-Host "Next:    review system_AUDIT.md, then build optimization_PLAN.md (Phase 2 decision table)."
