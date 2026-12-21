# AS-005 · When is it safe to close a frozen quote ticket?

**Application support, level 1** · Simulated incident · Igor Espleter

**18 December 2026 · All times UTC · High priority · Solved at 15:46 UTC**

A client reported that AAPL, MSFT and NVDA had stopped updating around 15:30. Canadian prices still moved. Other clients could be affected, and the customer could mistake an old price for a current one.

**The decision that mattered** — I kept the ticket open after the first successful HTTP response. It contained a quote from before the incident.

This exercise brings together three earlier labs. The request IDs, L2 audit, repair, stream observations and customer confirmation are fictional additions for practicing the full support process.

## 1. Triage and scope

**15:32 · Customer acknowledgment**

> Thanks for confirming which symbols are affected. Please treat the US prices on your screen as out of date while I check what’s happening. I’ll update you by 15:47 UTC.

| Evidence | Finding | L1 action |
|---|---|---|
| [Linux service and logs](linux-quote-freeze.md) | The service was active. A permissions sync was incomplete, three symbols were rejected and a second client had US access errors. | Keep the working service online and check the scope. |
| [SQL access records](sql-access-review.md) | From 15:30 up to 15:35, three US requests were denied across two clients. One denial had no reason recorded. | Count every denial and ask L2 to check both accounts. |
| [HTTPS requests and JSON](api-https-json.md) | At 15:36 the same signed-in client received a US 403 and a fresh Canadian 200. | Send the request IDs and timestamps to the permissions team. |

The original Linux and SQL samples lack common request IDs. I used them to compare scope and counted requests from SQL only. The later API checks have their own IDs.

<details>
<summary>Show the Linux and SQL checks behind the escalation</summary>

From the application-support folder, compare market denials with the symbol-level subscription errors. The final 15:40 entry falls outside the initial reporting window.

```bash
grep -F 'Access denied' application.txt
grep -F 'Subscription rejected' application.txt
```

I filtered on request time and counted rows so that a missing error reason would still count. The upper bound excludes the 15:35 test event.

```sql
SELECT client_id, COUNT(*) AS denials
FROM access_events
WHERE market = 'US' AND result = 'DENIED'
  AND time_utc >= '2026-12-18 15:30:00'
  AND time_utc <  '2026-12-18 15:35:00'
GROUP BY client_id
ORDER BY denials DESC, client_id;
```

CLIENT-1042 had two denials. CLIENT-2085 had one.

</details>

## 2. Escalation and repair

**15:37 · Internal note to L2**

> Please check the approved US market rights for CLIENT-1042 and CLIENT-2085 against the active permissions on feed-server-01. The sync warning appeared at 15:30:01. For CLIENT-1042, US request sim-4011 was denied and Canadian request sim-4012 succeeded. Please review the sync history before changing access. My next customer update is due at 15:47.

**15:41–15:42 · Simulated L2 finding** — The [audit and handoff timeline](replay/timeline.txt) records a skipped batch in the US permissions sync. Both clients had approved access. L2 reapplied those permissions and refreshed the subscriptions. No billing change or service restart was needed.

## 3. Prove recovery

For these actively updating test symbols, the lab allows a quote age of up to five seconds. That threshold is specific to this exercise.

| Checked at | AAPL response | Quote time | Age | Decision |
|---|---|---|---:|---|
| 15:42:10 | 200 · sim-5011 | 15:29:59 | 731 s | Still stale. Keep investigating. |
| 15:43:00 | 200 · sim-5012 | 15:42:59 | 1 s | Fresh snapshot. Check live updates. |

At 15:44 I checked the [stream observations](replay/stream.csv) separately. AAPL, MSFT and NVDA all had subscription acknowledgments and advancing quote times. Canadian quotes still updated, and the second client’s US check passed too.

## 4. Follow up and close

**15:44 · Customer update**

> Your US market access has been restored. We can now see fresh updates for AAPL, MSFT and NVDA. Could you confirm that all three are updating on your screen? I’m sorry for the interruption.

**15:46 · Resolution note** — The reporting client confirmed that all three symbols were updating. I marked the ticket solved and requested a follow-up to alert the team when a sync skips an approved account.

## Reproduce the investigation

From the repository root, run the Linux log review and the [offline evidence checks](replay/check.py). They use the saved log excerpts, an in-memory SQLite database, JSON responses and recorded stream observations. The customer confirmation is a separate entry in the timeline.

```bash
bash application-support/investigate.sh
python3 application-support/replay/check.py
```

[API analysis](api-https-json.md) · [Back to the portfolio](../README.md)
