"""Reproduce all 8 high-DPI figures for Man Utd Part 2 (Pochettino Sack vs Keep Verdict)."""
from pathlib import Path
import subprocess, sys

SCRIPTS = Path(__file__).resolve().parent
for name in ["generate_part2_charts_a.py", "generate_part2_charts_b.py"]:
    print(f"Running {name}...")
    subprocess.run([sys.executable, str(SCRIPTS / name)], check=True)
print("All 8 Man Utd Part 2 charts reproduced cleanly.")
