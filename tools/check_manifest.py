#!/usr/bin/env python3
"""Release guard for manifest.json (runs on every pull request).

Rule (Gunnar, 9 + 14 Dec 2026): LMG plugins are portfolio-wide. Every entry that
gets a new version in a pull request must list all five sites, so one merge
offers the update everywhere and nobody has to upload zips by hand.
A plugin that really belongs to fewer sites says so in the entry:
    "site_only": "why it runs on these sites only"
An entry may also never lose a site it listed before without "site_only".

Usage: python3 tools/check_manifest.py [base-manifest.json]
       (with no argument it compares against git origin/main)."""
import json, subprocess, sys

ALL = ["traveltalk.dk", "traveltalk.travel", "winetalk.dk", "worldsporttalk.com", "think-smarter.net"]
# vacation-talk.com (21 Dec 2026): opt-in per plugin. Gunnar wants its admin kept light, so LMG tools go there
# one at a time; a plugin may list it, none has to.
OPTIONAL = ["vacation-talk.com"]

def load_base(arg):
    if arg:
        return json.load(open(arg))
    try:
        return json.loads(subprocess.check_output(["git", "show", "origin/main:manifest.json"]))
    except Exception:
        return {"plugins": {}}

new = json.load(open("manifest.json"))["plugins"]
old = load_base(sys.argv[1] if len(sys.argv) > 1 else "").get("plugins", {})
errors = []
for key, e in new.items():
    sites = e.get("sites") or []
    unknown = [s for s in sites if s not in ALL + OPTIONAL]
    if unknown:
        errors.append(f"{key}: unknown site(s) {unknown}")
    if e.get("site_only"):
        continue
    before = old.get(key)
    lost = [s for s in (before or {}).get("sites", []) if s not in sites]
    if lost:
        errors.append(f"{key}: drops {lost} (add \"site_only\" with the reason if that is intended)")
    changed = before is None or before.get("version") != e.get("version")
    if changed and e.get("zip"):
        missing = [s for s in ALL if s not in sites]
        if missing:
            errors.append(f"{key} {e.get('version')}: not offered to {missing}. List all five sites, "
                          f"or add \"site_only\" with the reason.")
if errors:
    print("Manifest check FAILED:\n- " + "\n- ".join(errors))
    sys.exit(1)
print(f"Manifest check OK ({len(new)} entries)")
