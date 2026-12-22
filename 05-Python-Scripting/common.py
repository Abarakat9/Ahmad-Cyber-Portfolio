"""Shared CSV, timestamp and JSON helpers for the offline security scripts."""
import csv
import json
from datetime import datetime, timezone
from pathlib import Path

# Validate the input schema before any analysis.
def rows(path, required):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = set(required) - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        return list(reader)

# Normalize timezone-aware event timestamps to UTC.
def timestamp(value):
    event = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if event.tzinfo is None:
        raise ValueError("Timestamp must include a timezone: " + value)
    return event.astimezone(timezone.utc)

# Keep structured results easy to inspect or redirect to a file.
def output(value):
    print(json.dumps(value, indent=2, default=str))
