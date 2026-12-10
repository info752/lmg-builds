# LMG BuildTrip – release notes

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
