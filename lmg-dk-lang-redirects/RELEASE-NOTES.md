# LMG DK Language Redirects – release notes

For editors and reviewers on traveltalk.dk. Newest first.

## 1.3.0 – 29 Dec 2026

### New
- **English addresses on traveltalk.dk no longer show Danish articles.** Addresses like traveltalk.dk/en/rejsemal/asien/asiens-10-mindste-lande/ opened the Danish article with its Danish title. Google showed them to people searching in English, who did not click: in the last eight weeks such addresses were shown 5,461 times and clicked 3 times. They now move on for good (a permanent redirect): to the same article in English on traveltalk.travel when it is published there, otherwise to the Danish article itself. The same goes for German, French and the other non-Nordic languages.
- The Language redirects page under Tools says so in one line, and the redirects show up in its list of redirected addresses.

### What you do differently
- Nothing day to day. To install: Tools → LMG Updates → Update on traveltalk.dk, then Purge All in LiteSpeed (otherwise the old pages stay in the cache for a while).
- Check after installing: https://www.traveltalk.dk/en/rejsemal/asien/asiens-10-mindste-lande/ should open the English page on traveltalk.travel, and https://www.traveltalk.dk/rejsemal/asien/asiens-10-mindste-lande/ should still open the Danish page.

### Good to know
- An article only goes to traveltalk.travel when LMG Generator has it listed as published there, the same list that tells Google which language versions belong together. If the English version is a draft, the reader lands on the Danish article.
- Swedish, Norwegian and Finnish addresses are not touched. Danish articles shown under /sv/, /se/, /no/ and /fi/ have the same problem on a smaller scale (a few hundred Google showings in eight weeks); that is left for a later version.
- Tested on a test site: an article with a published English version went to traveltalk.travel; articles without one, or with only a draft, went to the Danish page; German and Danish prefixes went to the Danish page; Swedish and Finnish were left alone; a real translation at its own address, the language front pages and old addresses that do not exist behaved as before; no errors. Not tested: the live site, and category pages under /en/.
- Google needs some weeks to drop the old addresses and pick up the English ones. We read the result in Search Console on 26 January.

### Older content
- Applies automatically from installation on, to all existing articles. Nothing to run.

## 1.2.0 – 16 Dec 2026

### Fixed
- **15 Swedish, Norwegian and Finnish pages on traveltalk.dk answered 301** (/se/resebranschen/, /se/pa-vagen/, /no/reisebransjen/, /no/paa-veien/, /fi/tiella/, /fi/junalla/ and 9 more). They are published pages in the sitemap, but 1.1.0 sent them to the language front page, so Google was told to index pages that move away. A published page at the address is now shown. If one is ever unpublished, the old redirect applies again, so the address never gives a 404.

### What you do
- Press Update (LMG Updates), Purge All in LiteSpeed, then Generator → Edition check → Run now.

## 1.1.0 – 10 Nov 2026

### New
- **Swedish, Norwegian and Finnish stay on traveltalk.dk.** The front pages /sv/, /no/ and /fi/ and the translations under them are no longer sent to traveltalk.travel. This ends the loop where traveltalk.dk sent /sv/ to traveltalk.travel and traveltalk.travel sent it back.
- **Old Nordic addresses go to the right front page on traveltalk.dk.** /se/ goes to /sv/, /nb/ goes to /no/, and the old Nordic pages (for example /no/med-fly/ or /fi/tiella/) go to that language's front page on traveltalk.dk instead of traveltalk.travel.
- English, German and the other languages are sent to traveltalk.travel as before.

### What you do differently
- Nothing. Install it over the existing plugin (Plugins → Add New → Upload → Replace current), then purge LiteSpeed.
- Do not tick "Redirect these now" under Tools → Language redirects. The Swedish, Norwegian and Finnish lines are no longer listed there; the English and German ones still are.

### Good to know
- Tested: the code loads without errors, and a local test of the addresses above gave the expected targets. Not tested on the live site.
- Check after installing: https://www.traveltalk.dk/sv/ and https://www.traveltalk.dk/no/ open on traveltalk.dk; https://www.traveltalk.dk/en/ still goes to traveltalk.travel.
- Version 1.0.0 was not in the repository before today; it was copied from the live site first, so the change can be seen line by line.

### Older content
- Applies automatically from installation on. Nothing to run.
