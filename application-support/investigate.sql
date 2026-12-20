-- Read-only analysis. Load sample-data.sql in the same SQLite session first.
-- 1. What did each market return for the client who reported the issue?
-- Use both keys so that a US event cannot pick up a Canadian permission.
SELECT a.time_utc, a.market, a.result, e.status AS current_permission
FROM access_events AS a
LEFT JOIN entitlements AS e
  ON e.client_id = a.client_id AND e.market = a.market
WHERE a.client_id = 'CLIENT-1042'
  AND a.time_utc >= '2026-12-18 15:30:00'
  AND a.time_utc <  '2026-12-18 15:35:00'
ORDER BY a.time_utc, a.id;

-- 2. Which clients received denials? A missing reason still counts as a denial.
SELECT client_id, COUNT(*) AS denials, ROUND(AVG(latency_ms), 2) AS avg_ms
FROM access_events
WHERE market = 'US' AND result = 'DENIED'
  AND time_utc >= '2026-12-18 15:30:00'
  AND time_utc <  '2026-12-18 15:35:00'
GROUP BY client_id
ORDER BY denials DESC, client_id;

-- 3. How many events, distinct clients and missing reasons are in scope?
SELECT COUNT(*) AS denials,
       COUNT(DISTINCT client_id) AS affected_clients,
       COUNT(*) - COUNT(reason) AS missing_reasons,
       ROUND(AVG(latency_ms), 2) AS avg_ms
FROM access_events
WHERE market = 'US' AND result = 'DENIED'
  AND time_utc >= '2026-12-18 15:30:00'
  AND time_utc <  '2026-12-18 15:35:00';

-- 4. Who had repeat failures? Filter groups after counting individual events.
SELECT client_id, COUNT(*) AS denials
FROM access_events
WHERE market = 'US' AND result = 'DENIED'
  AND time_utc >= '2026-12-18 15:30:00'
  AND time_utc <  '2026-12-18 15:35:00'
GROUP BY client_id
HAVING COUNT(*) >= 2
ORDER BY denials DESC, client_id;
