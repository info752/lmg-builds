# lmg-builds

Finished plugin builds for Leisure Media Group sites, read by LMG Updater. Builds only: no content, briefs or keys.

`manifest.json` lists which version of each plugin should run on which site, with a SHA-256 fingerprint per zip.

Since 25 Nov 2026 (LMG Updater 1.2.0) the list holds every Leisure Media Group plugin. Entries with a zip and fingerprint are offered as updates; entries without a zip are watched only (Tools → LMG Updates shows where they run, nothing is offered). Keys starting with `name:` are found on each site by the plugin's name.

Rule: every build handed to G goes into this list in the same turn, so the list is never behind the sites.

Rule (14 Dec 2026): a new version lists all five sites (traveltalk.dk, traveltalk.travel, winetalk.dk, worldsporttalk.com, think-smarter.net), so one merge offers it everywhere and nothing is uploaded by hand. A plugin that belongs to fewer sites carries `"site_only": "reason"` in its entry. `tools/check_manifest.py` checks this on every pull request (Manifest check) and fails a release that skips a site or drops one. vacation-talk.com (21 Dec 2026) is opt-in per plugin: a plugin may list it, none has to, so LMG tools reach it one at a time (Gunnar wants its admin kept light). Since 22 Dec 2026 it lists the LMG plugins already installed there (LeisureIntel, LeisureSocial and others), plus Link Repair, Rank Math Keywords and TT Admin Speed Fix as optional installs. BuildTrip (own settings there) and Rejsefilm are left out until checked.


## Admin load budget (Gunnar, 20 Dec 2026)

"Plugins should not add substantial load times in admin." Benchmark: Rank Math, a big plugin with little friction (about 0.2 s per admin page, Free + Pro).

On every admin screen that is not its own, an LMG plugin may add at most **20 ms** and **5 database queries**, and it may **never call another site or service while the page loads**. That work goes to WP-Cron, or loads after the page has opened. On its own screens the limit is 0.3 s, and anything slower loads after the page has opened.

Before a release that touches admin code is listed, run the admin-load profiler on one site (Mac: `bash tools/admin-load/run_admin_load.sh dk`, read-only, over SSH), then `python3 tools/check_admin_budget.py <results dir> --plugin <slug>`. A plugin marked OVER is not listed until it is fixed. To test a new build before installing it, swap it in for the profiler process only (`run-swap.sh`), and block its version-change purge while you do.
