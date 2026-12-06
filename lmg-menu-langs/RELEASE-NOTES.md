# LMG Menu Languages – release notes

## 1.1.1 – 6 December 2026

### New
- Rows that open a further list (for example the continents Europe, Asia and Africa under Travel Destinations) no longer show language codes. Their arrow stays at the right edge, so all arrows in a dropdown line up again.
- Countries and other rows without a further list keep their codes, as before.

### What you do differently
- Nothing. Update from Tools → LMG Updates on each site that has the plugin.

### Good to know
- A continent's own translations are still reachable from the language button on the continent page itself.
- A country that has its own sub-list in the menu (for example regions under it) also shows no codes in the menu.
- Tested in a local copy of each site's menu layout at desktop, laptop and phone widths. Not yet tested on the live sites before release.

### Older content
- Applies automatically from the update on; nothing to catch up.

## 1.1.0 – 6 December 2026

**New**
- Now works on all four sites: traveltalk.dk, traveltalk.travel, winetalk.dk and worldsporttalk.com. Install this version directly; 1.0.0 was never installed anywhere.
- traveltalk.travel: a destination shows the other languages it exists in on traveltalk.travel, for example "Austria DE FR ES IT". Danish, Swedish, Norwegian and Finnish live on traveltalk.dk and stay in the language switcher, so the dropdown stays short.
- winetalk.dk and worldsporttalk.com: an item shows the languages it has been translated into on the same site, for example "Formula 1 FR IT".
- traveltalk.dk is unchanged: NO SV FI and EN↗ (English on traveltalk.travel).
- When a name and its codes don't fit in a narrow dropdown column, the codes move to their own line just under the name instead of squeezing it.

**What you do differently**
- Nothing. The links appear by themselves once a page that sits in the top menu has a published translation, and disappear if the translation is withdrawn.
- First time on each site: Plugins → Add New → Upload Plugin, choose the zip, Activate. Later versions arrive through Tools → LMG Updates.

**Good to know**
- Today winetalk.dk and worldsporttalk.com show nothing yet. Their translations so far (Montefalco Rosso on winetalk, the Abu Dhabi Grand Prix on worldsporttalk) are articles, not pages in the top menu. The codes appear as soon as a menu page, such as a sport or a wine region, gets a translation.
- Only the dropdowns show codes, not the top bar itself, and only on screens wider than 1024 px. Phone and tablet menus stay as they are.
- Hovering a code says which language it opens ("Austria in German", "Østrig på svensk").
- When a translation is published or withdrawn, the page cache is cleared (at most once every 10 minutes) so every page shows the updated menu.
- Tested in a local WordPress with LMG Translator 2.24.7, set up four times to match each site (Danish source site, English target site, and single sites with a Kadence header and an Elementor menu): codes as expected, a new translation appears by itself, a withdrawn one disappears, the cache clear fires, nothing shows at 375 px, deactivating removes everything, and nothing breaks without the Translator. The layout was also laid into the live menus of all four sites at 1440, 1100 and 375 px.
- Seen while testing, not caused by this plugin: on traveltalk.dk the Europa dropdown and on traveltalk.travel the Europe dropdown can stick out past the right edge on smaller laptop screens, so the last column is partly cut off. That was the case before too.

**Older content**
- Applies automatically from installation on to every translation already published. No catch-up needed.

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
- Tested in a local WordPress with LMG Translator 2.24.1: activated, menu checked with and without translations at 1440, 1100 and 375 px, a new translation appeared by itself, the cache clear fired once, it stays off on traveltalk.travel, and deactivating removes everything. Also laid into the live traveltalk.dk menu in a browser at the same widths. The local test used a stand-in for the Kadence header, so take one look at the real menu after activating.

**Older content**
- Applies automatically from installation on to every translation already published. No catch-up needed.
