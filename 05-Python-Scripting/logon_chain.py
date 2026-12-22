"""Find repeated Windows logon failures followed by a success."""
import argparse
from collections import defaultdict, deque
from datetime import timedelta
from common import rows, timestamp, output

# Group by identity, source IP and host. Match only preceding failures in the window.
def analyze(events, threshold=10, minutes=10):
    if threshold < 1 or minutes <= 0:
        raise ValueError("Threshold and window must be positive")
    failures, findings, excluded = defaultdict(deque), [], 0
    for row in sorted(events, key=lambda r: timestamp(r["timestamp"])):
        key = tuple(row[k].strip().casefold() for k in ("domain", "account", "source_ip", "host"))
        if any(not v or v == "-" for v in key[1:]):
            excluded += 1
            continue
        time = timestamp(row["timestamp"])
        queue = failures[key]
        while queue and time - queue[0] > timedelta(minutes=minutes):
            queue.popleft()
        if row["event_id"] == "4625":
            queue.append(time)
        elif row["event_id"] == "4624":
            if len(queue) >= threshold:
                findings.append(dict(zip(("domain","account","source_ip","host"), key),
                                     failures=len(queue), first_failure=queue[0], success=time))
            queue.clear()
    return {"findings": findings, "excluded_rows": excluded}

# Read a CSV export and print review leads (not confirmed compromises).
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--threshold", type=int, default=10)
    p.add_argument("--minutes", type=float, default=10)
    a = p.parse_args()
    output(analyze(rows(a.csv, ("timestamp","event_id","domain","account","source_ip","host")), a.threshold, a.minutes))
