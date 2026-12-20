# AS-002 · US quotes stopped updating

**Linux log investigation** · Simulated L1 support case · Igor Espleter

A client could sign in and still see Canadian prices change, but US quotes for AAPL, MSFT and NVDA had stopped updating. The first report came in at 15:30 UTC. I wanted to find out whether the service had stopped or the client had lost access to one market.

**Decision** — I escalated the US access failures to the team responsible for market permissions. I left the service running and kept the ticket open for verification.

## What I checked

The exercise placed the `marketdata` service on `feed-server-01`. The service was active. That told me the process was running. I still needed evidence that it was delivering prices.

I used these read-only checks in the Linux exercise. The replay below runs on the saved excerpts without requiring a server.

```bash
systemctl is-active marketdata
journalctl -u marketdata --utc --since "2026-12-18 15:29:00 UTC" \
  --until "2026-12-18 15:35:00 UTC" --no-pager
```

| UTC, 18 Dec 2026 | Evidence | Why it mattered |
|---|---|---|
| 15:29:58–15:30:01 | A scheduled permissions sync reported that it was incomplete. | I flagged the timing for investigation. |
| 15:30:02–15:30:03 | The application denied US access for `CLIENT-1042` and rejected three symbol subscriptions. | The failures matched the symbols the client reported. |
| 15:30:04 | The journal showed a failed subscription refresh. | I included the warning in my escalation. |
| 15:31:10–15:32:15 | A second client received a US denial, followed by another denial for the first client. | I widened the investigation to include both accounts. |

## How I measured the impact

From the [application excerpt](application.txt), I counted market-level denials between 15:30 UTC and 15:35 UTC, excluding the end time. I kept rejected symbols separate so I would not count the same problem several times.

```bash
awk '$1 >= "15:30:00" && $1 < "15:35:00" &&
     $4 == "US_EQUITIES" && $5 == "Access" && $6 == "denied" {print $3}' \
  application.txt | sort | uniq -c
```

```text
2 CLIENT-1042
1 CLIENT-2085
```

The [service journal](journal.txt) makes the incomplete sync worth checking. It does not establish the cause. With Canadian prices still moving, restarting a shared service could interrupt working subscriptions without addressing the denied access.

## Customer update

> Hi, thanks for confirming that Canadian prices are still updating. I found that the service is rejecting your US subscriptions. I’ve asked our market data team to check your access and will update you in 15 minutes, even if we’re still investigating.

## Handoff to L2

Please compare the last successful permissions sync with the incomplete run around 15:30 UTC. Check the US access history for both accounts and confirm whether their subscriptions should be active. Before closing, verify that the affected symbols receive fresh quotes, Canadian data still updates and the client confirms recovery.

## Reproduce the log review

From the repository root, run `bash application-support/investigate.sh`. The [script](investigate.sh) reads the two simulated excerpts locally and lists the three rejected symbols. It makes no service changes.

[Continue to the SQL investigation](sql-access-review.md) · [Back to the portfolio](../README.md)
