# Useful SQL Inspection Queries

Run these queries with any SQLite browser, or compare them with `inspect_database.py`.

```sql
SELECT * FROM students;
SELECT * FROM assignments;
SELECT * FROM planning_requests;
SELECT * FROM memory_events;
SELECT * FROM tool_calls;
```

Inspect whether a request completed or was rejected, and read stored reasons:

```sql
SELECT request_id, status, created_at, updated_at
FROM planning_requests
ORDER BY request_id;

SELECT request_id, event_type, message, created_at
FROM memory_events
ORDER BY memory_event_id;

-- A rejected request should have status Rejected and no matching successful plan
-- created for that unsafe candidate.
SELECT pr.request_id, pr.status, sp.plan_id
FROM planning_requests AS pr
LEFT JOIN study_plans AS sp ON sp.student_id = pr.student_id
ORDER BY pr.request_id;
```

Reconstruct a stored plan with a relational join:

```sql
SELECT a.title, pi.scheduled_slot, pi.planned_hours
FROM plan_items AS pi
JOIN assignments AS a ON a.assignment_id = pi.assignment_id
WHERE pi.plan_id = 1;
```
