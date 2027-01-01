# LeisureSocial – release notes

For editors. Newest first.

## 2.1.1 – 1 Jan 2027

### Fixed
- **Each site has its own default hashtags.** think-smarter.net suggested "#travel #traveltalk" under Share to Social. Now: #ThinkSmarter there, #vin #winetalk on winetalk.dk, #sport #worldsporttalk, and #travel #vacationtalk. The traveltalk sites are unchanged.
- Posts that were saved with only the old traveltalk tags on another site show that site's own tags. Hashtags you wrote yourself are kept.

### What you do differently
- Nothing. Other defaults: LeisureSocial → Settings → Default hashtags.

### Good to know
- Posts already shared are not changed.
- Tested on a WordPress 6.9 test site, not on the live sites.

## 2.1.0 – 17 Dec 2026

### New
- **Post queue** (LeisureSocial → Post queue). One post, written once, goes to the site's Facebook Page and its X account: 3-4 lines, an English line on Danish sites, the link with the article's own picture, and 1-2 hashtags.
- **Suggest posts** drafts posts from the newest updated articles with a picture that were not shared in the last 90 days. **Add a post you choose** takes a post's address or ID. The post screen has an **🗓 Add to post queue** button too.
- Drafts are written by Claude with the house rules (strongest fact first, little-known details, no obvious advice, "dertil" not "derhen"), using the Claude key the Generator or LeisureIntel already has on the site. Without a key the draft is the title plus the first two sentences.
- **Nothing goes out until you press Approve.** Approved posts go out on the weekly rhythm: Mon, Wed and Fri at 09:00 (site time), one post per slot. Change days and time under **Rhythm**, or the time of a single post in its card.
- X gets the same post. If it is longer than X allows (280), X leaves out the English line, then the hashtags, then shortens the text. The counter under each card shows the X length as you type.
- **Sent and how it went**: per post, visits to the article from X and from Facebook (counted on the site, also on cached pages), X views, likes, reposts and replies, and Facebook reactions, comments and shares. Numbers are read once a day for 21 days, or now with **Update numbers**. Links carry utm_source=x / facebook and utm_campaign=ls2q, so GA4 shows them too.
- Settings has a new **X** section for the four keys from console.x.com (app with Read and write).

### What you do differently
- Press **Update all now** in the yellow LMG notice.
- Facebook: the Page ID and Page Access Token in Settings must be filled in (traveltalk.dk has them; check the other sites).
- X: create an app at console.x.com for each site's X account, buy a few dollars of credits (X charges per post since Feb 2026), and paste the four keys in Settings.
- Then: Post queue → Suggest posts → read, change, Approve.

### Good to know
- Each site posts to its own accounts: traveltalk.dk to its Page and X account, think-smarter.net to @ThinkSmarterNet, and so on.
- If a send fails (for example no X credits left), the card says why and stays as **Not sent**. **Try again now** only retries the platform that failed, so nothing is posted twice.
- Tested on a test WordPress (Danish site language) with Facebook, X and Claude answers simulated: suggest, add by address/ID, edit, save, approve, back to draft, write again, remove, approve all, send with nothing connected, send, X failing then retry, the 15-minute timer, visit counting from X and Facebook links, and the numbers table. The X sign-in signature was checked against a standard OAuth library. Not tested against the real Facebook and X accounts.

### Older content
- Not affected. The share buttons and share log on each post work as before; queue sends are added to the same log.

## 2.0.4 – 25 Nov 2026

### New
- **Captions follow the site's language.** On traveltalk.travel and other English sites the captions now read "👉 Read the full article", "🔗 Link in bio — or search for" and "Read more". Danish sites keep "Læs hele artiklen", "Link i bio — eller søg på" and "Læs mere".
- When no hashtags are set, English sites start from #travel #traveltalk; Danish sites keep #rejser #traveltalk.

### What you do differently
- Nothing. Press **Update all now** in the yellow LMG notice on each site.

### Good to know
- The language comes from Settings → General → Site Language. A site set to Danish gets Danish captions; everything else gets English.
- Hashtags already saved in Settings → LeisureSocial, or on a single post, are kept as they are. If traveltalk.travel has Danish hashtags saved there, change them by hand.
- The article title and excerpt are taken from the post as before, so they are in the post's own language.
- Tested on a test WordPress with the site in English and in Danish: captions and all three copy buttons worked. Not tested on the live sites.

### Older content
- Not affected. Captions are built when you open the post, so older posts get the new wording from installation on; the share log stays as it is.

## 2.0.3 – 25 Nov 2026

### New
- **"📷 Copy for Instagram" copies the caption again.** The button looked for the caption under the wrong name, so it copied nothing and said "The caption is empty". It now copies the Instagram caption from the Captions tab. The same fault and fix apply to "Copy for YouTube".

### What you do differently
- Nothing. Click "📷 Copy for Instagram", open the app and paste.

### Good to know
- If you edit the Instagram caption in the Captions tab first, your edited text is what gets copied.
- Tested on a test WordPress with the classic editor: 2.0.2 copied nothing and showed "The caption is empty"; 2.0.3 copied the caption. Not tested on the live sites.
- The captions are still written in Danish ("Læs hele artiklen", "Link i bio") on every site, also on traveltalk.travel. Changed in 2.0.4.

### Older content
- Not affected. The share log on each post stays as it is.

## 2.0.2 – put in the LMG Updater list 25 Nov 2026

### New
- Nothing new in the plugin. This is exactly the version that runs on traveltalk.dk, now offered to the other sites through LMG Updater so all sites run the same version.

### What you do differently
- On each site still on 2.0.1: press **Update all now** in the yellow LMG notice. LeisureSocial is a one-file plugin; the Updater keeps a copy of the old file (Tools → LMG Updates → "Put this version back").

### Good to know
- The copy was taken from traveltalk.dk with "Download a copy" on 25 Nov 2026. Tested on a test WordPress: 2.0.1 → 2.0.2 installed and stayed active. Not tested on the live sites.

### Older content
- Not affected. The share log on each post stays as it is.
