# AS-003 · Who was affected by US access denials?

**SQL incident investigation** · Simulated L1 support case · Igor Espleter

The [Linux review](linux-quote-freeze.md) raised a question. Was the reporting client the only one seeing repeated failures? I checked the request records for **18 December 2026, from 15:30 UTC up to 15:35 UTC**.

**Finding** — Two clients had US requests denied. Only `CLIENT-1042` had more than one denial in the five-minute window. The same client had a successful Canadian request.

## Count requests and clients separately

```sql
SELECT client_id, COUNT(*) AS denials, ROUND(AVG(latency_ms), 2) AS avg_ms
FROM access_events
WHERE market = 'US' AND result = 'DENIED'
  AND time_utc >= '2026-12-18 15:30:00'
  AND time_utc <  '2026-12-18 15:35:00'
GROUP BY client_id
ORDER BY denials DESC, client_id;
```

| Client | Denied US requests | Average response time |
|---|---:|---:|
| CLIENT-1042 | 2 | 70 ms |
| CLIENT-2085 | 1 | 90 ms |
| **Both clients** | **3** | **76.67 ms** |

One denial had a missing reason. Counting only the populated reasons would have missed the second client entirely. I used `COUNT(*)` for requests and `COUNT(DISTINCT client_id)` for clients. I calculated the overall average from all three requests, which took 80, 90 and 60 ms.

## Check the client’s permissions by market

```sql
SELECT a.time_utc, a.market, a.result, e.status AS current_permission
FROM access_events AS a
LEFT JOIN entitlements AS e
  ON e.client_id = a.client_id AND e.market = a.market
WHERE a.client_id = 'CLIENT-1042'
  AND a.time_utc >= '2026-12-18 15:30:00'
  AND a.time_utc <  '2026-12-18 15:35:00'
ORDER BY a.time_utc, a.id;
```

| UTC | Market | Request result | Current permission in the sample |
|---|---|---|---|
| 15:30:01 | US | DENIED | DISABLED |
| 15:30:20 | CA | ALLOWED | ENABLED |
| 15:32:15 | US | DENIED | DISABLED |

Joining on the client alone would pair each request with both markets. I matched the client **and** the market. A `LEFT JOIN` also keeps a request visible if its permission record is missing.

## What I sent to L2

> Three US requests were denied across two accounts. The reporting client’s current US permission is disabled, and its Canadian permission is enabled. Please check the permission history at the request times and review the incomplete sync. The second client’s denial has no recorded reason, so please verify that account separately.

The sample shows current permissions. It cannot establish when access changed or why. The log and database exercises also lack a shared request ID, so I would not add their counts together or assume that individual timestamps correspond.

## Reproduce the results

From the repository root, run this command with SQLite 3 installed.

```bash
cd application-support
sqlite3 -header -column :memory: <<'SQL'
.read sample-data.sql
.read investigate.sql
SQL
```

The [sample data](sample-data.sql) reproduces the exercise’s three US denials. It includes a Canadian comparison, a test event exactly at 15:35 and a small illustrative permission snapshot. The [four read-only queries](investigate.sql) check access by market, group failures, calculate totals and identify repeat denials with `HAVING`. The 15:35 event belongs to the next window.

[Review the Linux evidence](linux-quote-freeze.md) · [Back to the portfolio](../README.md)
