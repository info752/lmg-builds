# LMG GA4 Key

## 1.0.1 (2026-12-05)

**New**
- After you press "Upload key" you come back to the GA4 key page with a clear message. Before, you landed on "Sorry, you are not allowed to access this page" and never saw whether the key was taken.
- If a file is refused, the message now says why: not JSON, not a service account key (for example an OAuth client file), or a key that can't be read.

**What you do differently**
- Nothing. Go to LeisureIntel → GA4 key (upload), choose the .json file, check the Property ID and press Upload key.

**Good to know**
- The Property ID is now saved even when the key file is refused.
- The Property ID field no longer shows traveltalk.dk's ID on other sites; it is empty until you fill it in.
- Tested on think-smarter.net: the page opens and the return after upload lands on the right page. The upload of a real key was done by you, not by Claude.

**Older content**
- Not affected. A key already uploaded stays in use.

## 1.0.0 (2026-11-26)
- "Upload key" page under LeisureIntel (GA4 key): upload the Google service account .json from wp-admin, no Hostinger file manager needed.
- Key is stored outside the web root (falls back to a locked folder in wp-content) and LeisureIntel is pointed to it.
- Page shows the service account address to add in GA4, and runs a live read to confirm "GA4 aktiv".
