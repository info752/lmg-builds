# LMG Page Speed release notes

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
