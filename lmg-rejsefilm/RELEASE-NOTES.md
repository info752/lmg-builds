# LMG Rejsefilm – release notes

## 1.1.2 – 23 Dec 2026

**New**
- The video sitemap, lmg-video-sitemap.xml, now opens. In 1.1.1 it answered "page not found" on all three sites, because Rank Math handles every address that ends in -sitemap.xml and took ours too.
- The video sitemap is never served from a saved copy, so the films that open each day are in it at once.
- Saved copies of Lens and the front page are cleared when the update is installed.
- Film pages: more space between paragraphs, and the link back to the library simply says "All videos".

**What you do differently**
- Add lmg-video-sitemap.xml under Sitemaps in Search Console on each site, once this version is installed.

**Good to know**
- Tested on a local WordPress with Rank Math's own sitemap code: 1.1.1 gives "page not found" there too, 1.1.2 opens.

**Older content**
- Applies automatically. Film pages that are already open keep their address.

## 1.1.1 – 22 Dec 2026

Replaces 1.1.0 from the same day, which was handed out as a zip but not installed on any site.

**New**
- Every film gets its own page under the Lens page, with the player at the top, length, date, destination tags, a link to the article, the full description and related films. Google only considers a video on a page where it is the main content, so the front preview box and the Lens library could not qualify.
- The film pages open 10 a day: the front preview film first, then films linked to an article, then the newest. The first 10 open right after the update. About 330 films take roughly a month.
- A video sitemap, lmg-video-sitemap.xml, lists the open film pages. It is also added to Rank Math's sitemap index.
- Film titles in Lens, the front preview box and the "see the video" line under articles link to the film's own page once it is open.
- A written [youtube …] code in an article shows the video instead of plain text, where no other plugin handles that code.
- One version for all three sites. The fix for films that played without a picture in Lens on traveltalk.travel now reaches traveltalk.dk and vacation-talk.com.
- Changed since 1.1.0: film titles in Lens keep their normal look, the films stay out of other plugins' lists, film pages get a search description, and saved copies of Lens and the front page are refreshed when new film pages open.

**What you do differently**
- Add lmg-video-sitemap.xml once under Sitemaps in Search Console for each site.
- Rejsefilm → Alle film has a new "Watch page" column and a line showing how many are open. The bulk menu can open or close film pages by hand.

**Good to know**
- Search Console will keep calling the front preview video supplementary. That is expected.
- A film page does not guarantee a place in Google's video results. Google decides, and it can take weeks.
- The robots.txt on the three sites is a fixed file, so the sitemap line is not added there. That is why adding it in Search Console matters.
- Tested on a local WordPress with 25 films. Not tested on the live sites, with the live themes or together with Rank Math.

**Older content**
- Applies automatically to films already in the library, 10 a day. Films without their own page yet work as before. Texts and articles are not changed.
