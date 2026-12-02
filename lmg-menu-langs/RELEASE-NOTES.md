# LMG Menu Languages – release notes

## 1.0.0 – 2 December 2026

**New**
- In the top menu on traveltalk.dk, each destination with a published translation now shows small language links after its name, for example "Østrig SV FI EN↗".
- NO, SV and FI open the Norwegian, Swedish and Finnish page on traveltalk.dk. EN↗ opens the English guide on traveltalk.travel in a new tab.
- Only languages that really exist are shown. Destinations without translations look exactly as before.
- Hovering a code shows "Østrig på svensk" and so on.

**What you do differently**
- Nothing. The links come from the same translation list the Translator already uses for its language tags, so a new translation appears in the menu by itself once it is published.
- To add a country to the menu itself, use Appearance → Menus as before. The language links then follow automatically.

**Good to know**
- Shown on screens wider than 1024 px only. The phone and tablet menus stay as they are.
- Only Norwegian, Swedish, Finnish and English are shown, to keep the menu short. German, French, Spanish and Italian are on traveltalk.travel and reachable from there.
- Only for traveltalk.dk. On traveltalk.travel the plugin does nothing.
- When a translation is published or withdrawn, the page cache is cleared (at most once every 10 minutes) so every page shows the updated menu.
- Tested by laying the links into the live traveltalk.dk menu in a browser at 1440, 1100 and 375 px wide (Europa and Asien columns), and by running the plugin's code outside WordPress. Not yet run inside a real WordPress install.

**Older content**
- Applies automatically from installation on to every translation already published. No catch-up needed.
