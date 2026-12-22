"""Group Sysmon events by host and process GUID."""
import argparse
from collections import defaultdict
from common import rows, timestamp, output

# Use stable process identities; missing GUIDs cannot safely be correlated.
def analyze(events):
    groups, unlinked = defaultdict(list), []
    for row in sorted(events, key=lambda r: timestamp(r["timestamp"])):
        event = dict(row, timestamp=timestamp(row["timestamp"]).isoformat())
        host, guid = (row[k].strip().casefold() for k in ("host","ProcessGuid"))
        if not host or not guid or guid == "-":
            unlinked.append(event)
        else:
            groups[(host, guid)].append(event)
    return {"processes":[{"host":h,"process_guid":g,"events":e} for (h,g),e in groups.items()],
            "unlinked":unlinked}

# Load the exported events with their original fields intact.
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    a = p.parse_args()
    output(analyze(rows(a.csv, ("timestamp","host","ProcessGuid","event_id"))))
