# RetailFlow • Windows starter

A UK retailer wants daily sales figures it can trust. Our first question is how many invoices there are, and what each row means. This starter completes inspection and profiling. PostgreSQL comes next.

## Start in VS Code

Extract the project ZIP once. Leave the dataset ZIP in data/raw closed. Open the folder containing this README and requirements.txt. Use Terminal > New Terminal with PowerShell. Python 3.11 or 3.12 is a good choice.

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m lessons.preview
```

If py is unavailable, use python in the first two commands. The first command checks Python. The second creates an isolated environment. The third installs pandas for working with tables and openpyxl for reading Excel. The fourth runs a Python module from this folder. You don't have to activate the environment or change PowerShell policy. In VS Code use Ctrl+Shift+P and Python: Select Interpreter to choose .venv if the Python extension is installed.

## Lesson 1 • Inspect ten lines

Open lessons/preview.py alongside the terminal. Run with the module command above from the project root. Read docs/lesson.md and try the exercise. Restore limit=10 when done.

## Lesson 2 • Profile the workbook

```powershell
.\.venv\Scripts\python.exe -m lessons.profile_data
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Allow several minutes for the whole file. Compare reports/profile.json with docs/expected_profile.json. The two tests check the preview and a made-up cancellation example. No database or cloud connection is used.

## First local Git commit

```powershell
git init
git add .
git status
```

Confirm .venv, the data ZIP, generated JSON and credentials are absent from staged files. Then run this command.

```powershell
git commit -m "Inspect retail invoice lines and verify source counts"
```

## Where to put new work

| Location | Purpose |
| --- | --- |
| data/raw | Original source, attribution and download instructions |
| retailflow | Reusable Python functions, starting with source.py |
| lessons | Small programs that call those functions |
| tests | Repeatable checks |
| reports | Generated local results |
| docs | Lessons and a reference result |
| sql | Next step, database schema and reconciliation queries |

## Planned milestones

1. Load the same workbook twice into PostgreSQL without duplicating lines. See sql/README.md.
2. Separate sales, cancellations and adjustments. Document assumptions. Keep unidentified customers in sales totals when appropriate.
3. Use SQL to build product and calendar tables and daily totals. Check that the dashboard agrees with the underlying lines.
4. Replay historical days automatically. Test recovery after a failed day. Add Docker, dbt and orchestration as needed.
5. Compare a simple next-day forecast with last week's same-day sales on later, unseen dates. Keep the final partial day out of evaluation.
6. Optionally port a transformation to PySpark on Azure. Compare results and costs with the local version.

Dataset credit and licence are in data/raw/README.md. No database passwords belong in this repository.
