# LMG Rejsefilm – release notes

## 1.1.0 – 22 Dec 2026

**Why**
Search Console said our videos are "not on a watch page – the video is supplementary content". Google only indexes a video on a page where that video is the main thing. The front preview box and the Lens library (330 films on one page) are never that, so none of our films could be indexed.

**New**
- Every film gets its own watch page under the Lens page, e.g. `/traveltalk-lens/unknown-thailand-hidden-places-most-tourists-never-discover/`: player at the top (plain embed Google can see, no autoplay), length, date, destination tags, link to the article, the full description, 4 related films, link back to Lens. Video data (VideoObject) on each page.
- Watch pages open in **daily batches of 10** (the front preview film first, then films linked to an article, then the newest). The first 10 open on the first visit after the update. That follows the traffic rule: no mass auto pages at once. 330 films take about a month.
- Video sitemap: `/lmg-video-sitemap.xml`, added to robots.txt and to Rank Math's sitemap index. Submit it once in Search Console (Sitemaps).
- Lens: film titles link to their watch page once it is open. The front preview box and the "see the video" line under articles also go to the watch page.
- Lens page now tells Google "here is a list of watch pages" instead of carrying 330 videos it ignores.
- Articles with a written `[youtube https://…]` that showed as plain text (found on .travel "Bohol") now show the video. Only when no other plugin owns that shortcode.
- One file for all sites now (.travel's play fix in Lens reaches .dk and vacation-talk too).

**What you do differently**
- Nothing. Update, then in Search Console add the sitemap `lmg-video-sitemap.xml` on each site.
- Film list in wp-admin (Rejsefilm → All films): new "Watch page" column, a line saying how many are open, bulk actions "Open watch page now" / "Close watch page".

**Good to know**
- The front preview box will stay "supplementary" in Search Console. That is correct; the watch pages are what Google indexes. Indexing takes weeks, and Google only indexes videos on pages it already ranks.
- Turn it all off: `wp option update lmg_rf_watch off` (plugin behaves as 1.0). Change the pace: `wp option update lmg_rf_watch_per_day 5` (0 = pause).
- Tested on a local WordPress with 25 films: watch pages, redirect of not-yet-open films to Lens, sitemap (valid XML), robots line, off switch, daily batch, preview and article links, [youtube] fallback. Not tested on the live sites yet.
