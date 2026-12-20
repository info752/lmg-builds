#!/usr/bin/env python3
"""Admin load budget for LMG plugins (Gunnar, 20 Dec 2026: "plugins should not add substantial load times in admin";
benchmark: Rank Math, "big dev, little friction", ~0.2 s per admin page for Free + Pro).

Budget per plugin, on every admin screen that is not the plugin's own:
  - at most 20 ms (file load + all its hook callbacks, warm run)
  - at most 5 database queries
  - no call to another site or service while the page loads (do it in cron, or after the page has opened)
On its own screens a plugin may use up to 300 ms; anything slower loads after the page has opened.

Input: a results folder from the admin-load profiler (tools/admin-load on the Mac, run_admin_load.sh), one
subfolder per site with <screen>-<run>.json. Runs 2 and 3 are the warm runs; run 1 shows cold-cache pauses.
Usage: python3 tools/check_admin_budget.py RESULTS_DIR [--plugin lmg-translator] [--all-plugins]
Exit 1 if any checked plugin is over budget.
"""
import json, glob, os, sys, re, statistics as st, collections

MS, Q = 20.0, 5
args = sys.argv[1:]
root = args[0]
only = args[args.index('--plugin') + 1] if '--plugin' in args else None
allp = '--all-plugins' in args
fail = False
for site in sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))):
    runs = {}
    for p in glob.glob(os.path.join(root, site, '*.json')):
        k = os.path.basename(p)[:-5]
        if 'nolmg' in k or 'noplugins' in k: continue
        try: runs[k] = json.load(open(p))
        except Exception: pass
    if not runs: continue
    meta = next(iter(runs.values())).get('plugins', {})
    per = collections.defaultdict(lambda: collections.defaultdict(list))  # owner -> screen -> [(ms,q)]
    http = collections.defaultdict(list)
    for k, r in runs.items():
        m = re.match(r'(.+)-(\d+)$', k)
        if not m: continue
        screen, n = m.group(1), int(m.group(2))
        tot = collections.defaultdict(lambda: [0.0, 0])
        for name, ms in r.get('inc', []):
            tot[name.split(':', 1)[1]][0] += ms
        for o, v in r.get('own', {}).items():
            tot[o][0] += v['ms']; tot[o][1] += v['q']
        if n >= 2:
            for o, v in tot.items(): per[o][screen].append(v)
        for h in r.get('http', []):
            http[h['owner']].append((screen, n, h['url'], h['ms']))
    print(f"\n== {site}  (budget: {MS:.0f} ms, {Q} queries, no outside calls per admin page)\n")
    rows = []
    for o, scr in per.items():
        if not o.startswith('plugin:'): continue
        pm = meta.get(o, {})
        if only and o != 'plugin:' + only: continue
        if not only and not allp and not pm.get('lmg'): continue
        worst_ms = max(st.median([x[0] for x in v]) for v in scr.values())
        worst_q = max(st.median([x[1] for x in v]) for v in scr.values())
        calls = http.get(o, [])
        over = worst_ms > MS or worst_q > Q or calls
        fail |= bool(over)
        rows.append((worst_ms, o, pm.get('ver', ''), worst_q, calls, over))
    for worst_ms, o, ver, worst_q, calls, over in sorted(rows, reverse=True):
        flag = 'OVER ' if over else 'ok   '
        extra = f"; outside calls: {len(calls)} e.g. {calls[0][2]} {calls[0][3]} ms ({calls[0][0]})" if calls else ''
        print(f"{flag} {o[7:]} {ver}: worst screen {worst_ms:.1f} ms, {worst_q:.0f} queries{extra}")
sys.exit(1 if fail else 0)
