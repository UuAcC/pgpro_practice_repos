import subprocess
import sys

for suffix in sys.argv[1:]:
    subprocess.run([sys.executable, "pgau_build_tps_plot.py", suffix, "0"])
    subprocess.run([sys.executable, "pgau_build_lat_plot.py", suffix, "0"])