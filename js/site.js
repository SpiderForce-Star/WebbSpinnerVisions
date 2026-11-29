/* Webb Spinner Visions — studio interactions */
(function () {
  "use strict";

  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));

  const PACKAGE_MAP = {
    launch: "Launch",
    grow: "Grow",
    heavy: "Heavy",
    visual: "Visual sales",
    promo: "Visual sales",
    software: "Software",
    ai: "AI consulting",
    AI: "AI consulting",
    "AI Solutions": "AI consulting",
    "AI consulting": "AI consulting",
    hosting: "Hosting",
    logo: "Visual sales",
    other: "Not sure",
  };

  function initNav() {
    const header = $(".site-header");
    const btn = $(".menu-btn");
    const drawer = $(".drawer");
    const onScroll = () => header?.classList.toggle("is-scrolled", window.scrollY > 12);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });

    if (!btn || !drawer) return;
    const setOpen = (open) => {
      drawer.classList.toggle("is-open", open);
      header?.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("menu-lock", open);
      drawer.hidden = !open;
    };
    setOpen(false);
    btn.addEventListener("click", () => setOpen(!drawer.classList.contains("is-open")));
    $$("a", drawer).forEach((a) => a.addEventListener("click", () => setOpen(false)));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") setOpen(false);
    });
  }

  const MUTED_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3 3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4 9.91 6.09 12 8.18V4z"/></svg>';
  const SOUND_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/></svg>';

  const INTRO_LINES = [
    "AI Specialist Services — Consulting for Company Operations",
    "Logo Design & Animation",
    "Promotional Videos",
    "Website Design & Development",
    "Website Hosting Setup",
  ];
  const INTRO_CUES = [0, 5.4, 10.6, 15.8, 21];

  function initIntro() {
    const intro = $("#intro");
    const video = $("#intro-video");
    if (!intro || !video) return;

    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const skipIntro = reduced || document.documentElement.classList.contains("intro-done");
    if (skipIntro) {
      video.pause();
      video.removeAttribute("src");
      return;
    }

    const skip = $("#intro-skip");
    const mute = $("#intro-mute");
    const line = $("#intro-service");
    const shell = [".skip", ".site-header", "main", ".site-footer", ".sticky-contact"];
    shell.forEach((sel) => $(sel)?.setAttribute("inert", ""));
    document.body.classList.add("intro-lock");

    const arm = (el) => {
      if (!el) return;
      el.playsInline = true;
      el.setAttribute("playsinline", "");
      el.setAttribute("webkit-playsinline", "");
      if (!el.querySelector("source") && el.dataset.src) {
        const source = document.createElement("source");
        source.src = el.dataset.src;
        source.type = "video/mp4";
        el.appendChild(source);
        el.load();
      }
    };
    arm(video);
    video.loop = false;
    video.muted = false;
    video.defaultMuted = false;

    let active = -1;
    const show = (i) => {
      const next = ((i % INTRO_LINES.length) + INTRO_LINES.length) % INTRO_LINES.length;
      if (next === active) return;
      active = next;
      if (!line) return;
      line.textContent = INTRO_LINES[next];
      if (!line.classList.contains("is-on")) {
        line.classList.add("is-on");
        return;
      }
      line.classList.remove("is-on");
      window.requestAnimationFrame(() => line.classList.add("is-on"));
    };
    show(0);

    const syncFromTime = () => {
      const t = video.currentTime || 0;
      let i = 0;
      for (let n = 0; n < INTRO_CUES.length; n += 1) if (t >= INTRO_CUES[n]) i = n;
      show(i);
    };
    video.addEventListener("timeupdate", syncFromTime);
    const sparks = initIntroSparks();

    const paintMute = () => {
      if (!mute) return;
      mute.setAttribute("aria-pressed", video.muted ? "true" : "false");
      mute.setAttribute("aria-label", video.muted ? "Unmute film" : "Mute film");
      mute.innerHTML = video.muted ? MUTED_ICON : SOUND_ICON;
    };
    paintMute();

    let settled = false;
    let userSetMute = false;
    const unlockEvents = ["pointerdown", "touchstart", "keydown", "scroll", "wheel"];
    const onInteract = (e) => {
      if (settled || userSetMute || !video.muted) return;
      const target = e.target;
      if (target && target.closest && target.closest("#intro-mute")) return;
      video.muted = false;
      const resumed = video.play();
      if (resumed && resumed.catch) resumed.catch(() => { video.muted = true; paintMute(); });
      paintMute();
    };
    const detachInteract = () => {
      unlockEvents.forEach((name) => document.removeEventListener(name, onInteract, true));
    };
    unlockEvents.forEach((name) => document.addEventListener(name, onInteract, true));

    const settle = () => {
      if (settled) return;
      settled = true;
      detachInteract();
      sparks.stop();
      try { sessionStorage.setItem("wsv-intro", "seen"); } catch (e) {}
      document.documentElement.classList.add("intro-done");
      document.body.classList.remove("intro-lock");
      intro.setAttribute("aria-hidden", "true");
      video.pause();
      shell.forEach((sel) => $(sel)?.removeAttribute("inert"));
      document.dispatchEvent(new CustomEvent("wsv-intro-done"));
      const heading = $("#hero-heading");
      if (heading) {
        heading.setAttribute("tabindex", "-1");
        heading.focus();
      }
    };
    const finish = () => {
      if (settled || intro.classList.contains("is-leaving")) return;
      intro.classList.add("is-leaving");
      intro.addEventListener("animationend", settle, { once: true });
      window.setTimeout(settle, 900);
    };

    const started = video.play();
    if (started && started.then) {
      started.then(() => paintMute()).catch(() => {
        video.muted = true;
        const fallback = video.play();
        if (fallback && fallback.catch) fallback.catch(() => {});
        paintMute();
      });
    } else {
      paintMute();
    }

    skip?.addEventListener("click", finish);
    mute?.addEventListener("click", () => {
      userSetMute = true;
      video.muted = !video.muted;
      if (!video.muted) {
        const resumed = video.play();
        if (resumed && resumed.catch) resumed.catch(() => { video.muted = true; paintMute(); });
      }
      paintMute();
    });
    video.addEventListener("ended", finish);

    const focusables = () => [skip, mute].filter((el) => el && !el.hidden);
    document.addEventListener("keydown", (e) => {
      if (settled || intro.classList.contains("is-leaving")) return;
      if (e.key === "Escape") {
        e.preventDefault();
        e.stopPropagation();
        finish();
        return;
      }
      if (e.key !== "Tab") return;
      const items = focusables();
      if (!items.length) return;
      const current = items.indexOf(document.activeElement);
      e.preventDefault();
      const next = e.shiftKey
        ? items[(current <= 0 ? items.length : current) - 1]
        : items[(current + 1) % items.length];
      next.focus();
    }, true);

    window.setTimeout(() => skip?.focus(), 0);
  }

  function initIntroSparks() {
    const canvas = $("#intro-sparks");
    if (!canvas) return { stop() {} };
    const ctx = canvas.getContext("2d", { alpha: true });
    if (!ctx) return { stop() {} };
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const portrait = window.matchMedia("(max-width: 900px) and (orientation: portrait)");
    const clouds = [
      { x: 0.22, y: 0.16, rx: 0.42, ry: 0.2, color: [120, 18, 32], a: 0.55, drift: 0.00004 },
      { x: 0.72, y: 0.12, rx: 0.38, ry: 0.18, color: [150, 90, 28], a: 0.38, drift: 0.00003 },
      { x: 0.48, y: 0.22, rx: 0.28, ry: 0.14, color: [70, 40, 110], a: 0.28, drift: 0.00005 },
      { x: 0.3, y: 0.84, rx: 0.4, ry: 0.18, color: [90, 16, 40], a: 0.5, drift: 0.000035 },
      { x: 0.78, y: 0.86, rx: 0.36, ry: 0.16, color: [160, 110, 40], a: 0.32, drift: 0.000045 },
      { x: 0.55, y: 0.78, rx: 0.22, ry: 0.12, color: [40, 90, 120], a: 0.22, drift: 0.00005 },
    ];
    const stars = Array.from({ length: 70 }, () => ({
      x: Math.random(),
      band: Math.random() < 0.5 ? 0 : 1,
      y: Math.random(),
      r: Math.random() < 0.15 ? 1.6 : Math.random() * 1.1 + 0.3,
      phase: Math.random() * Math.PI * 2,
      speed: 0.0012 + Math.random() * 0.0022,
      gold: Math.random() > 0.62,
    }));
    let raf = 0;
    let running = true;
    let hidden = document.hidden;
    const resize = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      const rect = parent.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    const bandY = (band, y, h) => (band === 0 ? y * 0.4 * h : h * (0.62 + y * 0.38));
    const draw = (now) => {
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      ctx.clearRect(0, 0, w, h);
      if (!portrait.matches || w < 2 || h < 2) return;
      const t = reduced ? 0 : now;
      clouds.forEach((cloud) => {
        const ox = Math.sin(t * cloud.drift + cloud.x * 8) * w * 0.03;
        const oy = Math.cos(t * cloud.drift * 0.8 + cloud.y * 6) * h * 0.012;
        const cx = cloud.x * w + ox;
        const cy = cloud.y * h + oy;
        const grd = ctx.createRadialGradient(cx, cy, 0, cx, cy, Math.max(cloud.rx * w, cloud.ry * h));
        const [r, g, b] = cloud.color;
        grd.addColorStop(0, `rgba(${r},${g},${b},${cloud.a})`);
        grd.addColorStop(0.55, `rgba(${r},${g},${b},${cloud.a * 0.35})`);
        grd.addColorStop(1, `rgba(${r},${g},${b},0)`);
        ctx.fillStyle = grd;
        ctx.beginPath();
        ctx.ellipse(cx, cy, cloud.rx * w, cloud.ry * h, 0, 0, Math.PI * 2);
        ctx.fill();
      });
      ctx.save();
      ctx.globalAlpha = 0.14;
      ctx.strokeStyle = "rgba(226,230,236,0.9)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(w * 0.5, h * 0.4);
      ctx.bezierCurveTo(w * 0.2, h * 0.22, w * 0.15, h * 0.08, w * 0.05, h * 0.02);
      ctx.moveTo(w * 0.5, h * 0.4);
      ctx.bezierCurveTo(w * 0.8, h * 0.2, w * 0.82, h * 0.08, w * 0.95, h * 0.03);
      ctx.moveTo(w * 0.5, h * 0.62);
      ctx.bezierCurveTo(w * 0.22, h * 0.78, w * 0.18, h * 0.9, w * 0.06, h * 0.98);
      ctx.moveTo(w * 0.5, h * 0.62);
      ctx.bezierCurveTo(w * 0.78, h * 0.8, w * 0.84, h * 0.92, w * 0.96, h * 0.97);
      ctx.stroke();
      ctx.restore();
      stars.forEach((star) => {
        const tw = reduced ? 0.75 : 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * star.speed + star.phase));
        const y = bandY(star.band, star.y, h);
        ctx.beginPath();
        ctx.fillStyle = star.gold
          ? `rgba(232, 190, 96, ${tw})`
          : `rgba(236, 240, 246, ${tw})`;
        ctx.arc(star.x * w, y, star.r * (0.7 + tw * 0.5), 0, Math.PI * 2);
        ctx.fill();
      });
    };
    const frame = (now) => {
      if (!running) return;
      if (!hidden) draw(now);
      raf = window.requestAnimationFrame(frame);
    };
    const onHide = () => {
      hidden = document.hidden;
      if (!hidden && running && !reduced) draw(performance.now());
    };
    resize();
    window.addEventListener("resize", resize);
    document.addEventListener("visibilitychange", onHide);
    if (reduced) draw(0);
    else raf = window.requestAnimationFrame(frame);
    return {
      stop() {
        running = false;
        if (raf) window.cancelAnimationFrame(raf);
        window.removeEventListener("resize", resize);
        document.removeEventListener("visibilitychange", onHide);
      },
    };
  }

  function initHero() {
    const video = $("#hero-video") || $(".hero-video");
    const muteBtn = $(".mute-btn");
    if (!video) return;

    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    video.muted = true;
    video.playsInline = true;
    video.setAttribute("playsinline", "");
    video.setAttribute("webkit-playsinline", "");

    const play = () => {
      const p = video.play();
      if (p && p.catch) p.catch(() => {});
    };

    const start = () => {
      if (reduced) {
        video.pause();
        video.removeAttribute("autoplay");
        return;
      }
      play();
      document.addEventListener("visibilitychange", () => {
        if (document.hidden) video.pause();
        else play();
      });
    };

    if ($("#intro") && !document.documentElement.classList.contains("intro-done")) {
      video.pause();
      document.addEventListener("wsv-intro-done", start, { once: true });
    } else {
      start();
    }

    if (!muteBtn) return;
    const icon = () => {
      muteBtn.setAttribute("aria-label", video.muted ? "Unmute film" : "Mute film");
      muteBtn.setAttribute("aria-pressed", video.muted ? "true" : "false");
      muteBtn.innerHTML = video.muted ? MUTED_ICON : SOUND_ICON;
    };
    icon();
    muteBtn.addEventListener("click", () => {
      video.muted = !video.muted;
      if (!video.muted) play();
      icon();
    });
  }

  function applyPackage(value) {
    const select = $("#package");
    if (!select || !value) return;
    const mapped = PACKAGE_MAP[value] || value;
    const match = Array.from(select.options).find(
      (o) => o.value === mapped || o.value.toLowerCase() === String(value).toLowerCase()
    );
    if (match) select.value = match.value;
    try {
      sessionStorage.setItem("wsv-package", match ? match.value : mapped);
    } catch (e) {}
  }

  function initPackagePrefill() {
    const params = new URLSearchParams(window.location.search);
    const fromUrl = params.get("package");
    let stored = null;
    try {
      stored = sessionStorage.getItem("wsv-package");
    } catch (e) {}
    if (fromUrl) applyPackage(fromUrl);
    else if (stored) applyPackage(stored);

    $$("[data-package]").forEach((el) => {
      el.addEventListener("click", () => applyPackage(el.getAttribute("data-package")));
    });
  }

  function initForm() {
    const form = $("#contact-form");
    if (!form) return;
    if (new URLSearchParams(window.location.search).get("sent") === "true") {
      form.classList.add("is-hidden");
      $("#form-success")?.classList.add("is-visible");
    }
    form.addEventListener("submit", () => {
      const email = form.querySelector('input[name="email"]');
      const replyto = form.querySelector('input[name="_replyto"]');
      if (email && replyto) replyto.value = email.value.trim();
    });
  }

  function initLightbox() {
    const box = $("#lightbox");
    const frame = $("#lightbox-frame");
    const title = $("#lightbox-title");
    const yt = $("#lightbox-yt");
    const close = $("#lightbox-close");
    if (!box || !frame) return;

    let last = null;
    const open = (id, name) => {
      last = document.activeElement;
      frame.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&modestbranding=1" title="${name}" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>`;
      if (title) title.textContent = name;
      if (yt) {
        yt.href = `https://www.youtube.com/watch?v=${id}`;
        yt.hidden = false;
      }
      box.classList.add("is-open");
      box.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
      close?.focus();
    };
    const shut = () => {
      box.classList.remove("is-open");
      box.setAttribute("aria-hidden", "true");
      frame.innerHTML = "";
      document.body.style.overflow = "";
      last?.focus();
    };

    $$("[data-youtube]").forEach((btn) => {
      btn.addEventListener("click", () => open(btn.dataset.youtube, btn.dataset.title || "Film"));
    });
    close?.addEventListener("click", shut);
    box.addEventListener("click", (e) => {
      if (e.target === box) shut();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && box.classList.contains("is-open")) shut();
    });
  }

  function initHangar() {
    const enter = $("#hangar-enter");
    const hangar = $("#hangar");
    const game = $("#game-frame");
    const status = $("#hangar-status");
    const iframe = $("#sf5");
    if (!enter || !hangar || !game) return;

    const lines = $$("#sys-list li");
    enter.addEventListener("click", () => {
      enter.disabled = true;
      if (status) status.textContent = "Hangar handshake in progress.";
      lines.forEach((li, i) => {
        window.setTimeout(() => li.classList.add("is-on"), 280 * (i + 1));
      });
      window.setTimeout(() => {
        hangar.hidden = true;
        game.classList.add("is-live");
        if (iframe && !iframe.getAttribute("src")) {
          iframe.src = iframe.dataset.src || "https://spiderforce-star.github.io/Spider-Force-5/";
        }
        game.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 280 * (lines.length + 2) + 400);
    });
  }

  function initSticky() {
    const sticky = $(".sticky-contact");
    if (!sticky) return;
    const contact = $("#contact");
    const update = () => {
      const past = window.scrollY > 900;
      let near = false;
      if (contact) {
        const r = contact.getBoundingClientRect();
        near = r.top < window.innerHeight * 0.9 && r.bottom > 0;
      }
      sticky.classList.toggle("is-visible", past && !near);
    };
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  function initYear() {
    $$("[data-year]").forEach((el) => {
      el.textContent = String(new Date().getFullYear());
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initIntro();
    initNav();
    initHero();
    initPackagePrefill();
    initForm();
    initLightbox();
    initHangar();
    initSticky();
    initYear();
  });
})();
