"""Project 2 step 3: put a tester's filled-in sheet into TestLink as real execution records
(status + actual result + failed step + run time, recorded under the tester's own login) and attach
the screenshots to the execution. Safe to run again: the latest result per case is replaced.

Usage: python3 -I qa/testlink/scripts/p2_record.py <name>|all
Only rows with status P, F or B are recorded. Empty status = not run.
"""
import base64
import csv
import mimetypes
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p2_common import BUILD, P2, TESTERS, call, cases_of, plan_id, sql  # noqa: E402

STATUS = {"P": "p", "F": "f", "B": "b"}
TPID = plan_id()
assert TPID, "run p2_plan.py first"


def rows(name):
    path = os.path.join(P2, name, f"{name}_results.csv")
    return list(csv.DictReader(open(path, newline="", encoding="utf-8-sig"))), path


def check(name):
    data, path = rows(name)
    mine = {c[0] for c in cases_of(name)}
    errors = []
    for n, r in enumerate(data, 2):
        st = (r["status"] or "").strip().upper()
        where = f"{os.path.basename(path)} line {n} ({r['case_id']})"
        if r["case_id"] not in mine:
            errors.append(f"{where}: not one of {name}'s cases")
        if st and st not in STATUS:
            errors.append(f"{where}: status must be P, F, B or empty")
        if not st:
            continue
        if not r["actual_result"].strip():
            errors.append(f"{where}: actual_result is empty")
        if st in "FB" and not r["failed_step"].strip():
            errors.append(f"{where}: failed_step is needed for F and B")
        if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", r["run_at"].strip()):
            errors.append(f"{where}: run_at must look like 2026-11-27 18:30")
        for shot in filter(None, (s.strip() for s in r["screenshot"].split(";"))):
            if not os.path.exists(os.path.join(P2, name, "screenshots", shot)):
                errors.append(f"{where}: screenshot {shot} not found in screenshots/")
    return data, errors


def record(name):
    data, errors = check(name)
    if errors:
        print("\n".join(errors))
        sys.exit(f"{name}: fix the sheet first, nothing was recorded")
    done = 0
    for r in data:
        st = r["status"].strip().upper()
        if not st:
            continue
        notes = f"Actual result: {r['actual_result'].strip()}"
        if st in "FB":
            notes += f"\n{'Failed' if st == 'F' else 'Blocked'} at step {r['failed_step'].strip()}."
        res = call("reportTCResult", login=name, testplanid=TPID, testcaseexternalid=r["case_id"], buildname=BUILD,
                   status=STATUS[st], notes=notes, timestamp=r["run_at"].strip() + ":00", overwrite=1, user=name)
        exec_id = int(res[0]["id"])
        # the case was run by hand; the XML-RPC API always stores "automated", so mark it manual (1)
        sql(f"UPDATE executions SET execution_type=1 WHERE id={exec_id}")
        have = {a[0] for a in sql(f"SELECT file_name FROM attachments WHERE fk_table='executions' AND fk_id={exec_id}")}
        for shot in filter(None, (s.strip() for s in r["screenshot"].split(";"))):
            if shot in have:
                continue
            blob = open(os.path.join(P2, name, "screenshots", shot), "rb").read()
            call("uploadExecutionAttachment", login=name, executionid=exec_id, filename=shot,
                 filetype=mimetypes.guess_type(shot)[0] or "image/png", title=shot,
                 content=base64.b64encode(blob).decode())
        done += 1
    print(f"{name}: {done} results recorded, {len(data) - done} not run")


for who in TESTERS if sys.argv[1:] == ["all"] else sys.argv[1:]:
    record(who)
