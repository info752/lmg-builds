# LeisureIntel – release notes

## 3.8.0 – 6 Dec 2026

**New**
- **LeisureIntel → Backlinks**: a backlinks insight that reads the data LMG Backlinks collects. It shows linking sites, new sites this week (against the week before) and in 30 days, lost links, links that land on our dead pages, and visits from links.
- **What to do next**: the most valuable steps first (redirect dead pages, ask lost sites for the link back, sections with many posts but no links, an overdue Search Console import), each with a link to the place in LMG Backlinks where it is done.
- **By section**: published posts and linking sites per top category, with sections that have 10+ posts and no links in red.
- **Link magnets** (our pages most sites link to) and **Sites that send readers**.
- Analysis tab: a small Backlinks box in the side column.
- Alerts: one LeisureIntel alert a week when links are lost or land on dead pages, with an Open button straight to Backlinks → To fix.

**Good to know**
- Read-only. The work itself (import, check, fix) stays in LMG Backlinks for now.
- Without LMG Backlinks active, the page says so and nothing else changes.
- Built from the live traveltalk.dk copy (identical to 3.7.3, file by file). Nothing stored is changed.

## 3.7.3 – 5 Dec 2026

**New**
- All admin screens are in English on every site: tabs, buttons, labels, notices, alerts, error messages and notification emails ("Indstillinger" is now "Settings", "Opdatér nu" is "Update now", "Stagnations-varsel" is "Stagnation alert").
- Settings → **Output language**: the same ten languages as LMG Translator (Danish, English, German, French, Spanish, Italian, Swedish, Norwegian, Portuguese, Finnish). Suggestions, insights and analyses are written in the chosen language.
- Settings → **Site profile**: traveltalk.dk, traveltalk.travel, winetalk.dk, worldsporttalk.com or think-smarter.net. It decides the editorial standards and topics. If no profile has been saved, the site's own domain picks it. A red warning shows if the profile doesn't match the site.
- Cluster insights and "Ask LeisureIntel" no longer talk about TravelTalk and travel on sites that aren't TravelTalk. This is where think-smarter.net got its travel insights.

**What you do differently**
- On each site, open LeisureIntel → Settings once, check Output language and Site profile, and press Save settings.
- think-smarter.net: choose English and think-smarter.net.

**Good to know**
- Nothing stored is changed: option names, tables and schedules are the same, and stored values are kept. A site that had Norwegian ("no") stored reads it as Norwegian.
- New installs no longer get traveltalk.dk's GA4 property or key path as defaults. traveltalk.dk keeps its own values.
- The travel-agency list and default competitors exist only for Danish, Swedish, Norwegian and Finnish. Other languages get none, never the Danish list.
- Partner analysis and competitor analysis are still travel tools; they make sense on the TravelTalk sites only.
- Prompts for Danish output are unchanged.

**Older content**
- Nothing is deleted or unpublished. Earlier suggestions, insights and reports stay as they are.

## 3.7.2 – 28 Nov 2026

**New**
- The publishing rhythm check (LeisureIntel → Publiceringsrytme, and the "Underpublicering" / "Stagnations-varsel" alerts) now counts translations made with LMG Translator, not only articles. traveltalk.travel, which mostly publishes translations, is no longer flagged as quiet when it isn't.

**What you do differently**
- Nothing.

**Good to know**
- The weekly analysis (Monday) already sees translations: it works from Google Search Console pages, so a new translation shows up once Google has data for it.
- The weekly content audit still reads articles only, on purpose: translations are checked by LMG Translator's own correction step, and auditing them here would add AI cost per language.
- Built on the exact copy running on traveltalk.dk (3.7.0) with only these changes; checked that every file the plugin loads is in the zip. Tested on traveltalk.travel first.
- 3.7.1 (27 Nov) was withdrawn: it was built from an incomplete copy and stopped traveltalk.travel from loading. Never install 3.7.1.

**Older content**
- Applies automatically: the rhythm numbers are recounted within 6 hours of installing, or at once with "Opdatér nu".
