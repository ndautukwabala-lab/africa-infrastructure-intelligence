-- Each current role creates a set of requirements, whether evidence exists or not.
CREATE TABLE employees (id TEXT PRIMARY KEY, team TEXT NOT NULL, role TEXT NOT NULL);
CREATE TABLE requirements (role TEXT, skill TEXT, PRIMARY KEY(role,skill));
CREATE TABLE evidence (
  evidence_id INTEGER PRIMARY KEY, employee_id TEXT REFERENCES employees(id),
  skill TEXT NOT NULL, issued_on TEXT NOT NULL, expires_on TEXT,
  CHECK(expires_on IS NULL OR expires_on >= issued_on)
);
INSERT INTO requirements VALUES
('Operator','First Aid'),('Operator','Equipment Safety'),
('Technician','First Aid'),('Technician','Electrical Isolation'),
('Supervisor','First Aid'),('Supervisor','Incident Reporting');

CREATE VIEW assessment AS
WITH ranked AS (
  SELECT e.*, ROW_NUMBER() OVER (
    PARTITION BY employee_id, skill ORDER BY issued_on DESC, evidence_id DESC
  ) AS rn
  FROM evidence e WHERE issued_on <= '2026-11-30'
)
SELECT p.id, p.team, p.role, q.skill, r.issued_on, r.expires_on,
  CASE WHEN r.evidence_id IS NULL THEN 'Missing'
       WHEN r.expires_on IS NULL THEN 'Unknown expiry'
       WHEN r.expires_on < '2026-11-30' THEN 'Expired'
       WHEN r.expires_on <= date('2026-11-30','+30 days') THEN 'Due in 30 days'
       ELSE 'Current' END AS status
FROM employees p
JOIN requirements q ON p.role=q.role
LEFT JOIN ranked r ON r.employee_id=p.id AND r.skill=q.skill AND r.rn=1;

