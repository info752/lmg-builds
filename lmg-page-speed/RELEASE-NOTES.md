# LMG Page Speed release notes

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
