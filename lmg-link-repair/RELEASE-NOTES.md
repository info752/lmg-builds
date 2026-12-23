# LMG Link Repair – release notes

For G and the editors. Newest first.

## 1.5.0 – 23 Dec 2026

### Why
- "Sure match" was not sure. A dead hotel page under Italy got the category "Italien" as a sure match, because any category or page name in the address counted. Which page replaces a dead one is a judgement, so a person now makes it every time.

### Changed
- **"Apply all sure suggestions" and "Set every row to" are gone.** Every row starts on "Leave" and no page is chosen for you.
- **Each idea shows its reason**: same name in the address, had this name before, category with the same name, how many words are in the title, or "the section above it, not the same page".
- **You see the full list of changes** before anything is saved.
- **A dead link is tested again, twice, before it is changed.** If the site is busy or answers anything but "not found", nothing is touched.
- **The page you choose is tested too.** If it does not open, nothing is changed.
- Orphan posts: "Link all" and "tick all" are gone. Only posts you tick yourself are linked.
- Translations in other languages are no longer suggested, and rare words count more than common ones.

- **It cannot remove, empty or shorten a text.** Every save compares what readers read before and after. If one word differs, nothing is saved.
- **Undo does nothing where it is not certain** which of several identical links it once changed.
- **Detours are only fixed when they end on the same page** (the last part of the address is the same). An old København address that now ends on Danmark works for readers, but writing Danmark into the post would lose what the link was about. Those are listed and left alone.

### The same as before
- Undo works for every link Link repair has changed, one kind at a time.

## 1.4.0 – 21 Dec 2026

### Fixed
- **"Fix selected" did nothing when you only looked at the suggestions.** The page to lead to was pre-selected, but "What to do" started on "Leave" on every row, so pressing Fix selected changed nothing ("0 addresses forwarded, 0 links changed"). Now rows with a sure match start on "Forward the old address", and if no row has an action the notice says so plainly.

### New
- **Apply all sure suggestions.** One button fixes every dead address in the list (all of them, not just the 60 shown) that has a sure match: a category or page with the same name, or a page whose title holds every word of the old address. With Rank Math they are forwarded (301), otherwise the links are changed in the posts. It runs in small batches with a progress line, so 200+ addresses never time out.
- **Loose matches are never applied blind.** A suggestion found only by a text search is marked "loose match, check it" in orange and left in the list. Sure matches are marked green.
- **Set every row to.** One dropdown above the table sets "What to do" on every row at once, for when you have looked at the loose ones and want them all done.
- **Undo dead-link fixes.** Removes the Rank Math forwardings Link repair added and puts back the links it changed or removed for dead links. Detour fixes and every other edit stay.
- **Better suggestions.** Title matches come first, posts that carry the dead link are never suggested, and old addresses that lost æ/ø/å ("rejsemaal") still find "Rejsemål" pages.

### What you do differently
- Update, press **Scan again** once, then **Apply all sure suggestions**. Look through what is left (loose matches) and use the row dropdowns or "Set every row to".

### Good to know
- Tested in a local WordPress with 83 dead addresses: one click fixed 81, the loose and the unmatched one stayed, pressing it again did nothing new, "Set every row to" + Fix selected handled the rest, and Undo removed all 82 forwardings; a rescan listed all 83 again. Change-the-links + Undo put the links back and kept a later hand edit.

## 1.3.3 – 20 Dec 2026

### Fixed
- **Apply no longer looks like it did nothing.** After Apply, the same detours stayed in the list, so pressing Apply again said "0 links fixed, 338 already fixed" and it was impossible to tell whether anything had happened. Now every detour Apply has dealt with is removed from the list as soon as it finishes. The notice says how many were fixed now, how many were already fixed by an earlier run, and how many were no longer in the post text. When nothing is left it says "No detours left" and the Apply button disappears.

### What you do differently
- After updating, press **Scan again** once. The list then shows only what is really left.

### Good to know
- The "338 already fixed" result on traveltalk.dk on 20 Dec means the links were fixed by an earlier Apply press. Those posts already point straight at the right page.

## 1.3.2 – 13 Dec 2026

### Fixed
- **Undo is now safe.** Until now, "Undo all" wrote back a full copy of each post as it was before Link repair's first change, some of them weeks old. That would have wiped every edit made since (977 posts on traveltalk.dk). "Undo link changes" now puts back only the exact links Link repair changed, in the post as it is today. Everything else stays. The old full copies are never written back.
- **Undo hub links is safe too.** It now removes only the "Læs også" list Link repair added, and keeps every other edit to the hub page.

### What you do differently
- Nothing new. The button is now called "Undo link changes".

### Good to know
- Undo covers changes made from this version on. Link changes made by older versions (the detour fixes in November) cannot be undone from here any more. They were correct fixes, so there is no reason to.
- If a post was edited so a changed link is no longer there, Undo leaves that spot alone and says how many it skipped.
- Tested in a local WordPress: Undo after Apply and after "Remove the link" put the links back and kept a later edit, and an old full copy was left untouched. Undo hub links removed only the added list.

### Older content
- The old full copies stay stored but are no longer used.

## 1.3.1 – 13 Dec 2026

### Fixed
- **Working pages were listed as dead.** 1.3.0 judged links only by looking in the database. That missed pages that exist in other ways, such as airport pages (for example Københavns Lufthavn), pages made by plugins, and old addresses WordPress still finds by name. Now every link that looks dead is opened on the live site first. Only links that really answer "not found" are listed as dead. Links that work through a forwarding are listed as detours instead, so Apply can point them straight at the page.
- **Old list hidden until you scan again.** A list from an earlier scan is not shown with fix options. You see a note asking you to press "Scan again" instead.
- **Fix selected checks again.** Just before fixing, each address is opened once more. If it works by then, it is left alone.

### What you do differently
- After updating, press **Scan again** and wait until it finishes. It takes longer than before, because it opens each suspect link one at a time, with a short pause so the site is never strained.

### Good to know
- If the site answers "busy" or is slow during the scan, those links are left out, not called dead. A line under the result says how many. Scan again later to check them.
- Tested in a local WordPress: a plugin-made page is no longer listed as dead, a truly missing page is, and a link that works through a forwarding is listed as a detour.

### Older content
- The list from an earlier scan is not used. Press Scan again once after updating.

## 1.3.0 – 13 Dec 2026

### New
- **Dead links can now be fixed, not just listed.** Under Tools → Link repair → "1. Links that detour", the dead links are grouped by address, with the most-linked ones first. Each address shows which posts link to it and a suggested page to lead to (a category or page with the same name, or the best title match). You can pick another suggestion or paste any address.
- Three ways to fix each one:
  - **Forward the old address** (recommended): adds a permanent redirect in Rank Math. This fixes every link to it at once, including links from other sites and old bookmarks.
  - **Change the links**: writes the new address into each post.
  - **Remove the link, keep the text**: for links that should not lead anywhere.
- Tick what you want per row and press **Fix selected**. Rows left on "Leave" are not touched.

### What you do differently
- Press **Scan again**, go through the dead links table, and choose an action for the rows you are sure of. Open the suggestion first (the "Open suggestion" link) if in doubt.
- After forwarding, the links in the posts become detours. Press Scan again and then **Apply**, so they point straight at the new page.

### Good to know
- Up to 60 addresses are shown at a time. Fix those, scan again, and the next ones appear.
- **Undo all** also restores links that were changed or removed. Forwardings are switched off in Rank Math → Redirections.
- The suggestion is a best guess from the address's words. Check it before you fix.
- Tested in a local WordPress with Rank Math: suggestion, change links, remove link, Undo, and creating the forwarding. The forwarding itself was not tested on a live site.
- Translations (on traveltalk.travel) are not part of the scan, as before.

### Older content
- Not affected until you act. The dead links found by earlier scans show up with fix options after the next "Scan again".

## 1.2.1 – 27 Nov 2026

### Fixed
- **Apply on big sites.** On traveltalk.dk (2,088 detours in 895 posts) Apply ran out of time and then reported "0 links fixed". It now works through 40 posts at a time, with a progress line ("Fixing links… 120 of 895 posts"), and continues by itself. If it stops, reloading the page carries on from where it got to.
- **Honest count.** Links that an earlier, interrupted run had already fixed are now reported as "already fixed" instead of being silently counted as zero.

### What you do differently
- Dashboard → Updates → LMG Link Repair → Update. Then press Scan again, then Apply, and leave the page open until it says Done.

## 1.2.0 – 27 Nov 2026

### Better
- **Fewer "the hub is a category archive" rows.** When a post's category has no page, Link repair now looks for the right page in this order: a country, region or continent page named in the post's title (the most specific name wins, so Romania beats Europe), then one named in its opening lines, then the page of a parent category.
- **Paste the hub yourself.** Rows that still have no page get a box: paste the address of the page that should link to the post, then press "Link ticked posts".

### What you do differently
- Dashboard → Updates → LMG Link Repair → Update, then reopen 3. Orphan posts.

### Good to know
- Tested outside WordPress (syntax and name matching). Not yet tested inside WordPress itself.

## 1.1.0 – 27 Nov 2026

### New
- **Orphan posts are linked in one click.** Tools → Link repair → 3. Orphan posts: tick posts and press "Link ticked posts", or press "Link all". Each post is added to a short list at the end of its hub's text, under a heading in the site's language (Læs også, Read more and so on). The list is created once per hub and extended later. Nothing is removed.
- **"Check first" column.** Rows that shouldn't be linked automatically are marked in red and have no tick box: a post with the same name as its hub (such as Vinsnak and /vinsnak/, a possible duplicate), a hub that is only a category archive with no page text, or a hub that isn't published. You decide on those.
- **Undo hub links** puts every hub back exactly as it was.
- The CSV now has a "check_first" column.

### What you do differently
- Dashboard → Updates → LMG Link Repair → Update. Then 3. Orphan posts → Link all.

### Good to know
- Linked posts disappear from the list straight away. Rank Math's own count updates the next time the hub is saved in the editor.
- Translations of the hub don't get the list. It sits in the original only.
- Tested outside WordPress (syntax and the list-building logic). Not yet tested inside WordPress itself.

## 1.0.2 – 27 Nov 2026

### Safer
- **Old language addresses can never hit a live translation.** Three guards now apply before any 410: the address must already be a 404; its language must not be in the keep list (now also ja, zh, ko) or be any language Translator has used on this site; and its last part must not match a published post, page or translation.
- The tab shows the protected languages for this site.
- Runs after every other plugin has had its chance (LMG DK Language Redirects still redirects /de/, /en/ and so on first).
- The 410 page names the site instead of always saying traveltalk.dk.

### What you do differently
- Dashboard → Updates → LMG Link Repair → Update. The switch stays off until you turn it on.

## 1.0.1 – 27 Nov 2026

### Fixed
- **Every button gave "Det link, du fulgte, er udløbet".** The security code in the button links was escaped twice, so WordPress never received it. Scan, Apply, Undo and the CSV downloads now work.

### What you do differently
- Dashboard → Updates → LMG Link Repair → Update (or upload the zip again). Then Tools → Link repair → Start scan.

### Good to know
- Tested outside WordPress (syntax). Not yet tested inside WordPress itself.

## 1.0.0 – 27 Nov 2026

Covers recovery steps 1 to 3 from the Traffic playbook. Install it under Plugins → Add new → Upload, activate it, then open **Tools → Link repair**. It changes nothing until you press a button.

## 1. Links that detour
- **Start scan** reads every published post and page. It runs in batches, so the server isn't overloaded.
- The preview lists each link that costs a redirect: an old address, non-www, http or a missing slash. Next to it is the live address it will point to.
- **Apply** fixes all of them. Only the link address changes; the post date and text stay as they are, and Translator isn't triggered. Afterwards the LiteSpeed cache is purged.
- **Undo all** puts back the original text of every changed post.
- Dead links are only listed. Download them as CSV and decide for each one.

## 2. Old language addresses
- Old GTranslate addresses such as `/lt/…` and `/tr/…` are logged. The switch starts **off**, so it only logs at first.
- Switched on, they answer 410 Gone. Codes in the keep list (da, en, de, fr, es, it, nl, pt, pl, sv, se, no, nb, fi) are never touched, because they belong to Translator and LMG DK Language Redirects.
- Suggestion: leave it off for a week, read the log, then switch it on.

## 3. Orphan posts
- This lists published posts that nothing links to, using Rank Math's link counter, together with the country hub they should be linked from. You can download the list as CSV.
- The links themselves are written into the hub text. Send me the CSV and I'll draft the hub sections.

## Afterwards
In Rank Math → Link Genius, run the link audit again. Detours and broken links should drop to under 50.

### Good to know
- Install once by hand on each site (Plugins → Add New → Upload). After that, new versions arrive through Dashboard → Updates like the other LMG plugins.
- Tested outside WordPress (syntax and link logic). Not yet tested inside WordPress itself.
