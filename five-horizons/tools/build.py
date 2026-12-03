# -*- coding: utf-8 -*-
"""
FIVE HORIZONS — static page generator
Run from the project root:   python3 tools/build.py
Reads tools/data.py and writes index.html + one page per destination.
No dependencies beyond Python 3.
"""
import os
import sys
from html import escape as esc

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from data import DESTS, ACCENT, CATS, MONTHS  # noqa: E402

SHORT = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = {"prime": "100%", "lively": "72%", "calm": "46%", "none": "22%"}

# ------------------------------------------------------------------ SVG bits
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="none" stroke="currentColor" stroke-width="1.6"/>'
        '<path d="M16 4l3.2 9.2L28 16l-8.8 2.8L16 28l-3.2-9.2L4 16l8.8-2.8z" fill="var(--accent)"/>'
        '<circle cx="16" cy="16" r="2" fill="var(--bg)"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PLANE = '<svg class="plane" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" transform="rotate(90 12 12)"/></svg>'
SQUIGGLE = '<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 2, 50 20, 80 10 S 140 2, 198 10"/></svg>'
CURL_ARROW = '<svg viewBox="0 0 80 60" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M70 6C40 2 10 14 14 44"/><path d="M4 34l10 12 12-10"/></svg>'


def by_slug(s):
    return next(x for x in DESTS if x["slug"] == s)


# ------------------------------------------------------------------ shared chunks
def head(title, desc, depth_css=("css/fonts.css", "css/style.css")):
    css = "".join('<link rel="stylesheet" href="%s">' % c for c in depth_css)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0e0f1a">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M16 2l4 10 10 4-10 4-4 10-4-10L2 16l10-4z' fill='%23f2b84b'/%3E%3C/svg%3E">
{css}
<script>document.documentElement.className='js'</script>
</head>
"""


def nav(active):
    items = ['<a class="nl home" href="index.html" data-name="Five Horizons" %s><i>START</i><b>Home</b></a>'
             % ('aria-current="page"' if active == "home" else "")]
    for d in DESTS:
        cur = ' aria-current="page"' if d["slug"] == active else ""
        items.append(f'<a class="nl" href="{d["file"]}" style="--c:{ACCENT[d["slug"]]}" data-name="{esc(d["name"])}" '
                     f'data-code="{d["code"]}"{cur}><i>{d["code"]}</i><b>{esc(d["name"])}</b></a>')
    return f"""<div class="curtain" aria-hidden="true"><span></span></div>
<div class="progress" aria-hidden="true"></div>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html" data-name="Five Horizons" aria-label="Five Horizons — home">{LOGO}<span>Five <em>Horizons</em></span></a>
    <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="navlinks"><span></span><span></span><span></span></button>
    <nav class="nav-links" id="navlinks" aria-label="Destinations">
      {chr(10).join('      ' + i for i in items).strip()}
    </nav>
  </div>
</header>
"""


def footer():
    links = "".join(f'<li><a href="{d["file"]}" data-name="{esc(d["name"])}">{esc(d["name"])}, {esc(d["country"])}</a></li>' for d in DESTS)
    return f"""<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand" href="index.html" data-name="Five Horizons">{LOGO}<span>Five <em>Horizons</em></span></a>
        <p>Five cities. Five chapters. One story &mdash; yours. A travel guide told as a journey.</p>
      </div>
      <div><h4>Chapters</h4><ul>{links}</ul></div>
      <div><h4>Travel notes</h4><ul>
        <li><a href="index.html#how">How it works</a></li>
        <li><a href="index.html#chapters">Pick a chapter</a></li>
        <li><a href="#top">Back to top</a></li>
      </ul></div>
    </div>
    <div class="copy"><span>&copy; 2026 Five Horizons. Plan details and opening arrangements can change &mdash; check before you travel.</span><span>Made for curious travellers.</span></div>
  </div>
</footer>
"""


# ------------------------------------------------------------------ HOME
PRINTS = {  # position of each polaroid in the collage (percent of the collage square)
    "bali":    dict(x=0,  y=3,  w=50, r=-6, z=3, ar="3/2",    tr=-4, depth=14, i=0),
    "paris":   dict(x=50, y=0,  w=47, r=5,  z=4, ar="3/2",    tr=5,  depth=20, i=1),
    "tokyo":   dict(x=24, y=31, w=54, r=-2, z=6, ar="1.63/1", tr=-2, depth=28, i=2),
    "newyork": dict(x=-1, y=57, w=35, r=6,  z=5, ar="1/1",    tr=6,  depth=18, i=3),
    "rome":    dict(x=53, y=57, w=45, r=-5, z=5, ar="3/2",    tr=-5, depth=24, i=4),
}


def home():
    prints = []
    for d in DESTS:
        p = PRINTS[d["slug"]]
        prints.append(
            f'<a class="print" href="{d["file"]}" data-name="{esc(d["name"])}" data-code="{d["code"]}" data-depth="{p["depth"]}" '
            f'style="--x:{p["x"]}%;--y:{p["y"]}%;--w:{p["w"]}%;--r:{p["r"]}deg;--z:{p["z"]};--ar:{p["ar"]};--tr:{p["tr"]}deg;--i:{p["i"]};--c:{ACCENT[d["slug"]]}" '
            f'aria-label="Open the {esc(d["name"])} chapter">'
            f'<figure><img src="images/{d["slug"]}.jpg" alt="{esc(d["name"])}, {esc(d["country"])}" width="{p["w"]*10}" height="{p["w"]*7}">'
            f'<figcaption><b>{esc(d["name"])}</b><i>{d["code"]}</i></figcaption><span class="open">Open chapter &rarr;</span></figure></a>')

    moods = "".join(f'<button class="mood" style="--c:{ACCENT[d["slug"]]}" data-target="{d["slug"]}" aria-pressed="false">{esc(d["mood"])}</button>' for d in DESTS)

    tickets = []
    for d in DESTS:
        tickets.append(f"""
      <a class="ticket" href="{d['file']}" data-slug="{d['slug']}" data-name="{esc(d['name'])}" data-code="{d['code']}" style="--c:{ACCENT[d['slug']]}" data-reveal data-d="{d['chapter']}">
        <div class="ticket-photo"><img src="images/{d['slug']}.jpg" alt="" loading="lazy"><span class="ticket-ch">Chapter {d['chapter']:02d}</span><span class="ticket-code">{d['code']}</span></div>
        <div class="ticket-body">
          <h3><small>{esc(d['country'])}</small>{esc(d['name'])}</h3>
          <p>{esc(d['pick'])}.</p>
          <span class="go">Open chapter {ARROW.replace('<svg', '<svg width="18" height="18"')}</span>
        </div>
      </a>""")

    pills = "".join(f'<a class="pill" style="--c:{ACCENT[d["slug"]]}" href="{d["file"]}" data-name="{esc(d["name"])}" data-code="{d["code"]}">{esc(d["name"])}</a>' for d in DESTS)

    body = f"""<body data-dest="home" id="top">
{nav('home')}
<main>
<section class="hero" aria-labelledby="h1">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">A travel guide told as a story</span>
      <h1 id="h1">Your next chapter is <em>waiting.{SQUIGGLE}</em></h1>
      <p class="tagline">Five cities. Five chapters.<br>One story &mdash; yours.</p>
      <p class="lede">Bali, Tokyo, Paris, New York and Rome. Tap any photo to open its chapter and see where to go, when to go and what to taste.</p>
      <div class="hero-cta">
        <a class="btn" href="#chapters">Choose your chapter {DOWN}</a>
        <a class="btn ghost" href="#how">How it works</a>
      </div>
      <div class="hero-codes" aria-hidden="true"><span>DPS</span><span>HND</span><span>CDG</span><span>JFK</span><span>FCO</span></div>
    </div>
    <div class="collage" aria-label="A collage of five destinations — tap a photo to open it">
      {chr(10).join(prints)}
      <div class="doodle pick" aria-hidden="true">pick one! &searr;</div>
      <div class="stamp" aria-hidden="true"><div><b>5</b>chapters<br>to read</div></div>
    </div>
  </div>
  <div class="scroll-hint" aria-hidden="true"><span>scroll</span><i></i></div>
</section>

<section class="sec paper" id="how">
  <div class="wrap">
    <div class="sec-head" data-reveal>
      <span class="eyebrow">Before you set off</span>
      <h2>Reading this guide is easy.</h2>
      <p>Three steps. No sign-up, no clutter.</p>
    </div>
    <div class="steps">
      <div class="step" data-reveal data-d="0"><h3>Pick a place</h3><p>Choose a photo above, a boarding pass below, or use the menu at the top.</p></div>
      <div class="step" data-reveal data-d="1"><h3>Read its chapter</h3><p>Each city has its own page: facts, best months, places, museums, things to do and food.</p></div>
      <div class="step" data-reveal data-d="2"><h3>Start the next one</h3><p>Every chapter ends with a link to the next. Read them in order, or jump anywhere.</p></div>
    </div>
  </div>
</section>

<section class="sec paper" id="chapters" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head" data-reveal>
      <span class="eyebrow">Pick a chapter</span>
      <h2>Where does your story start?</h2>
      <p>Not sure? Tell us the mood you&rsquo;re in.</p>
    </div>
    <div class="moods" role="group" aria-label="Choose a mood" data-reveal>{moods}</div>
    <div class="route">
      <svg class="route-svg" aria-hidden="true"><path d=""/></svg>
      {PLANE}
      <div class="tickets">{''.join(tickets)}
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap" data-reveal>
    <span class="eyebrow">The next page is yours</span>
    <h2>The world is a book. <em>Start reading.</em></h2>
    <div class="btns">{pills}</div>
  </div>
</section>
</main>
{footer()}
<script src="js/main.js"></script>
<script src="js/home.js"></script>
</body>
</html>
"""
    h = head("Five Horizons — Five cities. Five chapters. One story.",
             "A story-style travel guide to Bali, Tokyo, Paris, New York and Rome. Pick a chapter and start your journey.")
    return h + body


# ------------------------------------------------------------------ DESTINATION PAGES
def spans(word):
    """Wrap each letter in a span (for the staggered entrance); letters of a word stay together."""
    out, i = [], 0
    for w in word.split(" "):
        letters = ""
        for ch in w:
            letters += '<span style="--i:%d">%s</span>' % (i, esc(ch))
            i += 1
        out.append('<span class="w">%s</span>' % letters)
        i += 1
    return " ".join(out)


def sec_head(num, title_html, blurb, label):
    return f"""<div class="d-head" data-reveal>
        <div><span class="chapter-tag" style="margin-bottom:10px">{label}</span><h2>{title_html}</h2></div>
        <span class="num" aria-hidden="true">{num}</span>
      </div>"""


# ---- signature moments -----------------------------------------------------
def moment_bali(d):
    stars = "".join('<circle cx="%d" cy="%d" r="%.1f" fill="#fff" opacity="%.2f"/>' % (x, y, r, o) for x, y, r, o in
                    [(60, 30, 1.3, .9), (140, 70, 1, .6), (230, 25, 1.6, .9), (330, 60, .9, .7), (420, 20, 1.4, .9), (520, 75, 1, .5),
                     (610, 35, 1.5, .8), (700, 62, 1, .7), (760, 22, 1.3, .9), (90, 100, 1, .5), (480, 48, 1, .8), (300, 100, .9, .5)])
    return f"""<section class="d-sec" id="moment">
    <div class="wrap">
      {sec_head("03", "Sunrise at <em>Mount Batur</em>", "", "Signature moment")}
      <div class="moment" data-reveal>
        <div class="scene" aria-hidden="false">
          <svg viewBox="0 0 800 300" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Illustration of a volcano at sunrise">
            <defs>
              <linearGradient id="skyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050a1e"/><stop offset="1" stop-color="#1a2a5e"/></linearGradient>
              <linearGradient id="skyD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f8f"/><stop offset=".55" stop-color="#ff8a5c"/><stop offset="1" stop-color="#ffd27a"/></linearGradient>
              <radialGradient id="sunG"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffc658"/><stop offset="1" stop-color="#ffc658" stop-opacity="0"/></radialGradient>
            </defs>
            <rect width="800" height="300" fill="url(#skyN)"/>
            <rect class="sky-day" width="800" height="300" fill="url(#skyD)"/>
            <g class="stars">{stars}</g>
            <g class="sun"><circle cx="410" cy="150" r="90" fill="url(#sunG)" class="glow"/><circle cx="410" cy="150" r="30" fill="#fff0b0"/></g>
            <path d="M0 220 L90 175 L170 205 L260 150 L340 200 L800 200 L800 300 L0 300Z" fill="#26325e" opacity=".75"/>
            <path d="M0 250 L120 215 L230 238 L330 185 L405 100 L440 100 L520 190 L620 225 L720 190 L800 215 L800 300 L0 300Z" fill="#101a3a"/>
            <path d="M405 100 L440 100 L450 114 L395 114Z" fill="#ff7b4a" class="glow" opacity=".6"/>
            <path d="M0 270 Q100 245 200 268 T400 266 T600 268 T800 262 L800 300 L0 300Z" fill="#0b1a1c"/>
            <path d="M0 285 Q100 270 200 284 T400 283 T600 284 T800 280 L800 300 L0 300Z" fill="#06110f"/>
          </svg>
          <div class="cap" aria-live="polite">Before dawn.</div>
        </div>
        <div class="slider"><span>Night</span><input id="sunrise" type="range" min="0" max="100" value="8" aria-label="Move from night to sunrise"><span>Sunrise</span></div>
        <div class="moment-top" style="padding-top:0"><p>Drag the slider. The sunrise trek up Mount Batur &mdash; one of Bali&rsquo;s active volcanoes &mdash; is among the island&rsquo;s most loved experiences.</p></div>
      </div>
    </div>
  </section>"""


def moment_tokyo(d):
    return f"""<section class="d-sec" id="moment">
    <div class="wrap">
      {sec_head("03", "Two seasons, <em>two Tokyos</em>", "", "Signature moment")}
      <div class="moment" style="--sc:#ff8fb8" data-reveal>
        <div class="moment-top">
          <div><h3 class="neon">Choose your season</h3><p>Flip the switch &mdash; the petals falling across this page change with it.</p></div>
          <div class="seasons" role="group" aria-label="Season">
            <button data-mode="sakura" aria-pressed="true" style="--sc:#ff8fb8">&#127800; Sakura</button>
            <button data-mode="autumn" aria-pressed="false" style="--sc:#f0803c">&#127809; Autumn</button>
          </div>
        </div>
        <div class="season-view" style="--sc:#ff8fb8">
          <div class="season-card on" data-mode="sakura" style="--sc:#ff8fb8"><span class="m">March &ndash; April</span><h4>Sakura</h4><p>Cherry blossoms, pleasant spring weather and beautiful parks. Cherry blossom season transforms the city into a beautiful pink landscape.</p></div>
          <div class="season-card" data-mode="autumn" style="--sc:#f0803c"><span class="m">October &ndash; November</span><h4>Autumn</h4><p>Beautiful autumn foliage and comfortable sightseeing weather &mdash; perfect for wandering shrines and gardens.</p></div>
        </div>
      </div>
    </div>
  </section>"""


def eiffel():
    # Simplified Eiffel Tower silhouette + twinkling bulbs
    bulbs = []
    pts = [(100, 14), (98, 40), (102, 40), (96, 70), (104, 70), (92, 100), (108, 100), (87, 130), (113, 130), (80, 160), (120, 160),
           (72, 190), (128, 190), (66, 220), (134, 220), (58, 250), (142, 250), (52, 276), (148, 276), (100, 108), (100, 150)]
    for i, (x, y) in enumerate(pts):
        bulbs.append(f'<circle class="bulb" style="--i:{i}" cx="{x}" cy="{y}" r="2.2"/>')
    return f"""<svg viewBox="0 0 200 300" aria-hidden="true">
        <path class="body" d="M100 4 L97 40 L92 90 L86 128 L78 170 L68 214 L56 256 L40 296 L66 296 Q100 236 134 296 L160 296 L144 256 L132 214 L122 170 L114 128 L108 90 L103 40 Z"/>
        <rect class="body" x="84" y="104" width="32" height="6" rx="2"/><rect class="body" x="70" y="160" width="60" height="8" rx="2"/><rect class="body" x="56" y="250" width="88" height="8" rx="2"/>
        {''.join(bulbs)}
      </svg>"""


def moment_paris(d):
    return f"""<section class="d-sec" id="moment">
    <div class="wrap">
      {sec_head("03", "The <em>City of Light</em>", "", "Signature moment")}
      <div class="moment" data-reveal>
        <div class="light-scene" style="padding-top:clamp(24px,4vw,40px)">
          <div>
            <h3 style="font-size:clamp(1.8rem,4vw,3rem);margin-bottom:14px">Switch on <em style="color:var(--accent)">Paris</em></h3>
            <p style="color:var(--muted);margin-bottom:24px">Paris is often called the City of Light, reflecting its historical association with education and culture, as well as its illuminated streets. Flip the switch and watch the tower sparkle.</p>
            <button class="switch" id="lights" aria-pressed="false"><i></i><span id="lights-text">Lights off &mdash; tap to switch on</span></button>
          </div>
          <div class="tower-box"><span class="beam"></span>{eiffel()}</div>
        </div>
      </div>
    </div>
  </section>"""


def moment_newyork(d):
    items = [p[0] for p in d["places"]]
    row = "".join(f"<span>{esc(n)}</span>" for n in items) * 1
    bor = "".join(f"<button>{esc(b)}</button>" for b in d["boroughs"])
    return f"""<section class="d-sec" id="moment">
    <div class="wrap">
      {sec_head("03", "Bright lights, <em>big city</em>", "", "Signature moment")}
      <div class="moment" data-reveal>
        <div class="moment-top"><div><h3>Times Square, after dark</h3><p>Bright lights, giant screens and entertainment &mdash; the whole guide on one billboard.</p></div></div>
        <div class="led" aria-hidden="true"><div class="led-track">{row}{row}</div></div>
        <div class="boroughs"><p style="color:var(--ink);font-weight:600;margin-bottom:0">New York consists of five boroughs. Tap one:</p>{bor}<p>&nbsp;</p></div>
      </div>
    </div>
  </section>"""


def moment_rome(d):
    return f"""<section class="d-sec" id="moment">
    <div class="wrap">
      {sec_head("03", "Make a <em>wish</em>", "", "Signature moment")}
      <div class="moment" data-reveal>
        <div class="fountain" aria-hidden="true">
          <svg class="facade" viewBox="0 0 600 230" preserveAspectRatio="xMidYMax meet">
            <rect x="40" y="70" width="520" height="160" fill="#e3d3ae"/><rect x="28" y="56" width="544" height="16" fill="#cdb78c"/>
            <polygon points="215,56 300,8 385,56" fill="#d8c49a"/><circle cx="300" cy="38" r="9" fill="#b99a62"/>
            <g fill="#f3e9cf" stroke="#b9a173" stroke-width="2"><rect x="110" y="72" width="24" height="158"/><rect x="190" y="72" width="24" height="158"/><rect x="386" y="72" width="24" height="158"/><rect x="466" y="72" width="24" height="158"/></g>
            <path d="M236 230 V130 A64 64 0 0 1 364 130 V230 Z" fill="#6b4a2c"/>
                        <g fill="#5a3d24" opacity=".6"><rect x="138" y="110" width="40" height="70" rx="20"/><rect x="422" y="110" width="40" height="70" rx="20"/></g>
          </svg>
          <div class="water"></div><div class="coin">&euro;</div>
        </div>
        <div class="wish">
          <button class="btn" id="toss">Toss a coin &#129689;</button>
          <output aria-live="polite">Rome has hundreds of historic fountains &mdash; the most famous is Trevi.</output>
        </div>
      </div>
    </div>
  </section>"""


MOMENTS = {"bali": moment_bali, "tokyo": moment_tokyo, "paris": moment_paris, "newyork": moment_newyork, "rome": moment_rome}
MOMENT_LABEL = {"bali": "Sunrise", "tokyo": "Seasons", "paris": "Lights", "newyork": "Billboard", "rome": "Wish"}


def dest_page(d):
    i = DESTS.index(d)
    nxt = DESTS[(i + 1) % len(DESTS)]
    accent = ACCENT[d["slug"]]

    marquee = "".join(f"<span>{esc(p[0])}</span>" for p in d["places"])
    pass_items = [("Country", d["country"])] + [(k, v) for k, v in d["passport"].items()]
    passport = "".join(f"<div><small>{k}</small><b>{esc(v)}</b></div>" for k, v in pass_items)
    passport += f'<div><small>Local time</small><b><span data-tz="{d["tz"]}">--:--</span></b></div>'

    facts = "".join(
        f'<article class="fact" data-n="{n:02d}"><span class="ico" aria-hidden="true">{d["emoji"]}</span><p>{esc(t)}</p></article>'
        for n, t in enumerate(d["facts"], 1))

    bars = []
    for n, (cat, note) in enumerate(d["months"]):
        bars.append(f'<button class="bar" role="tab" aria-selected="false" data-cat="{cat}" data-month="{MONTHS[n]}" data-note="{esc(note)}" '
                    f'style="--h:{HEIGHT[cat]};--i:{n}" aria-label="{MONTHS[n]}: {CATS[cat]}"><span class="fill"></span><em>{SHORT[n]}</em></button>')
    legend = "".join(f'<li style="--col:{c}">{CATS[k]}</li>' for k, c in
                     [("prime", "var(--accent)"), ("lively", "var(--accent2)"), ("calm", "#8c93b5"), ("none", "#555a70")])

    places = "".join(
        f'<article class="place" tabindex="0" data-reveal data-d="{n % 3}"><span class="n">{n:02d}</span><span class="big-emoji" aria-hidden="true">{e}</span>'
        f'<span class="vibe">{esc(v)}</span><h3>{esc(nm)}</h3><p>{esc(txt)}</p></article>'
        for n, (nm, e, v, txt) in enumerate(d["places"], 1))

    museums = "".join(
        f'<article class="exhibit"><div class="room"><span>Gallery</span><span>No. {n:02d}</span></div><h3>{esc(nm)}</h3><p>{esc(txt)}</p><div class="frame"></div></article>'
        for n, (nm, txt) in enumerate(d["museums"], 1))

    todo = "".join(
        f'<li data-reveal data-d="{n % 4}"><label><input type="checkbox"><span class="box">{CHECK}</span><span class="txt">{esc(t)}</span></label></li>'
        for n, t in enumerate(d["acts"]))

    food = "".join(f'<button class="dish" style="--i:{n}" data-emoji="{d["food_emoji"]}">{esc(f)}</button>' for n, f in enumerate(d["food"]))

    dots = [("story", "Story"), ("facts", "Facts"), ("moment", MOMENT_LABEL[d["slug"]]), ("when", "When"), ("places", "Places"),
            ("museums", "Museums"), ("do", "Do"), ("taste", "Taste")]
    dotlinks = "".join(f'<a href="#{a}" aria-label="{b}"><span>{b}</span></a>' for a, b in dots)

    title = f'{d["name"]}, {d["country"]} — {d["title"]} | Five Horizons'
    desc = f'{d["name"]}: {d["title"]} — {d["sub"]}. Facts, best time to visit, must-see places, museums, activities and food.'

    # section numbering: story 01, facts 02, when 03?  -> keep moment as 04 visually; renumber below
    body = f"""<body data-dest="{d['slug']}" id="top">
<div class="dest-bg" aria-hidden="true"></div>
<canvas id="fx" aria-hidden="true"></canvas>
{nav(d['slug'])}
<nav class="dots" aria-label="On this page">{dotlinks}</nav>

<header class="d-hero">
  <div class="backdrop" style="background-image:url('images/{d['slug']}.jpg')" data-parallax=".25" aria-hidden="true"></div>
  <div class="wrap d-grid">
    <div>
      <span class="chapter-tag"><b>{d['chapter']:02d}</b> Chapter {d['chapter']} of 5 &middot; {esc(d['country'])}</span>
      <h1 aria-label="{esc(d['name'])}" style="--len:{max(4, len(d['name']))}">{spans(d['name'])}</h1>
      <p class="d-title">{esc(d['title'])}</p>
      <p class="d-sub">{esc(d['sub'])}</p>
      <p class="d-note">&ldquo;{esc(d['note'])}&rdquo;</p>
      <div class="d-cta">
        <a class="btn" href="#story">Begin the chapter {DOWN}</a>
        <a class="btn ghost" href="#when">When to go</a>
      </div>
    </div>
    <div class="arch-wrap">
      <div class="arch"><img src="images/{d['slug']}.jpg" alt="{esc(d['name'])}, {esc(d['country'])}" style="object-position:{d['objpos']}" data-parallax="-.06"></div>
      <div class="badge-code" aria-hidden="true"><small>Fly to</small>{d['code']}</div>
      <div class="clock" aria-hidden="true"><small>Local time</small><b data-tz="{d['tz']}">--:--</b></div>
    </div>
  </div>
</header>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee * 3}{marquee * 3}</div></div>

<main>
  <section class="passport" aria-label="Quick facts"><div class="wrap" data-reveal><div class="passport-in">{passport}</div></div></section>

  <section class="d-sec" id="story">
    <div class="wrap">
      {sec_head("01", f"The <em>story</em> so far", "", "Introduction")}
      <div class="story">
        <p class="opener" data-reveal="left">{esc(d['opener'])}</p>
        <p class="story-text" data-reveal="right">{esc(d['intro'])}</p>
      </div>
    </div>
  </section>

  <section class="d-sec" id="facts">
    <div class="wrap">
      {sec_head("02", "Fascinating <em>facts</em>", "", "Did you know?")}
      <div class="facts" data-reveal tabindex="0" aria-label="Fascinating facts, scroll sideways">{facts}</div>
      <p class="hint">Drag or swipe &rarr;</p>
    </div>
  </section>

  {MOMENTS[d['slug']](d)}

  <section class="d-sec" id="when">
    <div class="wrap">
      {sec_head("04", "When to <em>go</em>", "", "Best time to visit")}
      <div class="planner" data-reveal>
        <div class="bars" role="tablist" aria-label="Months of the year">{''.join(bars)}</div>
        <div class="plan-panel" aria-live="polite"><div><span class="tag">&nbsp;</span><h3>&nbsp;</h3></div><p>&nbsp;</p></div>
        <ul class="legend">{legend}</ul>
      </div>
    </div>
  </section>

  <section class="d-sec" id="places">
    <div class="wrap">
      {sec_head("05", "Must-visit <em>places</em>", "", "Where to wander")}
      <div class="places">{places}</div>
    </div>
  </section>

  <section class="d-sec" id="museums">
    <div class="wrap">
      {sec_head("06", "Museums &amp; <em>culture</em>", "", "Step inside")}
      <div class="gallery" tabindex="0" aria-label="Museums, scroll sideways">{museums}</div>
      <p class="hint">Drag or swipe &rarr;</p>
    </div>
  </section>

  <section class="d-sec" id="do">
    <div class="wrap">
      {sec_head("07", "Your <em>bucket list</em>", "", "Fun things to do")}
      <div class="bucket">
        <aside class="ring-card" data-reveal="zoom">
          <div class="ring"><svg viewBox="0 0 180 180" aria-hidden="true"><circle class="bg" cx="90" cy="90" r="80"/><circle class="fg" cx="90" cy="90" r="80"/></svg><b>0<small>/ {len(d['acts'])}</small></b></div>
          <p aria-live="polite">Tick off what you dream of doing.</p>
          <button type="button">Reset list</button>
        </aside>
        <ul class="todo">{todo}</ul>
      </div>
    </div>
  </section>

  <section class="d-sec" id="taste">
    <div class="wrap">
      {sec_head("08", "Must-try <em>food</em>", "", "Come hungry")}
      <div class="food" data-reveal>{food}</div>
      <p class="hint" style="text-align:center">Tap a dish</p>
    </div>
  </section>

  <section class="d-sec" style="padding-top:20px">
    <div class="wrap">
      <a class="next" href="{nxt['file']}" data-name="{esc(nxt['name'])}" data-code="{nxt['code']}" style="--nc:{ACCENT[nxt['slug']]};--c:{ACCENT[nxt['slug']]}" data-reveal="zoom">
        <div class="nbg" style="background-image:url('images/{nxt['slug']}.jpg')"></div>
        <small>Next chapter &middot; {nxt['chapter']:02d} / 05</small>
        <h2>{esc(nxt['name'])}</h2>
        <p style="color:var(--muted)">{esc(nxt['title'])} &mdash; {esc(nxt['sub'])}</p>
        <span class="go" style="color:{ACCENT[nxt['slug']]}">Turn the page {ARROW}</span>
      </a>
    </div>
  </section>
</main>
{footer()}
<script src="js/main.js"></script>
<script src="js/fx.js"></script>
<script src="js/dest.js"></script>
</body>
</html>
"""
    return head(title, desc) + body


def main():
    out = {"index.html": home()}
    for d in DESTS:
        out[d["file"]] = dest_page(d)
    for name, html in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", name, len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
