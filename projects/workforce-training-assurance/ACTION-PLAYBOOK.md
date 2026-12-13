# Training assurance: from dashboard to decisions

**Decision:** Where should a supervisor reserve a limited number of training seats while keeping unresolved evidence visible?

The synthetic workforce has 240 required person-skill pairs, of which 81 need seats or provisional reservations under the demo policy. With ten provisional seats per team, **13 expired or missing requirements still wait**: 2 in Field Operations, 6 in Logistics and 5 in Maintenance. Two additional unknown-expiry records belong in an evidence-review queue, not an automatic booking queue. These are workload counts, not employee counts.

| Evidence status | First action | Accountable role in a real implementation |
|---|---|---|
| Expired | Assess whether task restrictions apply; schedule reassessment where required | Supervisor and safety lead |
| Missing | Check source records and role mapping before confirming a training seat | Training administrator |
| Valid, due within 30 days | Schedule renewal before lapse | Planner and line manager |
| Unknown expiry | Verify date and validity rule; do not infer expiry | Records steward |

The demonstration prioritises expired, missing and due-soon records, with expiry date, synthetic employee ID and skill as deterministic tie-breakers. A seat is one requirement reservation, not a unique person, training completion or permission to work.

**Not optimised:** course-specific capacity, instructor availability, shift minimums, duplicate bookings across teams and site-specific safety policy. These constraints must be validated before automating recommendations. A production version should capture action owner, due date, disposition, completion evidence and audit history. Measure aged backlog and overdue closure; do not use seats booked as the outcome KPI.

Run `python3 build_queue.py` to create the ranked CSV and browser snapshot. SQLite performs the ranking. Checks confirm unique person-skill pairs, continuous team ranks, exclusion of unknown-expiry rows and capacity reconciliation.
