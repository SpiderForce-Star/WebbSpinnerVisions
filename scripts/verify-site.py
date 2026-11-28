"""Desktop + mobile verification screenshots and checks for the generated site."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = Path("/opt/cursor/artifacts")
OUT.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:4173"
ISSUES = []


def check_page(page, label, expect_video=False, mobile=False, screenshot=False):
    page.wait_for_timeout(800)
    overflow = page.evaluate(
        """() => {
          const doc = document.documentElement;
          return { scrollWidth: doc.scrollWidth, clientWidth: doc.clientWidth };
        }"""
    )
    if overflow["scrollWidth"] > overflow["clientWidth"] + 1:
        ISSUES.append(f"{label}: horizontal overflow {overflow}")

    yt = page.locator("iframe[src*='youtube']")
    hero = page.locator(".hero")
    if expect_video:
        if yt.count() and hero.count():
            # youtube inside hero is forbidden
            in_hero = page.evaluate(
                """() => {
                  const h = document.querySelector('.hero');
                  if (!h) return false;
                  return !!h.querySelector('iframe[src*="youtube"]');
                }"""
            )
            if in_hero:
                ISSUES.append(f"{label}: YouTube iframe in hero")
        vid = page.locator("#hero-video")
        if vid.count() == 0:
            ISSUES.append(f"{label}: missing native hero video")
        else:
            tag = vid.evaluate(
                """(v) => ({
                  muted: v.muted,
                  loop: v.loop,
                  playsInline: v.playsInline,
                  autoplay: v.autoplay,
                  hasSource: !!v.querySelector('source[src*="wsv-world-video"]')
                })"""
            )
            if not tag["muted"] or not tag["loop"] or not tag["playsInline"] or not tag["hasSource"]:
                ISSUES.append(f"{label}: hero video attrs {tag}")

    if page.locator("h1").count() != 1:
        ISSUES.append(f"{label}: expected exactly one h1")
    for selector, name in [
        ("head title", "title"),
        ('meta[name="description"]', "meta description"),
        ('meta[property="og:title"]', "Open Graph title"),
        ('meta[property="og:description"]', "Open Graph description"),
        ('meta[property="og:image"]', "Open Graph image"),
        ('link[rel="canonical"]', "canonical URL"),
    ]:
        if page.locator(selector).count() != 1:
            ISSUES.append(f"{label}: missing {name}")

    if mobile:
        if page.locator(".menu-btn").count() == 0:
            ISSUES.append(f"{label}: missing hamburger")
        ai = page.locator('.drawer a[href="ai.html"]')
        if ai.count() == 0:
            ISSUES.append(f"{label}: AI Consulting missing from drawer")
    else:
        ai = page.locator('.nav-links a[href="ai.html"]')
        if ai.count() == 0:
            ISSUES.append(f"{label}: AI Consulting missing from desktop nav")

    if screenshot:
        page.locator("img").evaluate_all(
            """images => images.forEach(img => {
              img.loading = "eager";
              if (!img.complete) img.src = img.src;
            })"""
        )
        page.wait_for_function(
            """() => [...document.images].every(img => img.complete && img.naturalWidth > 0)""",
            timeout=15000,
        )
        page.evaluate(
            """async () => {
              for (let y = 0; y < document.body.scrollHeight; y += Math.max(300, innerHeight * 0.75)) {
                scrollTo(0, y);
                await new Promise(resolve => setTimeout(resolve, 140));
              }
              scrollTo(0, 0);
              await new Promise(resolve => setTimeout(resolve, 400));
            }"""
        )
        page.add_style_tag(
            content="""
              .site-header { position: absolute !important; }
              .sticky-contact { display: none !important; }
            """
        )
        page.screenshot(
            path=str(OUT / f"option_b_review_{label.replace('-', '_')}.png"),
            full_page=True,
        )


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)

        desk = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        d = desk.new_page()
        d.goto(f"{BASE}/index.html", wait_until="networkidle", timeout=30000)
        d.wait_for_timeout(1500)
        check_page(d, "home-desktop", expect_video=True, mobile=False, screenshot=True)
        if d.locator(".work-card, .film-card").count():
            ISSUES.append("home-desktop: portfolio samples must not appear on the advertising homepage")
        for href in ("ai.html", "websites.html", "films.html", "services.html"):
            if d.locator(f'.service-tile[href="{href}"]').count() != 1:
                ISSUES.append(f"home-desktop: missing service tile for {href}")

        for path, name in [
            ("/work.html", "work-desktop"),
            ("/websites.html", "websites-desktop"),
            ("/play.html", "play-desktop"),
            ("/contact.html", "contact-desktop"),
            ("/ai.html", "ai-desktop"),
            ("/films.html", "films-desktop"),
            ("/about.html", "about-desktop"),
            ("/services.html", "services-desktop"),
            ("/marketing.html", "marketing-desktop"),
        ]:
            d.goto(BASE + path, wait_until="domcontentloaded", timeout=30000)
            d.wait_for_timeout(600)
            check_page(
                d,
                name,
                expect_video=False,
                mobile=False,
                screenshot=name in {"work-desktop", "ai-desktop"},
            )

        d.goto(f"{BASE}/ai.html", wait_until="domcontentloaded")
        if d.locator(".offer-grid article").count() != 6:
            ISSUES.append("ai-desktop: expected six AI offering areas")
        if d.locator(".engagement-steps li").count() != 3:
            ISSUES.append("ai-desktop: expected discovery, pilot, and rollout")

        d.goto(f"{BASE}/work.html", wait_until="domcontentloaded")
        for href in ("https://oneworldsteel.com", "https://barn-central.vercel.app"):
            if d.locator(f'a[href="{href}"]').count() != 1:
                ISSUES.append(f"work-desktop: missing portfolio link {href}")

        # package prefill
        d.goto(f"{BASE}/contact.html?package=launch", wait_until="domcontentloaded")
        d.wait_for_timeout(400)
        val = d.locator("#package").input_value()
        if val != "Launch":
            ISSUES.append(f"package prefill got {val!r}")
        fields = ["name", "email", "business", "website_or_socials", "package", "message"]
        for f in fields:
            if d.locator(f"[name='{f}']").count() == 0:
                ISSUES.append(f"missing form field {f}")
        opts = d.locator("#package option").all_text_contents()
        joined = " | ".join(opts)
        for need in ("Heavy Site", "Visual sales", "$2,000", "$1,250"):
            if need not in joined:
                ISSUES.append(f"interest dropdown missing {need!r}")
        if "Promo" in joined or "from $1,000" in joined or "$600" in joined or "$1,750" in joined:
            ISSUES.append(f"stale package option: {joined}")

        desk.close()

        mob = browser.new_context(
            viewport={"width": 390, "height": 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
        )
        m = mob.new_page()
        m.goto(f"{BASE}/index.html", wait_until="networkidle", timeout=30000)
        m.wait_for_timeout(1500)
        check_page(m, "home-mobile", expect_video=True, mobile=True, screenshot=True)
        m.locator(".menu-btn").click()
        m.wait_for_timeout(400)
        if not m.locator(".drawer.is-open").count():
            ISSUES.append("mobile menu did not open")
        m.locator(".menu-btn").click()
        m.goto(f"{BASE}/work.html", wait_until="domcontentloaded")
        m.wait_for_timeout(700)
        check_page(m, "work-mobile", expect_video=False, mobile=True, screenshot=True)
        m.goto(f"{BASE}/ai.html", wait_until="domcontentloaded")
        m.wait_for_timeout(700)
        check_page(m, "ai-mobile", expect_video=False, mobile=True, screenshot=True)
        mob.close()
        browser.close()

    print("ISSUES", len(ISSUES))
    for i in ISSUES:
        print(" -", i)
    if ISSUES:
        raise SystemExit(1)
    print("OK")


if __name__ == "__main__":
    main()
