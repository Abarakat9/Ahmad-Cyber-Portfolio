"""Reassemble exported PowerShell 4104 script blocks as inert text."""
import argparse
from collections import defaultdict
from common import rows, output

# Group fragments by host and block ID; report gaps and conflicting duplicates.
def analyze(events):
    groups=defaultdict(list)
    for r in events:
        groups[(r["host"],r["script_block_id"])].append(r)
    results=[]
    for (host,block),items in groups.items():
        parts, totals, conflicts={},set(),set()
        for r in items:
            number,total=int(r["message_number"]),int(r["message_total"])
            if not 1<=number<=total<=100000:
                raise ValueError("Invalid fragment count")
            totals.add(total)
            if number in parts and parts[number]!=r["text"]:
                conflicts.add(number)
            parts.setdefault(number,r["text"])
        missing=sorted(set(range(1,max(totals)+1))-parts.keys())
        results.append({"host":host,"script_block_id":block,"complete":not missing and not conflicts and len(totals)==1,
                        "missing":missing,"conflicting_fragments":sorted(conflicts),"reported_totals":sorted(totals),
                        "fragments":[{"number":n,"text":parts[n]} for n in sorted(parts)],
                        "text":"".join(parts[n] for n in sorted(parts)) if not missing and not conflicts and len(totals)==1 else None})
    return results

# Read 4104-only CSV exports; never execute the reconstructed content.
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    output(analyze(rows(p.parse_args().csv,("host","script_block_id","message_number","message_total","text"))))
