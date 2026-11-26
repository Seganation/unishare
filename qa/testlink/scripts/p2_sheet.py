"""Project 2 step 2: write each tester's execution sheet qa/project2/<name>/<name>_results.csv.

Usage: python3 -I qa/testlink/scripts/p2_sheet.py [name ...]     (default: all four testers)
Never overwrites a sheet that already exists (testers fill it in by hand).

Columns the tester fills in after running a case on http://localhost:3000:
  status        P = pass, F = fail, B = blocked, empty = not run
  actual_result what really happened, in one or two plain sentences
  failed_step   step number where it failed or got blocked (only for F / B)
  run_at        when it was run, YYYY-MM-DD HH:MM
  screenshot    file name(s) in qa/project2/<name>/screenshots/, separated by ;   e.g. US-12_rawa.png
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p2_common import P2, TESTERS, case_type, cases_of  # noqa: E402

COLUMNS = ["case_id", "suite", "case_name", "type", "technique", "status", "actual_result", "failed_step",
           "run_at", "screenshot"]

for name in sys.argv[1:] or TESTERS:
    folder = os.path.join(P2, name)
    os.makedirs(os.path.join(folder, "screenshots"), exist_ok=True)
    path = os.path.join(folder, f"{name}_results.csv")
    if os.path.exists(path):
        print("exists, left alone:", path)
        continue
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLUMNS)
        for ext, cname, suite, tech in cases_of(name):
            w.writerow([ext, suite, cname, case_type(cname, tech), tech, "", "", "", "", ""])
    print("wrote", path)
