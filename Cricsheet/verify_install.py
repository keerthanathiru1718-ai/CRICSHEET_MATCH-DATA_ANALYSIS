import os
import sys

results = []
try:
    import matplotlib
    results.append(f"matplotlib: {matplotlib.__version__}")
except ImportError:
    results.append("matplotlib: MISSING")

try:
    import seaborn
    results.append(f"seaborn: {seaborn.__version__}")
except ImportError:
    results.append("seaborn: MISSING")

try:
    import plotly
    results.append(f"plotly: {plotly.__version__}")
except ImportError:
    results.append("plotly: MISSING")

with open("install_check.txt", "w") as f:
    f.write("\n".join(results))
    f.write(f"\nPython Path: {sys.executable}")
