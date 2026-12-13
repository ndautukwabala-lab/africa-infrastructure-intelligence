import csv, json, sqlite3
from pathlib import Path
from build import build

ROOT = Path(__file__).resolve().parent

def run():
    rows = build()
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE assessment (id, team, role, skill, issued_on, expires_on, status)")
    db.executemany("INSERT INTO assessment VALUES (:id,:team,:role,:skill,:issued_on,:expires_on,:status)", rows)
    db.executescript((ROOT / "triage.sql").read_text())
    queue = [dict(row) for row in db.execute("SELECT * FROM triage_queue ORDER BY team,team_rank")]
    assert len(queue) == 81
    assert len({(r["id"],r["skill"]) for r in queue}) == len(queue)
    action = {"Expired":"Schedule reassessment", "Missing":"Verify evidence, then schedule if needed", "Due in 30 days":"Schedule renewal"}
    for r in queue:
        r["proposed_action"] = action[r["status"]]
    summaries=[]
    for team in sorted({r["team"] for r in queue}):
        q=[r for r in queue if r["team"] == team]
        assert [r["team_rank"] for r in q] == list(range(1,len(q)+1))
        active_blockers=sum(r["status"] in ("Expired","Missing") for r in q)
        deferred_at_10=sum(r["status"] in ("Expired","Missing") for r in q[10:])
        assert deferred_at_10==max(0,active_blockers-10)
        summaries.append((team, len(q), active_blockers, deferred_at_10))
    unknown=[r for r in rows if r["status"]=="Unknown expiry"]
    assert len(unknown)==2
    with (ROOT / "priority-queue.csv").open("w", newline="") as f:
        w=csv.DictWriter(f,list(queue[0]))
        w.writeheader()
        w.writerows(queue)
    (ROOT / "queue.js").write_text("const QUEUE="+json.dumps(queue,separators=(",",":"))+";\nconst UNVERIFIED="+json.dumps(unknown,separators=(",",":"))+";\n")
    print(summaries)
if __name__ == "__main__":
    run()

