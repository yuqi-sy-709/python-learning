import os
from datetime import datetime

path = os.path.join(os.path.dirname(__file__), "exception_basic.py")
ts=os.path.getmtime(path)
print(ts)
dt=datetime.fromtimestamp(ts)
print(dt)
print(dt.strftime("%Y-%m"))
