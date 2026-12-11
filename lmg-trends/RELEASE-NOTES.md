# LMG Trends – release notes

## 1.2.0 – 11 December 2026

### New
- Interests and ski lists are now ranked by how many times Danes searched on Google last month, a real number instead of the Google Trends index. Google Trends could not measure small words such as "golfrejse" or "vinrejse" (they came out as 0) and counted the Safari browser as safari trips. Destinations still use Google Trends, which works well for country names.
- One row can have several search words, separated by commas, for example "golfrejser, golfrejse, golfferie". Their searches are added up. Hover over the number in "Searches a month" to see each word's share.
- Each list has a new setting, "Ranked by", under List settings: Automatic (destinations by Google Trends, interests and ski by Google searches), Google Trends, or Google searches.
- On the update page, interest and ski lists get a "Fetch Google searches" button instead of the Google Trends comparisons.

### What you do differently
- Under Lists, replace the search words of Rejseinteresser and Skirejsemål with the forms people type (the text to paste comes with this release). Then press "Fetch Google searches" under those two lists on the update page.
- Suggested change in Settings → "Source line": "Google Trends og Googles søgetal, {country}, {period}. Traveltalks egen beregning." And a line for the method box: "Rejseinteresser og skirejsemål rangeres efter antal søgninger på Google den seneste måned."

### Good to know
- "Last month" is the last full month Google reports, so in mid-December it is November. The message after fetching names the month.
- Cost: about $0.08 per list.
- Tested on a local test site with made-up DataForSEO answers. The search numbers themselves were not checked against real data; the first real fetch on traveltalk.dk shows them.
- The search words are a first suggestion. If a row looks too low, add the form people use (for example "skirejser østrig").

### Older content
- Not affected. Published updates keep their scores. Scores already in a draft stay until you fetch again.

## 1.1.0 – 11 December 2026

### New
- A "Fetch from Google Trends" button under each list on the update page. It gets all the comparisons for that list straight from Google Trends through DataForSEO, with the country, the period and the Travel category already set, and reads them in. No downloads, no picking files.
- A new column, "Searches a month", shows how many times a month each search term is searched on Google in the country (from Google Ads data). It is shown in wp-admin only, never on the site, and does not change the ranking.
- The downloaded-files way still works, folded under "Or do it by hand with downloaded files".

### What you do differently
- Start an update as before, then press "Fetch from Google Trends" under each list, check the ranking and press "Approve and publish".
- If the page stops before it is done, press the button again: comparisons already read are skipped, so it continues where it stopped. Tick "fetch again" only if you want fresh numbers for all of them.

### Good to know
- Uses the DataForSEO login already on the site (the one entered under LeisureIntel → Muligheder, also used by the Generator). Without it, the button is not shown and the manual way is used.
- Cost: about $0.01 per comparison and $0.08 for the monthly searches, so about $0.13 (under 1 kr.) for the 20 destinations.
- Tested on a local test site with DataForSEO answers built from the real Google Trends files of 11 December; it gave the same ranking as the files (Thailand first, Spanien 100). Not yet tested against DataForSEO itself, so the first press on traveltalk.dk is the real test. If DataForSEO refuses, the message at the top says why.
- The same days-without-numbers rule as 1.0.5 applies.

### Older content
- Not affected. Updates already published keep their scores. Scores already read into a draft stay; the button only fetches comparisons that are still missing.

## 1.0.5 – 11 December 2026

### New
- Stricter about days without numbers. 1.0.4 left out a day only when most terms showed 0. Gunnar's next files showed days where Spain (the anchor) was 0 while Thailand or Norway had a rough number, and those days pushed the other countries too high (Thailand came out 5.6 times Spain instead of 4.5). Now a day counts only when every term in the file has a number. If fewer than 7 such days are left, the days where the anchor has a number are used instead.

### What you do differently
- Nothing. Read the same files again; no new downloads needed.

### Good to know
- With the files from 11 December this leaves about 15 of 30 days per file, which is the part of the month where Google reports travel searches day by day.
- Tested with the four real Travel-category files from 11 December on a local test site. Not yet tested on traveltalk.dk itself.

### Older content
- Updates already published keep their scores. Drafts get the new calculation when files are read again.

## 1.0.4 – 11 December 2026

### New
- Days without numbers are left out. With the Travel category on, Google shows 0 on days when too few Danes searched for a term to report a figure. Those days are gaps, not real zeros. A day where most of the terms in a file show 0 is now left out, and the message after "Read files" says how many days were left out per file. In the first real file, 14 of 30 days were empty; counted as zeros they made Italy and France look 3.5 times bigger than Spain instead of about 2 times.

### What you do differently
- Nothing. Read the same files again; no new downloads needed.

### Good to know
- If fewer than 7 days with numbers are left in a file, all days are used, so a very quiet comparison still gets a score.
- Tested with the real Travel-category file from 11 December on a local test site. Not yet tested on traveltalk.dk itself.

### Older content
- Updates already published keep their scores. Drafts get the new calculation when files are read again.

## 1.0.3 – 11 December 2026

### New
- Only travel searches count. The comparison links now open Google Trends with the Travel category ("Rejser") set. Before, a search for "USA" or "Japan" counted news, sport and politics too, so USA came out about four times bigger than Spain. A file downloaded without the Travel category is skipped with a message telling you to download it again from the link.
- One-day spikes no longer decide the list. For each search term, the 3 highest and 3 lowest days of the 30 are left out before the average is taken. Example from the first update: Portugal had one day at 100 on 14 November (most likely news or football) and otherwise sat around 3; it now ranks on its normal level instead of jumping past Spain.

### What you do differently
- Download the comparisons again from the links on the update page; files downloaded before 1.0.3 are "Alle kategorier" and are skipped. Then press "Read files" as before.
- The category is a setting per market (Settings → "Google Trends category number", 67 = Travel). Leave it at 67.

### Good to know
- The anchor term is treated the same way, so all terms stay on one scale.
- The method box on the list page can say this in one line if you like (Settings → "Method box text"), for example: "Enkeltdage med usædvanlige udsving, fx nyheder eller sport, tæller ikke med."
- Tested with the real Google Trends file from 11 December on a local test site. Not yet tested on traveltalk.dk itself.

### Older content
- Updates already published keep their scores. Drafts get the new calculation when new files are read.

## 1.0.2 – 11 December 2026

### New
- Under Lists, each list's settings (title, phrase in badges, anchor term, kind) are folded away under "List settings", so they can't be changed by mistake while you work on the rows.
- Page titles under each row show dashes and quotes properly instead of codes such as "&#8211;".

### What you do differently
- To rename a list or change its kind or anchor term, click "List settings" above its rows. For a new list ("+ Add a list") the settings are open from the start.

### Good to know
- Nothing else changed. Tested on a local test site; not yet tested on traveltalk.dk itself.

### Older content
- Not affected. Lists, updates and badges stay as they are.

## 1.0.1 – 11 December 2026

### New
- Lists are easier to work with: under Lists, a row of buttons (Rejsemål, Rejseinteresser, the ski list …) shows one list at a time, with the number of rows on each button. "+ Add a list" opens an empty list.
- A "Find a row in this list" box hides every row that doesn't match what you type.
- Each list is now a table: Name, Search term in Google Trends and Our page, with "+ Add a row" and "Remove" on each row.
- Our page is a search box: type a few letters and pick the page from the list that drops down. Under each row you see which page it points to (title and address), or "No page – shows without a link".

### What you do differently
- No more page numbers: type in Our page and pick from the list. If the name field is empty, it is filled from the page you pick.
- To paste many rows at once, open "Edit as text" under the table. It works as before (Name | search term | our page).
- After "Save lists" you stay on the list you were working on.

### Good to know
- The search covers published and draft pages and posts, pages first.
- "Find missing pages" works as before.
- Tested on a local test site: switching lists, filtering, searching and picking a page, adding and removing rows, editing as text, adding a new list and saving. Not yet tested on traveltalk.dk itself.

### Older content
- Applies automatically. Your lists, page links, updates and badges stay exactly as they are; only the Lists screen looks different.

## 1.0.0 – 6 December 2026

### New
- A "Lige nu" list of the destinations and travel interests people in one country search for most, based on Google Trends for that country over the last 30 days.
- Two Top 10 lists (destinations and interests), and for an interest such as ski, the top 3 destinations inside it.
- A small dated badge at the top of every page in the Top 10, in three levels: "Lige nu topper …" for number one, "Lige nu i top 3 …" and "Lige nu i top 10 …". Each badge names the source and period and links to the list page.
- Arrows show the movement since the last update, and a "På vej op" line names the fastest risers.
- A table of earlier number ones on the list page, plus a short method box saying it is search interest, not bookings.
- An overview for you and sales: the Top 10 with our own Search Console impressions for each page (from Rank Math), optional Bing search counts, and ready-made sales lines to copy.
- Markets are settings: Denmark is set up; Norway, Sweden, Finland and others can be added with their own country code, texts and lists.

### What you do differently
- Where to find it: LeisureIntel → Trends (Lige nu). On a site without LeisureIntel it is under LMG SEO, or Tools.
- Once: create a page (for example "Danskernes rejsemål og rejseinteresser lige nu"), put `[lmg_trends]` in it, and choose it under Settings → List page. Then check the rows under Lists and press "Find missing pages" to connect each name to our page.
- Every two weeks: Updates → "Start a new update". Click each suggested comparison, download the Google Trends file ("Interest over time", the download arrow), upload it under the right list and press "Read files". Check the ranking, then press "Approve and publish".
- Nothing shows on the site before you press "Approve and publish". "Take back to draft" removes it again.

### Good to know
- Google Trends has no open data access yet, so the files are downloaded by hand. Every comparison must include the list's anchor term, so the groups can be put on one scale. The plugin warns when a file lacks it.
- Badges disappear by themselves 21 days after publishing unless a new update is published. You can change the number of days under Settings.
- Paid partners have no influence on the list or the badges.
- Bing numbers and our Search Console numbers are shown only in the admin, never on the site.
- Tested on a local test site (WordPress 6.8 with test pages and test data). Not yet tested on traveltalk.dk itself.

### Older content
- Not affected. Badges appear only on pages connected to a row in a list, and only after an update is published.
