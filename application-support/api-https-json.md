# AS-004 · Why did a connected client get a 403?

**API troubleshooting over HTTPS** · Simulated L1 support exercise · Igor Espleter

> I can sign in. My Canadian quotes are moving, but AAPL is frozen. Should I reset my password?

**My decision** — Check the account’s US market permissions first. The service recognized the client and refused the quote request. A password reset would send the client down the wrong path.

## Read the response in context

I compared two read-only requests for the same simulated account, two seconds apart. Here’s the US exchange with only the relevant headers shown.

```http
GET /v1/quotes/AAPL HTTP/1.1
Accept: application/json

HTTP/1.1 403 Forbidden
Content-Type: application/json
X-Request-ID: sim-4011
```

```json
{
  "authenticated": true,
  "symbol": "AAPL",
  "subscriptionActive": false,
  "market": "US",
  "clientId": "CLIENT-1042",
  "error": "INSUFFICIENT_ENTITLEMENTS"
}
```

| Check | Evidence | What I could conclude |
|---|---|---|
| HTTPS | The client received an HTTP response over TLS. | This exchange reached an HTTP responder. |
| Identity | The JSON contains `"authenticated": true`. | The application recognized this session. A 403 alone would not establish that. |
| Access | The US subscription is inactive and the API reports insufficient permissions. | Compare the account’s approved rights with the permissions currently in effect. |
| Comparison | `GET /v1/quotes/RY.TO` returned 200 for the same account. The quote was one second old. | Canadian access was working at the time of the check. |

I matched each `X-Request-ID` to its entry in the [gateway timeline](replay/timeline.txt). The response does not tell me why US access is inactive. I would check the subscription history before suggesting any plan change.

<details>
<summary>Show the curl request used to inspect a replay</summary>

The local simulator chooses an example with the lab-only header `X-Lab-Replay`. Here’s the equivalent diagnostic command while it is running. The script supplies the temporary certificate and loopback URL automatically.

```bash
curl --max-time 5 --cacert "$LAB_CERT" -i \
  -H "Accept: application/json" -H "X-Lab-Replay: sim-4011" \
  "$LAB_URL/v1/quotes/AAPL"
```

The status, headers and JSON body are visible together. The [Python replay](replay/https_probe.py) saves headers and body separately to check each one.

</details>

## Reply to the customer

> Your sign-in worked, so you can leave your password as it is. I found that the service is rejecting your request for US quotes. I’m checking the permissions on your account and will update you within 15 minutes, even if I’m still investigating.

## Try the checks

Read the [four JSON exchanges](replay/exchanges.json) and decide which of the two successful AAPL responses contains a current price. Use the observation time in each example.

From the repository root, run the offline check with Python 3.9 or later. On Windows, use `py` in place of `python3` if needed.

```bash
python3 application-support/replay/check.py
```

For a real HTTPS exchange with a **local simulator**, use the optional mode below. It needs curl and OpenSSL 1.1.1 or later. The [replay server](replay/https_probe.py) binds to the loopback address, creates a temporary test certificate and exits after the checks. Curl verifies the certificate for each request. No account, API key or external data feed is needed.

```bash
python3 application-support/replay/check.py --https
```

[Next · Verify recovery in AS-005](complete-incident.md) · [Portfolio](../README.md)
