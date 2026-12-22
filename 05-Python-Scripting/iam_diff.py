"""Compare two membership exports by stable IDs."""
import argparse
from common import rows,output

# Use stable account/group IDs, ignoring mutable display names.
def analyze(before,after,privileged):
    def memberships(records):
        return {(r["account_id"].strip(),r["group_id"].strip()) for r in records if r["account_id"].strip() and r["group_id"].strip()}
    a,b=memberships(before),memberships(after)
    return {"added":[{"account_id":u,"group_id":g,"privileged":g in privileged} for u,g in sorted(b-a)],
            "removed":[{"account_id":u,"group_id":g} for u,g in sorted(a-b)]}

# Accept explicit privileged group IDs; no automatic directory modifications.
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("before");p.add_argument("after")
    p.add_argument("--privileged",action="append",default=[])
    a=p.parse_args()
    output(analyze(rows(a.before,("account_id","group_id")),rows(a.after,("account_id","group_id")),set(a.privileged)))
