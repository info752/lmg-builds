# LMG Newsletter Popup

## 1.0.2 (16 Dec 2026)

- Gunnar: no welcome gift (the "solferie-bog" and "50 Places" guide were never sent). Instead a stronger promise we can keep:
  - .dk: "Rejser, du ikke finder i brochurerne" / 3-4 gange om måneden: nye rejsemål, redaktionens egne fund og de gode tips, der aldrig kommer med i katalogerne. Plus vores egne rejsevideoer. / ✓ Håndplukket af redaktionen. Ingen spam, og du afmelder med ét klik.
  - .travel: "Trips you won't find in the brochures" + the same in DE/FR/ES/IT/SV/NO/FI.
- Saved copies of the old texts are cleared once, so the new ones show even where the settings were saved.

## 1.0.1 (16 Dec 2026)

- Phones: by default a small bar at the bottom (about 15% of the screen), only after the reader has scrolled; no timer, no dark overlay, keyboard not forced open. Google can demote mobile pages whose text is covered by a popup soon after arrival. Setting "On phones": bar (default) / same popup / off.
- Bot guard: honeypot, sign-ups sent under 1.5 s after the popup opened, and Gmail names cut up by 3+ dots are kept as "Blocked as bot" and never sent to Brevo (the bot gets a quiet "thanks"). Also applies to sign-ups from the in-article box, Aianna and LMG Match that call the Brevo Bridge directly. Blocked ones are shown separately and not counted as sign-ups.
- Tested locally 53/53.

## 1.0.0 (16 Dec 2026)

Replaces LMG Signup Popup 1.0 (switched off automatically on activation; it stays installed).

**Why:** the old popup only opened when the mouse left the window (never on phones), the sign-up said "thanks" even when it failed on traveltalk.dk/.travel, and nothing was kept on the site.

- When it opens (Tools → Newsletter sign-ups): after N seconds (default 20), or at N % scroll (default 40), or when the mouse heads for the tabs (computers); whichever comes first. Optional "from page N of the visit", "not on these pages".
- "Not now" or ×: shown again after at most 48 hours (setting 1–48, capped in code).
- Signed up, "I already subscribe", or arriving from a newsletter (utm_medium=email): never again in that browser (localStorage + cookie renewed each visit).
- Waits while the Complianz cookie banner or a travel video is showing.
- Every sign-up is stored in the site's own table first, then sent to Brevo through the existing LMG Brevo Bridge (/lmg/v1/subscribe). Failed sends are retried hourly (6 tries); red dashboard line while any are waiting. Sign-ups from inline boxes, Aianna and LMG Match that call the bridge directly are logged too.
- Admin: counts, Brevo status per sign-up with the bridge's reply, "Send a test sign-up", "Send waiting sign-ups now", CSV download, texts and colour per site.
- Traveltalk language folders (/en/ /de/ /fr/ /es/ /it/ /sv/ /no/ /nb/ /fi/) get the popup in that language (no welcome-gift line there).
- Test switches: ?lmgnp=show opens it, ?lmgnp=reset forgets this browser.

Tested in a local WordPress 6.8 with a stand-in bridge: 42/42 checks (timers, scroll, exit, phone, 47 h/49 h re-show, sign-up ok/existing/invalid/Brevo down/no bridge, retry, cookie banner, old cookie, admin save/test/CSV). Not tested against the real Brevo account.
