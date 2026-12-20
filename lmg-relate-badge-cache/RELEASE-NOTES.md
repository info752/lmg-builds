# LMG Relate badge cache – release notes

## 1.1.0 – 20 Dec 2026

From "plugins should not add substantial load times in admin".

- **Admin pages never wait for leisuretalk.net.** LeisureRelate Satellite asks the hub for its queue on every admin page, to show the number on its menu. 1.0.0 kept the answer for 10 minutes, so one page in every 10 minutes still waited 0.5–0.9 s (measured 20 Dec), and after a cache flush every page waited.
- Now the menu shows the last known number at once. When it is older than 10 minutes, it is refreshed in the background (WP-Cron), and a page never waits for that. Until the first answer has arrived, the number is simply not shown.
- The LeisureRelate screens (Prospects, Leads) still read the hub live. After Approve or Dismiss, the menu number is refreshed in the background right away.
- Walked through with stubs: first page (no number, background job queued, 0 calls to the hub), background job (1 call), next page (number shown, 0 calls), LeisureRelate screen (live call), copy older than 10 minutes (old number shown, refresh queued).

## 1.0.0 – 19 Dec 2026

- 10-minute cache and 3-second time limit for the menu badge call.
