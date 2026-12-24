# LMG Updater – release notes

For G and the editors. Newest first.

## 1.5.1 – 24 Dec 2026

From the night of 24 Dec: LMG Generator was put back on traveltalk.travel and worldsporttalk.com because the front page gave no answer. It still gave none with the old version back, and the Updater had not kept the reason.

### New
- **The reason is kept.** When a check fails, the log, the red notice and the e-mail say why: the error text or the HTTP code, and how many seconds it took.
- **One more try.** When a page gives no answer at all, the site is asked a third time, 30 seconds later, before the old version is put back.
- **The plugin isn't blamed when the site stays silent.** If there is still no answer with the old version back, the log says so, and that version is tried again the next nights, after the other plugins. It is held only after three such nights in a row.
- **The other plugins get their turn.** When a night run stops because the site doesn't answer, or the server cuts it off, it goes on 50 minutes later with the plugins it had not reached. If the site still doesn't answer then, they wait for the next night.

### What you do differently
- Nothing.

### Good to know
- A real error page (PHP fatal, HTTP 500) is handled as before: the old version is put back within seconds and held.
- A page that hangs because of a plugin can now stay up to about a minute longer before the old version is back.
- Versions already held stay held. This does not try Generator again on the two sites.
- It does not explain last night. It shows the reason if it happens again.
- Tested in a test WordPress with staged answers: good update, no answer that recovers, no answer three nights in a row, a run that is cut off halfway and picked up again, a plugin that hangs the front page, a PHP error, and a silent site before the later part. Not yet run on the live sites.

## 1.5.0 – 21 Dec 2026

### New
- **Night updates.** At a quiet hour (04:00 site time unless you change it) each site installs the LMG updates waiting for it, by itself, one plugin at a time. LMG Updater itself goes last.
- **Safety check after every plugin.** Before the first update the site checks its own front page and wp-admin Dashboard. After each plugin it checks both again. If either is worse (PHP fatal, error page, no answer), the old version is put back at once. You get a red notice in wp-admin, an e-mail to the site's admin address, and a line under Issues on Tools → LMG Updates on every site. That version is not tried again by night.
- **Nothing installed on a sick site.** If the front page is not healthy before the run, the site installs nothing that night and says so.
- **Night updates box** on Tools → LMG Updates: on/off, the hour, the next run, "Run the night update now" and the last runs.

### Kept
- **"Update all now"** in the yellow notice and **Update now** under Dashboard → Updates work as before, for when you need a plugin straight away. The yellow notice adds "or leave it: installs by itself at 04:00".

### What you do differently
- Update LMG Updater once on each site (Dashboard → Updates). From then on, updates arrive by themselves at night.
- A plugin that must never go in unattended can carry `"auto": false` in the list.

### Good to know
- A run that starts more than 3 hours after the quiet hour (no visits to wake WP-Cron) waits for the next night.
- Copies of the old version are kept in uploads/lmg-updater-backups/night (two per plugin, web access blocked); a broken version is moved aside there, never deleted.
- No extra load on admin pages: all the work runs in WP-Cron.
- Tested in a local WordPress 6.9: a good update installed; an update that broke the front page and one that broke only wp-admin were both put back in about 10 s with notice + e-mail; a single-file plugin updated; a sick site got nothing installed; a late run waited; the box, Save, Run now, OK-hide and on/off all walked through.

## 1.4.1 – 20 Dec 2026

### New
- **"← Go back to …" on the update screens themselves.** Dashboard → Updates, Plugins, Add Plugins and Tools → LMG Updates now show the blue Go back button at the top, and the admin bar has "← Back: …". So it also works when you press "Update now" on the Plugins page, where WordPress shows no update-done screen.
- **Pages on the site count too.** If you were reading a page on the site (admin bar showing) and then went to update, Go back takes you to that page.

### Fixed
- The remembered page is kept 12 hours, then forgotten. "Add New" and links that do something (trash, activate, links with a security code) are never remembered, so Go back never repeats an action.

### What you do differently
- Nothing. Update LMG Updater on each site.

### Good to know
- Tested in a local WordPress: post edit → Plugins → Go back, front page → Updates → admin-bar Back, Settings → LMG Updates → Updates → Plugins → Go back (lands on Settings), a real plugin update → blue Go back button on the done screen → back in the post.

## 1.4.0 – 20 Dec 2026

### New
- **"Go back" after an update.** The "Alle opdateringer er installeret" screen keeps its links (Plugins page, WordPress Updates page, front page) and now ends with a blue **← Go back to …** button. It leads to the admin page you were working on before the update, for example "Go back to Link repair". Nothing happens by itself; you press it.

### What you do differently
- Nothing. Update LMG Updater on each site. The button shows from the next update after that, once you have opened an ordinary admin page.

### Good to know
- The Updates, Plugins, plugin-install and admin-post screens are never counted as "the page you were on".
- Tested outside WordPress (the page is remembered and the button comes last in the row). Not yet tested inside WordPress itself.

## 1.3.0 – 15 Dec 2026

### Fixed
- **A plugin no longer looks absent where it actually runs.** If a plugin runs on a site that the list does not name for it, the table showed "–" and nothing was offered there (LeisureIntel 3.9.0, LMG Trends 1.1.0 and Rank Math Keywords 1.0.0 on traveltalk.travel). The cell now shows the version in orange with "not offered here – site missing from the list", and **Issues** names it.
- **"not here" now reads "not installed".** On this site's own column it has an **Install here** button: the first install comes from the list, fingerprint checked, and the plugin is left switched off until you press Activate. Other sites install it from their own LMG Updates page.

### What you do differently
- Update LMG Updater on each site (Dashboard → Updates). After that, an orange cell or a line under Issues means the list needs a site added; tell Claude.

### Good to know
- Tested outside WordPress against the live status of traveltalk.dk and .travel. Not yet tested inside WordPress.

## 1.2.1 – 26 Nov 2026

### New
- **"Go to the site's front page" after an update.** When WordPress reports an update done (plugins or themes, one or several), the screen now has a third link next to "Go to Plugins page" and "Go to WordPress Updates page": it opens the site's front page, so you can check the result straight away.

### What you do differently
- Nothing. Update LMG Updater on each site.

### Good to know
- Tested outside WordPress (syntax only). Not yet tested inside WordPress itself.

### Older content
- Not affected.

## 1.2.0 – 25 Nov 2026

### New
- **The list now covers all our plugins, not four.** Tools → LMG Updates has two tables: plugins that are **updated through the list**, and plugins that are **watched only** (the list knows which version should run, but holds no build yet). A watched plugin is never offered as an update; it only shows where it runs and in which version.
- **"🔼 newer than the list".** When a site runs a newer version than the list says, the cell turns orange. That is what happened with LMG Translator (the list said 2.17.19 while every site ran 2.21.1): the list was behind, not the sites.
- **Single-file plugins can be updated too.** These are plugins that are one file, not a folder. WordPress's own update would move them into a new folder and switch them off, so "Update all now" installs them itself. It keeps a copy of the old file first. Tools → LMG Updates → "Copies kept from single-file updates" has a **Put this version back** button for each one.
- **A build always lands in the plugin's own folder.** If a build's folder is named differently from the folder the plugin is installed in, it is unpacked into the installed folder, so the plugin stays switched on.
- **"Our plugins on this site".** At the bottom of Tools → LMG Updates: every Leisure Media Group plugin on this site, its version, whether it is in the list, and **Download a copy**. The copy is the plugin exactly as it is installed, as a zip. Send it to Claude when a plugin with no reliable copy (LeisureIntel, LeisureRelate, Brevo Bridge) is to get its next version.
- **"Update all now" in the yellow notice** now handles both kinds: single-file plugins first, then WordPress's usual update screen for the rest.

### What you do differently
1. On each site with the Updater (traveltalk.dk, traveltalk.travel, winetalk.dk, worldsporttalk.com): press **Update all now** in the yellow notice, or Dashboard → Updates → LMG Updater → Update.
2. On think-smarter.net, which has no Updater yet: Plugins → Add New → Upload Plugin → choose the zip → Install → Activate. From then on it updates like the others.
3. Look at Tools → LMG Updates once all sites run 1.2.0. Orange 🔼 cells mean the list is behind; tell Claude.

### Good to know
- **Nothing installs by itself.** As before, a person presses the button.
- Until a site runs 1.2.0, the table shows "? older Updater there" for the new rows of that site, and "Issues" says which sites still run an older Updater.
- A plugin in the list that is not on a site shows "not here". The Updater never installs a plugin that is not already there.
- The public status address still shows only the plugins in the list and their versions; nothing else.
- "Download a copy" is for administrators only and gives only our own plugins.
- **Tested:** on a test WordPress 6.9 site: a folder plugin updated through Dashboard → Updates; a single-file plugin updated through "Update all now", the old file kept and put back with the button; a build with a differently named folder landed in the installed folder and stayed active; a wrong fingerprint was refused; "newer than the list" and "watched only" showed as described; Download a copy gave a working zip. **Not tested on the live sites**, and not behind Hostinger's LiteSpeed server.

### Older content
- **Not affected.** Plugins already installed keep running; the Updater only offers newer versions from the list.

## 1.1.2 – 14 Nov 2026

### New
- **Tools → LMG Updates links to every site.** Each site's name at the top of the table opens that site's Dashboard → Updates in a new tab, and every "⏳ update waiting" does the same. Includes 1.1.1.

### What you do differently
- From the table on any one site, click the site name to go and update it.

### Good to know
- Tested: the code loads without errors. **Not tested on the live sites.**

### Older content
- **Not affected.**

## 1.1.1 – 14 Nov 2026

### New
- **New versions show at once.** GitHub's public file address kept serving the old list for more than 20 minutes after a new version was put in, so "Update all now" installed the previous version (2.17.8 instead of 2.17.9). The Updater now reads the list through GitHub's own interface, which answers within a minute; if that is busy it falls back to the old address.

### What you do differently
- Nothing.

### Good to know
- Tested: the new address returned the current list (2.17.9) while the old one still returned 2.17.8. The code loads without errors. **Not tested on the live sites.**

### Older content
- **Not affected.**

## 1.1.0 – 14 Nov 2026

### New
- **A notice at the top of every wp-admin page** when an update is waiting on that site: "LMG: 2 update(s) waiting – LMG Translator 2.17.6 → 2.17.7 · LMG Leisure Family 1.1 → 1.3" with one button, **Update all now**. No searching under Dashboard → Updates (G, 14 Nov: "I still need to know here").
- **The site notices a new list within 10 minutes** and tells WordPress at once, so the update shows straight away instead of after up to half a day. This is why LMG Leisure Family 1.3 did not show on worldsporttalk.com: the site still had the list from before WST was added.
- **"Read the list again"** also reads every site's status afresh, so old "no answer" lines disappear.

### What you do differently
- When Claude says something is in the list: open wp-admin on each site, press **Update all now** in the yellow notice. That is all.

### Good to know
- Tested on a test WordPress 6.5 in a real browser: the notice showed "LMG: 1 update(s) waiting", Update all now updated the plugin and it stayed active. **Not tested on the live sites.**

### Older content
- **Not affected.**

## 1.0.1 – 14 Nov 2026

### New
- The status address each site gives (which versions it runs) is never cached any more. On traveltalk.dk the page cache kept an old, empty answer, so the status read from outside showed nothing.

### What you do differently
- Nothing new: Dashboard → Updates → LMG Updater → Update, on each site.

### Good to know
- Tested: the code loads without errors. **Not tested on the live sites.**

### Older content
- **Not affected.**

## 1.0.0 – 14 Nov 2026

### New
- **Updates for our own plugins from one list.** Claude keeps one list of which version of each Leisure Media Group plugin should run on which site. When a new version is in the list, it shows under **Dashboard → Updates** on each site it is meant for, like any other WordPress update, with its release notes under "View version details". You press **Update**; no zip, no upload.
- **Nothing installs by itself.** A person presses Update on each site (house rule: no unattended changes to a live site).
- **Safe downloads.** Every version in the list carries a fingerprint. If a download does not match it, the update is refused and the problem is reported.
- **Tools → LMG Updates**: one table, plugin by plugin and site by site – ✅ runs the version in the list · ⏳ update waiting · ⚠️ not installed, inactive or no answer – plus a list of problems. Claude can read the same status, so you do not have to report back after an update.

### What you do differently
1. Install LMG Updater once on each site (traveltalk.dk, traveltalk.travel, winetalk.dk, worldsporttalk.com): Plugins → Add New → Upload → Activate. This is the last plugin you upload by hand.
2. When Claude says a new version is in the list: on each site, Dashboard → Updates (or Tools → LMG Updates → "Read the list again" if it does not show yet) → tick → Update.
3. Tools → LMG Updates shows where it is done.

### Good to know
- The list lives in the public repository info752/lmg-builds, which holds only finished plugin builds (no content, no briefs, no keys).
- Each site shows only the plugins and versions in the list at its own public address /wp-json/lmg-updater/v1/status – no other data.
- Single-file plugins (LeisureSocial) are not handled yet; they keep the manual upload.
- WordPress looks for updates about twice a day; "Read the list again" makes it look at once.
- Tested on a test WordPress 6.5: a new version was offered, installed through the Dashboard update route and stayed active; a download with the wrong fingerprint was refused and reported; the status address and the Tools page work. **Not tested on the live sites.**

### Older content
- **Not affected.** Plugins already installed keep running; the Updater only offers newer versions from the list.
