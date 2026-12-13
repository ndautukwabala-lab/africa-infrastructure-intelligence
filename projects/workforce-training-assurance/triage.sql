-- Seat priority is an illustrative scheduling policy, not a compliance decision.
CREATE VIEW triage_queue AS
SELECT *, ROW_NUMBER() OVER (
  PARTITION BY team ORDER BY
    CASE status WHEN 'Expired' THEN 1 WHEN 'Missing' THEN 2
                WHEN 'Due in 30 days' THEN 3 END,
    COALESCE(expires_on,'9999-12-31'), id, skill
) AS team_rank
FROM assessment
WHERE status IN ('Expired','Missing','Due in 30 days');

