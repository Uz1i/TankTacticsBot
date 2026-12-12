# Just to be able to do init here.

import os
import subprocess

path = os.path.dirname(__file__)+"/res"
subprocess.call(["python3", os.path.dirname(__file__)+"/app/bot.py", path])
