from pathlib import Path
import csv, io, json, random, sqlite3
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parent
AS_OF = date(2026,11,30)

def build():
    db=sqlite3.connect(":memory:")
    db.row_factory=sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript((ROOT/"model.sql").read_text())
    rng = random.Random(8042)
    def evidence(who,skill,issued,expiry):
        db.execute("INSERT INTO evidence(employee_id,skill,issued_on,expires_on) VALUES(?,?,?,?)",(who,skill,issued,expiry))
    roles=("Operator","Technician","Supervisor")
    teams=("Field Operations","Maintenance","Logistics")
    reqs={role:[r[0] for r in db.execute("SELECT skill FROM requirements WHERE role=? ORDER BY skill",(role,))] for role in roles}
    for n in range(1,121):
        who=f"DEMO-{n:03}"
        role=roles[(n-1)%3]
        team=teams[((n-1)//3)%3]
        db.execute("INSERT INTO employees VALUES(?,?,?)",(who,team,role))
        if n == 1:
            # Older expired evidence, active renewal expiring today, future evidence ignored.
            evidence(who,"First Aid","2025-01-01","2025-12-31")
            evidence(who,"First Aid","2026-01-01","2026-11-30")
            evidence(who,"First Aid","2026-12-01","2027-12-01")
            continue  # No Equipment Safety record; still part of the denominator.
        for skill in reqs[role]:
            x=rng.randrange(100)
            if x<9: continue
            offset = -rng.randint(1,80) if x<19 else rng.randint(1,30) if x<35 else rng.randint(31,365)
            expiry=None if x==35 else (AS_OF+timedelta(days=offset)).isoformat()
            evidence(who,skill,"2026-06-01",expiry)
            if x%4==0: evidence(who,skill,"2025-01-01","2025-12-31")
    rows=[dict(r) for r in db.execute("SELECT * FROM assessment ORDER BY team,id,skill")]
    assert len(rows)==240 and len({(r["id"],r["skill"]) for r in rows})==240
    first={(r["skill"],r["status"]) for r in rows if r["id"]=="DEMO-001"}
    assert first=={("First Aid","Due in 30 days"),("Equipment Safety","Missing")}, first
    assert set(r["status"] for r in rows)=={"Current","Due in 30 days","Expired","Missing","Unknown expiry"}
    assert not list(db.execute("PRAGMA foreign_key_check"))
    return rows

if __name__=="__main__":
    rows=build()
    (ROOT/"data.js").write_text("const ASSESSMENT = "+json.dumps(rows,separators=(",",":"))+";\n")
    f=io.StringIO(newline="")
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    (ROOT/"assessment.csv").write_text(f.getvalue())
    from collections import Counter
    print(Counter(r["status"] for r in rows))

