# LMG Image Credits – release notes

## 1.2.3 – 24 Dec 2026

- **The photographer's name is kept.** When a picture is credited in several places, the fullest credit wins: "Henry Ren/Unsplash" from an article instead of only "Unsplash" from the alt text. "Image: …" and "Bild: …" are understood too, and "(CC BY-SA 4.0)" keeps its bracket.
- **Wikimedia pictures** get the licence "Wikimedia Commons (CC licence, name required)", with the author where one is written.
- "Foto af en strand" (what the picture shows) is no longer read as a photographer.
- Pictures credited in the caption get their licence filled in when the credit tells it (Unsplash, Pexels, Wikimedia …).
- The one-click and bulk stock credit now sets the licence "Licensed stock photo" (it said Getty before).
- **Undo** never removes a credit typed after the copy was made.
- The work now runs in the background, not while admin pages load. Pictures already handled by 1.2.1 or 1.2.2 are checked once more.

## 1.2.2 – 17 Dec 2026

- **Credits written in the wrong field are found first.** Before a picture gets the preset, the plugin looks for a credit in its title, alt text, description, camera data, file name and in captions inside published articles ("Foto: …", "Photo by …", "©…", Unsplash, Getty …). If it finds one, that credit is copied into **Photo credit** instead of the preset. The original text stays where it is.
- **Pictures that already got the preset from 1.2.1 are checked again.** Where the preset is still unchanged and a credit is found in another field, the found credit replaces the preset.
- Image check → Settings shows how many credits were found this way. **Undo** also takes those copies off again.

## 1.2.1 – 16 Dec 2026

- **The preset is now on every picture without a credit.** After the update, all pictures that have no credit (not in the credit field, not in the caption) get **Foto: Licenseret stockfoto** (English sites: **Photo: Licensed stock photo**) and the licence **Licensed stock photo**, stored with the picture. It runs by itself in the admin, 300 pictures at a time. Real credits and licences someone chose are never touched.
- The licence is called just **Licensed stock photo**. The words "exact source not known yet" are gone everywhere.
- Image check never shows an empty "— choose —" for such a picture any more.
- Image check → Settings shows how many pictures carry the preset and has **Undo the preset** (it only takes it off pictures nobody has changed since).
- Typing a real credit replaces the preset as before.

## 1.2.0 – 16 Dec 2026

- **Preset credit.** A picture with no credit now starts as "Foto: Licenseret stockfoto" (English sites: "Photo: Licensed stock photo"), with the licence set to "Licensed stock photo". Change both when you know who took the picture. New uploads get the same preset, marked "check it", unless the file name tells more (Unsplash, Getty …).
- The field is yellow while it holds the preset, red only when it is empty.

## 1.1.1 – 15 December 2026

### Changed
- **New one-click credits, in the site's language.** On traveltalk.dk: **Foto: Licenseret stockfoto** and **Foto: Leisure Media Group**. On the English sites: **Photo: Licensed stock photo** and **Photo: Leisure Media Group**. If you kept the old texts ("Photostock, licensed" / "Leisure"), the new ones take over by themselves. A text you typed yourself in Settings stays.
- Still admin only. Nothing changes on the site, and no caption or article text is touched.

### Good to know
- Credits already given the old text keep it. Nothing is rewritten in bulk.
- The general stock text is not enough for Getty editorial pictures, tourist office media banks or Wikimedia/Creative Commons pictures. Write the photographer or source there, for example "Foto: VisitDenmark".
- Your proof against a claim is the invoice or the stock subscription's download history, not the caption. The **Licence note** field (not shown on the site) is a good place for an invoice or licence number.

## 1.1.0 – 12 December 2026

Image Credits now works in the admin only. Nothing changes on the site.

### Changed
- **Nothing on the site.** The "Foto: …" line under pictures and the frame around pictures are gone. Your pages look exactly as they did before the plugin, with your own captions and credits.
- **No check when you publish.** The "Image credits" box beside the editor still lists pictures without a credit, but publishing is never warned about or held back.

### New
- **One-click credits.** Under Photo credit in the media window there are two buttons, **Photostock, licensed** and **Leisure**. One click fills in the credit.
- **Many pictures at once.** In Media → Library (list view), filter on **Missing credit**, tick the pictures and choose **Credit: Photostock, licensed** or **Credit: Leisure** under Bulk actions. Pictures that already have a credit keep it.
- The two texts can be changed in Media → Image check → Settings.

### What you do differently
- Use the Missing credit filter in Media to find the pictures, then the one-click credit or bulk action.

## 1.0.0 – 29 November 2026

### New
- **Photo credit on every picture.** In the media window and on Edit Media, each picture now has three fields: **Photo credit** (who took it or owns it, for example "Nils Schirmer / Unsplash" or "VisitDenmark"), **Licence / source** (own photo, Unsplash+ with our licence, Getty/iStock, Unsplash free, Pexels, Wikimedia Commons, tourist office media bank, partner, other) and a **Licence note** that is not shown on the site (licence, link to the original, or who gave permission). An empty credit field has a red frame.
- **Suggestions.** Where the caption already says "Foto: …", "Photo by …", "©…" or names a picture bank, that counts as the credit. Pictures uploaded with a known stock file name (Unsplash, Unsplash+, Getty, iStock, Pexels) get the credit filled in automatically, marked "check it".
- **The credit is shown under the picture on the site** in the page's language: "Foto: …" on traveltalk.dk, "Photo: …" in English, "Foto: …" in German and Spanish, "Photo: …" in French. Also under the featured picture. Translations on traveltalk.travel show the same credit as the Danish picture.
- **Missing alt text is filled in when the page is shown.** If an article has a picture with an empty alt text and the picture has one in Media, the site uses the one from Media. Fixing a picture once in Media fixes every article that uses it.
- **Media → Library (list view)** has a new column, **Credit / alt**, and a filter: Missing credit, Missing alt text, Missing both, Credit to check.
- **An "Image credits" box beside the editor** lists the pictures in the post that lack a credit or alt text, with a link to fix each one.
- **When you publish,** a notice says if pictures lack a credit or alt text. In Settings you can choose to hold back instead: then a new post published from the editor stays a draft until every picture has a credit, unless the editor ticks "I have checked the rights".
- **Media → Image check:**
  - **Overview** counts every picture in published posts, pages and translations and shows how many lack a credit or alt text. Counting only reads.
  - **Fix pictures** lists the pictures that need it, most used first, with a suggested credit to check, a licence choice and an alt text field. Nothing is saved until you tick a row and press Save. There is a daily limit (20 pictures by default).
  - **Fetch credits** (on traveltalk.travel) gets the credits written on traveltalk.dk, so translations show them too.
  - **Settings:** warn or hold back, credits on the site on or off, pictures a day, and a **Google update pause** that stops all saving in Fix pictures.

### What you do differently
- When you add a picture, fill in **Photo credit** and **Licence / source** in the media window (right-hand column, under the alt text). Write the photographer's name when there is one.
- Unsplash+ and Getty pictures are fine when downloaded with our licence. A preview with a watermark is never licensed: do not use it.
- If you cannot tell where an old picture comes from, do not guess. Leave it, and replace the picture with one we have the rights to.
- Fix old pictures from **Media → Image check → Fix pictures**, a batch a day. Start on traveltalk.dk, then on traveltalk.travel press **Fetch credits**.
- Alt texts written from the article's context: keep using **Translator → Alt texts** and Catch-up. Image check fills in plain alt texts only.

### Good to know
- The plugin never rewrites article texts. The credit and the alt text are added when the page is shown, so a fix in Media shows at once on every page that uses the picture, without changing the posts' "last modified" date.
- Holding back only works for a person pressing Publish in the classic editor. LMG Translator, the publishing queue, scheduled posts and other automatic publishing are never held back, only listed in the box.
- Pictures narrower than 200 px (icons, logos), maps and videos are not checked.
- A caption that only names a bank ("Palawan, Unsplash") counts as credited ("Unsplash"), even though the photographer is not named.
- How the credit looks under the featured picture depends on the theme. If it looks wrong in the header, turn off "Also under the featured picture" in Settings.
- Fetch credits needs LMG Image Credits on traveltalk.dk as well. traveltalk.dk answers with credits only; nothing on either site is changed by fetching.
- Tested: the credit rules and the page changes in an automatic test (26 checks). Not tested on a live WordPress yet: the media window fields, the editor box, Publish, the Library filter and Image check. Try them on traveltalk.dk first.

### Older content
- **Applies automatically from installation:** credits already in captions ("Foto: …") are shown and counted, and empty alt texts in articles are filled in from Media where Media has one.
- **Needs a catch-up:** the roughly 4,400 pictures on traveltalk.dk and 470 on traveltalk.travel without any credit (count of 29 Nov 2026). Do them in daily batches from Media → Image check → Fix pictures, most used first. Never all at once, and not while a Google update is running.
- **Translations:** show the Danish picture's credit after **Fetch credits** on traveltalk.travel. Their alt texts still come from Translator → Catch-up.
