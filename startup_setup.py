# startup_setup.py — Run once as Administrator to set up auto-start
import subprocess
import os
import sys

python_path  = sys.executable
project_path = os.path.abspath("main.py")
work_dir     = os.path.dirname(project_path)
task_name    = "JARVIS_VoiceAgent"

print(f"📁 Python  : {python_path}")
print(f"📁 Script  : {project_path}")
print(f"📁 Work dir: {work_dir}\n")

# Use simple schtasks command — no XML needed
cmd = [
    "schtasks", "/Create",
    "/TN", task_name,
    "/TR", f'"{python_path}" "{project_path}"',
    "/SC", "ONLOGON",        # triggers on every login/unlock
    "/RL", "HIGHEST",        # run with highest privileges
    "/F"                     # force overwrite if exists
]

result = subprocess.run(cmd, capture_output=True, text=True)

if result.returncode == 0:
    print("✅ SUCCESS! JARVIS will auto-start when you log in!")
    print(f"\n📌 Task name : {task_name}")
    print("📌 Trigger   : On every login / unlock")
    print("\n🗑️  To remove JARVIS auto-start, run:")
    print(f'   schtasks /Delete /TN "{task_name}" /F')
else:
    print(f"❌ Failed: {result.stderr.strip()}")
    print(result.stdout.strip())
    print("\n💡 Make sure you opened VSCode as Administrator:")
    print("   Right click VSCode icon → Run as Administrator")