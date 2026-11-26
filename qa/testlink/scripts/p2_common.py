"""Shared helpers for Project 2 (manual test execution) scripts."""
import os
import re
import subprocess
import xmlrpc.client

BASE = "http://localhost:8090"
PROJECT = "UniShare"
PREFIX = "US"
PLAN = "Project 2 - Manual Test Execution"
BUILD = "UniShare main@64ce5ea (local)"
TESTERS = ["aland", "karoz", "parwar", "rawa"]
TOP_SUITES = {
    "aland": "Aland - Registration, Login & Admin Approval (Iteration 2)",
    "karoz": "Karoz - Course, Resource & Timetable Management (Iteration 3 UC1, Iteration 4 UC-S4-005)",
    "parwar": "Parwar - AI Assistant, Quizzes, Study Plans & Collaborative Notes (Iterations 3-4)",
    "rawa": "Rawa Dara - Sharing, Articles & Notifications (Iteration 4)",
}
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QA = os.path.dirname(KIT)
P2 = os.path.join(QA, "project2")
api = xmlrpc.client.ServerProxy(f"{BASE}/lib/api/xmlrpc/v1/xmlrpc.php", allow_none=True)


def sql(q):
    out = subprocess.run(["docker", "compose", "exec", "-T", "db", "mariadb", "-uroot", "-proot", "-N", "testlink",
                          "-e", q], cwd=KIT, capture_output=True, text=True, check=True).stdout
    return [line.split("\t") for line in out.strip().splitlines() if line]


def key(login):
    """API key of a TestLink user (created if missing) so each result is recorded under its tester."""
    k = sql(f"SELECT script_key FROM users WHERE login='{login}'")[0][0]
    if not k or k == "NULL":
        k = os.urandom(16).hex()
        sql(f"UPDATE users SET script_key='{k}' WHERE login='{login}'")
    return k


def call(method, login="admin", **kw):
    kw["devKey"] = key(login)
    res = getattr(api.tl, method)(kw)
    if isinstance(res, list) and res and isinstance(res[0], dict) and "code" in res[0] and "message" in res[0]:
        raise RuntimeError(f"{method}: {res[0]['message']}")
    return res


def project_id():
    return int(sql(f"SELECT id FROM testprojects WHERE prefix='{PREFIX}'")[0][0])


def plan_id():
    rows = sql(f"SELECT tp.id FROM testplans tp JOIN nodes_hierarchy nh ON nh.id=tp.id WHERE nh.name='{PLAN}'")
    return int(rows[0][0]) if rows else None


def cases_of(tester):
    """[(external id, name, suite name, technique)] for one tester, in tree order."""
    pid = project_id()
    top = sql(f"SELECT id FROM nodes_hierarchy WHERE node_type_id=2 AND parent_id={pid} "
              f"AND name='{TOP_SUITES[tester]}'")[0][0]
    rows = sql(
        "SELECT CONCAT('US-', tcv.tc_external_id), tc.name, s.name, tcv.summary "
        "FROM nodes_hierarchy s JOIN nodes_hierarchy tc ON tc.parent_id=s.id AND tc.node_type_id=3 "
        "JOIN nodes_hierarchy v ON v.parent_id=tc.id AND v.node_type_id=4 JOIN tcversions tcv ON tcv.id=v.id "
        f"WHERE s.parent_id={top} AND s.node_type_id=2 ORDER BY s.node_order, s.id, tc.node_order, tc.id")
    out = []
    for ext, name, suite, summary in rows:
        m = re.search(r"Test design technique:</b>\s*([^<]*)", summary)
        out.append((ext, name, suite, m.group(1).strip() if m else ""))
    return out


NEG = re.compile(r"\b(negative|invalid|cannot|can't|not |rejected|reject|blocks?|denied|unauthori[sz]ed|"
                 r"without|empty|missing|wrong|duplicate|unavailable|another user|non-owner|non-collaborator|"
                 r"is required|no question|twice|outsider)", re.I)


def case_type(name, technique):
    """Best guess Positive/Negative from the case name and technique. Testers confirm it in their sheet."""
    return "Negative" if NEG.search(name) or re.search(r"negative|invalid", technique, re.I) else "Positive"
