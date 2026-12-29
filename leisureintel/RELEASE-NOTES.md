# LeisureIntel – release notes

## 3.21.0 – 29 Dec 2026

From "travel destinations price indicator … hvad koster 7 dage, 2 uger, Mallorca Cheap, Affordable, Premium" and "our own tool, proprietary; when you click the link you see who".

**New: LeisureIntel → Price indicator**
- One entry per destination: what 7 and 14 days cost for two adults at Billig, Mellem and Premium, per season, as a range in kr. Each level says what it contains (shown to readers), and each source line says what was searched and when it was checked (never shown to readers).
- A source line older than 30 days, or with no date, is marked "Check again" in the tab.
- Shortcode `[prisindikator sted="mallorca" niveau="mellem" dage="7"]` prints Traveltalk's own table with "opdateret" = the oldest source date, so the date never claims more than the data.
- Under the table: "Vil du se de N, der kan levere Mallorca, 7 dage, Mellem?" counting providers tagged with that destination and level, linking to Find din rejse. With N = 0 the 3-proposals box from LMG Faktabokse (`[lmg_rejseforslag]`) is shown instead; without Faktabokse, nothing.
- The link offers at most 3 providers per level (Gunnar: "3 x 3"). Change the number in the tab; no new build needed.
- Providers (Find din rejse) get a small "Price indicator (Intel)" box on their edit screen: which levels and which price-indicator destinations they deliver. Nothing else about providers changes, and the public Find din rejse page is not touched.
- traveltalk.dk starts with Mallorca (May and July 2027), Crete and Gran Canaria (May 2027), measured 29 Dec 2026. Other sites start empty.

**What you do**
- Look at the figures in the tab. Meals are our own estimate and say so in the sources; replace that line when a real source is found.
- Put the shortcode on the Mallorca price page when it exists. Tag providers only once you have chosen how the count should work.

**Good to know**
- Find din rejse returns no agencies for "Mallorca" today (checked 29 Dec), although it promises to fall back to the country. Until that is fixed, use `link="…?dest=Spanien"` in the shortcode or leave providers untagged so the 3-proposals box shows.
- No remote calls, no cron, nothing on other admin screens: one autoloaded option read per request.
- Tested in a local WordPress 6.9 (SQLite) named like traveltalk.dk: seeding once, empty on other hosts, the tab, saving with a bad range (kept out, warned), stale marking, the shortcode with 0 and 1 tagged providers, an unknown destination (prints nothing). Not run on the live sites.

## 3.20.0 – 29 Dec 2026

From "so please add it" (run Intel before every article, also on worldsporttalk.com and think-smarter.net).

**Why**
- Intel 3.18.1 already runs on worldsporttalk.com and think-smarter.net, but with traveltalk.dk's settings. On worldsporttalk.com (checked 29 Dec in its Intel settings) the site description was "Danmarks ældste uafhængige digitale rejsemedie — luksus og oplevelsesrejser" and the output language Danish.
- Partner ideas, the competitor analysis, the content audit and the partner search still used travel lenses there: TravelTalk's travel-agency list, "velhavende rejsende", Nordic departure airports, "luksus-intent".

**New on worldsporttalk.com and think-smarter.net only**
- Each site gets its own profile, set once when the new version first opens in admin: English output, its own site description and audience (Audience Intelligence), its own reader types to compare against, and partner types that fit the site (sport: leagues, event organisers, broadcasters, sports travel; think-smarter: grant funders for adult education, foundations, libraries, media-literacy groups).
- A site's own text is kept. Only empty fields and traveltalk.dk's Danish description are replaced. The old values are kept in the option li_own_profile_before.
- Partner ideas, competitor analysis, audit, topic partners and partner search use that profile instead of the travel lenses. No airline routes on these sites.
- "What this rests on" looks up Google's monthly searches in the United States (English). Settings → Search market can switch it to the United Kingdom.
- Content mix on wine, sport and think-smarter (from PR #177, never released) is included.
- Editorial standards: worldsporttalk.com is "insight, not results" (was "luxury travel angle on elite sport"); think-smarter.net is "tools to think and reflect better" (was "AI productivity and tools media"). The rule against naming competing AI products is unchanged.

**What you do**
- Enter the Claude API key under LeisureIntel → Settings on each of the two sites (empty on worldsporttalk.com today). Without it Intel cannot analyse.
- Read the two descriptions in Settings once and correct them if they are not how you see the site.

**Good to know**
- No scheduled job in Intel writes drafts. The weekly analysis fills the Idébank and mails; drafts are only made when someone presses a button.
- traveltalk.dk, traveltalk.travel, winetalk.dk and vacation-talk.com: nothing changes. Tested: their prompts are byte-identical to 3.19.0.
- Tested in local WordPress copies named worldsporttalk.com, think-smarter.net and traveltalk.dk, with made-up data and the AI calls answered by a stub. Not run on the live sites.

## 3.18.1 – 28 Dec 2026

From "we follow the market, not the other way around" and the choice of 60 / 25 / 15 for skiing.

**New: Content mix (LMG Insight → Content mix), on traveltalk.dk, traveltalk.travel and vacation-talk.com**
- Counts our articles per country, interest and combination every night, and compares them with demand: half Google searches, half real holiday trips.
- **The next ten** lists what to write next, with the reason, when to publish and what we already have. Two of the ten are free choices for special interest, news and inspiration.
- **Skiing** follows 60% Austria, Italy and France, 25% Nordic and 15% the rest on traveltalk.dk, and shows how to share out the next ten new ski pieces so that we reach those shares by adding. Austria has far more than its share, so it gets no new ones for now. The English sites start at 50 / 10 / 40, because British skiers look elsewhere.
- A subject with enough articles is marked "enough: refresh". It gets no new suggestions, and nothing is deleted or taken out: we balance by adding.
- **Of the next 50 new** shows how to share out the next 50 articles between the countries, and the same for interests. On traveltalk.dk Germany gets the most.
- **Last 90 days** shows how much of what we published went to subjects with too few articles.
- Open any number to see the articles behind it.
- All shares can be changed under Settings on the page, also for a single country or interest.

**What you do differently**
- Open LMG Insight → Content mix and press **Count now**, then **Get search numbers** once on each site. It costs about $0.09. After that the numbers are refreshed four times a year, which can be turned off.
- Use **To Idea bank** or **Not relevant** on a suggestion, and the next one moves up.

**Good to know**
- It only counts and suggests. It never changes, hides or deletes content.
- Articles are counted by title and category, so expect an error of a few per country. Searches show interest, not bookings.
- A search for a ski resort's name is often for a piste map or webcam, so it weighs less in the list.
- The other sites do not get the page: they are not about destinations.
- Tested in a local WordPress with the real article lists of traveltalk.dk and .travel. Not tested on the live sites.

**Older content**
- Everything already published is counted from the first press on Count now. No content or setting is touched.

## 3.17.0 – 26 Dec 2026

From "he should maintain reading right for Intel to use the tool for sales". Includes everything in 3.15.0 and 3.16.0.

**New: reading access for sales**
- A person who is not an administrator can now read LMG Insight: Pitch facts with the Teaser and Full downloads, Movers, Results (social and mail), Visitor flow, Backlinks and Publishing rhythm.
- They see finished numbers only. Settings, keys, forms and buttons that run, save or cost money are not on their pages, and they cannot start them another way.
- An administrator gives or removes the access under LMG Insight → LeisureIntel → Settings → Access control, with the person's e-mail address.

**Fixed: Editors get their plugin menus back**
- Since the LMG menus were grouped under Health, Content, Business and Insight, Editors could no longer see Generator, BuildTrip, Fly There, LMG SEO, the social post queue and Publishing in the left menu. They now see them in their normal places again. Administrators see the four groups as before.

**What you do differently**
- Administrators: nothing.
- Editors: look for Generator and the other tools directly in the left menu.
- Sales: open LMG Insight → Pitch facts, choose the destination, read the numbers and download the Teaser or the Full version.

**Good to know**
- A salesperson cannot make a new pitch or update the numbers; an administrator does that. Outreach, Partner-fit, the Idea bank and the AI analyses stay with administrators.
- A salesperson's download is noted on the pitch with the person's login, as for everyone else.
- Tested in a local WordPress with the other LMG plugins: every reading page, all downloads, every button's action tried as a reader and refused, and the administrator's menu is the same as before. Not tested on the live sites.

**Older content**
- Not affected. Pitches, reports and settings stay as they are, and nobody gets reading access until an administrator gives it.

## 3.16.0 – 26 Dec 2026

From "important to get on top of things /intel" and "Add both". Includes everything in 3.15.0.

**New: Brand watch (LMG Insight → Movers)**
- Shows our position in Google for our own name, week by week: position, days as number 1, impressions, clicks, and what happened that week (Google updates, saves of the front page).
- traveltalk.dk raises an alert when it is not first two weeks in a row. The alert goes away by itself when we are first again.
- The other sites have the same table with the alert off. Turn it on, or change the name and its spellings, in the Movers settings.
- The All sites table has a new column, Our own name, so .dk and .travel stand next to each other.

**New: where the Facebook followers live (LMG Insight → Results: social & mail)**
- Top ten countries per Facebook Page, with followers, share, and the share four weeks ago.
- Facebook gives the countries only to a connection with the read_insights permission. Until the Page is connected that way, the screen says what is missing.

**Good to know**
- Both run in the existing weekly checks (Monday and Wednesday), never while a page loads. No cost, nothing changes for readers.
- Search Console is a few days behind and leaves out rare searches. A week without data is shown as such and never judged.
- Tested in a local WordPress with made-up rows and made-up Facebook answers. Not run on a live site yet.

## 3.15.0 – 26 Dec 2026

From "yes to daily update page".

**New: Intel reads Google's own update page every day**
- Google lists every ranking update on its status page. Each site now reads that page once a day, in the background.
- You get an alert when an update is announced, when it starts and when it is finished. One alert per update: the newest news replaces the older one. Faults at Google (indexing, crawling, ranking) are reported the same way.
- While an update runs, and for seven days after it ends, the Dashboard, LeisureIntel and Generator screens show one calm line about it. "Hide this" removes it for you.
- LMG Insight → Movers starts with a new box, Google's calendar: what ran, when it started and when it finished.
- Movers uses the same dates by itself when it explains why the numbers moved.

**What you do differently**
- Nothing. You no longer have to type Google's update dates in the Movers settings. Dates you typed there still count, and win over Google's.

**Good to know**
- It only tells. It changes no posts, stops no publishing and costs nothing.
- If Google's page cannot be read, the last good list stays and Movers says so.
- Tested in a local WordPress with Google's real list and with made-up cases: announced, running, finished, a fault, no answer and a changed format. Not run on a live site yet.

## 3.14.3 – 24 Dec 2026

- LMG Weekly Link Sweep is now called LMG Sweep. Its screen stays in the same place in the Health hub and under Insight → SEO. Nothing else changed.

## 3.14.2 – 22 Dec 2026

From "we need Intel on vacation too".

**New: vacation-talk.com has its own profile**
- Intel had no profile for vacation-talk.com, so it fell back to traveltalk.dk: Danish texts, the traveltalk.dk voice and, if Settings had ever been saved there, traveltalk.dk's Analytics numbers.
- Now it writes English and suggests what belongs there: when to go, what kind of holiday, where the money goes furthest. Luxury and in-depth destination topics are left to traveltalk.travel.
- On its first run on vacation-talk.com it switches the profile, the language, the site description (only if empty or the old Danish text) and the Analytics property (only if empty or traveltalk.dk's; it takes the one connected in Site Kit). The old values are kept in the option `li_vt_before_3142`.

**What you do differently**
- Nothing. It arrives with the night update.

**Good to know**
- Nothing changes on the other sites. Includes 3.14.1.
- Tested in a local WordPress as vacation-talk.com, going from 3.7.2 straight to 3.14.2 with the old Danish settings saved: all Intel screens open, the settings switch once. Not run against the live AI or the live Analytics.

## 3.14.1 – 21 Dec 2026

From "Intel's suggested posts are in English and can't go to Danish with a click like the other way round … the sites should not be identical twins".

**New: Suggest on traveltalk.dk / traveltalk.travel**
- In Posts, an Intel post (a suggestion or an article written from one) has a new link under its title: **Suggest on traveltalk.dk** (on .travel) or **Suggest on traveltalk.travel** (on .dk). On .travel the link is also on every post written there first, since those have no Danish original.
- One click sends the idea, not the text. The other site's Intel rewrites it for its own readers: language, market, departure airports, currency and the words they search for, with its own title, angle and headings. It lands under **Posts → Intel suggestions** there, and Intel's writer turns it into a native article. So the two sites cover the same ground without being twins.
- The link then reads "Suggested on … ✓". Ideas that came from the sister site have no link, so nothing bounces back and forth.

**What you do differently**
- Both sites need the same shared key under LeisureIntel → Pitch facts → Settings (it is already used by Pitch facts and Movers). Without it the link tells you so.

**Good to know**
- Cost: one short AI call on the receiving site per idea (well under a cent).
- Built from 3.14.0; files: includes/class-li-sister-idea.php (new), class-li-claude.php (adapt_idea), leisureintel.php. Tested in a local WordPress 6.9: the link shows on the right posts, the click files a rewritten suggestion with a success notice, a wrong key is refused, a missing key or old Intel on the other site gives a clear message. The AI answer was simulated.

## 3.14.0 – 21 Dec 2026

From "make sure Intel lives up to its name, updated relevant travel intel … perhaps just dates, not older than, or state this is from 2018". Case: Intel called Boracay and the Shangri-La there "mass-market, no experiential luxury", which describes the island before its 2018 clean-up.

**Why it happened**
- Intel's verdicts on places come from the AI model's own memory. No prompt gave it today's date or asked how old a fact is, so an old reputation could come out as today's truth.

**New: fresh facts (a light touch, nothing else changes)**
- **Date rule in every Intel prompt.** The model is told today's date, that places change (clean-ups, visitor caps, renovations, rebrands, closures), and to judge each place by the latest situation. A fact it can only date to 3 or more years back gets its year in the text, e.g. "(pr. 2018)" / "(as of 2018)" in the output language.
- **Orange badge.** On Intel's screens such a marker gets "8 years old — check" next to it, so you see at a glance what to double-check before using it in a pitch.
- **Quick web check on one-off verdicts.** Opportunity analysis, partner suggestions and partner fit may run up to 2 web searches to confirm a place's current state before answering. Only when something time-sensitive is involved, never in the weekly runs. On by default; Settings → "Fresh facts" turns it off and sets a monthly cap (default 150 searches, about $1.50). Over the cap, or if a search fails, Intel answers as before.
- **Article writer.** Writes places as they are now; an uncertain older fact is given with its year in the sentence ("since 2018 …") or left out. No markers in article text.

**New: Intel suggestions get their own place in Posts**
- Posts now shows **Intel suggestions (N)** right after Drafts. It lists Intel's article ideas that nobody has written yet, its revision reports and blocked think-smarter logs. **Drafts** no longer counts or lists them, so real drafts stop drowning.
- When Intel's writer turns a suggestion into an article, it becomes a normal draft and moves to Drafts by itself. All still shows everything. "Mine" and the other WordPress links stay as they are.

**What you do differently**
- Nothing. Update under Dashboard → Updates (or the night run).

**Good to know**
- Cost: the date rule adds about 120 words to each prompt (a fraction of a cent). Web searches cost $10 per 1,000; the month's count and cost are shown under Settings.
- Built from 3.13.0 (PR #122); files changed: includes/class-li-freshness.php (new), includes/class-li-suggestions-view.php (new), class-li-claude.php, class-li-writer.php, class-li-admin.php (one settings row), leisureintel.php. Tested outside the live sites: the answer with and without a search, a failed search (falls back), switched off, over the cap, and the badge on loaded and later-loaded results. Posts list walked through in a local WordPress 6.9: All, Drafts (real drafts plus written briefs) and Intel suggestions (unwritten briefs and revision reports) show the right posts and counts. Not yet run against the live AI.

## 3.13.0 – 21 Dec 2026

From "a results management function for Intel: what works on social media and in the newsletter, what does not, then a schedule based on insight".

**New: LMG Insight → Results: social & mail**
- **Overview**: what works and what does not, across Facebook, Instagram, YouTube, X and the newsletter. Every post is compared with the usual result on its own platform (1.0× = a normal post there), grouped by format (video, reel, photo…), topic, day, time of day, text length and link. Each line shows how many posts it is based on, plus site visits and conversions per post.
- **Changes and sign-outs**: shifting behaviour (last 4 weeks against the 12 before, 30% or more), mails that lost unusually many readers, and newsletter topics that cost readers.
- **Schedule**: per platform and for the newsletter, how often, which days, which time, which topics and formats, with how sure it is (number of posts). Rebuilt every Monday, so it follows the readers.
- **Social posts**: every group in a table, the 10 best and 10 weakest posts with links.
- **Newsletter**: Brevo lists (subscribers, unsubscribed), sign-ups on this site and the pages they happen on, every mail with open rate, click rate, clicks to providers and unsubscribes (warnings in red), and groups by topic, day, time, subject length and time since the last mail.
- **Visits & conversions**: GA4 visits from each social platform and from the newsletter, engagement, and conversion actions (clicks to other sites, sign-ups, leads), against the 12 weeks before.
- One alert at a time in the LeisureIntel panel when a mail loses many readers or behaviour shifts.

**What it reads (nothing new is tracked on the site)**
- Facebook Page posts and the linked Instagram account: the Page token LeisureSocial already holds. Reach needs the token to have `read_insights`; without it posts are compared on reactions, comments and shares, and the Overview says so.
- YouTube: public numbers, needs a free YouTube Data API key (Settings).
- X: the numbers LeisureSocial's post queue fetches (2.1.0, not installed yet), no extra X calls.
- Newsletter: Brevo campaigns and lists with the key LMG Brevo Bridge already uses (`lmg_brevo_api_key`). Mails are judged on clicks, because Apple Mail opens every mail by itself.
- Visits and conversions: GA4 with the key LeisureIntel already uses. Site Kit and Rank Math are not touched or duplicated.
- Sign-ups: LMG Newsletter Popup's table where it exists, otherwise LMG Brevo Bridge's sign-up log.

**What you do differently**
- Open **LMG Insight → Results: social & mail** and press **Update now** once. After that it updates every Monday morning.
- Optional, under its **Settings** tab: a YouTube API key, extra Facebook Pages, which GA4 events count as conversions.

**Good to know**
- Reads only; never posts or mails. Admin only: nothing changes for readers. No calls to other services while admin pages load (weekly cron, or the button).
- Built from 3.12.1 + includes/class-li-results.php (new), leisureintel.php (load/boot), class-li-alerts.php (no "Find partners" on this alert). Tested in a local WordPress with simulated Facebook, Instagram, YouTube, Brevo and GA4 answers (every tab, Update now, Settings saved, missing token, wrong Brevo key, token without insights). Not yet run against the live accounts.

## 3.12.1 – 20 Dec 2026

From "plugins should not add substantial load times in admin".

- **No more once-a-day freeze in wp-admin.** The publishing-rhythm check asked the five sites for their post counts (about 20 calls, one after another, up to 15 s each) on the first admin page someone opened each day. On traveltalk.travel that page took 16 seconds. The check now runs in the background twice a day, and admin pages never wait for it.
- The stagnation alert works as before. It is now raised from the background run.
- **Publishing rhythm** (LMG Insight) shows the stored numbers. If there are none yet, it says they are being collected, and **Update now** fetches them on the spot.
- Each call now gives up after 8 seconds instead of 15.

## 3.12.0 – 19 Dec 2026

**New: all LMG plugins grouped under four menus**
- The left menu now has **LMG Health** (speed, errors, redirects, consent), **LMG Content** (Generator, pictures, menus, languages, front hero), **LMG Business** (Faktabokse, BuildTrip, Fly There, offers, Match, newsletter, social, Aianna) and **LMG Insight** (LeisureIntel and its tools).
- Each group opens on an **Overview**: one card per plugin with its version, a line on what it does and links to all its screens, then the plugins that only run in the background, then any that are switched off.
- **LMG Insight → SEO**: every SEO tool on the site in one place (Movers, Outreach, backlinks, positions, language redirects, Link Repair, Link Sweep, Edition check, Rank Math Keywords, Rank Math).
- Only the menu changes. Every plugin keeps its own screens, settings, links and bookmarks. The old menu entries are hidden, not removed.
- LMG Updater stays where it was (Tools → LMG Updates) so it can always roll back an update; it is also listed under LMG Health.
- A new LMG plugin turns up by itself: listed by name, or under "Not sorted yet" in Insight.

**What you do differently**
- Find a plugin under its group in the left menu. **LMG Insight → Menu grouping**: move any plugin to another group, show the old menu places too, or switch the grouping off (the old menu comes back at once).

**Good to know**
- Admin only; nothing changes for readers or Google.
- Built from 3.11.0 + includes/class-li-hubs.php (new) and leisureintel.php (load/boot). Tested in a local WordPress 6.9.4 with 31 LMG plugins: all 74 screens open from the cards, the right group lights up on every screen, settings saved twice, grouping off/on and moving a plugin walked through.

## 3.11.0 – 17 Dec 2026

**New: LeisureIntel → Movers** (what is moving in Google, and what to do about it)
- **Whole site**: impressions, clicks and average position, last 28 days against the 28 before, plus a 120-day curve of impressions a day.
- **Pattern changes**: days where the whole site stepped up or down (35% or more in a week). Each one is matched with Google updates (a list you can edit under Settings) and our own changes that week (published, edited, taken down). A bulk change is flagged as a likely cause.
- **Falling pages**: pages that lost 30% or more of their impressions or clicks, with a likely cause: lost position, fewer people searching (same position), seasonal (the same weeks fell last year too), page changed, the whole site is down, or gone from Google. Shows the search words each page lost most on.
- **Taking off: work these**: our own search words with 50% more impressions, new ones, or a climb of 5+ positions. Each has a concrete "work it" step by where it ranks (top 3, page 1, close to page 1, being tested), **Edit** (opens the page with Generator), **To Idea bank** and **Not relevant** (hidden from then on).
- **Two pages, one word**: search words where two or more of our pages compete. The likely main page is starred.
- **All sites**: one row per site (impressions, clicks, position, counts). Other sites answer with the shared key from Pitch facts → Settings.
- **Alert**: checked every Wednesday. LeisureIntel raises one Movers alert (it replaces the earlier one) with an Open button, only when something moved.

**Good to know**
- Free: reads only the Search Console data Rank Math already stores. Reads and suggests; never changes content.
- Low-traffic sites: judged on impressions and positions; clicks count only where there are 10+ before. All thresholds are under Settings.
- Built from 3.10.1; nothing else changed except that Movers alerts get no "Find partners" button. Tested in a local WordPress with synthetic Search Console data (every button walked through); not yet on live data.

## 3.10.1 – 15 Dec 2026

**Fixed**
- **One stagnation alert, not a pile.** The panel showed the same week several times (each time the count of quiet sites changed), older weeks, and an old Danish "Stagnations-varsel". Now only the latest stagnation alert is kept; the week reads "week 51, 2026". Once you press Mark as seen it stays seen until the list of quiet sites changes.

**What you do differently**
- Nothing. Update under Dashboard → Updates.

**Good to know**
- Tested outside WordPress (syntax). The leftover pile disappears the first time the check runs after the update (once a day, on an admin page view).



**New: LeisureIntel → Outreach** (link asks with ready emails)
- Up to 5 numbered suggestions a week. Pick one, press **Copy email** (or **Open in my mail**), paste and send from your own mail, then press **Sent**. Nothing is ever sent from the site.
- **Fix a dead page**: other sites link to a page of ours that is gone. The best live page is suggested; **Add 301 in Rank Math** puts those links back to work in one click.
- **Lost link**: a site that linked to us removed the link in the last 60 days; a short, polite mail asks for it back.
- **Provider profile**: providers in Planlæg din rejse whose own site does not link to their profile yet; the mail includes a ready link code and says the profile stays either way.
- **Link gap** (DataForSEO): sites that link to two or more similar travel sites (editable list) but not to us, with their exact page and the page of ours that fits. A site with no fitting page of ours is left out. About $0.15 a run; monthly cap (default $5) shown on the page.
- **Add a contact of your own**: tourist office or other site + our page to pitch; the email is written for you (tourist offices: press list + link).
- **Waiting**: a sent ask is ticked off by itself when LMG Backlinks sees a live link from that site; "Got the link" does it by hand.
- Emails are in Danish to .dk addresses from traveltalk.dk, otherwise in English. The To address you type is remembered per site. Signature under Settings.

**Good to know**
- Runs by itself once a week (free sources always; link gap only when fewer than 5 are open and the cap allows).
- One ask per site, never a paid link, and a listing never depends on a link.
- Built from 3.9.0; nothing else changed. Tested in a local WordPress with a DataForSEO mock, not yet against the live DataForSEO Backlinks API.

## 3.9.0 – 12 Dec 2026

**New: LeisureIntel → Pitch facts** (for tourist office and provider pitches)
- Make one pitch per destination and partner (e.g. Filippinerne for Bohol Tourism Office). A category with the same name is picked for you.
- **1. What we have published**: the articles (categories + title words + IDs you add), their language versions on this site, translations on the sister site (traveltalk.travel), Google numbers (Search Console via Rank Math, last 90 days), shares from LeisureSocial, YouTube videos found in the articles, and social posts you add by hand. Untick an article to leave it out.
- **2. Interest**: per market (Denmark, Norway, Sweden, Finland; optional UK, Germany, France, Spain) the Google searches a month (Google Ads, 12-month average, last month, busiest month) and the Google Trends direction (Travel category, last 12 months against the 12 before), plus the searches that found our pages. One click, DataForSEO, about $0.09 per market.
- **3. Export**: **Teaser** (top numbers only, for mail 1; also as email text to copy) or **Full** (everything, for mail 2), as PDF (print page) or Word. A log shows what was exported when.

**No bullshit rules built in**
- Every number carries its date and source. A number without a date (video views, social reach) is not used.
- Variants Google counts together are counted once. Too few searches or too little Trends data is said as such, never as 0 or a guess.
- Videos only go in when ticked "Ours"; a warning shows if the channel is not one of ours. Numbers older than 30 days are flagged before you send.

**Connections (optional, at the bottom of a pitch)**
- YouTube API key for automatic view counts (without it, type views with the date).
- Sister site + shared key: the same key on traveltalk.dk and traveltalk.travel lets .dk read the .travel translations and their Google numbers. Both need 3.9.0.

**Good to know**
- Built from 3.8.0; nothing else changed. The export is in English ("Name in the export" sets e.g. "the Philippines").

## 3.8.0 – 6 Dec 2026

**New**
- **LeisureIntel → Backlinks**: a backlinks insight that reads the data LMG Backlinks collects. It shows linking sites, new sites this week (against the week before) and in 30 days, lost links, links that land on our dead pages, and visits from links.
- **What to do next**: the most valuable steps first (redirect dead pages, ask lost sites for the link back, sections with many posts but no links, an overdue Search Console import), each with a link to the place in LMG Backlinks where it is done.
- **By section**: published posts and linking sites per top category, with sections that have 10+ posts and no links in red.
- **Link magnets** (our pages most sites link to) and **Sites that send readers**.
- Analysis tab: a small Backlinks box in the side column.
- Alerts: one LeisureIntel alert a week when links are lost or land on dead pages, with an Open button straight to Backlinks → To fix.

**Good to know**
- Read-only. The work itself (import, check, fix) stays in LMG Backlinks for now.
- Without LMG Backlinks active, the page says so and nothing else changes.
- Built from the live traveltalk.dk copy (identical to 3.7.3, file by file). Nothing stored is changed.

## 3.7.3 – 5 Dec 2026

**New**
- All admin screens are in English on every site: tabs, buttons, labels, notices, alerts, error messages and notification emails ("Indstillinger" is now "Settings", "Opdatér nu" is "Update now", "Stagnations-varsel" is "Stagnation alert").
- Settings → **Output language**: the same ten languages as LMG Translator (Danish, English, German, French, Spanish, Italian, Swedish, Norwegian, Portuguese, Finnish). Suggestions, insights and analyses are written in the chosen language.
- Settings → **Site profile**: traveltalk.dk, traveltalk.travel, winetalk.dk, worldsporttalk.com or think-smarter.net. It decides the editorial standards and topics. If no profile has been saved, the site's own domain picks it. A red warning shows if the profile doesn't match the site.
- Cluster insights and "Ask LeisureIntel" no longer talk about TravelTalk and travel on sites that aren't TravelTalk. This is where think-smarter.net got its travel insights.

**What you do differently**
- On each site, open LeisureIntel → Settings once, check Output language and Site profile, and press Save settings.
- think-smarter.net: choose English and think-smarter.net.

**Good to know**
- Nothing stored is changed: option names, tables and schedules are the same, and stored values are kept. A site that had Norwegian ("no") stored reads it as Norwegian.
- New installs no longer get traveltalk.dk's GA4 property or key path as defaults. traveltalk.dk keeps its own values.
- The travel-agency list and default competitors exist only for Danish, Swedish, Norwegian and Finnish. Other languages get none, never the Danish list.
- Partner analysis and competitor analysis are still travel tools; they make sense on the TravelTalk sites only.
- Prompts for Danish output are unchanged.

**Older content**
- Nothing is deleted or unpublished. Earlier suggestions, insights and reports stay as they are.

## 3.7.2 – 28 Nov 2026

**New**
- The publishing rhythm check (LeisureIntel → Publiceringsrytme, and the "Underpublicering" / "Stagnations-varsel" alerts) now counts translations made with LMG Translator, not only articles. traveltalk.travel, which mostly publishes translations, is no longer flagged as quiet when it isn't.

**What you do differently**
- Nothing.

**Good to know**
- The weekly analysis (Monday) already sees translations: it works from Google Search Console pages, so a new translation shows up once Google has data for it.
- The weekly content audit still reads articles only, on purpose: translations are checked by LMG Translator's own correction step, and auditing them here would add AI cost per language.
- Built on the exact copy running on traveltalk.dk (3.7.0) with only these changes; checked that every file the plugin loads is in the zip. Tested on traveltalk.travel first.
- 3.7.1 (27 Nov) was withdrawn: it was built from an incomplete copy and stopped traveltalk.travel from loading. Never install 3.7.1.

**Older content**
- Applies automatically: the rhythm numbers are recounted within 6 hours of installing, or at once with "Opdatér nu".
