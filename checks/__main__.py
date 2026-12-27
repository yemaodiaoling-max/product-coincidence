"""Run isolated checks, preserving their assertions and comparing stored evidence."""
import argparse
import csv
import io
import json
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic

ROOT = Path(__file__).resolve().parents[1]
FAST = ("coefficients", "cycles", "hidden_singularity", "solutions", "inversion")
ALL = tuple(sorted(p.stem for p in (ROOT/"checks").glob("*.py") if not p.stem.startswith("_")))


def compare_result(name, text):
    if name == "alignment":
        reference = json.loads((ROOT/"data/checked108.json").read_text(encoding="utf-8-sig"))
        if json.loads(text) != reference:
            raise ValueError("regenerated alignment solutions differ from data/checked108.json")
    if name == "stability":
        expected = (ROOT/"data/stability110.csv").read_text(encoding="utf-8-sig")
        rows = list(csv.reader(io.StringIO(text)))
        refs = list(csv.reader(io.StringIO(expected)))
        # Only the displayed SVD is floating-point. Compare the certified bounds exactly.
        if len(rows) != len(refs) or rows[0] != refs[0]:
            raise ValueError("stability table shape or header changed")
        for got, ref in zip(rows[1:], refs[1:]):
            if got[:2]+got[3:] != ref[:2]+ref[3:] or not abs(float(got[2])-float(ref[2])) < 1e-7:
                raise ValueError(f"stability table mismatch at {ref[:2]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_true", help="run every module")
    group.add_argument("--list", action="store_true", help="list module names")
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("checks", nargs="*", help="one or more names from --list")
    args = parser.parse_args()
    if args.list:
        print("\n".join(ALL))
        return 0
    if not __debug__:
        parser.error("assertions are required; do not run with -O or PYTHONOPTIMIZE")
    if args.checks and args.all:
        parser.error("pass either a selection or --all")
    chosen = ALL if args.all else (args.checks or FAST)
    missing = set(chosen)-set(ALL)
    if missing:
        parser.error(f"unknown checks: {sorted(missing)}")
    failed = []
    for name in chosen:
        started = monotonic()
        proc = subprocess.run([sys.executable, "-B", "-m", "checks."+name], cwd=ROOT,
                              env=dict(os.environ, PYTHONIOENCODING="utf-8", OPENBLAS_NUM_THREADS="1"),
                              text=True, encoding="utf-8", errors="replace", capture_output=True)
        try:
            proc.check_returncode()
            compare_result(name, proc.stdout)
        except (ValueError, subprocess.CalledProcessError, IndexError) as exc:
            failed.append(name)
            print(f"FAIL {name}: {exc}", file=sys.stderr)
            print(proc.stdout[-1500:], proc.stderr[-2500:], file=sys.stderr)
        else:
            if args.verbose:
                print(proc.stdout.rstrip())
            print(f"PASS {name} ({monotonic()-started:.1f}s)", flush=True)
    print(f"{len(chosen)-len(failed)}/{len(chosen)} checks passed", flush=True)
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
