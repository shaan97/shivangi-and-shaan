"""Build the three static design previews from the wedding site's current content."""

from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
PREVIEWS = ROOT / "previews"
SOURCE = (ROOT / "index.html").read_text(encoding="utf-8")
DESIGNS = {
    "garden-album": "Garden Album",
    "peacock-court": "Peacock Court",
    "pink-city-postcard": "Pink City Postcard",
}


def extract(start, end):
    return SOURCE[SOURCE.index(start):SOURCE.index(end)].strip()


def relative_assets(fragment):
    return re.sub(r'\b(src|href)="(assets/[^"]+)"', r'\1="../../\2"', fragment)


photos = relative_assets(extract('<section class="cc-section" id="cc-engagement"', '<section class="cc-section cc-timeline"'))
timeline = extract('<section class="cc-section cc-timeline"', '<section class="cc-section" aria-labelledby="cc-guest-heading">')
timeline = relative_assets(timeline)
guest = extract('<section class="cc-section" aria-labelledby="cc-guest-heading">', '<div class="cc-section"><div class="cc-inner">')
guide = extract('<div class="cc-section"><div class="cc-inner">', '<footer class="cc-section cc-contact"')
guide = relative_assets(guide.replace('<div class="cc-section">', '<div class="cc-section" id="jaipur-guide">', 1))
footer = extract('<footer class="cc-section cc-contact"', '</footer>\n</div>\n</div>') + '</footer>'
place_data = extract('<script type="application/json" id="jp-places">', '</body>')
venue_link, date, location, site_style, site_script = (
    re.search(pattern, SOURCE).group(1)
    for pattern in (
        r'<a class="cc-directions" href="([^"]+)"',
        r'<p class="cc-date">([^<]+)</p>',
        r'<p class="cc-location">([^<]+)</p>',
        r'<link rel="stylesheet" href="(styles\.css[^"]*)"',
        r'<script defer src="(site\.js[^"]*)"',
    )
)
directions = f'<a class="preview-directions" href="{venue_link}" target="_blank" rel="noopener noreferrer">Directions</a>'
emblem = '<img class="design-emblem" src="../../assets/wedding-emblem.svg" width="394" height="556" alt="">'
palace = '<img class="palace-photo" src="../../assets/chomu-palace-hero.webp" width="1536" height="736" alt="The illuminated façade of Chomu Palace" fetchpriority="high">'


def design_switcher(active):
    options = []
    for slug, name in DESIGNS.items():
        current = ' aria-current="page"' if slug == active else ''
        options.append(f'<a href="../{slug}/"{current}>{name}</a>')
    return f'''<nav class="design-switcher" aria-label="Design previews">
  <a class="preview-home" href="../">Compare designs</a>
  <div class="design-options">{''.join(options)}</div>
</nav>'''


def layout(slug, hero, sections):
    title = DESIGNS[slug]
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <title>{escape(title)} | Shivangi &amp; Shaan</title>
  <link rel="stylesheet" href="../../assets/vendor/photoswipe-5.4.4/photoswipe.css">
  <link rel="stylesheet" href="../../{site_style}">
  <link rel="stylesheet" href="../designs.css?v=1">
  <script defer src="../../{site_script}"></script>
  <script type="module" src="../../photo-lightbox.js"></script>
</head>
<body class="design-page {slug}">
{design_switcher(slug)}
<div id="chomu-palace-compact">
  <div class="cc-site">
    <main>
{hero}
{chr(10).join(sections)}
    </main>
{footer}
  </div>
</div>
{place_data}
</body>
</html>
'''


garden = f'''<header class="garden-hero" id="home" aria-labelledby="preview-names">
  <nav class="garden-links" aria-label="Wedding sections">
    <a href="#home">Home</a>
    <a href="#cc-engagement">Photos</a>
    <a href="#cc-timeline">Timeline</a>
    <a href="#jaipur-guide">Jaipur</a>
    <a href="#cc-guest-heading">Guest info</a>
  </nav>
  <div class="garden-title">
    {emblem}
    <h1 id="preview-names">Shivangi <span>&amp;</span> Shaan</h1>
    <div class="garden-meta">
      <p>{date}</p>
      <p>{location} {directions}</p>
    </div>
  </div>
  <figure class="garden-photo">
    <img src="../../assets/engagement/white-flower-meadow.webp" width="1440" height="960" alt="Shivangi leaning into Shaan's shoulder in a meadow of white flowers" fetchpriority="high">
  </figure>
</header>'''

peacock = f'''<header class="peacock-hero" id="home" aria-labelledby="preview-names">
  <div class="peacock-frame">
    <div class="peacock-cover">
      {emblem}
      <h1 id="preview-names">Shivangi <span>and</span> Shaan</h1>
      <p class="peacock-place">{location}</p>
      <p class="peacock-date">{date}</p>
      <div class="peacock-actions">
        <a class="peacock-timeline-link" href="#cc-timeline">The Timeline</a>
        {directions}
      </div>
    </div>
    <div class="peacock-arch">
      {palace}
    </div>
    <img class="peacock-art" src="../../assets/peacock-motif.webp" width="400" height="200" alt="">
  </div>
</header>'''

postcard = f'''<header class="postcard-hero" id="home" aria-labelledby="preview-names">
  <div class="postcard-frame">
    <div class="postcard-cover">
      <h1 id="preview-names">Shivangi <span>&amp;</span> Shaan</h1>
      <p class="postcard-date">{date}</p>
      <a class="postcard-timeline-link" href="#cc-timeline">The Timeline</a>
    </div>
    <figure class="postcard-photo">
      {palace}
      {emblem}
      <figcaption><span>{location}</span> {directions}</figcaption>
    </figure>
  </div>
</header>'''

variants = {
    "garden-album": (garden, (photos, timeline, guest, guide)),
    "peacock-court": (peacock, (timeline, photos, guest, guide)),
    "pink-city-postcard": (postcard, (timeline, guide, guest, photos)),
}
for slug, (hero, sections) in variants.items():
    out = PREVIEWS / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(layout(slug, hero, sections), encoding="utf-8")
