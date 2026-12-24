# LMG Sweep – release notes

## 1.7.0 – 24 December 2026

### New
- **Every finding says who can fix it.** "Claude, you approve" means the fix is made and waits for your yes. "Only you" means Claude cannot do it, and says why.
- **Suggested fixes, old and new side by side.** Press **See the suggested fix** on a post, or **Show the suggestions for all posts** on a group. For each one: **Approve**, **Change the words first**, or **Leave it as it is**.
- **What Claude can suggest:** a translation of text, short lines and picture texts in the wrong language; a dead link pointed at the page's new address, or taken off with the words kept; empty links; broken boxes; staff names; leftover notes and filler text; Russian look-alike letters; menu links that take a detour.
- **Picture texts that do not fit the picture.** Press **Let Claude look at the pictures** and it reads the pictures and their texts, 10 posts at a time, and suggests a text that fits.
- **Undo** on every change, right away or later under "Changes made with Sweep".

### Changed
- Codes such as [video …] and web addresses no longer count as English text (the Tour de France post).

### What you do differently
- After updating, press **Check content now** once in Tools → Sweep.

### Good to know
- Nothing changes by itself. The weekly check still only reads. A post changes only when you press Approve, one post at a time.
- "Approve all" takes only the ones shown on the screen. A fix that removes words, or where a number differs, is always approved by itself.
- A translation that loses a link, picture or code is thrown away and shown as "Only you".
- If the post has changed since the suggestion, or is open in the editor with someone else, nothing is saved.
- Pages made in Elementor are "Only you": change them there.
- Translations and the picture check use the Generator's Claude key. The other suggestions cost nothing.

## 1.6.2 – 24 December 2026

### New
- **New name: Sweep.** LMG Weekly Link Sweep is now LMG Sweep in the plugin list, and Tools → Link sweep is now Tools → Sweep. It finds more than links: English text, leftover notes, broken boxes and traffic problems too.

### What you do differently
- Look for **Sweep** under Tools. Old bookmarks still work.

### Good to know
- Only the name changed. The checks, reports, settings and weekly schedule are the same.
- Older notes below still say "Link sweep".

## 1.6.1 – 23 December 2026

### New
- **Error messages printed by a plugin are found.** The check read only the saved text, and some error messages appear first when the page is shown. On traveltalk.dk it said 0, while two Mallorca posts show "TravelTalkBook: Could not connect to database" to readers.
- **Filler text left in the page**: "Lorem ipsum", the example text of a page builder.
- **Links with a missing slash after the site's name** (www.traveltalk.dktravel-agency/…) are listed as dead at once, with the reason.

### Fixed
- **The dead link test got stuck.** One link with a missing slash made it believe the site was not answering, so it paused for 6 hours, again and again. An address without a clear answer now goes to the back of the queue, and the line says which address caused a pause and until when.

### What you do differently
- After updating, press **Check content now** once in Tools → Link sweep.

### Good to know
- The check still changes nothing in your posts.
- To find plugin messages it runs each kind of plugin code in the texts once, as a visit to the page would. That can make the check a little slower, at most about a minute.
- The dead link test is slow on purpose: 8 addresses every 15 minutes. 200 addresses take most of a day.
- Tested in a local WordPress with made-up posts and answers. Not yet run on the live sites.

### Older content
- Applies automatically to all published texts, old ones included, at the next check.

## 1.6.0 – 23 December 2026

### Why
- The "leftover AI/SEO note" fix of 1.4.0 took plain numbers in tables for notes. On 21 December it removed 147 real numbers from ten posts on traveltalk.dk, and 8 real pieces from posts on worldsporttalk.com. A tool that changes a site must be right every time, and judging language or notes never is. So the Content check no longer changes anything.

### Changed
- **The Content check is a report. It cannot change a post.** Gone: the fix buttons, "Fix all", "Translate into Danish" and "Translate all in this post" (1.5.0 was never released). You make changes yourself with **Edit**.
- **Regret stays** for fixes made by 1.4.0, under "Changes made by the old fix buttons". It now puts a piece back only where today's text shows exactly where it was; otherwise it does nothing and says so.
- **One line per post, in groups**, instead of one line per paragraph: mostly in another language, some paragraphs, picture texts, short lines.
- Each group says how sure it is. **Fact** is true by construction. **Look** is a judgement: you decide.
- "It's fine" is now called **Meant to be so**. It hides the line; the post is not touched.
- Numbers are never notes, and nothing inside a table is. Ordinary sentences starting with "Here is the…" or "Sure," are no longer notes either.
- Pages in a language folder (/fi/, /se/, /no/) are checked against that language.

### New
- **Error message shown to readers**: a plugin's technical message in the text.
- **Words with look-alike letters**: Russian letters inside ordinary words.
- **Maybe pasted from Google Translate**: the text carries the invisible mark such text often has.
- **Main picture used more than once**, with the picture and its own name, so you can see if it fits.
- **Dead links are tested on the site itself**, slowly and in the background: 8 addresses every 15 minutes, one at a time. A link is called dead only after two "not found" answers. If the site is busy, the test stops for 6 hours.

### What you do differently
- Press **Check content now** once. The old list is not shown any more.

## 1.4.0 – 19 December 2026

### New
- **Content check**, at the top of Tools → Link sweep. Once a week (and with "Check content now") it reads every published text and lists what readers should never see:
  - **Wrong language**: a paragraph, heading, list line or SEO description that is not in the page's language (English left in Danish "Den store migration"). Translations are checked against their own language.
  - **Leftover AI/SEO notes**: "URL: /migration/", "Parent cluster:", "These links strengthen the SEO cluster", "Schema Markup", "Meta description: …", a lone "2" and the like.
  - **Staff names** in titles, SEO titles, headings and link texts ("Mio" in a Læs også link). The names are set under "Names that must never be shown to readers" (Mio to start with).
  - **Broken boxes**: a questions, facts or "who takes you there" box that lost its start or end, or is empty.
  - **Dead links**, from the weekly link report, with a button to Link repair.
- **A fix button on every line**, showing what it will do: Remove it, Remove those lines, Take "Mio" out (with the new wording shown), Change the link text, Remove the stray marker, Translate into Danish (done by the Generator). "Fix all" for notes, names and boxes. "It's fine" hides a line for good while the text stays the same.
- **Regret** under "Fixed lately" takes a fix back. Every fix keeps a copy of the field as it was, and WordPress keeps a revision.
- A red line on the Dashboard and Plugins screens while broken boxes, notes or staff names are listed.
- The same check shows in the Generator's Structure step (Generator 2.32.3), so it is caught before a text is published.

### What you do differently
- After updating, press "Check content now" once. Then fix from the top: red lines first.
- Wrong-language lines are fixed one by one, because each is translated. Where the English text only repeats a Danish paragraph already there, use Edit and delete it instead.

### Good to know
- It reads the database only, with no page requests, so it cannot slow the sites.
- Nothing is ever changed by the weekly run. Only a button you press changes text, and only the piece shown.
- Pages built with Elementor are listed but fixed in Elementor.
- Danish, Norwegian and Swedish look alike, so a Danish paragraph in a Norwegian translation is only caught when it is clearly Danish.
- Tested in a local WordPress with a copy of the "Den store migration" faults, a Mio title and link, a broken and an empty box, a Gutenberg note block and a clean classic text (no false alarms): every button pressed twice, the screen reopened, Regret pressed twice. Not yet run on the live sites.

### Older content
- The first check lists everything already on the site, old posts included.

## 1.3.1 – 18 December 2026

### New
- **Links to pictures and files that exist no longer count as dead.** The checker looked up every link as if it were a page, so a link to an existing picture or PDF was reported as "page does not exist" (107 of the 836 dead links on traveltalk.dk on 14 December). A link to a file is now checked on disk: present = fine, missing = "Missing pictures or files".
- **The link checker ships inside the plugin**, so every site gets the same, fixed version through LMG Updater. Until now it was a separate file placed on each server by hand, so sites without it got no link report at all.
- **"Check links now"** under "Links inside posts and pages" runs the link check straight away instead of waiting for Monday. It reads the database only, with no page requests, so it doesn't load the site.

### What you do differently
- After updating, press "Check links now" to see the corrected numbers.

### Good to know
- Tested in a local WordPress: a link to an existing picture (two spellings) is not flagged, a missing PDF and a missing picture show under "Missing pictures or files", a dead page link still shows as dead. Not yet run on the live sites.

### Older content
- The next check counts all existing posts and pages again, so last week's number will drop on the first run.

## 1.3.0 – 18 December 2026

### New
- **Every address in the report is clickable.** In Traffic health (findings, details and fixes) and in "Posts to fix first", each address opens in a new tab, so you can click it and see for yourself whether it is broken, missing or forwarding.
- **Each post lists all its problem links**, not just the first three: dead links, outside sites that don't answer, missing images, link text with no address, empty links and detours, each with the link text and the address it points to. Short lists open by themselves; longer ones open with one click ("N links to check").
- Addresses the checker stored without the site name (e.g. /europa/italien/cinque-terre/) are opened on this site.

### What you do differently
- Click an address to check it. "Edit" next to the post still opens the post to fix it.

### Good to know
- Includes 1.2.1 (busy server counted as untested, page/category name twins), which was never merged on its own.
- Tested in a local WordPress with a seeded report: all 11 addresses open in a new tab, the post title opens the post, Edit opens the editor. Not yet tested on the live sites.

### Older content
- Shows on the next visit to Tools → Link sweep; the last report is reused, nothing needs to run again.

## 1.2.1 – 15 December 2026

### New
- **"Server busy" is no longer a fault.** When the site answers "busy" (508, 503 or 429) during the check, the check waits a few seconds and tries once more. If it is still busy, the address goes on a separate "Could not be tested" note instead of being called a forwarding or a broken sitemap. Until now, a busy moment showed up as false alarms, for example 6 "language links point to forwarding addresses" on traveltalk.travel and "the sitemap does not open" on worldsporttalk.com.
- **Same name on a page and a category** (was "Same destination has two hub pages"). The check now flags a pair only when the page and the category also have the same name, e.g. a page "Italien" and a category "Italien". A category that already has its own name, such as "Rejser til Italien", counts as solved. The list shows every pair, not just the first 25, with the number of articles in each category, biggest first.
- The advice now follows what was agreed on 14 December: keep both. The page stays the guide named after the place. Rename the category to "Rejser til …" (Danish sites) or "Travel to …" (English sites) under Posts → Categories → Name. The address does not change.

### What you do differently
- Nothing new. If a "Could not be tested" note shows up week after week, tell us: it can mean the hosting plan is hitting its limits.

### Good to know
- A run can take a little longer on a busy day, by up to a few seconds per busy address.
- Tested in a local WordPress: a busy sitemap is reported as untested, a page and category both called "Italien" are flagged, and a page "Spanien – Rejseguide" next to a category "Rejser til Spanien" is not. Not yet tested on the live sites.

### Older content
- Applies from the next run: press "Run health check now" under Tools → Link sweep to see the new lists straight away.

## 1.2.0 – 12 December 2026

### New
- **Traffic health**: a weekly check of what can hold traffic, or the counting of it, back. It sits at the top of Tools → Link sweep, runs with the weekly sweep (Monday night, in each site's own slot), and has a "Run health check now" button.
- Each finding is marked **Fix now**, **Fix soon**, **OK** or **Note**, with what it means and how to fix it. Worst first.
- What it checks:
  - Google may index the site (search engine setting, maintenance mode, robots.txt).
  - Only one address answers: www/no-www and http forward to the real address, also through the QUIC.cloud cache (the cause of the .dk cookie banner repeat).
  - Front page and sample pages: exactly one H1, a canonical, no noindex, language links (hreflang) that reach a real page.
  - Tracking: the cookie banner, Burst or the Google Analytics tag held back by LiteSpeed until the first click; missing Google Consent Mode; more than one Google tag (risk of double counting).
  - Sitemap: sampled addresses must answer 200 on the site itself (not forward, not fail).
  - Speed: server answer time, uncached and cached, and page weight for the front page and sample pages, with last week's figure.
  - Two hubs for one destination: a page and a category with the same name, both open to Google.
  - Broken internal links and forwardings, from the weekly link report, with the trend from last week.
  - Not-found addresses hit this week (Rank Math 404 monitor), and which of them we link to ourselves.
  - Housekeeping: a very large debug.log, and LiteSpeed delaying Complianz without LMG Consent Keeper.
- A red line on the Dashboard and Plugins screens while a "Fix now" item is open.
- "Last weeks" table: red/amber counts, dead links, server time and 404 hits for the last 12 runs.

### What you do differently
- Look at Tools → Link sweep on Monday morning. Fix the "Fix now" lines first.

### Good to know
- It fetches about 30 of the site's own pages, one at a time with a pause between, and never crawls the site, so it cannot slow it down.
- Where the server cannot reach its own public address through QUIC.cloud, the address check says "not tested" instead of guessing.
- Tested in a local WordPress (delayed banner and GA tag, two Google tags, missing canonical, broken language link, page and category with the same name). Not yet tested on the live sites.

### Older content
- Nothing to catch up: the first run reads the site as it is now.

## 1.1.0 – 6 December 2026

### New
- The weekly link check now also checks every link in the site's menus: the header menu, the phone menu, the footer and any other menu.
- A menu link is flagged as **Dead** when it leads nowhere (the page was deleted or unpublished, or nothing exists at the address), and as a **Detour** when it works but goes through a forwarding or an old address.
- New page under Tools → Link sweep. It shows the menu check, and the result of the weekly check of links inside posts and pages, which until now was only saved to a file nobody saw. The worst posts come first, each with an Edit button.
- A "Check menus now" button runs the menu check straight away, for example right after you edit a menu.

### What you do differently
- Open Tools → Link sweep after the weekly run (Monday morning) or after editing a menu.
- For a menu problem, click "Edit menu", then point the menu item at the page itself, or at the final address shown.
- Detours inside posts can still be fixed in bulk under Tools → Link repair.

### Good to know
- The check reads the site's own database and forwarding list. It never loads pages over the internet, so it cannot slow the site down.
- It checks addresses on the site itself. Menu links to other sites (for example from traveltalk.dk to traveltalk.travel) are not checked.
- An old address that is no longer linked anywhere but still exists in someone's browser or bookmarks (as with the old Europa hub address on 6 December) is not something a menu check can see. That case is covered by the 404 list in Rank Math and by Link repair.
- Tested in a local WordPress with a deleted page, an unpublished page, a forwarding, a forwarding to a missing page and a dead address in a menu. Not yet tested on the live sites.

### Older content
- Applies automatically from installation on. The menu check runs the first time with the next weekly sweep, or at once when you click "Check menus now". The weekly report of links inside posts and pages shows the most recent run, so nothing needs a catch-up.
