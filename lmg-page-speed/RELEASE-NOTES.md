# LMG Page Speed

## 1.0.0 (10 Dec 2026)

New plugin for traveltalk.travel and traveltalk.dk. Settings: Tools → LMG Page Speed. Each fix can be switched off there. First install is a zip upload (Plugins → Add New → Upload Plugin).

What it does:
- **Cache warm-up.** Every 10 minutes it opens 20 pages that may not be cached yet: the front page each time, then the most recently changed pages, then the rest in rotation (translations included). A page that isn't cached took 1.1–1.7 s to start loading on .travel (measured 9 Dec). A cached page takes 0.1–0.4 s. It skips a run when the server is busy. The settings page shows the share of pages that were already fast, and it should rise over the first days.
- **Right image first.** The logo and the images in the sidebar and footer (the Bottiglia wine ad, for example) are no longer preloaded with "load first" priority. The ad is now lazy-loaded.
- **No Noto Serif web font.** Only the Brevo newsletter form asked for it, and it was loaded from Google by a script. The form now uses the site's own font.
- **Mobile menu printed once.** Kadence prints the main menu twice (desktop and mobile). The mobile copy is held back in a template until the visitor touches the page or opens the menu. On a phone, the page's elements at load went from 1,969 to 1,432 on the .travel front page, and from 1,827 to 1,290 on an article.
- **Lazy YouTube pictures.** YouTube preview images load when the visitor scrolls near them, not when the page opens.
- **Sizes for .dk images (.travel only).** Article images hot-linked from www.traveltalk.dk had no width, height or smaller versions. Each one is measured once, 25 at a time in the background. Pages then get width/height, so text no longer jumps, and the 768/1024/1536 px .dk versions for phones.

The changes reach each page when its cache renews, within a day. On save, the front page is refreshed straight away. It does not purge the whole site.

Tested:
- The HTML pass ran on saved live .travel pages (front page, German and English articles).
- In Chrome at phone size: the mobile menu opens, all 170 items are there, and submenus open. This was tested both before and after the theme script loads, with no console errors.
- Local WordPress 6.9: activation, settings save, warm-up run, .dk image measuring (logic checked on .travel images, because .dk can't be reached from the build machine), and deactivation clears the schedules.

Not tested: on the live server itself. That includes whether the warm-up can go straight to the server or has to use the normal address (it falls back by itself), and real PageSpeed scores.

Turn off: untick a fix in Tools → LMG Page Speed, or open any page with `?lmgps_off=1` to compare.
