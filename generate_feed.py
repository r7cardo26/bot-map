#!/usr/bin/env python3
"""Build public/feed.json from clusters.json, published_projects.json, bots_input.json.
Only names, roles, times and generic activity are emitted (no message content)."""
import json, os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
TZ = os.environ.get("BOT_MAP_TZ", "America/Lima"); ABBR = os.environ.get("BOT_MAP_TZ_ABBR", "PET")
L = lambda p: json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), p), encoding="utf-8"))
cl, projects, inp = L("clusters.json"), L("published_projects.json"), L("bots_input.json")["bots"]
byname = {b["name"]: b for b in inp}
used, groups = set(), []
def bot(b): return {"name": b["name"], "role": b.get("role"), "last_active": b.get("last_active"), "activity": b.get("activity")}
for c in cl["clusters"]:
    members = [bot(byname.get(n, {"name": n})) for n in c["bots"]]; used.update(c["bots"])
    groups.append({"id": c["id"], "name": c["name"], "bots": members})
rest = [bot(b) for b in inp if b["name"] not in used]
if rest: groups.append({"id": cl["catch_all"]["id"], "name": cl["catch_all"]["name"], "bots": rest})
now = datetime.now(ZoneInfo(TZ))
out = {"generated_at": now.isoformat(timespec="seconds"), "tz": TZ, "tz_abbr": ABBR, "clusters": groups, "projects": projects}
os.makedirs("public", exist_ok=True)
json.dump(out, open("public/feed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("feed.json:", sum(len(g["bots"]) for g in groups), "bots,", len(groups), "groups,", now.isoformat(timespec="minutes"))
