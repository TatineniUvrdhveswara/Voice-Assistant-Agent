# ============================================================
# tools.py — PowerShell Tools that the LangChain Agent can use
# ============================================================
# Each @tool decorated function is a "skill" the agent can call.
# The docstring tells the LLM WHEN and HOW to use each tool.

import subprocess
from langchain.tools import tool


# ─────────────────────────────────────────────
# TOOL 1: Run any PowerShell command
# ─────────────────────────────────────────────
@tool
def run_powershell(command: str) -> str:
    """
    Executes a PowerShell command on Windows and returns the output.
    Use this for tasks not covered by other tools — file operations,
    listing processes, network info, creating folders, etc.
    Always use safe, non-destructive commands.
    Example input: Get-Process | Select-Object -First 5 Name, CPU
    """
    try:
        result = subprocess.run(
            ["powershell", "-Command", command],
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout.strip()
        error  = result.stderr.strip()

        if output:
            return f"Success:\n{output}"
        elif error:
            return f"Error:\n{error}"
        else:
            return "Command executed successfully (no visible output)"

    except subprocess.TimeoutExpired:
        return "Error: Command timed out after 30 seconds"
    except Exception as e:
        return f"Error: {str(e)}"


# ─────────────────────────────────────────────
# TOOL 2: Open Windows Settings pages
# ─────────────────────────────────────────────
@tool
def open_settings(settings_page: str) -> str:
    """
    Opens a specific Windows Settings page in the GUI.
    Use this when user wants to open or view a settings panel.
    Available pages:
      bluetooth, wifi, display, sound, battery, apps,
      printer, camera, update, storage, nightlight, taskbar,
      mouse, keyboard, language, region, datetime, accounts
    Example input: bluetooth
    Example input: display
    """
    settings_map = {
        "bluetooth":  "ms-settings:bluetooth",
        "wifi":       "ms-settings:network-wifi",
        "display":    "ms-settings:display",
        "sound":      "ms-settings:sound",
        "battery":    "ms-settings:batterysaver",
        "apps":       "ms-settings:appsfeatures",
        "printer":    "ms-settings:printers",
        "camera":     "ms-settings:camera",
        "update":     "ms-settings:windowsupdate",
        "storage":    "ms-settings:storagesense",
        "nightlight": "ms-settings:nightlight",
        "taskbar":    "ms-settings:taskbar",
        "mouse":      "ms-settings:mousetouchpad",
        "keyboard":   "ms-settings:typing",
        "language":   "ms-settings:regionlanguage",
        "region":     "ms-settings:regionlanguage",
        "datetime":   "ms-settings:dateandtime",
        "accounts":   "ms-settings:yourinfo",
    }

    page = settings_page.lower().strip()
    uri  = settings_map.get(page, f"ms-settings:{page}")

    subprocess.run(
        ["powershell", "-Command", f"Start-Process '{uri}'"],
        capture_output=True, text=True
    )
    return f"✅ Opened '{settings_page}' settings page successfully"


# ─────────────────────────────────────────────
# TOOL 3: Get system information
# ─────────────────────────────────────────────
@tool
def get_system_info(info_type: str) -> str:
    """
    Retrieves real-time system information from the laptop.
    Use this when user asks about hardware status or resources.
    Available types:
      battery  — battery percentage
      cpu      — processor name and current load
      memory   — total and free RAM
      disk     — C: drive used and free space
      network  — active network adapters
      processes — top 10 CPU-consuming processes
      ip       — current IP address
    Example input: battery
    Example input: memory
    """
    commands = {
        "battery":
            "(Get-WmiObject Win32_Battery).EstimatedChargeRemaining",
        "cpu":
            "Get-WmiObject -Class Win32_Processor | Select-Object Name, LoadPercentage | Format-List",
        "memory":
            "Get-WmiObject Win32_OperatingSystem | Select-Object "
            "@{n='TotalRAM_GB';e={[math]::round($_.TotalVisibleMemorySize/1MB,2)}}, "
            "@{n='FreeRAM_GB';e={[math]::round($_.FreePhysicalMemory/1MB,2)}} | Format-List",
        "disk":
            "Get-PSDrive C | Select-Object "
            "@{n='Used_GB';e={[math]::round($_.Used/1GB,2)}}, "
            "@{n='Free_GB';e={[math]::round($_.Free/1GB,2)}} | Format-List",
        "network":
            "Get-NetAdapter | Where-Object Status -eq 'Up' | Select-Object Name, LinkSpeed | Format-List",
        "processes":
            "Get-Process | Sort-Object CPU -Descending | Select-Object -First 10 Name, CPU | Format-Table -AutoSize",
        "ip":
            "ipconfig | findstr IPv4",
    }

    command = commands.get(info_type.lower(), f"Get-{info_type}")
    result  = subprocess.run(
        ["powershell", "-Command", command],
        capture_output=True, text=True, timeout=15
    )
    return result.stdout.strip() or result.stderr.strip() or "No data returned"


# ─────────────────────────────────────────────
# TOOL 4: Control system volume
# ─────────────────────────────────────────────
@tool
def manage_volume(action: str) -> str:
    """
    Controls the system audio volume.
    Use this when user says mute, unmute, increase/decrease volume.
    Available actions:
      mute    — toggle mute
      up      — increase volume by ~10%
      down    — decrease volume by ~10%
      set_0   — set volume to 0%
      set_50  — set volume to 50%
      set_100 — set volume to 100%
    Example input: mute
    Example input: up
    """
    wsh = "(New-Object -ComObject WScript.Shell)"
    actions = {
        "mute":    f"{wsh}.SendKeys([char]173)",
        "unmute":  f"{wsh}.SendKeys([char]173)",
        "up":      f"1..5 | ForEach-Object {{ {wsh}.SendKeys([char]175) }}",
        "down":    f"1..5 | ForEach-Object {{ {wsh}.SendKeys([char]174) }}",
        "set_0":   "Set-Volume -Percentage 0",
        "set_50":  "Set-Volume -Percentage 50",
        "set_100": "Set-Volume -Percentage 100",
    }

    cmd = actions.get(action.lower(), f"{wsh}.SendKeys([char]173)")
    subprocess.run(["powershell", "-Command", cmd], capture_output=True)
    return f"✅ Volume action '{action}' executed successfully"


# ─────────────────────────────────────────────
# TOOL 5: Open applications
# ─────────────────────────────────────────────
@tool
def open_application(app_name: str) -> str:
    """
    Opens a Windows application by name.
    Use this when user asks to open or launch any application.
    Supported apps:
      chrome, edge, firefox, notepad, calculator, paint,
      explorer, task_manager, cmd, powershell, spotify,
      vscode, wordpad, snipping, outlook, teams, zoom
    For unlisted apps, it will try to launch them by name.
    Example input: chrome
    Example input: notepad
    """
    apps = {
        "chrome":       "Start-Process chrome",
        "edge":         "Start-Process msedge",
        "firefox":      "Start-Process firefox",
        "notepad":      "Start-Process notepad",
        "calculator":   "Start-Process calc",
        "paint":        "Start-Process mspaint",
        "explorer":     "Start-Process explorer",
        "task_manager": "Start-Process taskmgr",
        "cmd":          "Start-Process cmd",
        "powershell":   "Start-Process powershell",
        "spotify":      "Start-Process spotify",
        "vscode":       "Start-Process code",
        "wordpad":      "Start-Process wordpad",
        "snipping":     "Start-Process snippingtool",
        "outlook":      "Start-Process outlook",
        "teams":        "Start-Process teams",
        "zoom":         "Start-Process zoom",
    }

    key     = app_name.lower().replace(" ", "_")
    command = apps.get(key, f"Start-Process '{app_name}'")

    result = subprocess.run(
        ["powershell", "-Command", command],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        return f"✅ Opened '{app_name}' successfully"
    else:
        return f"⚠️ Tried to open '{app_name}' — {result.stderr.strip()}"
