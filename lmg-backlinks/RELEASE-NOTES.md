# LMG Backlinks – release notes

For G and the editors. Newest first.

## 1.0.0 – 6 Dec 2026

### New
- **Backlinks monitor** under LMG SEO → Backlinks (or Tools → Backlinks if LMG SEO is not installed). Shows which other sites link to us, what is new, what was lost, and which links land on our dead pages. Free sources only, no paid service.
- **Three sources:**
  1. **Visits from links.** When a reader arrives by clicking a link on another site, that site is listed. Search engines, our own pages and logged-in editors are left out. Social sites and our own network sites are kept apart. No IP addresses or cookies are stored. Many sites only pass on their domain, so those rows say "page not known".
  2. **Search Console import.** Search Console → Links → Export external links → Latest links → Download CSV, then upload the .zip as it is (Import & add). "Top linking sites" and the top linked pages table can be uploaded the same way.
  3. **Daily link check.** Opens 25 linking pages a day and confirms the link is still there. It records the link text, nofollow/sponsored, and whether our page is live, redirects or is dead (404). "Check links now" runs 8 at once.
- **Tabs:** Overview (counts, by section, sources), Links (filter Live / New / Lost / Not checked, search), Linking sites, Our linked pages (grouped by top category, plus Google's top linked pages), To fix (links that land on our 404s, and lost links), Import & add (add a link by hand, for example one a partner just confirmed), Settings (visits on/off, daily check on/off, extra domains, ignore list).

### What you do
- First install: Plugins → Add New → Upload Plugin → lmg-backlinks-1.0.0.zip → Activate (traveltalk.dk first). After that, updates come through LMG Updater.
- Then import the Search Console "Latest links" export once. Visits are collected by themselves from now on.

### Good to know
- Walked end to end in a local WordPress: visits from links (full address and domain only, a 404 landing), Search Console zip and CSV imports, add by hand, Check links now, Check now on one row, a lost link coming back, Ignore site, Remove, Settings.
- If LiteSpeed "delay JS" is on, a visit is recorded when the reader first scrolls or taps. That is fine for this purpose.
