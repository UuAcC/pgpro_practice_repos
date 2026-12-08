import subprocess
import sys

used_build = sys.argv[1]

ALL_SUFFIXES = [
    "flatten",
    "chunk",
    "zip",
    "compact",
    "pad",
    "slice",
    "repeat",
]

if len(sys.argv) > 2:
    SUFFIXES = sys.argv[2:]
    invalid = [f for f in SUFFIXES if f not in ALL_SUFFIXES]
    if invalid:
        print(f"Ошибка: неизвестные функции {invalid}")
        print(f"Доступные: {ALL_SUFFIXES}")
        raise SystemExit(1)
else:
    SUFFIXES = ALL_SUFFIXES

for suffix in SUFFIXES:
    subprocess.run([sys.executable, "pgau_build_tps_plot.py", used_build, suffix, "0"])
    subprocess.run([sys.executable, "pgau_build_lat_plot.py", used_build, suffix, "0"])