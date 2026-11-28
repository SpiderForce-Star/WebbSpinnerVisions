"""Render the static GitHub Pages studio.

Option A — Filament. Edit this file, then run it. The HTML in the repo root
is generated output; a rebuild replaces it.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://webbspinnervisions.net"

NAV = [
    ("work.html", "Work"),
    ("websites.html", "Websites"),
    ("video.html", "Video"),
    ("ai.html", "AI consulting"),
    ("about.html", "About"),
]

MORE = [
    ("logo.html", "Logo & animation"),
    ("hosting.html", "Hosting setup"),
    ("play.html", "Play"),
    ("services.html", "Services"),
    ("marketing.html", "Marketing"),
    ("contact.html", "Contact"),
]

SOCIAL = [
    ("https://x.com/Webb__X", "X", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.9 2H22l-6.8 7.8L23 22h-6.5l-5.1-7.5L5.7 22H2.6l7.3-8.3L1 2h6.7l4.6 6.8L18.9 2zm-1.1 18h1.8L6.3 3.9H4.4L17.8 20z"/></svg>'),
    ("https://www.youtube.com/@WebbSpinnerVideos", "YouTube", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31.5 31.5 0 0 0 0 12a31.5 31.5 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31.5 31.5 0 0 0 24 12a31.5 31.5 0 0 0-.5-5.8zM9.8 15.6V8.4L15.8 12l-6 3.6z"/></svg>'),
    ("https://www.facebook.com/profile.php?id=61572155061749", "Facebook", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H8v3h2v7h3v-7h2.6l.4-3H13v-2c0-.6.4-1 1-1z"/></svg>'),
    ("https://www.instagram.com/webbspinnervisions", "Instagram", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V7a4 4 0 0 1 4-4zm10 2H7a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2zm-5 3.2A3.8 3.8 0 1 1 8.2 12 3.8 3.8 0 0 1 12 8.2zm0 1.6A2.2 2.2 0 1 0 14.2 12 2.2 2.2 0 0 0 12 9.8zM17.4 6.6a1 1 0 1 1-1 1 1 1 0 0 1 1-1z"/></svg>'),
]

FILMS = [
    ("8nsN5ESSrY0", "HERO", "Hero HomePage", "The entrance film. Animated brand energy built to live on a site and on social."),
    ("TqUbd7HyNUo", "COMMERCIAL", "Commercial Brand Video", "High-impact commercial work made to win attention and drive leads."),
    ("YuyJKJcaPGY", "LIFESTYLE", "Lifestyle Brand Video", "Craft and atmosphere that sell the outcome, not just the product."),
    ("lxCcSFwQG7E", "TRANSFORM", "Before & After Showcase", "Transformation film for service businesses and local brands."),
    ("Ga7R0sbnzpc", "HOSPITALITY", "Restaurant Video", "Food, room, and brand energy — built to stop the scroll and fill tables."),
    ("7nM4UF3J6TQ", "CUSTOM", "Custom Vehicle Video", "Cinematic reveal and detail film for custom builds and specialty shops."),
    ("_mEvE69qwjY", "BRAND", "WSV Animation", "Animated logo motion for website heroes and social pins."),
]

WEB_SVG = """
    <svg class="hero-web" viewBox="0 0 720 720" aria-hidden="true" focusable="false">
      <g fill="none" stroke="rgba(244,245,247,0.28)" stroke-width="1">
        <circle cx="64" cy="300" r="70"/>
        <circle cx="64" cy="300" r="130"/>
        <circle cx="64" cy="300" r="200"/>
        <circle cx="64" cy="300" r="280"/>
        <circle cx="64" cy="300" r="370"/>
        <path d="M64 300 H720"/>
        <path d="M64 300 L720 40"/>
        <path d="M64 300 L720 150"/>
        <path d="M64 300 L720 450"/>
        <path d="M64 300 L720 580"/>
        <path d="M64 300 L280 -20"/>
        <path d="M64 300 L220 740"/>
      </g>
      <circle cx="64" cy="300" r="5" fill="#ff3b30"/>
      <circle cx="64" cy="300" r="14" fill="none" stroke="#ff3b30" stroke-width="1.4"/>
    </svg>"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def og_url(path: str) -> str:
    if path.startswith("http://") or path.startswith("https://"):
        return path.replace(" ", "%20")
    return f"{SITE}/{path.lstrip('/')}".replace(" ", "%20")


def nav_html(active: str) -> str:
    def link(href: str, label: str) -> str:
        cls = ' class="is-active" aria-current="page"' if href == active else ""
        return f'<a href="{href}"{cls}>{label}</a>'

    desktop = "\n          ".join(link(h, l) for h, l in NAV)
    drawer = "\n        ".join(link(h, l) for h, l in NAV + MORE)
    return f"""
  <header class="site-header">
    <div class="nav">
      <a class="brand" href="index.html" aria-label="Webb Spinner Visions home">
        <img src="assets/brand/shield-mark.png" width="40" height="40" alt="" decoding="async">
        <span class="brand-text"><strong>WEBB SPINNER</strong><span>Visions</span></span>
      </a>
      <nav class="nav-links" aria-label="Primary">
          {desktop}
          <a class="btn btn-primary nav-cta" href="contact.html">Contact Us</a>
      </nav>
      <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">
        <svg class="icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        <svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6L6 18"/></svg>
      </button>
    </div>
  </header>
  <nav class="drawer" id="drawer" hidden aria-label="Mobile">
        {drawer}
        <a class="btn btn-primary" href="contact.html">Contact Us</a>
  </nav>"""


def footer_html() -> str:
    col1 = "\n          ".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
    col2 = "\n          ".join(f'<a href="{h}">{l}</a>' for h, l in MORE)
    socials = "\n          ".join(
        f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name}">{svg}</a>'
        for url, name, svg in SOCIAL
    )
    return f"""
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <a class="footer-brand" href="index.html">
          <img src="assets/brand/shield-mark.png" width="48" height="48" alt="" decoding="async">
          <div>
            <strong>Webb Spinner Visions</strong>
            <p>Nashville studio. Websites, film, and AI consulting. Nationwide.</p>
          </div>
        </a>
        <div class="socials">
          {socials}
        </div>
      </div>
      <div class="footer-col">
        <h2>Studio</h2>
          {col1}
      </div>
      <div class="footer-col">
        <h2>More</h2>
          {col2}
        <a href="mailto:webbspinnervisions@gmail.com">webbspinnervisions@gmail.com</a>
      </div>
    </div>
    <div class="wrap footer-bottom">
      <p>You own the site, the film, and the tool.</p>
      <p>&copy; <span data-year>2026</span> Webb Spinner Visions. All rights reserved.</p>
    </div>
  </footer>
  <a class="btn btn-primary sticky-contact" href="contact.html">Contact Us</a>"""


def form_html(
    next_path: str,
    subject: str,
    *,
    action: str | None = None,
    track_reply: bool = False,
) -> str:
    nxt = f"{SITE}/{next_path}?sent=true#contact"
    endpoint = action or "https://formsubmit.co/webbspinnervisions@gmail.com"
    extra = ""
    if track_reply:
        extra = f"""
          <input type="hidden" name="_url" value="{SITE}/{next_path}">
          <input type="hidden" name="_replyto" value="">"""
    return f"""
        <form id="contact-form" class="form" action="{endpoint}" method="POST">
          <input type="hidden" name="_subject" value="{esc(subject)}">
          <input type="hidden" name="_captcha" value="false">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_next" value="{nxt}">{extra}
          <input class="honey" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
          <label>Name
            <input type="text" name="name" required autocomplete="name" placeholder="Your name">
          </label>
          <label>Email
            <input type="email" name="email" required autocomplete="email" placeholder="you@company.com">
          </label>
          <label>Business
            <input type="text" name="business" autocomplete="organization" placeholder="Business name">
          </label>
          <label>Website or socials
            <input type="text" name="website_or_socials" placeholder="Site, Facebook, Instagram, X…">
          </label>
          <label>What you need
            <select id="package" name="package">
              <option value="">Select interest…</option>
              <option value="Launch">Launch Site — One-page ($700)</option>
              <option value="Grow">Grow Site — 2–3 pages, animated hero ($1,250)</option>
              <option value="Heavy">Heavy Site — 5 pages, custom ($2,000)</option>
              <option value="Visual sales">Visual sales — logo, animation, video, cards</option>
              <option value="Software">Software / App development</option>
              <option value="AI consulting">AI consulting — company operations</option>
              <option value="Hosting">Website hosting setup</option>
              <option value="Not sure">Not sure yet — help me choose</option>
            </select>
          </label>
          <label>Message
            <textarea name="message" required rows="5" placeholder="What needs to get done?"></textarea>
          </label>
          <button class="btn btn-primary" type="submit">Send Message</button>
        </form>
        <div id="form-success" class="form-success" role="status">
          <h3>Message sent.</h3>
          <p>We will reply from webbspinnervisions@gmail.com. You own everything we build.</p>
        </div>"""


def packages_html() -> str:
    return """
        <div class="pkg-grid">
          <article class="pkg pkg-featured">
            <span class="badge">One page</span>
            <h3>Launch Site</h3>
            <p class="price">$700 <span>deposit $150</span></p>
            <p>A simple professional one-page. Looks like a real business. Fast. Clean. Built to get the call.</p>
            <ul>
              <li>Hero: professional still or slow-rotating social photos — no animated film at this tier</li>
              <li>One-page layout, up to 12 social photos</li>
              <li>Contact form to your email, social links</li>
              <li>Mobile-responsive</li>
              <li>Self-host on your accounts</li>
              <li>Two revision rounds</li>
            </ul>
            <a class="btn btn-primary" href="contact.html?package=launch" data-package="launch">Select Launch</a>
          </article>
          <article class="pkg">
            <h3>Grow Site</h3>
            <p class="price">$1,250 <span>deposit $300</span></p>
            <p>Moderate launch. 2–3 pages. More room to sell products, services, menus, venues, or a quote path.</p>
            <ul>
              <li>Everything in Launch</li>
              <li>Animated hero from your social photos and logo — also pins on Facebook, Instagram, and X</li>
              <li>2–3 pages, custom scope for how they sell</li>
              <li>Photos pulled from your site and socials</li>
              <li>Self-host on your accounts</li>
              <li>Two revision rounds</li>
            </ul>
            <a class="btn btn-steel" href="contact.html?package=grow" data-package="grow">Select Grow</a>
          </article>
          <article class="pkg">
            <h3>Heavy Site</h3>
            <p class="price">$2,000 <span>deposit $500</span></p>
            <p>Five pages. Heavier custom scope. The full storefront — still hosted on accounts you own.</p>
            <ul>
              <li>Everything in Grow</li>
              <li>Animated hero from social/site photos + logo</li>
              <li>5 pages at this rate</li>
              <li>Custom layout per page — menu, quote, gallery, events, services, about</li>
              <li>Self-host on your accounts</li>
              <li>Two revision rounds</li>
            </ul>
            <a class="btn btn-steel" href="contact.html?package=heavy" data-package="heavy">Select Heavy</a>
          </article>
        </div>"""


DISCOUNT_LINE = (
    "Discounts for Tennessee residents in Sumner, Robertson, Macon, Wilson, and Trousdale counties. "
    "Also for veterans, charitable, and faith-based organizations."
)


def marquee_html() -> str:
    return f"""
        <div class="discount-marquee" role="region" aria-label="{DISCOUNT_LINE}">
          <div class="discount-marquee-track">
            <p class="discount-marquee-item">{DISCOUNT_LINE}</p>
            <span class="discount-marquee-sep" aria-hidden="true">·</span>
            <p class="discount-marquee-item" aria-hidden="true">{DISCOUNT_LINE}</p>
            <span class="discount-marquee-sep" aria-hidden="true">·</span>
          </div>
        </div>"""


def ownership_html() -> str:
    return """
        <ul class="own-list">
          <li><strong>You own 100%</strong> of the code, photos we place, and the video we make for you.</li>
          <li>The contact form lands in the <strong>inbox you already use</strong>.</li>
          <li>We set hosting on <strong>your accounts</strong>. We are not a $25–$150/month hostage host.</li>
          <li><strong>Deposits start the work.</strong> We do not begin on a handshake.</li>
        </ul>"""


def visual_sales_html() -> str:
    return """
        <header class="section-head">
          <p class="eyebrow">Visual sales</p>
          <h2>Logo, motion, film, cards. Quoted to the job.</h2>
          <p class="lede">Priced after a short meeting. Often bundled with a site package. Quoted to the job, not a guess from a menu.</p>
        </header>
        <div class="cap-grid">
          <article class="card">
            <h3>Logo design</h3>
            <p>A mark that holds up on a truck door, a site header, and a business card.</p>
          </article>
          <article class="card">
            <h3>Logo animation</h3>
            <p>The motion lockup for site heroes and social pins. Samples of studio motion are on the <a href="video.html">video page</a>.</p>
          </article>
          <article class="card">
            <h3>Sales promotion videos</h3>
            <p>Stills to film. Social cuts, 30-second hooks, and longer sales pieces when the job needs them.</p>
          </article>
          <article class="card">
            <h3>Business card development</h3>
            <p>The card should match the site. Same type, same metal, same promise.</p>
          </article>
          <article class="card">
            <h3>Visual sales assistance</h3>
            <p>One-sheets, quote leave-behinds, social stills, presentation decks, before/after boards.</p>
          </article>
          <article class="card">
            <h3>Tell us what you sell</h3>
            <p>We quote after we see it. Available with a website or after a meeting.</p>
            <p><a class="btn btn-primary" href="contact.html?package=visual" data-package="visual">Tell us what you sell</a></p>
          </article>
        </div>"""


def business_dev_html() -> str:
    return """
        <header class="section-head">
          <p class="eyebrow">Business development</p>
          <h2 id="bd-heading">Get found. Look like you belong. Take the next job.</h2>
          <p class="lede">Webb Spinner Visions builds the storefront and the sales tools around it so an owner can take the call, send the quote, and keep the customer.</p>
        </header>
        <ol class="bd-list">
          <li>
            <h3>Conversion storefront</h3>
            <p>A site that asks for the job — quote, menu, booking, contact — with a next step a stranger can find.</p>
          </li>
          <li>
            <h3>Ownership and self-hosting</h3>
            <p>Domain, matching email, hosting on your accounts. You are not renting your name from us.</p>
          </li>
          <li>
            <h3>Visual sales system</h3>
            <p>Photo to film, logo to motion, card to site. One look across the truck, the phone, and the homepage.</p>
          </li>
          <li>
            <h3>Sales path design</h3>
            <p>How a stranger becomes an inquiry. Industrial quote in one day. Farm event calendar. Restaurant menu and hours. We lay out the path the business already uses to close.</p>
          </li>
          <li>
            <h3>Offer packaging</h3>
            <p>Launch / Grow / Heavy so the owner picks a real scope. Prices are $700, $1,250, and $2,000.</p>
          </li>
          <li>
            <h3>AI consulting for company operations</h3>
            <p>Workflows, reporting, cost tracking, document handling, internal assistants, and process automation. Discovery, a pilot, then rollout. Scoped after we see the job. No invented menu price.</p>
          </li>
          <li>
            <h3>Close-the-sale craft</h3>
            <p>Decades in structural steel estimating, value engineering, and design-build sales. The through-line is the same: the work has to close.</p>
          </li>
        </ol>"""


def work_card(
    url: str,
    domain: str,
    img: str,
    alt: str,
    kicker: str,
    title: str,
    text: str,
    *,
    preview: bool = False,
) -> str:
    go = "View preview →" if preview else "Visit live site →"
    shot = f'<img src="{img}" alt="{esc(alt)}" width="1440" height="900" loading="lazy" decoding="async">'
    if preview:
        shot = f'<div class="browser-shot"><span class="preview-flag">Preview</span>{shot}</div>'
    return f"""
        <a class="work-card" href="{url}" target="_blank" rel="noopener noreferrer">
          <div class="browser">
            <div class="browser-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="browser-url">{esc(domain)}</span></div>
            {shot}
          </div>
          <div class="work-body">
            <span class="kicker">{esc(kicker)}</span>
            <h3>{esc(title)}</h3>
            <p>{esc(text)}</p>
            <span class="go">{esc(go)}</span>
          </div>
        </a>"""


def film_card(vid: str, kicker: str, title: str, text: str) -> str:
    return f"""
        <button class="film-card" type="button" data-youtube="{vid}" data-title="{esc(title)}">
          <span class="film-thumb">
            <img src="https://img.youtube.com/vi/{vid}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">
            <span class="play-mark" aria-hidden="true"><span><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></span>
          </span>
          <span class="film-body">
            <span class="kicker">{esc(kicker)}</span>
            <h3>{esc(title)}</h3>
            <p>{esc(text)}</p>
          </span>
        </button>"""


def lightbox_html() -> str:
    return """
  <div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-hidden="true" aria-labelledby="lightbox-title">
    <div class="lightbox-panel">
      <div class="lightbox-frame" id="lightbox-frame"></div>
      <div class="lightbox-bar">
        <p id="lightbox-title"></p>
        <div>
          <a id="lightbox-yt" href="#" target="_blank" rel="noopener noreferrer" hidden>YouTube</a>
          <button class="icon-btn" id="lightbox-close" type="button" aria-label="Close">✕</button>
        </div>
      </div>
    </div>
  </div>"""


def page(
    *,
    filename: str,
    title: str,
    description: str,
    active: str,
    body: str,
    extra_head: str = "",
    extra_end: str = "",
    og_image: str = f"{SITE}/assets/brand/shield-mark.png",
    og_alt: str = "Webb Spinner Visions shield — chrome spider on a web",
    canonical: str | None = None,
) -> None:
    canon = canonical or f"{SITE}/{'' if filename == 'index.html' else filename}"
    image = og_url(og_image)
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>__TITLE__</title>
  <meta name="description" content="__DESC__">
  <meta name="theme-color" content="#070708">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="__CANON__">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Webb Spinner Visions">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="__TITLE__">
  <meta property="og:description" content="__DESC__">
  <meta property="og:url" content="__CANON__">
  <meta property="og:image" content="__OG__">
  <meta property="og:image:alt" content="__OG_ALT__">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@Webb__X">
  <meta name="twitter:title" content="__TITLE__">
  <meta name="twitter:description" content="__DESC__">
  <meta name="twitter:image" content="__OG__">
  <meta name="twitter:image:alt" content="__OG_ALT__">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="assets/brand/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="assets/brand/apple-touch-icon.png">
  <link rel="preload" href="assets/fonts/syne-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/site.css">
  <script>
    try {
      if (matchMedia("(prefers-reduced-motion: reduce)").matches || sessionStorage.getItem("wsv-intro") === "seen")
        document.documentElement.classList.add("intro-done");
    } catch (e) {}
  </script>
  __EXTRA_HEAD__
</head>
<body>
  <a class="skip" href="#main">Skip to main content</a>
  __NAV__
  <main id="main">
    __BODY__
  </main>
  __FOOTER__
  __EXTRA_END__
  <script src="js/site.js" defer></script>
</body>
</html>
"""
    html = (
        html.replace("__TITLE__", esc(title))
        .replace("__DESC__", esc(description))
        .replace("__CANON__", canon)
        .replace("__OG__", image)
        .replace("__OG_ALT__", esc(og_alt))
        .replace("__EXTRA_HEAD__", extra_head)
        .replace("__NAV__", nav_html(active))
        .replace("__BODY__", body)
        .replace("__FOOTER__", footer_html())
        .replace("__EXTRA_END__", extra_end)
    )
    (ROOT / filename).write_text(html, encoding="utf-8")
    print("wrote", filename)


def redirect(src: str, dest: str) -> None:
    url = f"{SITE}/{dest}"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0; url={dest}">
  <link rel="canonical" href="{url}">
  <title>Redirecting…</title>
  <meta name="robots" content="noindex">
  <script>location.replace("{dest}");</script>
</head>
<body>
  <p><a href="{dest}">Continue to {dest}</a></p>
</body>
</html>
"""
    (ROOT / src).write_text(html, encoding="utf-8")
    print("redirect", src, "->", dest)


ORG_JSON = """<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
  {"@type":"Person","@id":"https://webbspinnervisions.net/#christopher","name":"Christopher Woodmore"},
  {"@type":["Organization","ProfessionalService"],
   "@id":"https://webbspinnervisions.net/#business",
   "name":"Webb Spinner Visions",
   "url":"https://webbspinnervisions.net",
   "logo":"https://webbspinnervisions.net/assets/brand/shield-mark.png",
   "image":"https://webbspinnervisions.net/assets/hero-poster.jpg",
   "email":"webbspinnervisions@gmail.com",
   "founder":{"@id":"https://webbspinnervisions.net/#christopher"},
   "description":"Nashville studio for websites you own and host yourself, brand film and animation, and AI consulting. Nationwide.",
   "address":{"@type":"PostalAddress","addressLocality":"Nashville","addressRegion":"TN","addressCountry":"US"},
   "areaServed":{"@type":"Country","name":"United States"},
   "sameAs":["https://x.com/Webb__X","https://www.youtube.com/@WebbSpinnerVideos","https://www.facebook.com/profile.php?id=61572155061749","https://www.instagram.com/webbspinnervisions"],
   "priceRange":"$700–$2,000",
   "hasOfferCatalog":{"@type":"OfferCatalog","name":"Studio offers","itemListElement":[
     {"@type":"Offer","name":"Launch Site","price":"700.00","priceCurrency":"USD","description":"One-page professional site. Photo or rotating social-photo hero. Deposit $150."},
     {"@type":"Offer","name":"Grow Site","price":"1250.00","priceCurrency":"USD","description":"2–3 pages with animated hero from social photos and logo. Deposit $300."},
     {"@type":"Offer","name":"Heavy Site","price":"2000.00","priceCurrency":"USD","description":"Five pages, custom layout per page, animated hero. Deposit $500."},
     {"@type":"Offer","name":"AI consulting for company operations","description":"Workflows, reporting, cost tracking, document handling, internal assistants and bots, and process automation. Discovery, pilot, rollout. Scoped after discovery. No published menu price."}
   ]}
  }
]}
</script>"""


WORK_CARDS = (
    work_card(
        "https://oneworldsteel.com",
        "oneworldsteel.com",
        "assets/work/oneworldsteel-home.jpg",
        "One World Steel homepage — pre-engineered metal buildings with a live 3D designer and a path to quote",
        "Grow / custom · quote path",
        "One World Steel",
        "Pre-engineered metal buildings with a live 3D designer and a clear path to quote.",
    )
    + work_card(
        "https://barn-central.vercel.app",
        "barn-central.vercel.app",
        "assets/work/barncentral-home.jpg",
        "Barn Central homepage — Middle Tennessee barns, shops, and barndos",
        "Grow / custom · Middle Tennessee",
        "Barn Central",
        "Middle Tennessee barns, shops, and barndos — designed, supplied, and built on your site.",
    )
    + work_card(
        "https://bottomviewfarmtn.com",
        "bottomviewfarmtn.com",
        "assets/work/bottomview-home.jpg",
        "Bottom View Farm homepage — Portland Tennessee weddings, festivals, and events",
        "Grow / custom · Portland, TN",
        "Bottom View Farm",
        "Weddings, festivals, and a working calendar for a family-owned Tennessee venue.",
    )
    + work_card(
        "https://spiderforce-star.github.io/Roux-s/preview/",
        "Roux's Creole Cafe",
        "assets/work/rouxs-home.jpg",
        "Roux's Creole Cafe homepage — Gallatin restaurant, menu, hours, and food truck",
        "Preview · Gallatin, TN",
        "Roux's Creole Cafe",
        "Menu-first hospitality site — hours, food truck, and a path to order.",
        preview=True,
    )
)


def intro_html() -> str:
    return """
  <div id="intro" class="intro" role="dialog" aria-modal="true" aria-labelledby="intro-title" aria-describedby="intro-help">
    <video id="intro-video" class="intro-video" autoplay muted loop playsinline webkit-playsinline preload="auto" poster="assets/hero-poster.jpg" data-src="videos/wsv-world-video.mp4?v=20261126" aria-label="Webb Spinner Visions studio film"></video>
    <div class="intro-shade" aria-hidden="true"></div>
    <div class="intro-ui">
      <p id="intro-title" class="intro-kicker">Webb Spinner Visions</p>
      <p id="intro-service" class="intro-service" aria-live="polite"></p>
      <p id="intro-help" class="intro-help">The film is silent until you enter. Enter plays it from the start with sound. Skip opens the studio.</p>
      <div class="intro-actions">
        <button id="intro-enter" class="intro-enter" type="button">
          <span class="intro-enter-label">Enter</span>
          <span class="intro-enter-sub">Tap to enter with sound</span>
        </button>
        <button id="intro-skip" class="intro-skip" type="button">Skip</button>
        <button id="intro-mute" class="intro-mute" type="button" aria-pressed="true" aria-label="Unmute film">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3 3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4 9.91 6.09 12 8.18V4z"/></svg>
        </button>
      </div>
    </div>
  </div>"""


def home() -> None:
    body = f"""
    <section class="hero" aria-labelledby="hero-heading">
      {WEB_SVG}
      <div class="hero-stage">
        <div class="hero-copy">
          <p class="eyebrow">Nashville studio · Nationwide</p>
          <h1 id="hero-heading">
            <span class="metal">Own the site.</span>
            <span class="metal">Own the film.</span>
            <span class="filament-text">Own the tool.</span>
          </h1>
          <p class="lede">AI consulting for company operations. Websites you host yourself. Logo, animation, and promotional video. Nashville studio, nationwide.</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="ai.html">AI consulting</a>
            <a class="btn btn-ghost" href="contact.html">Contact Us</a>
          </div>
          <p class="hero-note">Launch $700 · Grow $1,250 · Heavy $2,000. AI consulting is scoped after discovery. The film in the frame is studio work.</p>
        </div>
        <div class="hero-media">
          <img class="hero-poster" src="assets/hero-poster.jpg" alt="" width="1104" height="816" decoding="async" fetchpriority="high">
          <video id="hero-video" class="hero-video" autoplay muted loop playsinline webkit-playsinline preload="metadata" poster="assets/hero-poster.jpg" aria-label="Webb Spinner Visions cinematic brand film">
            <source src="videos/wsv-world-video.mp4?v=20261126" type="video/mp4">
          </video>
          <button class="mute-btn" id="mute-btn" type="button" aria-label="Unmute film" aria-pressed="true">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3 3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4 9.91 6.09 12 8.18V4z"/></svg>
          </button>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="offer-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">Lead offer</p>
          <h2 id="offer-heading">AI consulting for company operations.</h2>
          <p class="lede">Workflows, reporting, cost tracking, document handling, internal assistants, and process automation. Discovery, a pilot, then rollout. Scoped after we see the job.</p>
        </header>
        <a class="svc svc-feature" href="ai.html">
          <span class="svc-kicker">Headline service</span>
          <h3>AI consulting</h3>
          <p>Built for the work a company already runs. No published price menu, no promised results. The page explains the engagement and how to start.</p>
          <span class="svc-go">See how an engagement works →</span>
        </a>
      </div>
    </section>

    <section class="section" aria-labelledby="promise-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">The offer</p>
          <h2 id="promise-heading">Plain terms, before the call.</h2>
        </header>
        <div class="promise-grid">
          <article class="promise">
            <h3>You own it</h3>
            <p>Code, the photos we place, and film we make for you. Domain and hosting on your accounts. We are not a $25–$150/month hostage host.</p>
          </article>
          <article class="promise">
            <h3>Website prices are published</h3>
            <p>Launch $700. Grow $1,250. Heavy $2,000. Deposits start the work. Visual sales, software, and AI consulting are quoted after we see the job.</p>
          </article>
          <article class="promise">
            <h3>Built to get the call</h3>
            <p>A storefront with a real next step, film that can hold a frame, and AI that does a defined task. Pretty that does not produce a call is wasted money.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="more-services-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">Also in the studio</p>
          <h2 id="more-services-heading">Four more practices. Each has a page.</h2>
        </header>
        <div class="svc-grid">
          <a class="svc" href="logo.html">
            <span class="svc-kicker">Identity</span>
            <h3>Logo design &amp; animation</h3>
            <p>A mark for the truck, the header, and the card. Motion when the lockup needs to move. Quoted after we see the job.</p>
            <span class="svc-go">See logo work →</span>
          </a>
          <a class="svc" href="video.html">
            <span class="svc-kicker">Film</span>
            <h3>Promotional videos</h3>
            <p>Spots, heroes, and motion marks. Samples live on the video page. The film on this homepage is studio work.</p>
            <span class="svc-go">See promotional video →</span>
          </a>
          <a class="svc" href="websites.html">
            <span class="svc-kicker">Web</span>
            <h3>Website design &amp; development</h3>
            <p>Launch $700, Grow $1,250, Heavy $2,000. You keep the code. Published prices, two revision rounds, hosting on your accounts.</p>
            <span class="svc-go">See website builds →</span>
          </a>
          <a class="svc" href="hosting.html">
            <span class="svc-kicker">Ownership</span>
            <h3>Website hosting setup</h3>
            <p>We set up hosting and the domain on accounts in your name. You own the site. We are not the monthly host.</p>
            <span class="svc-go">See hosting setup →</span>
          </a>
        </div>
      </div>
    </section>

    <section class="close-band" id="contact" aria-labelledby="close-heading">
      <div class="wrap">
        <p class="eyebrow">Contact</p>
        <h2 id="close-heading" class="display metal">Tell us what has to close.</h2>
        <p class="lede">One path. Email <a href="mailto:webbspinnervisions@gmail.com">webbspinnervisions@gmail.com</a> or use the <a href="contact.html">contact page</a>. Website samples are on the <a href="work.html">work page</a>.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="ai.html">AI consulting</a>
          <a class="btn btn-ghost" href="contact.html">Contact Us</a>
        </div>
      </div>
    </section>
    """
    page(
        filename="index.html",
        title="Webb Spinner Visions | Websites, film, and AI consulting",
        description="Nashville studio. Websites you own and host yourself, brand film and animation, and AI consulting for companies. Launch $700, Grow $1,250, Heavy $2,000. Nationwide.",
        active="index.html",
        body=body,
        extra_head=ORG_JSON + '\n  <link rel="preload" as="image" href="assets/hero-poster.jpg" fetchpriority="high">',
        extra_end=intro_html(),
        og_image=f"{SITE}/assets/hero-poster.jpg",
        og_alt="Still from the Webb Spinner Visions studio film",
    )


def play() -> None:
    body = """
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Play · Origin first</p>
        <h1 class="display metal">Spider-Force 5</h1>
        <p class="lede">Original WSV work, built with a few different AI systems, from a love of two games that never left: Asteroids and Star Wars. Origin, then hangar, then the cockpit.</p>
      </div>
    </header>

    <section class="section" aria-labelledby="origin-heading">
      <div class="wrap origin-grid">
        <div class="prose">
          <h2 id="origin-heading">How it was made</h2>
          <p>Spider-Force 5 started as a question: could a studio that ships client sites also ship an original game with AI in the loop — and keep the craft honest?</p>
          <p>We built it with a few different AI systems. Original ships. Original systems. The brief was not “remake a classic.” It was: take the feelings that never left, and make something that is ours.</p>
          <p><strong>Asteroids</strong> never left — thrust, drift, inertia, rocks that split when you hit them. You are flying a mass, not a cursor.</p>
          <p><strong>Star Wars</strong> never left — the cockpit, the trench, the targeting. Pressure in a corridor. A memory of how it felt to sit in the seat. Not a license.</p>
          <p>That is the origin. The hangar is next. Then you fly.</p>
        </div>
        <aside class="card">
          <h3>What this is</h3>
          <p>Original ships, an original world, original WSV work. Proof that the studio can ship playable software. It is not a client project and it is not affiliated with Lucasfilm, Disney, or Atari.</p>
          <p><a class="btn btn-ghost" href="ai.html">AI consulting</a></p>
        </aside>
      </div>
    </section>

    <section class="section" aria-labelledby="hangar-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">Hangar 5</p>
          <h2 id="hangar-heading">Handshake, then launch.</h2>
          <p class="lede">Short and cinematic. Systems come up. Then the live game loads in this page.</p>
        </header>
        <div class="hangar" id="hangar" style="background-image:url('SpiderVenom.jpg')">
          <div class="hangar-veil" aria-hidden="true"></div>
          <div class="hangar-panel">
            <p class="eyebrow">WSV · Original software</p>
            <h3>Canopy closed. Thrust armed.</h3>
            <ul class="sys-list" id="sys-list">
              <li>Thrust / drift model</li>
              <li>Splitting rock field</li>
              <li>Cockpit targeting</li>
              <li>Trench pressure</li>
            </ul>
            <p id="hangar-status" class="note">Origin complete. Enter the hangar to load the live game.</p>
            <div class="btn-row">
              <button class="btn btn-primary" id="hangar-enter" type="button">Enter hangar</button>
              <a class="btn btn-ghost" href="https://spiderforce-star.github.io/Spider-Force-5/" target="_blank" rel="noopener noreferrer">Open game in a new tab</a>
            </div>
          </div>
        </div>
        <div class="game-frame" id="game-frame">
          <iframe id="sf5" title="Spider-Force 5" data-src="https://spiderforce-star.github.io/Spider-Force-5/" allow="gamepad; fullscreen; autoplay" allowfullscreen></iframe>
        </div>
        <p class="legal">Spider-Force 5 is an original game by Webb Spinner Visions. Inspired by the feel of early arcade — Asteroids (thrust, drift, splitting rocks) and Star Wars (cockpit, trench, targeting). Original ships. Not a remake. Not affiliated with Lucasfilm, Disney, or Atari.</p>
        <p class="note">Desktop: WASD / arrows + space / enter / shift. Mobile: on-screen controls. Esc pauses.</p>
      </div>
    </section>
    """
    page(
        filename="play.html",
        title="Play Spider-Force 5 | Webb Spinner Visions",
        description="Spider-Force 5 is original Webb Spinner Visions work, built with a few different AI systems. Origin story, hangar, then the live game. Not affiliated with Lucasfilm, Disney, or Atari.",
        active="play.html",
        body=body,
        og_image=f"{SITE}/SpiderVenom.jpg",
        og_alt="Chrome spider mark of Webb Spinner Visions",
    )


def work() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Work · Website samples</p>
        <h1 class="display metal">Live sites. Real owners.</h1>
        <p class="lede">Website samples from the studio. Screenshots of pages that are online. These are Grow / custom jobs, not the $700 Launch tier. Open any card.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="websites.html">Website builds</a>
          <a class="btn btn-ghost" href="contact.html">Contact Us</a>
        </div>
      </div>
    </header>
    <section class="section" aria-label="Website samples">
      <div class="wrap">
        <div class="work-grid">{WORK_CARDS}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">One World Steel · 3D designer</p>
          <h2>A quote path, not a gallery.</h2>
          <p class="lede">The homepage sells the building. The designer lets a buyer set size, doors, and color, then send it for a quote.</p>
          <p class="btn-row"><a class="btn btn-ghost" href="https://oneworldsteel.com/designer.html" target="_blank" rel="noopener noreferrer">Open the 3D designer</a></p>
        </div>
        <a class="work-card" href="https://oneworldsteel.com/designer.html" target="_blank" rel="noopener noreferrer">
          <div class="browser">
            <div class="browser-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="browser-url">oneworldsteel.com/designer.html</span></div>
            <img src="assets/work/oneworldsteel-designer.jpg" alt="One World Steel 3D designer page" width="1440" height="900" loading="lazy" decoding="async">
          </div>
          <div class="work-body">
            <span class="kicker">Interactive</span>
            <h3>Build it, then quote it</h3>
            <p>Live configuration sitting next to a written quote path.</p>
            <span class="go">Open designer →</span>
          </div>
        </a>
      </div>
    </section>
    <section class="section">
      <div class="wrap cta-band">
        <p>Need a storefront on this scale? Launch $700, Grow $1,250, Heavy $2,000 — you own it and you host it.</p>
        <a class="btn btn-primary" href="contact.html">Contact Us</a>
      </div>
    </section>
    """
    page(
        filename="work.html",
        title="Website Samples | Webb Spinner Visions",
        description="Live website samples by Webb Spinner Visions: One World Steel, Barn Central, Bottom View Farm, and Roux's Creole Cafe (preview).",
        active="work.html",
        body=body,
        og_image=f"{SITE}/assets/work/oneworldsteel-home.jpg",
        og_alt="One World Steel homepage, a Webb Spinner Visions website sample",
    )


def websites() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Websites</p>
        <h1 class="display metal">You own it. You host it.</h1>
        <p class="lede">Launch $700 · Grow $1,250 · Heavy $2,000. Photo hero on Launch. Animated hero on Grow and Heavy. Live samples are on the <a href="work.html">work page</a>.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="contact.html?package=launch" data-package="launch">Contact Us</a>
          <a class="btn btn-ghost" href="work.html">Website samples</a>
        </div>
      </div>
    </header>
    <section class="section" id="packages">
      <div class="wrap">
        {packages_html()}
        {marquee_html()}
        {ownership_html()}
        <div class="not-box">
          <h3>What Launch is</h3>
          <p>Launch is a professional one-page with a still or slow-rotating social photos. It is a standard-profile launch. Grow is the step when you have more to show. Heavy is the five-page storefront.</p>
        </div>
      </div>
    </section>
    <section class="section" id="visual">
      <div class="wrap">
        {visual_sales_html()}
      </div>
    </section>
    <section class="section" id="hosting">
      <div class="wrap-narrow">
        <header class="section-head">
          <p class="eyebrow">Self-host</p>
          <h2>Five steps. Your accounts.</h2>
          <p class="lede">Agencies often charge $25–$150+ a month to host a site you already paid to build. Self-host can cost $0–$20 after the domain. Setup is included with every website package.</p>
        </header>
        <ol class="host-steps">
          <li>
            <h3>Purchase your domain</h3>
            <p>Register the business name — typically .com; add .net if you want protection. Secure close spellings so lookalikes are harder to grab.</p>
          </li>
          <li>
            <h3>Set up matching email</h3>
            <p>Customers trust you@yourdomain.com. We guide domain email, or a hybrid with Gmail for large attachments. The contact form still delivers to the inbox you use every day.</p>
          </li>
          <li>
            <h3>Host on your own account</h3>
            <p>GitHub Pages, Netlify, Cloudflare Pages, or similar — accounts in your name. Optional paid hosts work if you prefer.</p>
          </li>
          <li>
            <h3>Share a layout you like</h3>
            <p>Send a site you admire plus your social links. We lay out the path the business already uses to close. Launch: up to 12 social photos on one page. Grow: 2–3 pages. Heavy: 5 custom pages.</p>
          </li>
          <li>
            <h3>Hero that matches the package</h3>
            <p>Launch: a professional still or slow-rotating social photos. Grow and Heavy: an animated hero from your photos and logo — the same motion that pins on Facebook, Instagram, and X.</p>
          </li>
        </ol>
        <div class="card" style="margin-top:1.5rem">
          <h3>What is separate</h3>
          <p>Domain registration (you pay the registrar). Optional paid hosting beyond free tiers. Logo design, logo animation, sales film, and business cards — visual sales, quoted after a meeting. Pages beyond the package count need a new scope. AI consulting is its own engagement.</p>
        </div>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>Pick Launch, Grow, or Heavy.</h2>
        </header>
        {form_html("websites.html", "WSV inquiry — Websites")}
      </div>
    </section>
    """
    page(
        filename="websites.html",
        title="Website Builds | Launch $700 · Grow $1,250 · Heavy $2,000",
        description="Websites you own and host yourself. Launch one-page $700 with a photo hero. Grow $1,250, animated hero, 2–3 pages. Heavy $2,000, five custom pages. Nashville studio.",
        active="websites.html",
        body=body,
        og_image=f"{SITE}/assets/work/barncentral-home.jpg",
        og_alt="Barn Central homepage, a Webb Spinner Visions website",
    )


def services() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Services</p>
        <h1 class="display metal">The studio, in one place.</h1>
        <p class="lede">AI consulting for company operations comes first. Then logo and animation, promotional video, website design, and hosting you own. Special rates for veterans, charitable, and faith-based organizations.</p>
      </div>
    </header>
    <section class="section">
      <div class="wrap">
        <div class="svc-grid">
          <a class="svc svc-feature" href="ai.html">
            <span class="svc-kicker">Headline service</span>
            <h3>AI consulting for company operations</h3>
            <p>Workflows, reporting, cost tracking, document handling, internal assistants, and process automation. Discovery, a pilot, then rollout.</p>
            <span class="svc-go">How an engagement works →</span>
          </a>
        </div>
        <div class="svc-grid" style="margin-top:0.9rem">
          <a class="svc" href="logo.html"><span class="svc-kicker">Identity</span><h3>Logo design &amp; animation</h3><p>A mark, then motion. Quoted after a meeting.</p><span class="svc-go">Open the page →</span></a>
          <a class="svc" href="video.html"><span class="svc-kicker">Film</span><h3>Promotional videos</h3><p>Spots and heroes. Samples live on this page.</p><span class="svc-go">Open the page →</span></a>
          <a class="svc" href="websites.html"><span class="svc-kicker">Web</span><h3>Website design &amp; development</h3><p>Launch $700 · Grow $1,250 · Heavy $2,000.</p><span class="svc-go">Open the page →</span></a>
          <a class="svc" href="hosting.html"><span class="svc-kicker">Ownership</span><h3>Website hosting setup</h3><p>Your domain. Your accounts. You own it.</p><span class="svc-go">Open the page →</span></a>
        </div>
      </div>
    </section>
    <section class="section" id="visual">
      <div class="wrap">
        {visual_sales_html()}
      </div>
    </section>
    <section class="section" id="development">
      <div class="wrap">
        {business_dev_html()}
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">How a website proceeds</p>
          <h2>Clear from the first email.</h2>
        </header>
        <div class="step-grid">
          <article class="step"><div class="step-num">01</div><h3>Contact</h3><p>Social links, photos, and the outcome you need.</p></article>
          <article class="step"><div class="step-num">02</div><h3>Recommend</h3><p>Launch, Grow, Heavy, or a discovery quote. Deposit to start.</p></article>
          <article class="step"><div class="step-num">03</div><h3>Build</h3><p>Previews until you approve. Two revision rounds on every website package.</p></article>
          <article class="step"><div class="step-num">04</div><h3>Host</h3><p>Domain and hosting on accounts you control.</p></article>
          <article class="step"><div class="step-num">05</div><h3>Own</h3><p>Code, photos we place, and any video we make stay with you.</p></article>
        </div>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>Tell us what you sell.</h2>
        </header>
        {form_html("services.html", "WSV inquiry — Services")}
      </div>
    </section>
    """
    page(
        filename="services.html",
        title="Services | Websites, film, and AI consulting — WSV",
        description="Webb Spinner Visions: website packages, brand film, AI consulting, and software you host. Nashville studio, nationwide. Launch $700, Grow $1,250, Heavy $2,000.",
        active="services.html",
        body=body,
    )


def ai() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">AI consulting · Company operations</p>
        <h1 class="display metal">AI for the work the company already runs.</h1>
        <p class="lede">Consulting for operations: workflows, reporting, cost tracking, document handling, internal assistants, and process automation. Discovery, a pilot, then rollout. No published price. No promised results.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="#contact">Start with the job</a>
          <a class="btn btn-ghost" href="contact.html?package=ai" data-package="ai">Contact Us</a>
        </div>
      </div>
    </header>

    <section class="section" aria-labelledby="offer-ai-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">What is offered</p>
          <h2 id="offer-ai-heading">Operations. A defined job.</h2>
          <p class="lede">We do not publish a price menu for this work. Scope comes after discovery. Where the job allows it, you host the result and you can leave.</p>
        </header>
        <div class="offer-grid">
          <article class="offer">
            <span class="offer-num">01</span>
            <h3>Workflow automation</h3>
            <p>The repeated handoffs: a form into a system, a request into a draft, a status to the next person. We map the path the company already uses, then take the copying out of it.</p>
          </article>
          <article class="offer">
            <span class="offer-num">02</span>
            <h3>Reporting</h3>
            <p>Jobs, spend, and status pulled into a view someone can use on an ordinary day. The point is a figure the company already trusts, shown where the decision happens.</p>
          </article>
          <article class="offer">
            <span class="offer-num">03</span>
            <h3>Cost tracking</h3>
            <p>Internal bots that watch cost and surface it. Christopher Woodmore has built this kind of system inside a company he works for. That company is not named here.</p>
          </article>
          <article class="offer">
            <span class="offer-num">04</span>
            <h3>Document handling</h3>
            <p>Intake for the files and forms that pile up: what came in, what is missing, and where it goes next. A path, not a pile.</p>
          </article>
          <article class="offer">
            <span class="offer-num">05</span>
            <h3>Internal assistants and bots</h3>
            <p>Tools that answer from the company’s own material and do a bounded job — a cost line, a status, a summary — with a limit you can explain.</p>
          </article>
          <article class="offer">
            <span class="offer-num">06</span>
            <h3>Process automation</h3>
            <p>The checklist that lives in one person’s head, moved into a step the next person can run. You still decide what “done” means.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="from-heading">
      <div class="wrap split">
        <div class="prose">
          <p class="eyebrow">Where this comes from</p>
          <h2 id="from-heading">Where the operations work comes from.</h2>
          <p>Christopher Woodmore has built AI bot systems for cost control and reporting inside a company he works for. Internal tools: they watch spend and surface it. That company is not named on this site.</p>
          <p>That is the experience behind this offer. It is not a client roster, a results figure, or a certification. If a project needs proof we can stand behind in public, we will say so in the conversation. We will not invent it here.</p>
        </div>
        <figure>
          <img class="venom" src="SpiderVenom.jpg" alt="Webb Spinner Visions chrome spider mark" width="1200" height="800" loading="lazy" decoding="async">
        </figure>
      </div>
    </section>

    <section class="section" id="engagement" aria-labelledby="engage-heading">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">The engagement</p>
          <h2 id="engage-heading">Discovery. Pilot. Rollout.</h2>
          <p class="lede">Three steps. The pilot is allowed to end the project. That is the point of doing it before a wide build.</p>
        </header>
        <ol class="engage">
          <li>
            <div class="engage-num">01</div>
            <h3>Discovery</h3>
            <p>We start from the job, not the model. What is slow, what data and tools you already have, who has to trust the output, and what “useful” looks like on an ordinary day.</p>
          </li>
          <li>
            <div class="engage-num">02</div>
            <h3>Pilot</h3>
            <p>One slice, running. A workflow, a cost report, a document path, or an internal bot on a real task. You see it before anything wider is built. If the pilot is the wrong shape, we stop there.</p>
          </li>
          <li>
            <div class="engage-num">03</div>
            <h3>Rollout</h3>
            <p>The pilot becomes something the people who do the work actually use. Where the job allows it, it runs on accounts you control. Handoff includes how it fails and how you turn it off.</p>
          </li>
        </ol>
        <div class="not-box">
          <h3>What we will not do</h3>
          <p>Promise that AI runs the company. Hide the system on servers you cannot leave, when it can live on yours. Publish a price list for work we have not scoped. Invent a client, a metric, or a certification so the page looks fuller.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap cta-band">
        <p>Spider-Force 5 is original software this studio shipped with a few different AI systems. It is a game, not a client system and not this consulting offer.</p>
        <a class="btn btn-ghost" href="play.html">See the game</a>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>Tell us the job.</h2>
          <p class="lede">We will tell you whether a pilot is the right next step. Email <a href="mailto:webbspinnervisions@gmail.com">webbspinnervisions@gmail.com</a>.</p>
        </header>
        {form_html("ai.html", "WSV inquiry — AI consulting")}
      </div>
    </section>
    """
    page(
        filename="ai.html",
        title="AI Consulting for Company Operations | Webb Spinner Visions",
        description="AI consulting for company operations: workflows, reporting, cost tracking, document handling, internal assistants, and process automation. Discovery, a pilot, then rollout.",
        active="ai.html",
        body=body,
        og_image=f"{SITE}/SpiderVenom.jpg",
        og_alt="Chrome spider mark of Webb Spinner Visions",
    )


def video() -> None:
    cards = "".join(film_card(*f) for f in FILMS)
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Promotional videos</p>
        <h1 class="display metal">Film that has to hold the frame.</h1>
        <p class="lede">Promotional video, heroes, and motion marks. Quoted to the job. The gallery below is the sample reel. The film on the homepage is studio work. Launch sites start with a photo hero. Grow and Heavy include an animated hero.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="contact.html?package=visual" data-package="visual">Ask about a film</a>
          <a class="btn btn-ghost" href="logo.html">Logo &amp; animation</a>
        </div>
      </div>
    </header>
    <section class="section" aria-label="Video samples">
      <div class="wrap">
        <div class="film-grid">{cards}</div>
        <div class="cta-band">
          <p>More on <a href="https://www.youtube.com/@WebbSpinnerVideos" target="_blank" rel="noopener noreferrer">YouTube</a>. Motion on a Grow or Heavy site, or a quoted sales film, starts with what you sell.</p>
          <a class="btn btn-primary" href="contact.html">Contact Us</a>
        </div>
      </div>
    </section>
    """
    page(
        filename="video.html",
        title="Promotional Videos | Webb Spinner Visions",
        description="Promotional videos, heroes, and motion marks from Webb Spinner Visions. Samples live on this page. Nashville studio. Quoted to the job.",
        active="video.html",
        body=body,
        extra_end=lightbox_html(),
        og_image=f"{SITE}/assets/hero-poster.jpg",
        og_alt="Still from a Webb Spinner Visions brand film",
    )


def marketing() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Marketing</p>
        <h1 class="display metal">The name, in the places buyers look.</h1>
        <p class="lede">A local business gets found when the storefront asks for the job, the look matches across truck and phone, and the same name shows up where people already are.</p>
      </div>
    </header>
    <section class="section">
      <div class="wrap cap-grid">
        <article class="card"><h3>The site</h3><p>Launch, Grow, or Heavy. Clear offer, real photos, contact form to your email. Hosted on your accounts. <a href="websites.html">See the packages</a>.</p></article>
        <article class="card"><h3>The motion</h3><p>Grow and Heavy include an animated hero from your photos and logo. Launch starts with a professional photo hero. <a href="video.html">Film samples</a>.</p></article>
        <article class="card"><h3>The feed</h3><p>X, Facebook, Instagram, YouTube — a format that fits the channel. We do not hand you a 30-post calendar you will not keep.</p></article>
        <article class="card"><h3>Local presence</h3><p>Service-area language, hours, a map, and a path to write. Nearby buyers should be able to find the next step.</p></article>
        <article class="card"><h3>Lead path</h3><p>One honest CTA: Contact Us. Inquiries land in the inbox you already use.</p></article>
        <article class="card"><h3>Visual sales</h3><p>Logo, film, cards, leave-behinds — quoted after a meeting, often bundled with a site.</p></article>
      </div>
    </section>
    <section class="section">
      <div class="wrap-narrow prose">
        <h2>Motion when it earns the call</h2>
        <p>A logo in motion holds the frame. Pin one strong video and it works while you are on the job. That is why Grow and Heavy include the animated hero — the same asset can live on the site and on social.</p>
        <p>Launch is the standard-profile start: a professional still or slow-rotating social photos. Visual sales — logo animation, short hooks, longer pieces — are quoted after we see what you sell.</p>
        <p>We started in video, moved into websites, and now ship the system: a storefront that asks for the job, a look that matches, and a name that stays in the room. AI consulting is the same idea applied to a workflow. <a href="ai.html">Read how an engagement works</a>.</p>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>Bring the socials. We will map the path.</h2>
        </header>
        {form_html("marketing.html", "WSV inquiry — Marketing")}
      </div>
    </section>
    """
    page(
        filename="marketing.html",
        title="Marketing | Site, film, and a path to contact — WSV",
        description="How Webb Spinner Visions uses a site you own, film, and social to get a local business found. Launch $700, Grow $1,250, Heavy $2,000. Nashville studio.",
        active="marketing.html",
        body=body,
    )


def about() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">About</p>
        <h1 class="display metal">Nashville studio. Nationwide.</h1>
        <p class="lede">Webb Spinner Visions is Christopher Woodmore’s studio. Websites you own, film and animation, and AI consulting. The through-line is the work has to close.</p>
      </div>
    </header>
    <section class="section">
      <div class="wrap">
        <img class="banner" src="Metallic Header.jpg" alt="Webb Spinner Visions metallic wordmark" width="1600" height="400" decoding="async">
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div class="prose">
          <p>We started in video. We moved into websites. The studio now ships the storefront, the film, and practical AI — with a few different AI systems in the work, and with the owner in control of the accounts.</p>
          <p>Launch $700 is a professional one-page with a photo hero. Grow $1,250 and Heavy $2,000 include an animated hero. You get the code, the photos we place, any video we make, the domain, and hosting on your accounts.</p>
          <p>The background that still shows up: decades in structural steel estimating, value engineering, and design-build sales. That is why the craft is about closing. On the AI side, Christopher has built bot systems for cost control and reporting inside a company he works for. That company is not named here.</p>
          <p>Special rates for veterans, charitable, and faith-based organizations, and for Tennessee residents in Sumner, Robertson, Macon, Wilson, and Trousdale counties. Deposits start the work.</p>
          <p class="btn-row">
            <a class="btn btn-primary" href="contact.html">Contact Us</a>
            <a class="btn btn-ghost" href="ai.html">AI consulting</a>
          </p>
        </div>
        <div>
          <img class="venom" src="SpiderVenom.jpg" alt="Chrome spider, the Webb Spinner Visions mark" width="1200" height="800" loading="lazy" decoding="async">
          <div class="stat-row">
            <div class="stat"><b>Nashville</b><span>Studio based in Tennessee</span></div>
            <div class="stat"><b>Nationwide</b><span>We ship wherever you host</span></div>
            <div class="stat"><b>Yours</b><span>Code, film, domain, accounts</span></div>
          </div>
        </div>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>If it has to close, start here.</h2>
        </header>
        {form_html("about.html", "WSV inquiry — About")}
      </div>
    </section>
    """
    page(
        filename="about.html",
        title="About Webb Spinner Visions | Christopher Woodmore, Nashville",
        description="Christopher Woodmore’s Nashville studio. Websites you own, brand film, and AI consulting. Nationwide. The work has to close.",
        active="about.html",
        body=body,
        og_image=f"{SITE}/Metallic Header.jpg",
        og_alt="Webb Spinner Visions metallic wordmark",
    )


def contact() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Contact</p>
        <h1 class="display metal">Contact Us</h1>
        <p class="lede">One path. Choosing a package or AI consulting on the site prefills interest. Email <a href="mailto:webbspinnervisions@gmail.com">webbspinnervisions@gmail.com</a>.</p>
      </div>
    </header>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        {form_html(
            "contact.html",
            "WSV inquiry — Contact",
            action="https://formsubmit.co/a454c72d8f07cdcf68b533da31b30ddb",
            track_reply=True,
        )}
      </div>
    </section>
    """
    page(
        filename="contact.html",
        title="Contact Us | Webb Spinner Visions",
        description="Contact Webb Spinner Visions about a website, film, software, or AI consulting. Nashville studio, nationwide. webbspinnervisions@gmail.com",
        active="contact.html",
        body=body,
    )


def logo() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Logo design &amp; animation</p>
        <h1 class="display metal">A mark that holds still, then moves.</h1>
        <p class="lede">Logo design for the truck door, the site header, and the card. Animation when that mark needs to open a page or a social pin. Quoted after a short meeting. Not a menu price.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="contact.html?package=visual" data-package="visual">Tell us what you sell</a>
          <a class="btn btn-ghost" href="video.html">Promotional videos</a>
        </div>
      </div>
    </header>
    <section class="section" aria-labelledby="logo-offer">
      <div class="wrap">
        <header class="section-head">
          <p class="eyebrow">What this covers</p>
          <h2 id="logo-offer">Design, then motion if the job needs it.</h2>
        </header>
        <div class="cap-grid">
          <article class="card">
            <h3>Logo design</h3>
            <p>A mark that still reads small, on a phone, and on a vehicle. We start from what the business actually sells.</p>
          </article>
          <article class="card">
            <h3>Logo animation</h3>
            <p>The motion lockup for a site hero and for social. The same mark, with a beginning and an end. You approve it before it ships.</p>
          </article>
          <article class="card">
            <h3>With a website</h3>
            <p>Often bundled with Launch, Grow, or Heavy. Grow and Heavy already include an animated hero from your photos and logo. A new mark is a separate quote.</p>
          </article>
          <article class="card">
            <h3>What we will not invent</h3>
            <p>A wall of client logos, a turnaround promise, or a price before we have seen the name. Motion samples of studio film are on the video page.</p>
          </article>
        </div>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>Send the name and where it has to live.</h2>
        </header>
        {form_html("logo.html", "WSV inquiry — Logo")}
      </div>
    </section>
    """
    page(
        filename="logo.html",
        title="Logo Design & Animation | Webb Spinner Visions",
        description="Logo design and logo animation from Webb Spinner Visions. A mark for print, web, and motion. Quoted after a meeting. Nashville studio.",
        active="logo.html",
        body=body,
        og_image=f"{SITE}/assets/brand/shield-mark.png",
        og_alt="Webb Spinner Visions shield mark",
    )


def hosting() -> None:
    body = f"""
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Website hosting setup</p>
        <h1 class="display metal">Your domain. Your accounts. You own it.</h1>
        <p class="lede">We set up hosting and the domain with you, on accounts in your name. The site is not rented back to you. Setup is included with every website package. We are not a $25–$150 a month host.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="websites.html">Website packages</a>
          <a class="btn btn-ghost" href="contact.html?package=hosting" data-package="hosting">Ask about setup</a>
        </div>
      </div>
    </header>
    <section class="section" aria-labelledby="host-heading">
      <div class="wrap-narrow">
        <header class="section-head">
          <p class="eyebrow">How setup works</p>
          <h2 id="host-heading">Five steps. Then the keys are yours.</h2>
          <p class="lede">Self-host can cost $0–$20 a month after the domain, depending on the registrar and whether you stay on a free tier. Domain registration is yours to pay. We walk through the accounts. You keep the logins.</p>
        </header>
        <ol class="host-steps">
          <li>
            <h3>Purchase your domain</h3>
            <p>Register the business name — typically .com, and .net if you want the close spelling. The registrar account is in your name.</p>
          </li>
          <li>
            <h3>Matching email</h3>
            <p>you@yourdomain.com. We guide domain email, or a hybrid with the inbox you already use. The contact form delivers there.</p>
          </li>
          <li>
            <h3>Hosting on your account</h3>
            <p>GitHub Pages, Netlify, Cloudflare Pages, or a host you prefer. The account is yours. We configure it. We do not keep the site on our servers.</p>
          </li>
          <li>
            <h3>The site we built</h3>
            <p>Launch, Grow, or Heavy goes onto that account. You own the code, the photos we place, and any video we make for the site.</p>
          </li>
          <li>
            <h3>Handoff</h3>
            <p>You can change the site, move the host, or hand the logins to someone else. Nothing in the setup requires us to stay on the bill.</p>
          </li>
        </ol>
        <div class="not-box">
          <h3>What hosting setup is not</h3>
          <p>A monthly plan from Webb Spinner Visions. A lock on your domain. A substitute for the website package itself — design and development are priced separately, at $700, $1,250, and $2,000.</p>
        </div>
      </div>
    </section>
    <section class="section" id="contact">
      <div class="wrap-narrow">
        <header class="section-head center">
          <p class="eyebrow">Contact</p>
          <h2>If you already own the name, start there.</h2>
        </header>
        {form_html("hosting.html", "WSV inquiry — Hosting setup")}
      </div>
    </section>
    """
    page(
        filename="hosting.html",
        title="Website Hosting Setup | You own the domain — WSV",
        description="Webb Spinner Visions sets up website hosting and your domain on accounts you own. You keep the code and the logins. Not a monthly host. Nashville studio.",
        active="hosting.html",
        body=body,
    )


def extras() -> None:
    not_found = """
    <header class="page-hero">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1 class="display metal">This page is not on the site.</h1>
        <p class="lede">Head home, or go straight to Contact Us.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="index.html">Home</a>
          <a class="btn btn-ghost" href="contact.html">Contact Us</a>
        </div>
      </div>
    </header>
    """
    page(
        filename="404.html",
        title="Page not found | Webb Spinner Visions",
        description="That page is not on webbspinnervisions.net.",
        active="index.html",
        body=not_found,
        canonical=f"{SITE}/404.html",
    )

    pages = [
        ("", "weekly", "1.0"),
        ("work.html", "weekly", "0.8"),
        ("websites.html", "weekly", "0.9"),
        ("video.html", "weekly", "0.8"),
        ("ai.html", "weekly", "0.9"),
        ("logo.html", "monthly", "0.7"),
        ("hosting.html", "monthly", "0.7"),
        ("services.html", "monthly", "0.7"),
        ("play.html", "monthly", "0.5"),
        ("marketing.html", "monthly", "0.5"),
        ("about.html", "monthly", "0.6"),
        ("contact.html", "monthly", "0.7"),
    ]
    urls = "\n".join(
        f"  <url><loc>{SITE}/{p}</loc><changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        for p, freq, prio in pages
    )
    (ROOT / "sitemap.xml").write_text(
        f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
""",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8",
    )
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("wrote sitemap, robots, 404, .nojekyll")

    for src, dest in [
        ("website.html", "websites.html"),
        ("ai-solutions.html", "ai.html"),
        ("demos.html", "video.html"),
        ("samples.html", "work.html"),
        ("why-video.html", "video.html"),
        ("films.html", "video.html"),
    ]:
        redirect(src, dest)


def main() -> None:
    home()
    play()
    work()
    websites()
    services()
    ai()
    logo()
    hosting()
    video()
    marketing()
    about()
    contact()
    extras()
    (ROOT / "README.md").write_text(
        """# Webb Spinner Visions

Studio site for [webbspinnervisions.net](https://webbspinnervisions.net) — GitHub Pages from `main`, `CNAME` preserved.

Option A look: void black, chrome type, a single red filament, the spider web as structure. Static HTML, CSS, and JS. The homepage is advertising, with a full-screen studio-film intro on the first view of a session. Website samples live on `work.html`. Promotional videos live on `video.html`. Logo and animation live on `logo.html`. Hosting setup lives on `hosting.html`. AI consulting for company operations is `ai.html`.

The homepage hero, and the intro, use `videos/wsv-world-video.mp4` (native MP4, no YouTube chrome).

```
python scripts/build_site.py
```

Regenerates every page from `scripts/build_site.py`. Edit the generator, then rebuild. Do not invent prices, clients, metrics, or quotes.
""",
        encoding="utf-8",
    )
    print("wrote README.md")


if __name__ == "__main__":
    main()
