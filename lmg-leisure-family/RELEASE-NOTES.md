# LMG Leisure Family – release notes

For editors and G. Newest first.

## 1.9.4 – 28 Dec 2026

Contains everything in 1.9.3.

### Fixed
- **The last odd cases of text touching a picture:** pictures placed inside a paragraph, videos in articles, and Elementor picture and text boxes. Seen in a few articles, most of them on think-smarter.net.

## 1.9.3 – 27 Dec 2026

Contains everything in 1.9.2.

### Fixed
- **Picture captions are small and italic**, 14 px against 17 px for the text. Captions made in the classic editor had the same size and style as the article text. Also in the classic editor. vacation-talk.com already has small italic captions and keeps its own.

## 1.9.2 – 27 Dec 2026

Contains everything in 1.9.1. "Few pages only" is still off until you tick it.

### Fixed
- **Links and text no longer touch the next picture.** At least one line of text between a picture and the text above or below it, on front pages, lists and cards too. Until now only single articles and pages were covered.
- **The classic editor shows the same space**, so a front page box no longer looks glued to the next picture while you edit.

### What you do differently
- Nothing. Undo: install the previous version again.

## 1.9.1 – 27 Dec 2026

- Texts only: traveltalk.travel is presented as our international site, with its languages named: English, and part of the articles in German, Spanish, French and Italian. It no longer says "Nordic". Traveltalk.dk is described by its languages: Danish, with selected articles in Norwegian, Swedish and Finnish.

## 1.9.0 – 27 Dec 2026

Contains everything in 1.8.0.

### New
- **Settings → General → "Few pages only"**, one tick for each site, off until you tick it. When it is on:
  - The family cards stand low on the front page and on the About page (Om os), and nowhere else. A text says why we link. On traveltalk.dk it says that the site is for readers in Denmark, Sweden, Norway and Finland. A site shows no card for itself.
  - The footer list "Explore our other sites" becomes one line: part of Leisure Media Group (link to leisuretalk.net), and a link to the site's own About page. This works for footers made of WordPress widgets. A footer made in Elementor is changed in Elementor.
  - Lists of our sites pasted into articles are left out ("Andre medier fra Leisure Media Group", "Vores andre sites", "Other media from Leisure Media Group"): 28 pages on traveltalk.dk and 13 on traveltalk.travel. The saved text is not changed.

### Not changed
- Links in a sentence, links to a specific article on a sister site, the language menu, the social icons, the byline and the film line.

### What you do differently
- Nothing happens until you tick the box. Do one site at a time, clear the LiteSpeed cache, and look at the front page, Om os and one article.
- Undo: untick the box and clear the cache.

## 1.8.0 – 26 Dec 2026

### New
- **The family cards can be switched off without losing the film line.** Settings → General → "Leisure Family block": untick all three, and the eight cards are gone from the whole site. "Watch the films", picture spacing, centred pages and the social icons stay.

### Fixed
- **No more oversized first letter.** On vacation-talk.com the theme's big green first letter also caught the family text and the film icon.

### What you do differently
- Nothing. The update itself switches nothing off; each site keeps its present setting.

## 1.7.2 – 22 Dec 2026

### New
- **worldsporttalk.com shows an X icon that goes to @WorldSportTalk_** (with the underscore), beside the page heading. No other site changes.

### What you do differently
- Nothing. It contains everything in 1.7.1.

## 1.7.1 – 22 Dec 2026

### Fixed
- **The X icon uses each site's own footer link again.** The built-in list of X profiles from 1.5.1 is removed: several of those profiles don't exist. Sites without an X link in the footer or in Settings → General → Profile links show no X icon.

### What you do differently
- Nothing. Contains everything in 1.7 below. If you installed 1.7 by hand, update to this one.

## 1.7 – 21 Dec 2026

### New
- **The Leisure Family block now also shows under translated articles.** Until now it showed only under ordinary posts, so the Generator translations never got it. Counted on the live sites today:
  - traveltalk.travel: 255 translations without the block (only the 49 ordinary posts had it).
  - traveltalk.dk: 92 translations (/no/, /sv/, /fi/ …) without the block.
  - Same rule on every site that runs Generator.
- **Settings → General → "Leisure Family block"**: tick where it shows – Articles, Translations of articles (both on), Pages and translated pages (off, as before).
- **Per-post switch**: a small "Leisure Family" box in the edit screen of every article, page and translation: "Hide the family block on this one".

### What you do differently
- Nothing. Press Update, then purge LiteSpeed.

### Good to know
- Translated pages (e.g. a translated pillar page) stay without the block, same as pages on .dk, unless you tick Pages.
- The block is added when the page is shown, not written into the text, so nothing in 347 translations is changed and nothing needs re-running in Generator. Untick and it is gone everywhere at once.
- The links stay normal brand-name links (no nofollow), as on the articles.
- Tested in a test WordPress: settings on/off (saved twice), all off, per-post hide on/off, article/translation/translated page/page.
- Undo: install 1.6 again.

## 1.6 – 17 Dec 2026

### New
- **Pages follow the centred article width.** Text pages that ran across the whole screen now sit in the same centred column as the articles (794 px of text, heading lined up above it). Measured on the live sites, before → after, desktop:
  - traveltalk.dk Om os, /no/, /se/, /fi/ and their sub-pages, Find din rejse: 1376 px → 794 px.
  - traveltalk.dk continent pages such as /europa/: 1178 px → 794 px.
  - worldsporttalk.com text pages (Privacy, Terms, Contact, results pages): 1178 px → 794 px.
- Articles, the front page, pages with a sidebar and pages built in Elementor (WST Browse sports, think-smarter, leisuretalk) are not touched.
- Phones and small tablets are unchanged (they are already narrow).

### What you do differently
- Nothing. Press Update, then purge LiteSpeed.

### Good to know
- To give one page full width again, switch it to Elementor or give it a sidebar; tell me and I'll add an exception.
- Undo: install 1.5.1 again.

## 1.5.1 – 17 Dec 2026

### New
- **Every site's X icon now goes to its own X profile:** traveltalk.dk → @TravelTalk_DK, traveltalk.travel → @TravelTalk_Int, winetalk.dk → @WineTalkDK, worldsporttalk.com → @WorldSportTalk, think-smarter.net → @ThinkSmarterNet, leisuretalk.net → @LeisureTalkHQ.
  - traveltalk.dk's footer X icon pointed to x.com/traveltalkdk (no underscore, not our profile); footer and heading now both go to @TravelTalk_DK.
  - Sites with no X icon yet (.travel, WST, think-smarter) get one beside the heading, after Instagram.
- LinkedIn links in Settings → General → Profile links now get a LinkedIn icon.

### What you do differently
- Nothing for X. For LinkedIn on think-smarter.net: paste the page address into Settings → General → Profile links and save.

### Good to know
- A link typed in Profile links wins over the built-in X profile.
- Tested on live pages of .dk, .travel and WST (heading and footer links) and in a test WordPress set up as think-smarter (X alone, then X + LinkedIn).

## 1.5 – 17 Dec 2026

### New
- **The site's social icons once more, right of the page's main heading (H1)** on every page and post, the front page included. Round icons in the heading's own colour; each turns its brand colour on hover. They open the profile in a new tab.
  - traveltalk.dk: Facebook, Instagram, X, YouTube, Pinterest. traveltalk.travel: Facebook, Instagram, YouTube. worldsporttalk.com: Facebook, YouTube. winetalk.dk: whatever its footer shows.
  - On Kadence sites the set is copied from the footer icons, so links and order always match the footer (Customizer → Footer → Social). The old Twitter bird is shown as the X logo.
  - On a photo hero the icons sit on the heading's line at the right, white with dark symbols. On phones they sit in a small right-aligned row just above the heading.

### What you do differently
- Nothing. Press Update, then purge LiteSpeed.
- To switch off on one site: Settings → General → "Social icons beside the page heading" → untick "Show icons".

### Good to know
- think-smarter.net has no social icons in its footer and no profiles linked anywhere, so nothing shows there until links are added in Settings → General → Profile links (one per line).
- Tested on live pages of .dk, .travel and WST from the cloud (desktop + phone), and the settings screen in a test WordPress (add links, save, switch off, switch on). winetalk.dk can't be reached from the test machine.

## 1.4 – 17 Dec 2026

### New
- **Breathing room between pictures and text** on articles and pages, every site. Measured before/after on the live sites:
  - Top picture → first text on traveltalk.dk: 0 px → 44 px on desktop, 28 px on mobile (every post had the text glued to the picture).
  - The same spot on traveltalk.travel: 32 → 44 px (desktop), 24 → 28 px (mobile), so both sites look alike.
  - Pictures with a caption inside the text: 14-26 px → 36 px below, 36 px above.
  - think-smarter.net: featured picture → article heading 8 px → 44 px (desktop) / 32 px (mobile).
  - worldsporttalk.com already had 32 px; unchanged.
- Pictures floated left/right of the text get 20 px below them.

### What you do differently
- Nothing. Press Update, then purge LiteSpeed.

### Good to know
- Not on the front page (TT Front Hero has its own layout).
- winetalk.dk could not be opened from our test machine; it uses the same rules and gets the change too, check one post there.
- Undo: install 1.3 again.

## 1.3 – 13 Nov 2026

### New
- **The family block is always the last thing under an article.** On winetalk.dk it sat above the "Vinbreve fra winetalk.dk" newsletter box; now the newsletter box comes first and the eight family sites last, on every site.

### What you do differently
- Nothing. Install on each site that shows the family block, then purge LiteSpeed.

### Good to know
- Built from 1.1, the version live on winetalk.dk (checked from outside: the family links carry no "nofollow"). A 1.2 exists in the repository with "nofollow" on the family links and a footer note; it is **not** in 1.3. Whether family links should be "nofollow" is a separate decision for G.
- Check on other sites first which version they run (Plugins page); install 1.3 only over 1.1.
- Tested: the code loads without errors. **Not tested on the live site.**

### Older content
- **Applies automatically** to every article from installation on.
