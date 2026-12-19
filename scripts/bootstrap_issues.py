"""Create initial GitHub issues using an authenticated gh CLI. Dry-run by default."""
import argparse
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
tickets = json.loads((root / "project/backlog.json").read_text())
p = argparse.ArgumentParser()
p.add_argument("--repo", required=True, help="Explicit OWNER/REPO destination")
p.add_argument("--apply", action="store_true", help="Actually create labels and tickets")
args = p.parse_args()
if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo):
    p.error("Use OWNER/REPO")
if not args.apply:
    print(f"DRY RUN: {args.repo}, {len(tickets)} tickets. No GitHub changes.")
    for t in tickets:
        print(t["id"], t["sprint"], t["status"], t["title"])
    raise SystemExit(0)

def gh(*argv):
    return subprocess.run(["gh", *argv, "--repo", args.repo], check=True, text=True, capture_output=True).stdout
# Add only missing labels. Existing repo labels and existing issues are not overwritten.
colors = {"backlog":"64748b","ready":"0e8a16","in-progress":"1d76db","review":"5319e7","blocked":"b60205","done":"0e8a16"}
labels = {f"status:{name}":color for name,color in colors.items()}
labels.update({f"sprint:S{i:02d}":"bfe5bf" for i in range(1,7)})
labels.update({"priority:P0":"b60205","priority:P1":"fbca04","training":"c5def5"})
existing_labels = {x["name"] for x in json.loads(gh("label","list","--limit","500","--json","name"))}
for name, color in labels.items():
    if name not in existing_labels:
        gh("label","create",name,"--color",color)
existing = json.loads(gh("issue","list","--state","all","--limit","500","--json","title,number,url"))
known = {x["title"].split(" ",1)[0]:x["number"] for x in existing}
for t in tickets:
    if t["id"] in known:
        print("SKIP existing", t["id"], known[t["id"]])
        continue
    dep_links = ", ".join(f"#{known[d]}" if d in known else d for d in t["depends_on"]) or "None"
    body = f"## Business goal\n{t['business_goal']}\n\n## Deliverable\n{t['deliverable']}\n\n## Acceptance criteria\n{t['acceptance']}\n\n## Dependencies\n{dep_links}\n\n## Estimate\n{t['estimate_hours']} hours (planning estimate)\n\n## Interview drill\n{t['interview_drill']}\n\n## Evidence\nAttach actual commit, PR, test output and reviewer decision.\n"
    cmd=["issue","create","--title",f"{t['id']} {t['title']}","--body",body,"--label",f"training,status:{t['status']},priority:{t['priority']},sprint:{t['sprint']}"]
    if t["id"] == "FDE-001":
        cmd += ["--assignee","@me"]
    url=gh(*cmd).strip()
    known[t["id"]]=int(url.rstrip("/").split("/")[-1])
    print("CREATED",t["id"],url)
