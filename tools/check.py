"""Run the demonstration, structural tests, and generated-site checks."""
from pathlib import Path
import subprocess
import sys

from linear_guide import EXPECTED, TEST_MODULE

ROOT = Path(__file__).resolve().parent.parent


def main():
    demo = subprocess.run(
        [sys.executable, "-m", "guides.linear_structures"],
        cwd=ROOT, check=True, capture_output=True, text=True, encoding="utf-8",
    )
    if demo.stdout != EXPECTED or demo.stderr:
        raise SystemExit(f"Unexpected demonstration output:\n{demo.stdout}\n{demo.stderr}")
    for command in (("-m", TEST_MODULE), ("tools/build_site.py", "--check"), ("tools/check_site.py",)):
        subprocess.run([sys.executable, *command], cwd=ROOT, check=True)
    print("Demonstration, data structure tests, and site checks passed.")


if __name__ == "__main__":
    main()
