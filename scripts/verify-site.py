"""Desktop + mobile verification screenshots and checks."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "qa"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "http://127.0.0.1:4173"
ISSUES = []


def check_page(page, label, expect_video=False, mobile=False):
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
                  hasSource: !!v.querySelector('source[src*="wsv-globe-hero"]')
                })"""
            )
            if not tag["muted"] or not tag["loop"] or not tag["playsInline"] or not tag["hasSource"]:
                ISSUES.append(f"{label}: hero video attrs {tag}")

    if mobile:
        if page.locator(".menu-btn").count() == 0:
            ISSUES.append(f"{label}: missing hamburger")
        if page.locator('.drawer a[href="play.html"]').count() == 0:
            ISSUES.append(f"{label}: Play missing from drawer")
        if page.locator('.drawer a[href="ai.html"]').count() == 0:
            ISSUES.append(f"{label}: AI consulting missing from drawer")
    else:
        if page.locator('.nav-links a[href="ai.html"]').count() == 0:
            ISSUES.append(f"{label}: AI consulting missing from desktop nav")
        if page.locator('.nav-links a[href="video.html"]').count() == 0:
            ISSUES.append(f"{label}: Video missing from desktop nav")

    page.screenshot(path=str(OUT / f"{label}.png"), full_page=False)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)

        desk = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        desk.add_init_script("try{sessionStorage.setItem('wsv-intro','seen')}catch(e){}")
        d = desk.new_page()
        d.goto(f"{BASE}/index.html", wait_until="networkidle", timeout=30000)
        d.wait_for_timeout(1500)
        check_page(d, "home-desktop", expect_video=True, mobile=False)
        if d.locator(".work-card").count() or d.locator(".film-card").count():
            ISSUES.append("home still shows website or video samples")
        for href in ("websites.html", "video.html", "ai.html", "logo.html", "hosting.html", "work.html", "contact.html"):
            if d.locator(f'main a[href="{href}"]').count() == 0:
                ISSUES.append(f"home main missing link {href}")
        home_text = d.locator("main").inner_text()
        if "Ascent" in home_text or "Ascent" in d.content():
            ISSUES.append("Ascent named on the homepage")
        if "stampssteel" in d.content().lower():
            ISSUES.append("stampssteel on home")

        for path, name in [
            ("/work.html", "work-desktop"),
            ("/websites.html", "websites-desktop"),
            ("/play.html", "play-desktop"),
            ("/contact.html", "contact-desktop"),
            ("/ai.html", "ai-desktop"),
            ("/video.html", "video-desktop"),
            ("/about.html", "about-desktop"),
            ("/logo.html", "logo-desktop"),
            ("/hosting.html", "hosting-desktop"),
        ]:
            d.goto(BASE + path, wait_until="domcontentloaded", timeout=30000)
            d.wait_for_timeout(600)
            check_page(d, name, expect_video=False, mobile=False)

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
        for need in ("Heavy Site", "Visual sales", "$2,000", "$1,250", "AI consulting"):
            if need not in joined:
                ISSUES.append(f"interest dropdown missing {need!r}")
        d.goto(f"{BASE}/ai.html", wait_until="domcontentloaded")
        ai_text = d.locator("main").inner_text()
        for word in ("Discovery", "Pilot", "Rollout", "Workflow automation", "Cost tracking", "Document handling"):
            if word not in ai_text:
                ISSUES.append(f"ai page missing {word!r}")
        if "Ascent" in ai_text:
            ISSUES.append("Ascent named on the AI page")
        case = d.locator("#rouxs").inner_text()
        case_folded = case.casefold()
        for need in (
            "roux's creole cafe",
            "case study",
            "website preview",
            "gallatin",
        ):
            if need not in case_folded:
                ISSUES.append(f"rouxs case study missing {need!r}")
        for bad in ("Christopher", "Woodmore", "Ascent", "$", "%"):
            if bad in case:
                ISSUES.append(f"rouxs case study has {bad!r}")
        d.goto(f"{BASE}/video.html", wait_until="domcontentloaded")
        video_text = d.locator("main").inner_text()
        if "Roux's Creole Cafe: restaurant promo" not in video_text:
            ISSUES.append("video page missing Roux's promo title")
        if "fill tables" in video_text or "stop the scroll" in video_text:
            ISSUES.append("video page still promises results")
        d.goto(f"{BASE}/films.html", wait_until="domcontentloaded")
        d.wait_for_timeout(400)
        if not d.url.endswith("video.html"):
            ISSUES.append(f"films.html did not redirect, url={d.url}")
        for src, dest in (("/services.html", "index.html"), ("/marketing.html", "index.html")):
            d.goto(BASE + src, wait_until="domcontentloaded")
            d.wait_for_timeout(400)
            if not d.url.endswith(dest):
                ISSUES.append(f"{src} did not redirect, url={d.url}")
        if "Promo" in joined or "from $1,000" in joined or "$600" in joined or "$1,750" in joined:
            ISSUES.append(f"stale package option: {joined}")

        desk.close()

        intro = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        ip = intro.new_page()
        ip.goto(f"{BASE}/index.html", wait_until="domcontentloaded", timeout=30000)
        ip.locator("#intro-service.is-on").wait_for(timeout=8000)
        service = ip.locator("#intro-service").inner_text().strip()
        if service not in (
            "AI Specialist Services — Consulting for Company Operations",
            "Logo Design & Animation",
            "Promotional Videos",
            "Website Design & Development",
            "Website Hosting Setup",
        ):
            ISSUES.append(f"intro service overlay missing, got {service!r}")
        for sel in ("#intro-skip", "#intro-mute"):
            if ip.locator(sel).count() == 0:
                ISSUES.append(f"intro missing {sel}")
        if ip.locator("#intro-enter").count() or ip.locator("#intro-help").count():
            ISSUES.append("intro still has the enter button or helper line")
        attrs = ip.locator("#intro-video").evaluate(
            """(v) => ({
              playsInline: v.playsInline,
              loop: v.loop,
              cover: getComputedStyle(v).objectFit
            })"""
        )
        if not attrs["playsInline"] or attrs["loop"] or attrs["cover"] != "cover":
            ISSUES.append(f"intro video attrs {attrs}")
        phone = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pp = phone.new_page()
        pp.goto(f"{BASE}/index.html", wait_until="domcontentloaded", timeout=30000)
        pp.locator("#intro-service.is-on").wait_for(timeout=8000)
        portrait = pp.locator("#intro-video").evaluate(
            """(v) => ({
              fit: getComputedStyle(v).objectFit,
              field: getComputedStyle(document.querySelector('.intro-field')).display,
              titleTop: document.getElementById('intro-title').getBoundingClientRect().top,
              videoTop: document.getElementById('intro-video').getBoundingClientRect().top,
              videos: document.querySelectorAll('#intro video').length,
              serviceTop: document.getElementById('intro-service').getBoundingClientRect().top,
              videoBottom: (window.innerHeight + Math.min(window.innerHeight, window.innerWidth * 816 / 1104)) / 2
            })"""
        )
        if portrait["fit"] != "contain":
            ISSUES.append(f"portrait intro fit {portrait['fit']}")
        if portrait["field"] == "none":
            ISSUES.append("portrait cosmic field is hidden")
        if portrait["titleTop"] > portrait["videoTop"]:
            ISSUES.append("portrait wordmark is not above the film")
        if portrait["videos"] != 1:
            ISSUES.append(f"portrait intro decodes {portrait['videos']} videos")
        if portrait["serviceTop"] < portrait["videoBottom"] - 4:
            ISSUES.append(f"portrait service line covers the film {portrait}")
        phone.close()
        ip.wait_for_timeout(400)
        if ip.evaluate("() => document.getElementById('intro-video').muted"):
            ip.mouse.click(720, 420)
            ip.wait_for_timeout(300)
            if ip.evaluate("() => document.getElementById('intro-video').muted"):
                ISSUES.append("first interaction did not unmute the intro")
        ip.locator("#intro-mute").click()
        ip.wait_for_timeout(200)
        if not ip.evaluate("() => document.getElementById('intro-video').muted"):
            ISSUES.append("mute toggle did not mute")
        ip.mouse.click(720, 420)
        ip.wait_for_timeout(200)
        if not ip.evaluate("() => document.getElementById('intro-video').muted"):
            ISSUES.append("a later click overrode the mute toggle")
        ip.locator("#intro-skip").click()
        ip.wait_for_timeout(1000)
        if not ip.evaluate("() => document.documentElement.classList.contains('intro-done')"):
            ISSUES.append("skip did not finish the intro")
        if ip.evaluate("() => sessionStorage.getItem('wsv-intro')") != "seen":
            ISSUES.append("intro was not stored for the session")
        ip.reload(wait_until="domcontentloaded")
        ip.wait_for_timeout(400)
        if ip.locator("#intro").evaluate("el => getComputedStyle(el).display") != "none":
            ISSUES.append("repeat view in the session still shows the intro")
        intro.close()

        reduced = browser.new_context(
            viewport={"width": 390, "height": 844},
            reduced_motion="reduce",
        )
        rp = reduced.new_page()
        rp.goto(f"{BASE}/index.html", wait_until="domcontentloaded")
        rp.wait_for_timeout(400)
        if rp.locator("#intro").evaluate("el => getComputedStyle(el).display") != "none":
            ISSUES.append("reduced motion still shows the intro")
        if rp.locator(".hero-poster").count() == 0:
            ISSUES.append("reduced motion homepage is missing the poster")
        reduced.close()

        mob = browser.new_context(
            viewport={"width": 390, "height": 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
        )
        mob.add_init_script("try{sessionStorage.setItem('wsv-intro','seen')}catch(e){}")
        m = mob.new_page()
        m.goto(f"{BASE}/index.html", wait_until="networkidle", timeout=30000)
        m.wait_for_timeout(1500)
        check_page(m, "home-mobile", expect_video=True, mobile=True)
        m.locator(".menu-btn").click()
        m.wait_for_timeout(400)
        m.screenshot(path=str(OUT / "home-mobile-menu.png"))
        if not m.locator(".drawer.is-open").count():
            ISSUES.append("mobile menu did not open")
        m.locator('.drawer a[href="play.html"]').click()
        m.wait_for_timeout(800)
        check_page(m, "play-mobile", expect_video=False, mobile=True)
        m.goto(f"{BASE}/work.html", wait_until="domcontentloaded")
        m.wait_for_timeout(700)
        check_page(m, "work-mobile", expect_video=False, mobile=True)
        m.goto(f"{BASE}/websites.html", wait_until="domcontentloaded")
        m.wait_for_timeout(700)
        check_page(m, "websites-mobile", expect_video=False, mobile=True)
        m.goto(f"{BASE}/ai.html", wait_until="domcontentloaded")
        m.wait_for_timeout(500)
        check_page(m, "ai-mobile", expect_video=False, mobile=True)
        m.goto(f"{BASE}/logo.html", wait_until="domcontentloaded")
        m.wait_for_timeout(400)
        check_page(m, "logo-mobile", expect_video=False, mobile=True)
        m.goto(f"{BASE}/hosting.html", wait_until="domcontentloaded")
        m.wait_for_timeout(400)
        check_page(m, "hosting-mobile", expect_video=False, mobile=True)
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
