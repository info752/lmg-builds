# LMG Weekly Link Sweep – release notes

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
