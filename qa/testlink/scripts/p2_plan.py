"""Project 2 step 1: create the TestLink plan "Project 2 - Manual Test Execution" with all Project 1 cases,
one build, and each case assigned to the tester who designed it. Safe to run again.

Usage: python3 -I qa/testlink/scripts/p2_plan.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p2_common import BUILD, PLAN, PROJECT, TESTERS, call, cases_of, plan_id, project_id, sql  # noqa: E402

PID = project_id()
for login in TESTERS:
    uid = int(sql(f"SELECT id FROM users WHERE login='{login}'")[0][0])
    call("setUserRoleOnProject", userid=uid, rolename="senior tester", testprojectid=PID)

if not plan_id():
    call("createTestPlan", testplanname=PLAN, testprojectname=PROJECT, active=1, public=1,
         notes="<p>SECJ3343 Project 2. Manual execution of every Project 1 test case on UniShare. "
               "Each tester runs the cases they designed.</p>")
TPID = plan_id()
builds = call("getBuildsForTestPlan", testplanid=TPID) or []
if not any(isinstance(b, dict) and b.get("name") == BUILD for b in builds):
    call("createBuild", testplanid=TPID, buildname=BUILD, active=1, open=1,
         buildnotes="<p>github.com/Seganation/unishare main, commit 64ce5ea, run locally (npm run dev) "
                    "with a local PostgreSQL seeded by prisma/seed.ts.</p>")

in_plan = {r[0] for r in sql(f"SELECT CONCAT('US-', tcv.tc_external_id) FROM testplan_tcversions t "
                              f"JOIN tcversions tcv ON tcv.id=t.tcversion_id WHERE t.testplan_id={TPID}")}
total = 0
for login in TESTERS:
    cases = cases_of(login)
    for ext, *_ in cases:
        if ext not in in_plan:
            tc = call("getTestCase", testcaseexternalid=ext)[0]
            call("addTestCaseToTestPlan", testprojectid=PID, testplanid=TPID, testcaseexternalid=ext,
                 version=int(tc["version"]))
        call("assignTestCaseExecutionTask", testplanid=TPID, testcaseexternalid=ext, user=login, buildname=BUILD)
    total += len(cases)
    print(f"{login}: {len(cases)} cases assigned")
print(f"plan '{PLAN}' (id {TPID}), build '{BUILD}': {total} cases")
