"""Replay the simulated incident locally with Python 3.9+ and SQLite."""
from datetime import datetime
from pathlib import Path
import argparse
import csv
import json
import sqlite3

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
# Exercise rule for the selected, actively updating instruments only.
MAX_AGE_SECONDS = 5


def read(path):
    return path.read_text(encoding="utf-8")


def require(test, message):
    if not test:
        raise ValueError(message)


def clock(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def sql_review():
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(read(LAB / "sample-data.sql"))
        db.execute("PRAGMA query_only = ON")
        statements = read(LAB / "investigate.sql").split(";")
        rows, groups, totals, repeats = [
            db.execute(q).fetchall() for q in statements if q.strip()
        ]
    finally:
        db.close()
    require([r[1:] for r in rows] == [
        ("US", "DENIED", "DISABLED"), ("CA", "ALLOWED", "ENABLED"),
        ("US", "DENIED", "DISABLED")], "Check the permission join")
    require(groups == [("CLIENT-1042", 2, 70), ("CLIENT-2085", 1, 90)],
            "Check client counts and response times")
    require(repeats == [("CLIENT-1042", 2)], "Check repeat denials")
    require(totals == [(3, 2, 1, 76.67)], "Check time bounds and NULL handling")
    print("SQL    3 denials | 2 clients | 1 missing reason | mean 76.67 ms")


def classify(row):
    body = row["body"]
    require(body["authenticated"] is True, "Check authentication first")
    if row["status"] == 403:
        require(body["subscriptionActive"] is False and
                body["error"] == "INSUFFICIENT_ENTITLEMENTS", "Inspect the 403 body")
        return "DENIED"
    require(row["status"] == 200 and body["subscriptionActive"] is True,
            "Unexpected status or inactive subscription")
    age = (clock(row["observedAt"]) - clock(body["quoteTime"])).total_seconds()
    require(age >= 0, "Quote is in the future. Verify clock alignment")
    return "FRESH" if age <= MAX_AGE_SECONDS else "STALE"


def api_review(exchanges):
    timeline = read(HERE / "timeline.txt").splitlines()
    outcomes = []
    for row in exchanges:
        body = row["body"]
        tag = row["headers"]["X-Request-ID"]
        require(row["path"] == "/v1/quotes/" + body["symbol"], "Symbol mismatch")
        expected = [row["observedAt"][11:19], "gateway", tag, body["clientId"],
                    body["market"], body["symbol"], str(row["status"]), body.get("error", "OK")]
        require(sum(line.split() == expected for line in timeline) == 1,
                f"Check gateway correlation for {tag}")
        state = classify(row)
        print(f"API    {tag}  {body['symbol']:<6} {row['status']}  {state}")
        outcomes.append((body["market"], state))
    require(outcomes == [("US", "DENIED"), ("CA", "FRESH"),
                         ("US", "STALE"), ("US", "FRESH")], "Review the case sequence")


def stream_review():
    expected = {("CLIENT-1042", "US", symbol) for symbol in ("AAPL", "MSFT", "NVDA")}
    expected.update({("CLIENT-1042", "CA", "RY.TO"), ("CLIENT-2085", "US", "AAPL")})
    seen = set()
    checked = clock("2026-12-18T15:44:00Z")
    for row in csv.DictReader(read(HERE / "stream.csv").splitlines()):
        key = (row["client_id"], row["market"], row["symbol"])
        first, second = [clock("2026-12-18T" + row[name] + "Z") for name in
                         ("first_quote_utc", "second_quote_utc")]
        require(key not in seen and row["subscription"] == "ACK", f"Check subscription {key}")
        require(clock("2026-12-18T15:42:00Z") < first < second <= checked and
                (checked - second).total_seconds() <= MAX_AGE_SECONDS, f"Check stream {key}")
        seen.add(key)
    require(seen == expected, "Missing or unexpected stream")
    print("STREAM 5 subscriptions acknowledged, with advancing and recent quotes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--https", action="store_true", help="Also test local TLS with curl and OpenSSL")
    args = parser.parse_args()
    sql_review()
    samples = json.loads(read(HERE / "exchanges.json"))
    api_review(samples)
    if args.https:
        import https_probe
        https_probe.run(samples)
    stream_review()
    print("Evidence checks passed. See the separate customer confirmation in timeline.txt.")
