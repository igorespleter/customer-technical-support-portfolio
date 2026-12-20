#!/usr/bin/env bash
# Read the two local excerpts from the simulated incident. No live service required.
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

# Fixed-width HH:MM:SS, UTC, all from the same day.
start=15:30:00
end=15:35:00
client=CLIENT-1042

printf '%s\n' 'Service journal near the first report (UTC)'
cat journal.txt

printf '\n%s\n' "Client activity for $client from $start up to $end UTC"
awk -v start="$start" -v end="$end" -v client="$client" '
    $1 >= start && $1 < end && $3 == client
' application.txt

# A rejected symbol subscription and a market-level denial are different log events.
printf '\n%s\n' 'US market denial lines per client'
awk -v start="$start" -v end="$end" '
    $1 >= start && $1 < end && $2 == "ERROR" &&
    $4 == "US_EQUITIES" && $5 == "Access" && $6 == "denied" {print $3}
' application.txt | sort | uniq -c

printf '\n%s\n' "Rejected symbols for $client"
awk -v start="$start" -v end="$end" -v client="$client" '
    $1 >= start && $1 < end && $3 == client &&
    $5 == "Subscription" && $6 == "rejected" {print $4}
' application.txt | sort -u
