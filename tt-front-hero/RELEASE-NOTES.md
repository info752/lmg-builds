# TT Front Hero – release notes

## 1.7.4 – 28 December 2026

**New**
- Less Austria among the ski slides: Austria 26%, Italy 17% and France 17%. Together they are still 60%, with Nordic 25% and the rest of the world 15%.
- Austria had 40% in 1.7.3, which was too much for one country.

**What you do differently**
- Nothing. The shares are still under Appearance → Forsidens hero → Market mix.

**Good to know**
- This version replaces 1.7.3, which was never released to the sites.
- If ski shares were saved by hand in the Market mix tab, those are kept. To get the new ones: Back to the original shares.
- Tested on a local WordPress 6.9 with the ski posts from traveltalk.dk: over 60 days the slides landed within one percentage point of the shares. Not tested on the live server.

**Older content**
- Applies automatically to all published posts.

## 1.7.3 – 28 December 2026

**New**
- The ski slides follow the new split: Austria, Italy and France 60%, Nordic 25%, the rest of the world 15%. It was 70/20/10.
- Within the 60%, Austria has 40% and Italy and France 10% each, because Danes search far more for skiing in Austria.

**What you do differently**
- Nothing. The shares are still under Appearance → Forsidens hero → Market mix.

**Good to know**
- If ski shares were saved by hand in the Market mix tab, those are kept. To get the new ones: Back to the original shares.
- The split inside the 60% is our reading of the search numbers.
- Tested on a local WordPress 6.9 with the ski posts from traveltalk.dk: over 60 days every share was met. Not tested on the live server.

**Older content**
- Applies automatically to all published posts.

## 1.7.2 – 27 December 2026

**New**
- The slider follows the market. A theme can be divided between destinations or interests, and each gets the share of the slides that matches what people book.
- Skiing is set up from the start: Austria 40%, Italy 15% and France 15% (70% together), Nordic 20%, the rest of the world 10%.
- The strongest posts lead: those with the coming season and the theme in the title, and the most to read. Up to six per destination take turns, and Austria comes first in the row.
- A new tab, Appearance → Forsidens hero → Market mix, shows the shares next to how many posts you have for each, so you can see where content is missing.

**What you do differently**
- Nothing for skiing. To change the shares, or to give another theme shares, use the Market mix tab. A line without words takes everything the other lines do not name.

**Good to know**
- The shares hold over some weeks, not on every single day. Five ski slides a day is one full turn in 20 days.
- If a destination has no post left, its place goes to the biggest share that has one. traveltalk.travel has one ski post, so the shares do nothing there until there are more.
- The split of the 70% between Austria, Italy and France is our estimate.
- Only skiing has shares so far. The other themes work as before.
- Tested on a local WordPress 6.9 with the titles, dates, categories and text lengths of the ski posts on traveltalk.dk: over 60 days the slides landed within one percentage point of the shares.

**Older content**
- Applies automatically to all published posts. Shares, calendars and months changed by hand are kept.

## 1.7.1 – 27 December 2026

**New**
- The slider follows when people plan and book, not when they travel. Both calendars and the suggested months are moved forward.
- Skiing leads now. Until 29 December the calendar has three ski lines, and ski posts also fill the extra places. On traveltalk.dk that gives five ski slides from five countries.
- From 30 December: skiing and spring trips. From 16 January: skiing, spring and summer. From 16 February: spring and summer.
- New Year and Christmas posts leave before the holidays (20 and 18 December) and come back in August.

**What you do differently**
- Nothing. In Appearance → Forsidens hero → Calendar, choose what people plan and book in the period.

**Good to know**
- traveltalk.travel has one published ski post, so it shows one ski slide. New ski posts there are picked up by themselves. It has no spring post yet either.
- A calendar you saved yourself is kept. To get the new one: Calendar tab → Back to the original calendar.
- Tested on a local WordPress 6.9 with the titles, dates and categories from both sites.

**Older content**
- Applies automatically to all published posts. Months changed by hand are kept.

## 1.7.0 – 27 December 2026

**New**
- The front slider follows the season on traveltalk.dk and traveltalk.travel. Every slide has a job: about half show the themes of the current period, about a third are the newest posts (a new country each), and your own picks come last.
- A calendar decides the themes. Until 1 January: New Year, city breaks, winter sun, wellness and skiing. From 2 January: winter sun, skiing, winter holiday, wellness and city breaks. traveltalk.travel has its own calendar for readers from the whole world.
- Every post has months in which it may show, suggested from its title and categories. A post about the Norwegian fjords shows from March to August, a ski post from mid-September to March. A post whose title names only a past year stays out.
- The slides change every night, so the front looks new also when nothing was published.
- Your own picks: put any post in the slider with an end date, and it leaves by itself.
- You can make your own themes with your own words, so a site about something else than travel can use the slider too.

**What you do differently**
- Everything is under Appearance → Forsidens hero, in tabs. Slides shows what is on the front and why, and what will show on any later date. Calendar holds the periods. Themes is for your own themes. Months per post is where you correct the suggestions.
- To go back to the newest posts: Settings tab → Rækkefølge / Order → Seneste / Latest.

**Good to know**
- The months are suggestions made from words in the title, so some will be wrong. Nothing in the posts themselves is changed.
- Thin posts, posts hidden from Google, and posts whose main picture is upright or narrower than 1000 pixels are not chosen for the season or newest slides. Your own picks are not checked for this.
- On traveltalk.travel few posts fit wellness and skiing, so the same ones come back often.
- The season works for the hero type of slider. worldsporttalk.com uses the carousel and is not changed.
- Fixed: saving the settings for the first time emptied the list of left-out categories, so travel agency cards could enter the slider.
- Tested on a local WordPress 6.9 with the titles, dates and categories of all posts on both sites, every button. Not tested behind LiteSpeed on the live sites.

**Older content**
- Applies automatically to all published posts. No catch-up is needed.

## 1.6.4 – 21 December 2026

**New**
- worldsporttalk.com turns every slide at 4 seconds. It is a sports site, so a bit more pace fits. traveltalk.dk and traveltalk.travel keep 5 seconds.
- The first slide, the one you see when the front page opens, now also stays 4 seconds on worldsporttalk.com (5 on the travel sites). Before, it waited until the slider script had loaded, and page-speed tools could hold that script back until the visitor scrolled, so slide 1 stood much longer than the rest.

**What you do differently**
- Nothing. Update from the list and purge the cache (LiteSpeed Cache → Toolbox → Purge All).
- To change the speed on one site: Appearance → Forsidens hero → Sekunder pr. slide. Each site has its own value.

**Good to know**
- The 4 seconds are set once at the update, only on worldsporttalk.com. A later change in the settings is kept.
- Tested in headless Chrome with the script arriving 1.5 s late: slides turn at 4.0, 8.0 and 12.0 s from page open, carousel and hero alike. Not tested behind LiteSpeed on the live sites.

## 1.6.3 – 9 December 2026

**New**
- The line over each slide title now names the place: "Din næste rejse til Japan" on traveltalk.dk, "Your next trip to Saudi Arabia" on traveltalk.travel and worldsporttalk.com. It replaces "Verden er vores legeplads" / "The world is our playground" from 1.6.2.
- The place comes from, in this order: the slide's hero tail without "i"/"på" ("i Japan" becomes "Japan"), the slide's destination category (Rejsemål tree on traveltalk.dk), or the post title when it is a short place name such as "Saudi Arabia". When none fits, the line simply reads "Din næste rejse" / "Your next trip".
- Still plain text, not a heading.

**What you do differently**
- Nothing. Update from the list and purge the cache (LiteSpeed Cache → Toolbox → Purge All).
- A slide that shows only "Din næste rejse": give its category a hero tail under Posts → Categories (for example "i Japan"), or set the post's own hero tail.
- To change the wording: Appearance → Forsidens hero → Overskriftens stamme. End it with "til" or "to" and the place is added after it.

**Good to know**
- The earlier lines (Rejser med sjæl, Travel with soul and the playground lines) are replaced once at the update. A line someone typed by hand is kept.
- Tested on a local WordPress 6.9: place from tail, from destination category and from a short title; a long title such as "Rejser til Piemonte" is not used as a place; one H1 on the page; slider turns at 5 s. Not tested behind LiteSpeed on the live sites.

**Older content**
- Applies automatically from installation on. Posts, pages and category settings are not changed.

## 1.6.2 – 9 December 2026

**New**
- New line over the slide titles: "Verden er vores legeplads" on traveltalk.dk, "The world is our playground" on traveltalk.travel and worldsporttalk.com. It replaces "Rejser med sjæl" / "Travel with soul".
- The line is now plain text, not a heading. Before, the slider put 20 headings on the front page ahead of the page's own; now only the 10 slide titles are headings.
- With the line set, the place ("i Japan") is no longer added after it; the slide title already names the place.

**What you do differently**
- Nothing. Update from the list and purge the cache (LiteSpeed Cache → Toolbox → Purge All).
- To change the line later: Appearance → Forsidens hero → Overskriftens stamme → Save.

**Good to know**
- The old lines are replaced once, at the update. A line someone typed by hand is kept.
- The slider looks the same apart from the new words.
- Tested on a local WordPress 6.9: the line swaps once, shows on all 10 slides, slider turns at 5 s, no headings added. Not tested behind LiteSpeed on the live sites.

**Older content**
- Applies automatically from installation on. Posts, pages and category settings are not changed.

## 1.6.1 – 9 December 2026

**New**
- The slider no longer makes its first headline a main heading (H1). The front page's own headline is now the only H1, as Google expects. Before, traveltalk.dk and traveltalk.travel each had two.

**What you do differently**
- Nothing. Update from the list and purge the cache (LiteSpeed Cache → Toolbox → Purge All).

**Good to know**
- The slider looks exactly as before; only the heading level behind the text changes.
- Everything from 1.6.0 (10 slides, 5 seconds, pictures loaded just before they show) stays.

**Older content**
- Applies automatically from installation on. Nothing in posts, pages or settings is changed.

## 1.6.0 – 9 December 2026

**New**
- Trial: the front-page slider shows 10 slides, 5 seconds each, on every site that runs it (traveltalk.dk, traveltalk.travel, worldsporttalk.com). On worldsporttalk the page's own first section stays as slide 1, followed by 9 articles, so 10 in total there too. Worldsporttalk goes from 6 to 5 seconds.
- The page gets lighter, not heavier. Until now the browser downloaded every slide picture as soon as the page opened (5 pictures, measured 9 Dec 2026: 622 KB on traveltalk.dk, 354 KB on traveltalk.travel, 384 KB on worldsporttalk). Now only the first two pictures come with the page; each further picture is fetched five seconds before its slide shows. On a test WordPress: 5 slides on 1.5.3 = 5 pictures, 1,091 KB at page load; 10 slides on 1.6.0 = 2 pictures, 647 KB.
- Saving the settings on Appearance → Forsidens hero now clears the front page from the LiteSpeed cache at once.

**What you do differently**
- Update from the list, then look at the front page. Nothing to set.
- To end the trial: Appearance → Forsidens hero → Antal slides → 5 (worldsporttalk: 4, and 6 seconds) → Save. The box at the top of that screen shows the values from before the trial.

**Good to know**
- traveltalk.dk and traveltalk.travel: the news grid under the slider skips whatever the slider shows, so it now starts with article number 11 instead of number 6.
- Do not go back by reinstalling 1.5.3: it would keep 10 slides but load all 10 pictures at once.
- Tested on a local WordPress 6.9: hero and carousel types, upgrade from 1.5.3 settings, all 10 slides turning at 5 s with each picture loaded before it shows, dots, arrows, keyboard arrows, reduced motion (no turning, dots still work), phone width, settings screen save and back. Not tested behind LiteSpeed and ShortPixel on the live sites: look at the front page after updating.

**Older content**
- Applies automatically from installation on. The number of slides and seconds are set once per site at the update; posts and pages are not changed.

## 1.5.3 – 8 December 2026

**New**
- traveltalk.travel: new country guides (Saudi Arabia, Israel, Egypt and the like) now go into the top slider too, newest first. Until now the slider only took translated articles, never translated guide pages, so it stood still while the news grid below filled up.
- The slider and the news grid now pick from the same content. The slider takes the 5 newest, the grid shows the ones after them, so nothing appears twice.

**What you do differently**
- Update from the list on traveltalk.travel, then LiteSpeed Cache → Toolbox → Purge All, and look at the front page.
- "Everything About Camping Holidays" is pinned (Stick to the top of the blog), so it stays as slide 1. Unpin it if the newest guide should lead.

**Good to know**
- 5 seconds per slide, as on traveltalk.dk.
- Contact, About, Privacy and similar pages never go into the slider. Pages without a featured image are skipped.
- Tested against the plugin code with a stand-in for WordPress. Not tested on a real WordPress install.
- To go back: reinstall 1.5.1 from the list and purge the cache.

**Older content**
- Applies automatically from installation on. Nothing in posts, pages or settings is changed.

## 1.5.2 – 2 December 2026

**Fixed**
- traveltalk.travel: the front-page slider shows new content again. Since 1.4.0 it only looked at ordinary posts, and almost everything new on .travel is an English translation, so the same old posts (the forest fire post, Travel Trends 2026) stayed in the slider for weeks. Translations are back in the slider, newest first, as they were in 1.1.0.
- The "Seneste rejsenyt" / latest news grid again shows the newest posts and pages (and English translations on .travel), and the front page is cleared from the cache when something is published or updated. Both came with 1.2.0 and were lost in 1.4.0.
- The Latest / Most seen choice is back on Appearance → Forsidens hero.
- If a reader tabs into the slider with the keyboard, it starts turning again when they leave it. Before, it stopped for good.

**Speed**
- 5 seconds per slide on both traveltalk.dk and traveltalk.travel (unchanged; checked on the live .travel front page).

**What you do differently**
- Update from the list on traveltalk.travel, then LiteSpeed Cache → Toolbox → Purge All, and look at the front page.
- "Everything About Camping Holidays" is pinned (Stick to the top of the blog), so it stays as slide 1. Unpin it if the newest article should lead.

**Good to know**
- Tested against the plugin code with a stand-in for WordPress and on the live slider timing. Not tested on a real WordPress install.
- To go back: reinstall 1.5.1 from the list and purge the cache.

## 1.5.1 – 26 November 2026

**New**
- The front-page slider now uses exactly the same headline size as the article hero: 40 px on a computer, 28 px on a phone. The categories above the headline match the article hero too, and they are links.
- Article heroes are back to how they were before 1.5.0. Nothing on article pages is changed by this plugin any more.

**What you do differently**
- Update from the list, then LiteSpeed Cache → Toolbox → Purge All, and look at the front page on a phone.

**Good to know**
- Every link in the slider is at least 44 px tall, so a thumb can hit it. A tap anywhere on the picture still opens the article.
- Tested on a copy of the slider at phone width (390 px) and computer width (1280 px). Not tested on a real WordPress install or on traveltalk.travel.
- To go back: reinstall 1.4.0 from the list and purge the cache.

**Older content**
- Applies automatically from installation on. Nothing in posts or settings is changed.

## 1.5.0 – 26 November 2026

**New**
- The front-page hero now looks like the hero on an article: the article's headline is large (36 px on a computer, 26 px on a phone, one notch smaller than the article heroes had until now), with its categories in capitals just above.
- The categories in the front-page hero are links, as on the article pages. Up to three are shown.
- Every link in the hero is at least 44 px tall, so a thumb can hit it on a phone. A tap anywhere on the picture still opens the article.
- Article heroes get the same headline size (36 px / 26 px), and their category links are also at least 44 px tall.

**What you do differently**
- Nothing in the settings. After updating: LiteSpeed Cache → Toolbox → Purge All, then look at the front page and an article on a phone.

**Good to know**
- The "Rejser med sjæl" line stays hidden on traveltalk.dk, as before (that is set in the site's own Additional CSS, not in the plugin).
- Clicks are still counted in Google Analytics as "hero_click", now also saying whether a headline/picture or a category was tapped.
- The worldsporttalk.com carousel is unchanged.
- Tested on a copy of the hero markup at phone width (390 px) and computer width (1280 px), and the article-hero change was tried on the live Antica Enoteca page in the browser before building. Not tested: a real WordPress install of this version, and traveltalk.travel. Please look at both front pages after updating.
- To go back: reinstall 1.4.0 from the list and purge the cache.

**Older content**
- Applies automatically from installation on, to all articles and the front page. Nothing in posts or settings is changed.

## 1.4.0 – 21 November 2026

**New**
- A new type, **Karrusel** (carousel), made for worldsporttalk.com. The front page's own first section – the stadium picture with the heading, the intro text and the four buttons – stays exactly as it is and becomes slide 1. Slides 2 to 5 are the four newest published articles, each with its featured image and headline, and a click opens the article.
- Articles without a featured image are skipped; the next article fills the place, so there is never an empty slide.
- The carousel changes slide every 6 seconds. It does not stop when the mouse rests on it. Arrows left and right and a row of dots let readers move by hand, also with the keyboard. Readers whose phone or computer asks for less motion see no automatic change, but can still use the arrows and dots.
- A **Release notes** link on the settings screen, and a one-time notice in wp-admin after an update that links to these notes.

**What you do differently**
- On worldsporttalk.com: install the plugin (Plugins → Add New → Upload Plugin), activate it, then go to Appearance → Forsidens hero. Type is already **Karrusel**, slides 4 and seconds 6. Tick **Placér automatisk** and save. Then LiteSpeed Cache → Toolbox → Purge All, and look at the front page on a phone and on a computer.
- To switch the carousel off again: untick **Placér automatisk** and save, then purge the cache. The front page is back to exactly how it was.
- On traveltalk.dk and traveltalk.travel: nothing. The type stays **Hero** and the front page looks and behaves as before. Updating there is optional.

**Good to know**
- Slide 1 is the page's own section, not a copy, so changes made to that section in the page editor show in the carousel straight away. The newest articles follow publishing on their own; pin an article (Stick to the top of the blog) to put it first.
- The news grid under the carousel is not changed, so the newest articles appear both in the carousel and in the grid.
- The carousel is as tall as the first section is today. On a phone that is almost a full screen, so article pictures are cut to a tall shape there; headlines stay readable.
- Tested on a copy of the live worldsporttalk.com front page with the four newest articles, on a computer screen and a phone screen: slide 1 looks identical to today, the page does not jump while loading, slides change every 6 seconds, arrows, dots and keyboard work, nothing moves with reduced motion. Not tested: a real WordPress site (please try it on staging or live and look before you leave it), a real PageSpeed run, older browsers.
- Right now the newest post on worldsporttalk.com has no title and no picture (published 21 November, about Jimmy Connors). The carousel skips it, but it shows in the news grid.

**Older content**
- Not affected. The carousel reads the articles as they are; nothing is changed in posts, pages or settings on sites that already use the hero.

## 1.3.1 – 16 November 2026

**New**
- The front-page hero has its final size from the very first moment the page shows. Until now the pictures stood stacked at full height for a moment and then jumped into place while the page loaded on slow phones. Google PageSpeed counted that jump as a large layout shift (0.41 on traveltalk.travel), which pulls the speed score down.

**What you do differently**
- Nothing. Settings under Udseende → Forsidens hero are unchanged.
- After installing: LiteSpeed Cache → Toolbox → Purge All.

**Good to know**
- Only the front page is affected; the hero looks and rotates exactly as before.
- Tested on a copy of the live front page with slow loading simulated: the hero's jump fell from 0.53 to almost nothing. Not yet tested: a real PageSpeed run after installing (please run one and send it), and traveltalk.dk.
- If the hero ever looks wrong after installing, switch back by reinstalling 1.3.0 and purging the cache.

**Older content**
- Not affected. The change is in how the page loads, not in posts or settings.
