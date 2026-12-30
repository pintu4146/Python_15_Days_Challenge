# RunLab

Build one small simulation-results service, one layer at a time. Your first task is a FastAPI endpoint. Each track has its own exercises and tests. You can repeat any track independently.

## 1. Get started on Windows

Extract the ZIP, open the folder containing this README in VS Code or PyCharm, and open a PowerShell terminal there. Use Python 3.12 and an internet connection for the initial installation.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q tests/test_smoke.py
```

Expect **3 passed**. If the Python launcher is unavailable and `python --version` shows Python 3.12, use `python -m venv .venv` for the first line. Select `.venv\Scripts\python.exe` as your IDE interpreter.

The shorter commands below assume an activated environment. In PowerShell use `.\.venv\Scripts\Activate.ps1`. If scripts are blocked, use `.\.venv\Scripts\python.exe` wherever the command begins with `python`.

On macOS or Linux use `python3.12 -m venv .venv`, `source .venv/bin/activate`, then `python -m pip install -r requirements.txt`.

Start the local app in a second terminal from the same directory.

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open [the health check](http://127.0.0.1:8000/health) or [Swagger UI](http://127.0.0.1:8000/docs). The health check runs a SQL query. Tests can run with the server stopped.

## 2. Today • Write the preview endpoint

**Edit only `practice/api.py`.** Start from the existing router and request model. Work for 20 minutes with autocomplete off. Read the test failure before looking anything up.

An engineer wants to check a result before saving it. Build `POST /preview`. Return HTTP 200 and the validated body unchanged. Keep the preview independent of storage.

```json
{"cell": "SRAM_01", "delay_ns": 0, "passed": false}
```

This exercise uses an integer delay in nanoseconds and permits zero. A failed run is valid input. These rules are for learning and do not specify simulator physics.

| Case | Expected |
|---|---|
| The body above | 200 with the same values and types |
| A delay of 1,000,000,000 and passed set to true | 200 |
| A negative delay, a float, false or a numeric string for delay | 422 |
| A number or a string for passed | 422 |
| A missing field, null, an extra field, or a cell outside 1–64 characters | 422 |

```powershell
python -m pytest -q tests/test_api.py -x
```

The first failure should show 404 because you have yet to add the route. When all 18 cases pass, try the example in Swagger UI. Write one more test of your own. Explain why comparing two complete dictionaries with `==` might hide a bug involving zero and false.

## 3. Complete one small feature

| Track | File to edit | Command | Target |
|---|---|---|---|
| FastAPI | `practice/api.py` | `python -m pytest -q tests/test_api.py` | 18 checks for the body and route |
| Python | `practice/core.py` | `python -m pytest -q tests/test_core.py` | 15 checks for a script calling the validator directly |
| SQLAlchemy | `practice/repository.py` | `python -m pytest -q tests/test_repository.py` | 3 checks for inserts, generated keys and rollback |
| Integration | Wiring is provided | `python -m pytest -q tests/test_flow.py` | 2 checks for the combined flow |

The core validator is shared with non-HTTP callers. Use only Python there. The HTTP model also validates input because converting a wrong type too early can erase evidence of it. In the repository, populate a Run row and return its generated key. Keep commit and rollback under caller control.

**Full completion check** — `python -m pytest -q`. The starter has 41 tests, including 3 setup checks. The suite intentionally starts with failing exercise tests. A missing implementation may return 422 or 501 until you complete the corresponding files.

Try these steps after passing the suite.

1. Send the example to `POST /runs`. Expect 201 and a generated id.
2. Restart the server and use `GET /runs/{run_id}` with that id.
3. Confirm the zero delay and the boolean false were both preserved.

The API stores local data in `runlab.db` using synchronous SQLAlchemy and SQLite. Pytest uses separate temporary databases. No AWS account, Docker, credentials or external database are needed. Keep the app local and use simulated data.

## 4. Practise recall independently

```powershell
python review.py
python review.py api
python review.py api pass
```

Choose `api`, `python` or `db`. Use `pass` after you can write and explain the answer from memory. Use `again` to repeat that prompt tomorrow. For example, `python review.py db again` leaves your API and Python progress untouched.

Each track has four prompts. After each successful attempt, the next prompt is due in one, three, then seven days. Further practice rotates through the prompts weekly. This is self-assessment. The script stores progress in `.review.json` locally and shows due dates when you run it. It never sends reminders or overwrites your practice files.

Save later attempts separately under `recall/`. The aim is to be able to type the solution without re-reading your original code.

## 5. Where to go next

Only the first feature has starter code and automated tests. The rest are ideas for future sessions.

| Feature | Python revision | FastAPI revision | SQLAlchemy revision |
|---|---|---|---|
| Create a run | Truthiness and types | Request bodies and 422 | Insert and transaction scope |
| Change pass status | Missing vs None vs False | PATCH and omitted fields | Dirty state and rollback |
| Clone a run configuration | Nested dictionaries, aliasing and copying | Separate input and response models | Row keys vs object identity |
| List failed runs | Iterators and sorting | Query parameters and pagination | Filtering and indexes |
| Import a CSV | Generators and context managers | File upload and per-row errors | Batch writes and transaction boundaries |
| Find slowest runs | Bounded heap and complexity | Top K query | ORDER BY and LIMIT |

### References after your first attempt

- [FastAPI request bodies](https://fastapi.tiangolo.com/tutorial/body/)
- [Pydantic strict mode](https://docs.pydantic.dev/latest/concepts/strict_mode/)
- [SQLAlchemy session basics](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)
- [Python comparisons](https://docs.python.org/3/reference/expressions.html#comparisons)
