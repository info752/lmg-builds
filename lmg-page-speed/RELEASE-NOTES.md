# LMG Page Speed release notes

## 1.2.4 (14 December 2026)

### New
- **Visitor statistics start after the page shows.** On a phone, the .dk front page's top picture arrived in 0.2 seconds but was only shown after about 4.5 seconds, because the phone first ran scripts. The biggest of these was Burst Statistics (up to 1.2 seconds per page view). Burst's script now starts once the page has loaded and the phone has a free moment (at most 2 seconds later). It works the same on every site where Burst runs.

### What you do differently
- Nothing. The fix can be switched off under Tools → LMG Page Speed → "Visitor statistics start after the page shows".

### Good to know
- Burst still counts visits. A visitor who leaves within the first second or two may be missed, so Burst's numbers can drop very slightly. Google Analytics is not affected.
- Burst still waits for the cookie consent exactly as before.
- Tested in a browser on a copy of the .travel front page: Burst's script starts after the page has loaded and sets itself up in the same way as without the fix. The gain on a phone has not been measured on the live site yet (expected: the top picture shows up to about a second sooner).

### Older content
- Applies automatically from installation on, on every page.

## 1.2.3 (13 December 2026)

### New
- **Host limit (508) shown in red.** When the host answers "resource limit reached" (508), Google and other crawlers can get the same answer at that moment. Ahrefs found three .travel guides with a 508 on 13 December. The warm-up now notes every page where it met that answer, with the time, and shows them in red under Tools → LMG Page Speed and in the daily speed check.
- **The warm-up makes room.** When the host's limit is reached, the warm-up stops at once and rests for 30 minutes, so visitors and Google get the room. It also takes a slightly longer pause between pages. After a whole-cache clear, it re-warms 40 pages every 3 minutes (was 60 every 2 minutes).
- **"What cleared cached pages".** A new list on the settings page, also summed up in the daily check, shows every time a plugin or WordPress told the cache to clear pages, which plugin asked, and whether it cleared the whole cache. On traveltalk.travel the cache goes cold every hour or two without any whole-cache clear being seen, and this list will show who does it. If it stays empty while pages still go cold, the host is emptying the cache, and that question goes to Hostinger.

### What you do differently
- Nothing. After a day, look at "What cleared cached pages" under Tools → LMG Page Speed (or send Claude a screenshot).

### Good to know
- The server's own visitor logs are only in Hostinger's panel, so the plugin cannot see 508s that Google or Ahrefs got. It only sees the ones the warm-up meets itself. For Google, Search Console → Settings → Crawl stats → "By response" shows any 5xx answers over the last 90 days.
- A page that is in the cache is served without starting WordPress, so it never hits the limit. Keeping pages cached is therefore the best protection against 508s.
- Tested on a local test site: the 508 stop and rest, the red list, the cache-clear list and the daily check. Not yet tested on the live sites.

### Older content
- Applies automatically from installation on. The cache-clear list starts empty and fills from then on.

## 1.2.2 (13 December 2026)

### New
- **Fast catch-up after the whole cache is emptied.** LiteSpeed empties the whole page cache every time a plugin or theme is updated (on traveltalk.dk also every time a post or page is saved). Until now the warm-up carried on at its normal pace, so on a day with many updates most pages stayed slow. Now the plugin notices each full clear and re-warms the whole site from the top: 60 pages every 2 minutes until it has been round once. That is about an hour on traveltalk.travel and a few hours on traveltalk.dk.
- **Pages that forward elsewhere are skipped.** Some translations live on one site but forward visitors to the other (for example the Swedish, Norwegian and Finnish ones on .travel, and the German and English ones on .dk), and some language section pages forward to the language front page. The warm-up counted each of these as an error. It now leaves out pages that belong to another site, and pages that forwarded are left out for a week before it tries them again.
- **Clearer report.** "Blocked by the host's browser check" now really means that. When the site was closed for a moment during a plugin update, or the host's limit for the site was reached, the report says "Site briefly closed", which needs nothing from you.
- **Gentler on the server.** A short pause between pages, and a run stops after the site says "busy" three times, then tries again later.

### What you do differently
- Nothing. Tip: installing plugin updates in one go, once a day, keeps the site fast for longer, because each update empties the cache.

### Good to know
- Tools → LMG Page Speed now shows when the whole cache was last emptied and whether a catch-up is running. The daily check lists how often the cache was emptied in the last 24 hours, and does not raise the warm-up pace when the cache was emptied shortly before the check (a cold result is then expected).
- Tested on a local test site: catch-up, skipping forwarded pages, and stopping when the site is busy. Not yet tested on the live sites; the first real catch-up happens when this update itself is installed.

### Older content
- Applies automatically from installation on. Nothing to catch up by hand.

## 1.2.1 (12 December 2026)

### New
- **The warm-up now runs on traveltalk.travel too.** On .travel, 1.2.0 still skipped every run as "server busy". The host doesn't let the plugin see how many processors the server has, so the plugin guessed a small server and the limit stayed too low. Where the number of processors can't be seen, the load figure is no longer used at all. The warm-up watches its own pages instead: if one takes over 10 seconds to build, it stops and tries again 10 minutes later.

### What you do differently
- Nothing.

### Good to know
- Checked on the live servers on 12 December. Pages the warm-up opens are then fast for visitors (0.09 seconds against 1.1 seconds), for both the direct route and the public address. Phones get their own cached copy, and the warm-up fills that one too.
- The settings page now says whether the processor count is known on this server.

### Older content
- Applies automatically from installation on. Within about 3 hours the warm-up has gone through all of .travel's roughly 370 pages.

## 1.2.0 (12 December 2026)

### New
- **The warm-up now really runs.** Since 1.0.0 it was skipped every time. Its "server busy" limit was set for a small server, but the Hostinger server is shared by many sites, has 64 processors and always shows a load of about 55. The limit is now counted per processor. On traveltalk.travel the first visit to a page still waited about 1.6 seconds (30 pages tested on 12 December), against about 0.35 seconds once it was cached.
- **The top picture loads first.** The first picture of the front page slider, or the picture behind an article's title, is now fetched before anything else. On the article pages the browser only found that picture after the styling had loaded, which cost up to 2 seconds on a phone.
- **Daily speed check that fixes itself.** Every morning at about 05:00 the plugin opens 10 test pages as a first visitor would. It also checks that the warm-up ran and that llms.txt works. When it helps, it adjusts its own settings: it lets the warm-up run at a higher server load, opens more pages per run when many are slow (it eases back when they are fast), and switches its own llms.txt on if there is none. The result is under Tools → LMG Page Speed → Daily speed check, with a "Run the check now" button. If problems remain that it cannot fix, the Dashboard shows a notice.
- **Rank Math's llms.txt is respected.** Where Rank Math makes its own llms.txt (as on traveltalk.dk), that file is used and the plugin's version stays out of the way.

### What you do differently
- Nothing. To see whether speed holds, look at "Daily speed check" in Tools → LMG Page Speed.

### Good to know
- The check only changes this plugin's own settings. It never touches content, other plugins or WordPress itself.
- The warm-up opens about 2,900 pages a day (20 every 10 minutes), more if the check raises it. The server is large, so this is a small extra load.
- Tested in a local WordPress: the warm-up runs, the check and its fixes work, the top-picture preload appears on saved copies of live .travel pages, and Rank Math's llms.txt is detected. Not yet tested on the live servers.

### Older content
- Applies automatically from installation on. Pages pick up the top-picture change as their cache renews, which the warm-up now does within a few hours.

## 1.1.0 (10 December 2026)

### New
- **Files for AI agents.** PageSpeed's new "Agentic Browsing" section showed two red items on traveltalk.travel. Both happened because the site jumped to the front page when asked for a file it doesn't have.
  - **llms.txt.** The site now answers /llms.txt with a short guide in the format AI tools expect: the site name and tagline, the main sections, the 40 newest articles and translations, and the sitemap. The guide renews itself when something is published.
  - **Agent manifest.** The agent manifest (ARD) now answers "not found", which is correct, because the site has no agent tools to declare. PageSpeed then marks the check as "not applicable" instead of failing it.
- **Release notes page.** There's a "Release notes" link at the top of Tools → LMG Page Speed, and a one-time notice after each update.

### What you do differently
- Nothing. To see the new file, click "See llms.txt" at the top of Tools → LMG Page Speed. To switch the agent files off, untick "Files for AI agents" there.

### Good to know
- The "Agentic Browsing" section is experimental in PageSpeed. It doesn't change the performance score or Google rankings.
- robots.txt and access for search engines and AI crawlers are not touched.
- Tested in a local WordPress: llms.txt passes the same rules PageSpeed checks (a title, links, enough text), and the manifest answers "not found". Not yet checked in PageSpeed itself on the live site.

### Older content
- Applies automatically from installation on. The llms.txt guide is built from what is already published.

## 1.0.0 (10 December 2026)

### New
- **Cache warm-up.** Every 10 minutes the plugin opens 20 pages that may not be in the page cache yet, so visitors and Google get the fast cached page. It goes in this order: the front page every time, then the most recently changed pages, then all the rest in rotation, translations included. It skips a run when the server is busy.
- **Right image first.** The logo and the pictures in the sidebar and footer (the wine ad, for example) are no longer loaded ahead of everything else.
- **No Noto Serif web font.** Only the newsletter form used this extra Google font. The form now uses the site's own font.
- **Mobile menu printed once.** The second, mobile copy of the main menu is held back until the visitor touches the page or opens the menu. A page on a phone starts with about a third fewer elements.
- **Lazy YouTube pictures.** YouTube preview pictures load when the visitor scrolls near them.
- **Sizes for .dk images (on traveltalk.travel).** Pictures that come from traveltalk.dk get their width and height, so text no longer jumps while they load. Phones get the smaller .dk versions. Each picture is measured once in the background.

### What you do differently
- Nothing. Settings are under Tools → LMG Page Speed, and each fix can be switched off there. To compare, open any page with `?lmgps_off=1` at the end of the address.

### Good to know
- Installing or updating the plugin empties the page cache (LiteSpeed does this on its own). Pages are slower for a day or so until the warm-up has refilled them, and PageSpeed scores drop for that time.
- Tested on saved copies of live .travel pages and in Chrome at phone size: the menu and its submenus work. The plugin was also tested in a local WordPress.
- PageSpeed scores move 6 to 16 points between two runs of the same page. Judge a change on several runs, not one.

### Older content
- Applies automatically to every page as its cache renews, within a day. Nothing in posts or translations is changed.
