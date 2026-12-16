# LMG Match – release notes

For editors and reviewers on traveltalk.dk. Newest first.

## 0.5.0 – 16 Dec 2026

**New**
- **"Må vi sende dig 3 rejseforslag til …?" at the end of the ski-finder.** When the finder's answer includes Saalbach-Hinterglemm, Ischgl or Sölden, a box under the results offers the reader 3 trip proposals for that resort. If more than one of them matched, the reader picks which one. The reader's six answers go along as wishes (who, level, what matters, how they travel, when, budget), and "when" is filled in from the finder. Free and with no obligation, same wording and consent text as the safari box.
- **The same box mid-text on the three resorts' own guides**: Saalbach, Skiferie i Ischgl and Skiferie i Sölden.
- **Requests land where the safari requests land**: Settings → LMG Faktabokse → Quote requests, with a mail to you and a confirmation to the reader. From there you send the wishes (never the reader's name or e-mail) to up to 3 agencies and forward their proposals.
- **Settings → LMG Match pop-up → "Trip proposals (test)"**: one line per resort (place = name = post). Add a resort with one line, empty the box to switch it off.

**What you do differently**
- Needs LMG Faktabokse 1.5.0 or newer with quote requests on (PR #75, or #83 which includes it). Without it nothing shows, and the settings line says so.
- After the update: LiteSpeed Cache → Toolbox → Purge → Purge All.
- Take the ski-finder once on the ski hub (Skiferie i hele verden) with "Vennerne, Øvet, Après-ski" and send yourself a request, to see both mails arrive.
- Line up the agencies for the three resorts before the first requests come in (list delivered with this version).

**Good to know**
- Walked through in a local WordPress with Faktabokse 1.6.0: finder to results, picking another resort, sending without name or tick (clear message), sending for real (request saved, both mails written), the box on a resort guide, phone width. Not tested live.
- Opens and requests count per resort in Faktabokse's numbers, and in LMG Match's own readout as new events, so you can show agencies the interest.
- The finder only suggests Saalbach to groups of friends today, because our one Saalbach article is written for them. A family-friendly Saalbach article would let families reach it too.
- Faktabokse's budget steps are safari-sized, so the request says "Ved ikke endnu" and the finder's budget answer goes in the wishes instead.
- Limit: 5 requests an hour from the same connection.
- traveltalk.travel: nothing changes there until resorts are filled in on its settings page (Danish only for now).

**Older content**
- Not affected. The finder, its results and the mail/PDF buttons work as before; the new box only appears for the three resorts.

## 0.4.0 – 11 Dec 2026

**New**
- **Golf-finder: "Hvilken golfbane passer til dig?"** Six questions (when, how far, kind of course, what else, your game, budget). The answer is 5 of our own golf posts, with a picture and a "Matcher: …" line on each. Built from 46 published golf posts on traveltalk.dk, mapped by hand; every answer option is backed by at least 3 posts, and no combination of answers gives an empty result (all 17,820 tried).
- **Ski-finder: "Hvilket skisted passer til dig?"** Replaces the old general ski set with skier questions (who is going, how good, what matters most, how you travel, when, budget). 73 ski posts mapped by hand; all 8,100 combinations give results. Same set name, so the box already on the ski hub (Skiferie i hele verden) and the pop-up on ski posts upgrade by themselves.
- **"Få dine forslag på mail".** Under the results the reader can type an e-mail and get the list sent, with links and pictures. A tick box (off by default) also signs them up for the newsletter through LMG Brevo Bridge, tagged golf or ski. Without the tick the address is used for this one mail only and not stored.
- **"Gem eller udskriv som PDF"** prints just the results.
- **The finder sits on the Golfrejser pillar by itself**, after the intro and before the first heading. Settings → LMG Match pop-up → "Finders on pages" (one line per page: `44487 = traveltalk-golfrejser`). No page text is changed.
- **Golf and ski posts get their own pop-up** ("Find din golfbane" / "Find dit skisted") instead of the country set.

**Fixed**
- The newsletter form under results said "Tak. Tjek din indbakke" but sent the address nowhere. It now really signs up through LMG Brevo Bridge.

**What you do differently**
- After the update: LiteSpeed Cache → Toolbox → Purge → Purge All.
- Open traveltalk.dk/rejseinteresser/golfrejser/ and take the golf-finder once; send the result to your own mail to see that mail goes out from the site.
- Nothing to do on the ski hub.

**Good to know**
- Walked through in a local WordPress: every question, Back, Skip, results, wrong e-mail, send with and without the newsletter tick (mail and Brevo log checked), print, Try again, the pop-up on a golf post and a ski post, no pop-up on the pillar itself, phone width.
- Pictures come from the posts' own featured images.
- Some golf posts sit outside the Golfrejser category (Golfrejser i Tyskland, Golf i Vietnam, Golfferie i Østrig, Island, Boracay, Mallorca); the finder uses them anyway.
- traveltalk.travel comes next: the screen words can now be set per set, so an English set is configuration.

## 0.3.1 – 1 Nov 2026

**New**
- **The questions now come as a pop-up after 10 seconds, not as a thin bar.** A green card in the middle of the page says "Svar på 5 spørgsmål på 10 sek. og du er klar til afgang." (the number is the real number of questions in the set, 5 or 6) with the button "Find din rejse". The button opens the questions in the same window; the reader stays on the article. A × or a click outside closes it.
- **The questions can always be found again.** A small green button "Find din rejse" stays at the bottom right of the page, also after the pop-up is closed, so a reader can come back and answer with another set of interests. Any menu item or button that links to the address #find-din-rejse opens the questions too (Appearance → Menus → Custom Links, address #find-din-rejse).
- Settings → LMG Match pop-up has the seconds (10 to begin with), the text, the button text and the text of the small button.

**What you do differently**
- After installing: LiteSpeed Cache → Toolbox → Purge → Purge All, then open traveltalk.dk with ?lmgbar=1 at the end of the address to see the pop-up at once.
- Choose the question set for the front page in Settings → LMG Match pop-up.
- Optional: add a menu item "Find din rejse" with the address #find-din-rejse.

**Good to know**
- A visitor who has seen the pop-up does not get it again for 14 days (remembered in their own browser); the small button is always there.
- Neither the pop-up nor the small button shows on a page that already has the questions built in. The #find-din-rejse link still works there.
- Not tested on the live site and not run inside WordPress before; tried in a browser against a test page only.

**Older content**
- Not affected. This replaces the bar from 0.3.0, which was never installed.

## 0.3.0 – 1 Nov 2026

**New**
- **A slim bar at the bottom of the page offers the questions.** After 25 seconds a thin green bar slides up: "Tag få spørgsmål på 10 sekunder – og du er klar til afgang." with the button "Find din rejse". The button opens the questions in a window on top of the page; the reader stays on the article. A × closes the bar.
- **The bar picks the question set that fits the article.** An article about Italy gets the Italy questions, a wine article the wine questions. The front page and articles without a matching set get the set chosen in Settings → LMG Match bar (to begin with: Eventyrrejser).
- **Settings → LMG Match bar:** on/off, seconds before it appears, days before the same visitor sees it again (14), where it shows (articles and front page; articles only; every page), which set the front page uses, and the two texts.

**What you do differently**
- After installing: open traveltalk.dk with `?lmgbar=1` at the end of the address (for example traveltalk.dk/?lmgbar=1) to see the bar at once, whatever the cooldown. Press the button and answer the questions.
- Then LiteSpeed Cache → Toolbox → Purge → Purge All.
- Choose the question set for the front page in Settings → LMG Match bar.

**Good to know**
- A visitor who closes the bar or opens the questions does not see it again for 14 days (remembered in the visitor's own browser).
- The bar does not show on a page that already has the questions built in.
- The five or six questions come from the set; the bar text says "få spørgsmål" because the sets have five or six.
- Not tested on the live site, and not run inside WordPress before this version: LMG Match has not been installed on traveltalk.dk until now. The bar and the window were tried in a browser against a test page only.
- The text in the bar is ours to change in Settings; it reaches visitors only after a cache purge.

**Older content**
- Not affected. Pages that already carry the questions work as before; no catch-up is needed.
