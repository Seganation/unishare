# SECJ3343 Project 2 – Manual Test Execution (UniShare)

Due on Moodle **Monday 30 Nov 2026 12:00 AM (= Sunday night)**. One group Test Execution Report generated from
TestLink, with each tester's screenshots, totals for Pass / Fail / Blocked / Not run reconciled to the plan (175).
Project 3 (Katalon, due Sat 12 Dec 12:00 AM) automates 3 of the cases each of us runs here, so run those first.

## What is already set up (Rawa's Mac)

- TestLink plan **Project 2 - Manual Test Execution**, build **UniShare main@64ce5ea (local)**, all 175 Project 1
  cases, each assigned to the tester who designed it (Aland 45, Karoz 44, Parwar 45, Rawa 41).
  Recreate on any Mac: `qa/testlink/setup.sh` then `python3 -I qa/testlink/scripts/p2_plan.py`.
- UniShare runs locally: `qa/project2/run-unishare.sh` → http://localhost:3000, own test database in Docker,
  seeded by `prisma/seed.ts` (all accounts use password `admin123`). `--reset` gives a fresh database.
- Your sheet: `qa/project2/<name>/<name>_results.csv`, one row per case, already filled with case ID, suite,
  title, technique and a **guessed** Positive/Negative type (check and fix the type column).

## What each tester does by hand

1. Start UniShare (`qa/project2/run-unishare.sh`, needs the `.env` from Rawa) and open your cases in TestLink
   (http://localhost:8090, login = password = your name) to read the preconditions, steps and expected results.
2. Run every case yourself on http://localhost:3000, step by step.
3. Fill your sheet for each case you ran:
   - `status` P / F / B (empty = not run)
   - `actual_result` what really happened, one or two plain sentences (for not run cases: the reason)
   - `failed_step` the step number for F and B
   - `run_at` like `2026-11-27 18:30`
   - `screenshot` file name(s) in `screenshots/`, separate several with `;`
4. Screenshots: at least **three different cases**, the screen must show the outcome. Name them
   `<case id>_<name>.png`, e.g. `US-12_rawa.png`, and put them in `qa/project2/<name>/screenshots/`.
   Take them for your three Project 3 cases below, then you have them for both projects.
5. Commit only your folder (`qa/project2/<name>/`), `git pull --rebase`, `git push`.

Check your sheet before pushing (it records nothing if there is an error, and lists what to fix):
`python3 -I qa/testlink/scripts/p2_record.py <name>` (needs your TestLink running with `p2_plan.py` done).

## Rawa compiles the report

```bash
git pull
python3 -I qa/testlink/scripts/p2_record.py all    # every sheet → TestLink executions (manual) + screenshots
python3 -I qa/testlink/scripts/p2_report.py        # → qa/project2/final/UniShare_Test_Execution_Report.pdf
```

The PDF is: summary (totals per tester and status, Pass+Fail+Blocked+Not run = 175, completeness %, every
fail / block / not run case with step and what we saw) → TestLink's own Test Plan Execution Report → screenshots
labelled case ID | tester | status.

## Project 3 cases (2 positive + 1 negative each, run these first)

Picked because they are plain web flows Katalon can drive (no AI answers, file uploads or live co-editing).
Change them if your manual run shows a better choice, but keep 2 positive + 1 negative from your own runs.

| Tester | Positive | Positive | Negative |
|---|---|---|---|
| Aland | US-107 Approved student logs in with seeded credentials | US-109 Admin login reaches approval dashboard | US-110 Unknown email and wrong password have the same safe error |
| Karoz | US-132 Create a course with title, description and colour | US-144 Owner edits title, description and colour | US-145 Non-owner cannot edit or open settings |
| Parwar | US-59 Submit is enabled only when all questions are answered | US-69 Track task completion and progress | US-43 Empty and whitespace-only message is not sent |
| Rawa | US-1 Owner invites same-faculty student as VIEWER | US-16 Create article saved as draft | US-4 Owner cannot invite himself |

## Prompt for teammates (paste into Claude Code on your Mac)

```text
Help me with my part of SECJ3343 Project 2 (manual test execution) for our group project UniShare.
Repo: ~/dev/unishare (git pull first). Read qa/project2/README.md fully. I am <aland|karoz|parwar>.
1. Start TestLink (qa/testlink/setup.sh) and run python3 -I qa/testlink/scripts/p2_plan.py.
2. Put the .env Rawa sent me in ~/dev/unishare, then start UniShare with qa/project2/run-unishare.sh.
3. Open my sheet qa/project2/<me>/<me>_results.csv and show me my cases one by one with their preconditions,
   steps and expected results from TestLink, starting with my 3 Project 3 cases from the README.
   I run each case myself in the browser. Do NOT run the cases for me and never fill a status or actual result
   I did not tell you. After I tell you what happened, write my words into the sheet (status, actual_result,
   failed_step, run_at) and save the screenshot I give you into screenshots/ with the right name.
4. When I am done, run python3 -I qa/testlink/scripts/p2_record.py <me> to check the sheet, fix what it reports,
   then commit only qa/project2/<me>/ with message "Project 2: <Me> execution results", pull --rebase and push.
```
