#!/usr/bin/env python3
"""Install the Instagram helper for The Ways of the Wise.

Run from the folder that holds this file and wotw_instagram.py:
    python3 install.py
It copies the helper to ~/WaysOfTheWise, registers it with the Claude desktop app
as the local MCP server "wotw-instagram" (your existing config is backed up first),
then asks for each Instagram account's token.
"""
import json, os, platform, shutil, subprocess, sys, time
from pathlib import Path

here = Path(__file__).resolve().parent
dest_dir = Path.home() / "WaysOfTheWise"
dest_dir.mkdir(parents=True, exist_ok=True)
(dest_dir / "videos" / "whisker").mkdir(parents=True, exist_ok=True)
(dest_dir / "videos" / "vedas").mkdir(parents=True, exist_ok=True)
helper = dest_dir / "wotw_instagram.py"
shutil.copy2(here / "wotw_instagram.py", helper)
print("Helper copied to", helper)

sysname = platform.system()
if sysname == "Darwin":
    cfg = Path.home() / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
elif sysname == "Windows":
    cfg = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming")) / "Claude" / "claude_desktop_config.json"
    # Microsoft Store installs keep the config inside the app package instead.
    pk = Path(os.environ.get("LOCALAPPDATA", "")) / "Packages"
    if not cfg.exists() and pk.is_dir():
        for p in pk.glob("Claude_*/LocalCache/Roaming/Claude"):
            cfg = p / "claude_desktop_config.json"; break
else:
    cfg = Path.home() / ".config" / "Claude" / "claude_desktop_config.json"

data = {}
if cfg.exists():
    backup = cfg.with_name("claude_desktop_config.backup-%d.json" % int(time.time()))
    shutil.copy2(cfg, backup)
    print("Backed up your Claude config to", backup)
    try:
        data = json.loads(cfg.read_text("utf-8") or "{}")
    except Exception:
        sys.exit("Your Claude config is not valid JSON; fix it or add the server by hand (see the guide).")
cfg.parent.mkdir(parents=True, exist_ok=True)
data.setdefault("mcpServers", {})["wotw-instagram"] = {"command": sys.executable, "args": [str(helper)]}
cfg.write_text(json.dumps(data, indent=2), "utf-8")
print("Registered 'wotw-instagram' in", cfg)

if "--no-tokens" not in sys.argv and input("\nAdd Instagram account tokens now? [Y/n] ").strip().lower() in ("", "y", "yes"):
    while True:
        subprocess.call([sys.executable, str(helper), "setup"])
        if input("\nSet up the other series too? [y/N] ").strip().lower() not in ("y", "yes"):
            break
print("\nDone. Quit and reopen the Claude desktop app, then open The Ways of the Wise there and press the gear button to check.")
