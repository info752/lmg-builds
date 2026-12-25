# LMG BuildTrip – release notes

## 1.8.0 – 25 December 2026

### New
- **BuildTrip works on vacation-talk.com.** It used to need one "Destinations" category above all countries. Where a site has none, it now reads the continents (Africa, Asia, Europe, Middle East and so on) as they are. No category or web address is changed. Top categories that are not world regions (Airlines, Hotels, Travel ideas) are left out.
- **The site's own name in reader texts.** Emails, notes and the newsletter tick said "Traveltalk" on every site. On vacation-talk.com they now use that site's name. Unchanged on the Traveltalk sites.

### What you do differently
- traveltalk.dk and traveltalk.travel: nothing.
- vacation-talk.com: after the update, open BuildTrip → Settings. It lists the continents it found. Readers see nothing new until a builder page is published and a provider is approved under Overview.

### Good to know
- vacation-talk.com goes from 1.3.0 straight to 1.8.0. Money boxes were switched off there, so the booking boxes and agency-name links from 1.4 to 1.6 stay off too. Switch them on under BuildTrip → Money boxes when you want them.

### Older content
Not affected.

## 1.7.0 – 21 December 2026

### New
- **"Kommer januar 2027" on transport we have not mapped yet.** On Byg din rejse, the Fly, Tog, Bus, Færge and Krydstogt ticks stay, but where we have no providers yet the tick says "(kommer januar 2027)". After a search, those modes are gathered in one honest box, "Kommer januar 2027", instead of an empty list or "Vi har ikke kortlagt udbydere".
- **"Vis mig vejledende prisforslag".** A new tick on the builder. With it on, each provider shows "Vejledende pris fra 29.995 kr. · 12 dage inkl. fly (kan variere) · Senest tjekket 20. dec 2026". Each provider has its own price and its own link: no total and no "book all". Where a destination has no prices yet, the reader sees "Vejledende priser til Madagaskar kommer januar 2027" and a pointer to "Hold mig opdateret".
- **Choose one or more, then send or share.** Readers add proposals to "Min rejseplan" as before; the plan now carries the guide price. New "Kopiér link til planen" gives a link that opens the same plan in any browser (with the prices as they are that day).
- **"Få planen på mail".** Under the plan: email, "Hvornår vil du rejse?" (month or "Ved ikke endnu"), and two ticks, both off by default:
  - "Hold mig opdateret om Madagaskar: nye priser, artikler og en påmindelse før afrejse" (the destination watch). The reader confirms with a button in the email before anything else is sent.
  - "Send mig også Traveltalks nyhedsbrev", handed to LMG Newsletter Popup / Brevo, which keep their own confirmation.
- **Weekly destination email** to readers who confirmed the watch: only when there is something new (new articles in their destination, new guide prices), at most one a week, plus one reminder about six weeks before the month they said they travel, with their plan and the latest prices. One click unsubscribes.
- **BuildTrip → Requests.** Plans sent per destination, travel months, who keeps watch, CSV download. This is what readers want, per destination and month: material for partner talks. Also the settings below and "Send me a sample".
- **Guide prices per provider and destination**: BuildTrip → Providers → a provider → "Guide prices per destination" (one line each: destination | price | note | date checked | source page), or a price list loaded on the Requests page.

### What you do differently
- After the update, open BuildTrip → Requests and press "Send it to me" under "Send me a sample" for a destination with recent articles. If the sample arrives and looks right, tick "Send it" under "Weekly email to readers who keep watch" and Save. Until then no weekly emails go out (the plan email itself always goes out when a reader asks for it).
- When the date moves, change "Coming when" on the same page (empty = januar 2027).
- Fill in guide prices where you know them. A price is hidden 120 days after its check date (setting), because an old price hurts more than no price.

### Good to know
- Email addresses are only kept for readers who tick "Hold mig opdateret". Others leave only destination, month and how many items, for the counts.
- "Remove" on the Requests page deletes an address and stops all mail to it.
- The emails go out through WordPress' own mail (wp_mail). If the sample doesn't arrive, the site needs an SMTP/mail plugin before the watch can work; the reader then sees "Mailen kunne ikke sendes. Brug Gem som PDF i stedet."
- Spam guard: hidden field, a short time check, max 6 plans an hour from one address, and Gmail addresses cut up by dots are ignored (same rule as the newsletter popup). The email content is always built on the server from the plan, never from text a browser sends.
- Links in a plan follow the same rule as before: a provider's own page here, or their website only while a paid tier runs.
- Result pages, shared plan links and the thank-you pages are noindex.
- **Guide prices included for .dk**: 119 prices checked on 21 December on the agencies' own pages, loaded automatically on update (only where no newer price is set): Jysk Rejsebureau 42, Stjernegaard Rejser 40, Nyhavn Rejser 35, NYATI Safari 2. Each is the cheapest trip on that agency's country page whose title names the country, per person. Popular destinations such as Thailand, Japan, Sri Lanka, Maldiverne and Mexico now show three agencies side by side. Albatros and Blixen Tours show no prices on their country pages; KILROY was left out because its country pages mix in trips to neighbouring countries and local activities without flights, so a "fra"-price would mislead. A price is hidden after 120 days, so the list must be checked again before about 20 April 2027.
- Tested in a test WordPress (Danish words): kommer-ticks with and without a destination, prices on/off, old prices hidden, add/remove, copy link, opening a shared link in a new browser, a broken link, bad email, sending with both ticks, confirm, unsubscribe, a wrong confirm link, weekly off/on, reminder once, digest with new article and new price, Requests page, sample, settings, provider price lines, phone width. Not tested on the live sites or against real mail delivery. Admin load not profiled on the server; the new admin code only runs on its own page or when its own form is posted.

### Older content
Works from installation on. Existing trip plans in readers' browsers keep working and get the new buttons.

## 1.6.0 – 19 December 2026

### New
- **Agency names in posts get a link.** When a post or page names a travel agency without linking it, for example "specialister som Nyhavn Rejser, Kipling Travel, Africa Tours og Profil Rejser", the first mention of each agency gets a link when the page is shown. It goes to the agency's own profile under Rejsebureauer where we have one, and to the Rejsebureauer front page where we don't.
- The names come from the agency profiles in the Rejsebureauer category (Travel agencies on .travel) and from the travel agencies in BuildTrip. A new profile is picked up by itself.
- **BuildTrip → Money boxes** has a new list, "Agency names in posts", showing each name and where it links.

### What you do differently
- Nothing. If you would rather send every name to the Rejsebureauer front page, choose "Always to the travel agencies front page" under Settings at the bottom of BuildTrip → Money boxes.

### Good to know
- The saved text is not changed. Switch it off under Settings and the links are gone.
- An agency already linked anywhere on the page (to its profile, its own website or with a link on its name) is left alone. So are names in headings, picture captions, boxes and existing links. A profile page does not link to itself.
- At most 8 new links per page (you can change this in Settings), and only the first mention of each agency.
- Capitals must match: "Glamping Rejser" is linked, "glamping rejser" in a sentence is not. "KILROY" counts as Kilroy.
- Names that are also everyday words are never linked. "Tid til Ro, Local Living, Kingfish" are on that list in Settings, and you can add more.
- The "(Partner-plads)" note in the safari post is text in the post itself. The plugin leaves it, so remove it in the editor when you want readers not to see it.
- Tested in a test WordPress: the safari list from post 96029, headings, captions, boxes, an agency already linked, lowercase words, the front-page setting, the cap of links per page, and saving the settings. Not tested on the live site.

### Older content
Works on all published posts and pages from installation on.

## 1.5.0 – 18 December 2026

### New
- **Floating "Book her" box.** On articles with money boxes and on provider pages, a small box appears at the side once the reader has scrolled past the top box: "Book her – Din rejse til Maldiverne – Priser fra … (kan variere) – Se hvem der kan tage dig ↓". A click glides down to the booking box at the end, which folds open with a short animation. The floating box hides while that booking box is on screen. On phones it is a small "Book her ↓" pill at the bottom of the screen. Pages without a booking offer get no floating box, so the side stays clean.
- **"Priser fra" per provider.** BuildTrip → Providers → a provider has a new field, Prices from (e.g. "24.995 kr."). When filled in, the boxes and the floating box show "Priser fra 24.995 kr. (kan variere)". Empty = no price shown.
- **The provider's own booking widget.** A provider can have its own search or booking box (the kind providers give their partners) pasted into the new field "Their booking widget". It then shows inside the booking box at the end of the provider's page, and at the end of articles where that provider comes first, so readers can search and book without leaving us. Empty = the button goes to their website as before.
- **Floating-box clicks are counted** and shown in the "Floating box" column on BuildTrip → Money boxes.

### What you do differently
- Optional: fill in "Prices from" for providers where you know a current starting price, and paste a booking widget where a provider offers one.

### Good to know
- Prices are typed in by hand and don't update themselves: keep them current, or leave them empty.
- Clicks inside a provider's own widget can't be counted (it is their box). The button under it is still counted.
- A provider's widget may set its own cookies: check that the cookie banner covers it before pasting one in.
- Only administrators can paste or change a widget.
- Switch the floating box off under Settings at the bottom of BuildTrip → Money boxes.
- On .dk a "Find din rejse" button already sits at the bottom right on phones; the pill sits in the middle above it. Look at it once on your phone after the update.
- Tested in a test WordPress on desktop and phone: appears after the top box, glides down, hides at the end box, counted, price shown, widget shown and saved. Not tested on the live site or with a real provider widget.

### Older content
Applies automatically from installation on. Nothing in the saved articles changes.

## 1.4.0 – 18 December 2026

### New
- **"Book hos …" box on provider pages.** Every travel agency and airline page (categories Rejsebureauer and Flyselskaber) gets a clear booking offer near the top and again at the end: "Book hos Togrejser Europa – Se rejser, priser og afgange. Du booker direkte hos Togrejser Europa." with the button "Se rejser og priser hos Togrejser Europa →". The reader books on the provider's own website.
- **Every booking click is counted.** The button in both boxes and the page's own links to the provider's website ("Gå til … hjemmeside") now pass through Traveltalk first, so each click is counted before the reader goes on. Links to Facebook, Instagram, YouTube and the like are left as they are.
- **BuildTrip → Money boxes** has a new list, "Booking box on provider pages": each page, the website it books at, how often the box was shown, and the clicks from the top box, the end box and the links in the text. This is the material for showing providers what we send them.

### What you do differently
- Nothing. After the update, look at the list once and check that "Books at" shows the right website for each provider. Where it is wrong, the first outside link on that page points somewhere else: put the provider's own website first, or take the box off that page.

### Good to know
- Of the 83 travel agency pages on .dk, 76 get the box. 7 have no link to their own website (Nortlander, Nortlander Business, Danski, DFDS, Glamping Rejser, Globetrotter, Suncharter), so they get no box until a link is added.
- One provider, one button. There is no "book everything" button across providers: each part is booked direct with its own provider.
- A paid provider's box is marked "Annonce".
- Switch it off under Settings at the bottom of BuildTrip → Money boxes ("Booking box on provider pages"), or take the box off a single page from the list.
- Tested in a test WordPress: box at top and end, all three kinds of click counted and sent on to the provider, social links untouched, page without a website gets no box, take off / show again, switch off / on. Not tested on the live site.

### Older content
Applies automatically to all existing provider pages from installation on. The saved text is not changed.

## 1.3.0 – 18 December 2026

### New
- **bookdinrejse.dk links are gone.** The site is dormant, so every link to it was dead. They are now taken out whenever a page is shown, on every page of the site. A short "book here" line ("Se rejser, priser og afgange til San Sebastian", "Bookdinrejse.dk", "Book din rejse her") disappears completely; in longer text only the sentence that sent readers there goes, and an address in brackets is simply dropped ("Brug søgemaskiner som Momondo eller Google Flights"). FAQ questions whose answer pointed there go too. Cookie and privacy pages are left alone. Tested on all 140 .dk pages that have such links: none left.
- **Money boxes.** On chosen articles, a short box "Hvem kan tage dig til [sted]?" sits near the top (where the old booking line was, otherwise right after the intro) with the 3 best providers, and a full box "Book din rejse til [sted]" in the box area at the end, grouped by travel agencies, flights, cruise, train, ferry and hotels, with "Byg hele rejsen" to the builder. Each provider has a "Se rejser og priser →" button straight to the provider's own site, where the reader books direct.
- **Starter set:** articles in the categories safari, maldiverne, seychellerne, mauritius, polynesien, fiji-oeerne, caribien, tanzania, sydafrika, kenya, botswana and dubai. Kenya and Botswana sit outside Rejsemål, so they use Afrika's providers but the box still says "Kenya".
- **BuildTrip → Money boxes** (new page): which articles show boxes and how many providers, times shown, clicks from the top box and from the end box; a Waiting list with the reason (no destination, or no checked providers yet); change an article's destination; take boxes off an article or show them again; add any article by its number; the list of pages that still hold the old links in their saved text; settings.

### Good to know
- Most relevant provider first. A paid provider only moves up among equally relevant ones and is marked "Annonce".
- No providers = no box. Providers with no website and no page here are left out of the boxes.
- Translations (other languages) get no box for now.
- Editors and bots are not counted.

### What you do differently
- Nothing to start. Look at BuildTrip → Money boxes to see which articles show boxes, and add providers for the Waiting ones under Overview.

### Older content
Applies automatically from installation on; the saved article text is not changed. To undo: Settings at the bottom of BuildTrip → Money boxes: untick "Show money boxes" or "Take them out when pages are shown". The saved article text was never changed.

## 1.2.4 – 12 December 2026

### New
- **"dertil" as one word.** 1.2.3 wrote "der til"; it is now "dertil" again everywhere ("Se hvem der rejser dertil").

### What you do differently
- Nothing.

### Good to know
- Includes everything in 1.2.3 and 1.2.2 below.

### Older content
Not affected.

## 1.2.3 – 12 December 2026

### New
- **"der til" instead of "derhen".** In Danish "derhen" is for short distances (walking to the shop); a journey goes "der til". The box and the BuildTrip page now say "Se hvem der rejser der til", "Vi viser dig hvem der kan bringe dig der til" and "Vis hvem der kan bringe mig der til".

### What you do differently
- Nothing.

### Good to know
- Includes everything in 1.2.2 below.

### Older content
Not affected.

## 1.2.2 – 12 December 2026

### New
- **The front-page box "Hvem kan levere din rejse?" fits any column.** Where the box is narrow, the two choices stack on top of each other instead of being squeezed side by side. Words are no longer split across two lines ("rejsebureau"), headings shrink to fit, and the buttons wrap their text instead of being cut off.
- **Clearer wording for choice a.** It promised more than BuildTrip does today. It now reads **"a. Jeg planlægger selv"**, the text ends with "Du booker selv hver del direkte hos dem.", and the button says **"Se hvem der kører derhen"** (changed to "der til" in 1.2.3) (was "Jeg bygger den selv" / "Byg din rejse"). On English sites: "I plan it myself" / "See who goes there".

### What you do differently
- Nothing. The box looks best in a full-width row of its own on the front page.

### Good to know
- BuildTrip today finds the providers that go to a destination and lets the reader save a list. It does not book, and it shows no prices.

### Older content
Not affected. Applies wherever the box is shown, from installation on.

## 1.2.1 – 11 December 2026

### New
- **The Import page says which site its bundled lists are for.** On traveltalk.travel: the English, international list (international airlines, rail, ferries, cruise lines and international and Nordic incoming agencies). On traveltalk.dk: the Danish list, the Danish route proposals and the 42 checked Danish agencies.

### What you do differently
- Nothing. On traveltalk.travel, "Load the bundled proposals" is replaced by a file upload, because there are no bundled proposals for that site yet (the button loaded nothing there).

### Good to know
- Which set loads follows the reader language under BuildTrip → Settings. Leave it on Automatic: Danish on traveltalk.dk, English on traveltalk.travel.

### Older content
Not affected. Providers already loaded stay as they are.

## 1.2.0 – 11 December 2026

### New
- **One "Approve all" for the whole Overview.** BuildTrip → Overview is now one list. Tick providers in as many destinations as you like and press **Checked: show ticked to readers** once (buttons at the top and the bottom). **Tick everything** ticks every waiting proposal, and **Approve all N** approves every waiting proposal in one go. Before, each destination had its own button and ticks in other destinations were lost.
- **Checked list of travel agencies** under BuildTrip → Import, point 3. The 42 agencies checked on 10 December against their own destination pages are bundled. Press **Load the bundled checked list**: each agency's checked destinations are shown to readers at once, with the check date, a better line for readers and the source. 11 ski and golf agencies are new (Nortlander, Højmark Rejser, Slopestar, Danski, OnlineSki, skirejser.dk, Snowtours, NordicGolfers, Bravo Golf, GolfPlaisir, Caddie Golfrejser).
- **Ving is removed.** Ving does not sell in Denmark (Spies is its Danish brand). On traveltalk.dk it is moved to the bin when 1.2.0 is installed and no import brings it back.
- **Removed from BuildTrip** list under Import. Moving any provider to the bin puts it on that list, so a later import does not bring it back. **Allow again** undoes that.

### What you do differently
1. After the update, go to BuildTrip → Import and press **Load the bundled checked list** (keep the box ticked). The message says how many destinations were shown, how many were taken away and which agencies were not changed.
2. Six agencies on the list have no destinations and are not changed: Abundance Travel, Gislinge Rejser and The Collection (not found), Apollo and Politiken Plus (their sites could not be read), and Ving (removed). Apollo's proposals still wait under Overview.
3. Destinations that BuildTrip cannot find under Rejsemål are skipped and named in the message. On traveltalk.dk that includes Kenya, Botswana, Rwanda, Senegal, Kap Verde and Finland: those categories exist but sit at the top level, outside Rejsemål. Move them under Afrika and Europa (Posts → Categories → Parent), press the button again, and they appear. Countries with no category at all (for example Estland, Polen, Montenegro, Færøerne) appear once the category is made.

### Good to know
- "The list is the truth" (ticked by default) means: for the agencies on the list, destinations that were approved earlier but are not on the list are taken away. That matters because all proposals were approved in one go on 10 December. Untick it to only add.
- Nothing changes for airlines, trains, ferries and the other providers.


## 1.1.0 – 10 December 2026

### New
- **New name: LMG BuildTrip** (formerly LMG Rejsebygger). English, so it fits every site. The wp-admin menu is now called **BuildTrip**. Readers on traveltalk.dk still see Danish words ("Hvem kan levere din rejse?", "Byg din rejse").

### What you do differently
- If you already installed LMG Rejsebygger 1.0.0: go to Plugins, deactivate and delete **LMG Rejsebygger**, then upload **LMG BuildTrip**. Providers, checks, settings and clicks are kept.
- Everything in the 1.0.0 notes below now lives under **BuildTrip** in the left menu instead of "Travel builder".

### Good to know
- Nothing else changed from 1.0.0.

### Older content
Not affected. Data made by LMG Rejsebygger 1.0.0 is used as it is.

## 1.0.0 – 10 December 2026

### New
- **Front-page box "Hvem kan levere din rejse?"** with two choices: **a. Jeg bygger den selv** (pick a destination, go to the travel builder) and **b. Lad et rejsebureau hjælpe** (goes to Rejsebureauer). Put the shortcode `[lmg_hvem_leverer]` in a Shortcode block on the front page, where you want the box.
- **Travel builder page "Byg din rejse"**: the reader picks a destination and how to travel (fly, tog, bus, færge, krydstogt) and can add a rental car, hotel and travel insurance. The page lists the providers that can take them there, most relevant first, plus the travel agencies that go there and a link to the destination's own page.
- **Min rejseplan**: readers add providers to a plan that stays in their browser. They can save it as a PDF or send it to their own email. Each part is booked direct with the provider: there is no combined price and no "book all" button.
- **Travel builder menu in wp-admin** (left menu, airplane icon): Overview, Import, Clicks, Settings, Release notes.
- **Provider list**: the bundled "Rejs med" list (airlines, trains, ferries, cruise lines, buses, car rental, travel agencies) loads under Travel builder → Import. About 186 providers.
- **Proposals: who goes where**: 241 proposed links between providers and the most visited destinations, loaded under Import. They are only proposals. Readers see none of them until you tick them as checked.
- **Clicks**: every "add to plan" and every click to a provider's page or site is counted per provider, destination and type. Travel builder → Clicks shows the totals and gives a CSV per month. This is the material for talks with providers.

### What you do differently
1. Travel builder → **Settings**: choose the destinations category (Rejsemål), fill in the hotels hub (/hoteller/) and the travel insurance hub if you want them shown, and Save. Then press **Make the builder page as a draft**, open the page, check it and publish it.
2. Travel builder → **Import**: press **Load the bundled list**, then **Load the bundled proposals**. The message lists destinations it could not find on the site.
3. Travel builder → **Overview**: one row per destination. Open "to check", tick the providers you have checked on their own route or destination pages and press **Checked: show to readers**. Wrong ones: **Not true: remove** (they will not come back on a later import).
4. While you are logged in, the builder page also shows unchecked proposals in yellow, so you can preview before you check. Readers never see those.
5. To give a provider a link: open it under Travel builder → Providers and fill in **Their page on this site** (post/page id). Links to their own site appear only while a paid tier runs, marked "Annonce".

### Good to know
- Ranking: the most relevant provider comes first (this country, then its region). A paid tier only changes the order among equally relevant providers. A section with no providers is not shown.
- Providers without a page on our site and without a paid tier are shown by name, without a link. That is on purpose: links stay on our site first, and outbound links are for paying partners.
- The proposals were made from general knowledge of routes, not from timetables. Check each one before you tick it.
- Result pages (with a chosen destination) are noindex. The builder page itself can be indexed.
- "Send to my email" opens the reader's own mail program. We do not collect the email address yet; that is a later step.
- Tested in a local WordPress with the Twenty Twenty-Five theme: settings, page, imports, check and remove, builder as editor and reader, add to plan, reload, PDF, phone width. Not tested on traveltalk.dk's own theme.
- The emoji icons need the site's normal emoji support; without it they fall back to the system font.
- .travel: the plugin speaks English there automatically, but there are no English proposals yet. .dk first.

### Older content
Not affected. Nothing on existing posts or pages changes. The front-page box appears only where you put the shortcode.
