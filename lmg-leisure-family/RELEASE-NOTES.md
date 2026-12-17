# LMG Leisure Family – release notes

For editors and G. Newest first.

## 1.4 – 17 Dec 2026

### New
- **Breathing room between pictures and text** on articles and pages, every site. Measured before/after on the live sites:
  - Top picture → first text on traveltalk.dk: 0 px → 44 px on desktop, 28 px on mobile (every post had the text glued to the picture).
  - The same spot on traveltalk.travel: 32 → 44 px (desktop), 24 → 28 px (mobile), so both sites look alike.
  - Pictures with a caption inside the text: 14-26 px → 36 px below, 36 px above.
  - think-smarter.net: featured picture → article heading 8 px → 44 px (desktop) / 32 px (mobile).
  - worldsporttalk.com already had 32 px; unchanged.
- Pictures floated left/right of the text get 20 px below them.

### What you do differently
- Nothing. Press Update, then purge LiteSpeed.

### Good to know
- Not on the front page (TT Front Hero has its own layout).
- winetalk.dk could not be opened from our test machine; it uses the same rules and gets the change too, check one post there.
- Undo: install 1.3 again.

## 1.3 – 13 Nov 2026

### New
- **The family block is always the last thing under an article.** On winetalk.dk it sat above the "Vinbreve fra winetalk.dk" newsletter box; now the newsletter box comes first and the eight family sites last, on every site.

### What you do differently
- Nothing. Install on each site that shows the family block, then purge LiteSpeed.

### Good to know
- Built from 1.1, the version live on winetalk.dk (checked from outside: the family links carry no "nofollow"). A 1.2 exists in the repository with "nofollow" on the family links and a footer note; it is **not** in 1.3. Whether family links should be "nofollow" is a separate decision for G.
- Check on other sites first which version they run (Plugins page); install 1.3 only over 1.1.
- Tested: the code loads without errors. **Not tested on the live site.**

### Older content
- **Applies automatically** to every article from installation on.
