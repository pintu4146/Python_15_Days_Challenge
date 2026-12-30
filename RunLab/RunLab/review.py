"""Separate, offline recall prompts. Try python review.py api"""
import argparse
from datetime import date, timedelta
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROGRESS = ROOT / ".review.json"
GAPS = (1, 3, 7)

CARDS = {
    "api": [
        ("Give a prediction", "Before writing /preview, predict the status for a missing delay, null, 0, false and the string '0'. Then complete practice/api.py and run its tests."),
        ("Rebuild from memory", "In a fresh file, type a /preview endpoint that rejects a string delay and accepts zero. Explain what turns a bad request into 422. Use a TestClient to prove it."),
        ("Partial updates", "Design PATCH /runs/{id} for a passed flag. Distinguish an omitted flag, null and false. Write three tests before implementing it in your scratch app."),
        ("Request isolation", "Build a small endpoint with a per-request list of warnings. Show that two consecutive calls cannot leak warnings. What if the list lived at module scope?"),
    ],
    "python": [
        ("Validate values", "Implement check_measurement in practice/core.py. Explain why 0 == False cannot prove that a result kept the right type. Run the core tests."),
        ("Identity and equality", "Write inspect_objects(a,b) from memory. Return both type names, two ids, and three flags for same object, equal value and same type. Try True and 1, two empty lists, and None twice. Explain the cost for equal lists."),
        ("Shared state", "Write register_failure(job, failures=[]) and call it twice without passing a list. Predict the outputs if both are printed at the end. Fix it, ensuring an explicitly supplied empty list is still used."),
        ("Copy only what changes", "Build a base dict containing a nested settings dict and a list of temperatures. Derive two runs. Change only one temperature list. Prove the other run and base stayed unchanged without copying the entire object graph."),
    ],
    "db": [
        ("Own the transaction", "Implement add_run in practice/repository.py. The caller must be able to roll back, even after receiving a primary key. Run the repository tests."),
        ("Object versus row", "Keep a strong reference to an ORM row. Load its id again in the same session, then in a different session. Predict and compare the two is results and primary keys. Verify your prediction with a temporary SQLite database."),
        ("One batch, one transaction", "Insert two valid rows, then trigger a constraint failure on a third. Demonstrate all-or-nothing behavior with a fresh session. Explain how you would recover the failed session."),
        ("Query practice", "With two cells and both passing and failing runs, write a SQLAlchemy select that returns failed counts by cell. Include cells with zero failures and write a test for that case."),
    ],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("track", nargs="?", choices=CARDS)
    parser.add_argument("result", nargs="?", choices=["pass", "again"])
    args = parser.parse_args()
    today = date.today()
    state = json.loads(PROGRESS.read_text(encoding="utf-8")) if PROGRESS.exists() else {}
    for track in ([args.track] if args.track else CARDS):
        entry = state.get(track, {"step": 0, "due": str(today)})
        step = entry["step"]
        title, question = CARDS[track][step % len(CARDS[track])]
        if args.result:
            delay = 1
            if args.result == "pass":
                delay = GAPS[min(step, len(GAPS) - 1)]
                step += 1
            due = str(today + timedelta(days=delay))
            state[track] = {"step": step, "due": due}
            PROGRESS.write_text(json.dumps(state, indent=2), encoding="utf-8")
            print(f"{track}   recorded {args.result}   next review {due}")
        else:
            when = "due now" if entry["due"] <= str(today) else f"due {entry['due']}"
            print(f"{track:<7}  {when:<16}  {title}")
            if args.track:
                print(question)
                print(f"After your attempt use python review.py {track} pass  or  python review.py {track} again")


if __name__ == "__main__":
    main()
