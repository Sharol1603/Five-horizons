# Five Horizons — a travel guide told as a story

> **Five cities. Five chapters. One story — yours.**

A multi-page travel website for **Bali, Tokyo, Paris, New York and Rome**, built from your `places.docx`.
Plain HTML + CSS + JavaScript — no frameworks, no build step needed to *view* it.

---

## 1. How to open it

1. Unzip the folder.
2. Double-click **`index.html`** (works offline — fonts are bundled).

That's it. For hosting, upload the whole folder to any static host (Netlify, GitHub Pages, Vercel, a normal web server).

---

## 2. What's inside

```
five-horizons/
├── index.html          Home — collage hero, "how it works", mood picker, boarding-pass chapters
├── bali.html           Chapter 1 — Bali, Indonesia
├── tokyo.html          Chapter 2 — Tokyo, Japan
├── paris.html          Chapter 3 — Paris, France
├── newyork.html        Chapter 4 — New York, USA
├── rome.html           Chapter 5 — Rome, Italy
├── css/
│   ├── style.css       All layout, themes and animation (sectioned & commented)
│   └── fonts.css       @font-face rules for the bundled fonts
├── js/
│   ├── main.js         Sticky nav, page-wipe transition, scroll reveal, scroll-spy, live clock, drag rails
│   ├── home.js         Collage mouse-parallax, mood picker, scroll-driven flight path
│   ├── fx.js           Canvas particle scene per city (fireflies, petals, sparkles, lights, dust)
│   └── dest.js         Month planner, bucket list, place cards, food bursts, signature moments
├── images/             The 5 photos you supplied (bali, tokyo, paris, newyork, rome .jpg)
├── fonts/              Fraunces, Figtree, DM Mono, Caveat (SIL Open Font License)
├── tools/
│   ├── data.py         ★ ALL the guide content, taken from places.docx — edit text here
│   └── build.py        Generator that writes the 6 HTML pages from data.py
└── README.md
```

---

## 3. The design idea

**Concept: you are reading a travel journal.** Each destination is a *chapter*; the home page is the table of contents.

| Part | Idea |
|---|---|
| **Hero (home)** | A collage of the 5 destinations as taped-down polaroids that drift with your mouse. Tap one to open its chapter. Little "pick one!" doodle and "5 chapters" stamp make the action obvious. |
| **Tagline** | *"Your next chapter is waiting." — Five cities. Five chapters. One story — yours.* |
| **Sticky navbar** | Always visible. Each city shows its airport code (DPS, HND, CDG, JFK, FCO) in its own colour; the current page is highlighted. Turns into a full-screen menu on phones. A thin progress bar shows how far you've read. |
| **Home page = very little info** | One line per city, shown as a **boarding pass**. A dashed flight path links them and a plane flies along it as you scroll. A **mood picker** ("Neon & curious", "Romantic & artsy"…) highlights the matching city. |
| **Destination pages = lots of detail** | Intro story → Fascinating facts → *signature moment* → When to go → Must-visit places → Museums → Bucket-list activities → Must-try food → Next chapter. |
| **Page transitions** | A coloured curtain wipes in with the destination's name, like turning a page. |
| **Each city has its own colour world** | Bali = jungle green & marigold · Tokyo = neon pink & cyan · Paris = plum & champagne · New York = midnight & taxi yellow · Rome = terracotta & gold. |

### Unique effects per destination

| City | Background effect | Signature moment |
|---|---|---|
| **Bali** | Drifting fireflies | **Sunrise slider** — drag from night to dawn over Mount Batur |
| **Tokyo** | Falling sakura petals | **Season switch** — Sakura (Mar–Apr) ↔ Autumn (Oct–Nov); the falling petals turn into autumn leaves |
| **Paris** | Twinkling champagne sparkles | **City of Light switch** — turn on the Eiffel Tower's lights, sparkles double |
| **New York** | Rising window lights | **Times Square LED billboard** + tap-through of the five boroughs |
| **Rome** | Floating golden dust | **Trevi Fountain** — toss a coin, watch it splash, get a random wish |

### Interactive features on every destination page

- **When to go planner** — 12 month bars colour-coded *Prime / Lively & busy / Calm & quiet*. Hover or tap a month for the note from the guide. It highlights **the current month** ("you're here").
- **Fascinating facts** — big numbered cards in a drag-to-scroll rail.
- **Places** — spotlight-and-tilt cards that follow your cursor.
- **Museums** — "gallery ticket" cards in a horizontal rail.
- **Bucket list** — tick activities; a progress ring fills up. **Your ticks are remembered** (saved in the browser's localStorage).
- **Food** — floating dish bubbles; tap one for an emoji burst.
- **Passport strip** — country, currency, language, airport, and the **live local time** in that city.
- **Side dots** — jump between sections; the active section lights up.
- **Next chapter** — every page ends by inviting you to the next city (Rome loops back to Bali).

### Accessibility & polish
- Keyboard-friendly (visible focus rings, proper buttons/links, ARIA labels on interactive widgets).
- Honours **"reduce motion"** system setting — animations are switched off and everything is visible.
- Works without JavaScript for reading (content is plain HTML; effects are enhancements).
- Responsive from 360 px phones to wide desktops.

---

## 4. Editing the content

All the words from your document live in **`tools/data.py`** — one block per city (intro, facts, months, places, museums, activities, food, currency, language, time zone…).

To change something:

```bash
# 1. edit tools/data.py   (e.g. fix a sentence, add a place)
# 2. regenerate the pages:
python3 tools/build.py
```

Requires only Python 3 (no packages). The script rewrites `index.html` and the five city pages.
Prefer not to use Python? You can also edit the `.html` files directly — they're clean and readable — but re-running the build will overwrite those edits.

**Change a colour:** open `css/style.css` → section *1. TOKENS & THEMES* → edit the `body[data-dest="…"]` lines (and `ACCENT` in `tools/data.py` for the nav/ticket colours).

**Add a 6th city:** add an entry to `DESTS` in `data.py` (copy an existing one), add a `body[data-dest="…"]` theme in the CSS, drop its photo in `images/`, add a particle recipe in `js/fx.js`, and run the build.

---

## 5. Notes & honest caveats

- **Photos:** the 5 images you supplied are fairly small (about 540–680 px wide), so the design shows them in frames (polaroids, arches, tickets) rather than full-bleed. For a sharper result, swap in larger files with the **same filenames** in `images/` — no code changes needed.
- **Month planner:** your document doesn't give guidance for every month in every city (e.g. Tokyo in September, New York in July/August/March). Those months are shown as grey **"Not covered in guide"** instead of inventing advice.
- **Added facts:** besides your document's content, the passport strip adds currency, language, main airport and time zone (general reference information), and the short italic "opening line" and handwritten note at the top of each chapter are original story-style lines.
- **Check before you travel:** opening arrangements (e.g. Centre Pompidou, as your document notes), prices and seasons can change.
- Tested in Chromium. Uses modern CSS (`color-mix`, `clip`, `aspect-ratio`) supported by current Chrome, Edge, Safari and Firefox.

---

## 6. Credits
- Photos: supplied by you.
- Fonts: Fraunces, Figtree, DM Mono, Caveat — SIL Open Font License 1.1 (via Fontsource).
- Code, layout and animation: written for this project; no third-party JavaScript libraries.
