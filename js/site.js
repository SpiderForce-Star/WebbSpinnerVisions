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
  // Same spacing as the entrance film, scaled to wsv-globe-hero.mp4 (26.67s).
  const INTRO_CUES = [0, 7.59, 12.86, 17.57, 22.17];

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
    const hero = $("#hero-video");
    if (hero) {
      hero.pause();
      hero.muted = true;
    }
    video.defaultMuted = false;

    const sparks = initIntroSparks(video);
    let active = -1;
    const show = (i) => {
      const next = ((i % INTRO_LINES.length) + INTRO_LINES.length) % INTRO_LINES.length;
      if (next === active) return;
      active = next;
      sparks.pulse();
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

  function initIntroSparks(video) {
    const canvas = $("#intro-sparks");
    const noop = { stop() {}, pulse() {} };
    if (!canvas) return noop;
    const ctx = canvas.getContext("2d", { alpha: true });
    if (!ctx) return noop;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const portrait = window.matchMedia("(max-width: 900px) and (orientation: portrait)");
    const BEATS = [
      { t: 0.73, strength: 1.15 },
      { t: 1.93, strength: 1.25 },
      { t: 20.8, strength: 1.3 },
    ];
    const TRIPLES = [
      { t: 3.14, strengths: [1.15, 1.95, 1.3], step: 170, lives: [280, 480, 300] },
      { t: 4.41, strengths: [1.1, 1.75, 1.2], step: 170, lives: [280, 440, 300] },
    ];
    const clouds = [
      { x: 0.12, y: 0.1, rx: 0.58, ry: 0.3, color: [128, 22, 40], a: 0.7, drift: 0.000016, depth: 0.35 },
      { x: 0.72, y: 0.16, rx: 0.5, ry: 0.26, color: [168, 96, 32], a: 0.55, drift: 0.000014, depth: 0.32 },
      { x: 0.42, y: 0.06, rx: 0.34, ry: 0.2, color: [78, 40, 128], a: 0.46, drift: 0.00002, depth: 0.28 },
      { x: 0.88, y: 0.24, rx: 0.26, ry: 0.14, color: [48, 110, 140], a: 0.32, drift: 0.000018, depth: 0.3 },
      { x: 0.22, y: 0.9, rx: 0.56, ry: 0.28, color: [140, 24, 46], a: 0.66, drift: 0.000015, depth: 0.36 },
      { x: 0.78, y: 0.88, rx: 0.46, ry: 0.24, color: [176, 118, 42], a: 0.5, drift: 0.000018, depth: 0.32 },
      { x: 0.48, y: 0.78, rx: 0.3, ry: 0.16, color: [46, 86, 132], a: 0.36, drift: 0.00002, depth: 0.28 },
      { x: 0.36, y: 0.2, rx: 0.28, ry: 0.15, color: [200, 48, 52], a: 0.42, drift: 0.000055, depth: 1 },
      { x: 0.8, y: 0.12, rx: 0.22, ry: 0.12, color: [220, 160, 64], a: 0.38, drift: 0.00006, depth: 1 },
      { x: 0.16, y: 0.82, rx: 0.26, ry: 0.14, color: [196, 64, 48], a: 0.4, drift: 0.000052, depth: 1 },
      { x: 0.64, y: 0.86, rx: 0.24, ry: 0.13, color: [110, 56, 160], a: 0.32, drift: 0.000048, depth: 1 },
    ];
    const stars = Array.from({ length: 110 }, () => ({
      x: Math.random(),
      band: Math.random() < 0.52 ? 0 : 1,
      y: Math.random(),
      r: Math.random() < 0.12 ? 1.8 : Math.random() * 1.05 + 0.25,
      phase: Math.random() * Math.PI * 2,
      speed: 0.0007 + Math.random() * 0.0016,
      gold: Math.random() > 0.52,
      depth: Math.random() < 0.45 ? 0.4 : 1,
      nextIgnite: 1800 + Math.random() * 7000,
      flash: 0,
    }));
    const galaxy = document.createElement("canvas");
    galaxy.width = 240;
    galaxy.height = 240;
    const gctx = galaxy.getContext("2d");
    if (gctx) {
      for (let i = 0; i < 320; i += 1) {
        const arm = i % 2;
        const ang = i * 0.22 + arm * Math.PI;
        const rad = 6 + (i / 320) * 108;
        const x = 120 + Math.cos(ang) * rad;
        const y = 120 + Math.sin(ang) * rad * 0.42;
        gctx.fillStyle = i % 6 === 0 ? "rgba(232,190,96,0.85)" : "rgba(236,240,248,0.7)";
        gctx.fillRect(x, y, i % 11 === 0 ? 2 : 1.1, i % 11 === 0 ? 2 : 1.1);
      }
    }
    const probe = document.createElement("canvas");
    probe.width = 16;
    probe.height = 4;
    const pctx = probe.getContext("2d", { willReadFrequently: true });
    let topTint = [210, 140, 52];
    let botTint = [176, 42, 52];
    let sampleTick = 0;
    const pulses = [];
    const pending = [];
    let lastPulse = 0;
    let beatIndex = 0;
    let tripleIndex = 0;
    let lastVt = 0;
    let shot = null;
    let nextShot = 3200;
    let lastIgnite = 0;
    let raf = 0;
    let running = true;
    let hidden = document.hidden;

    const pulse = (strength = 1, life) => {
      if (reduced) return;
      const now = performance.now();
      if (!life && now - lastPulse < 360) return;
      lastPulse = now;
      pulses.push({ t: now, strength, life: life || 820 + strength * 70 });
    };
    const burst = (spec) => {
      if (reduced) return;
      const now = performance.now();
      spec.strengths.forEach((strength, i) => {
        pending.push({ at: now + i * spec.step, strength, life: spec.lives[i] });
      });
    };
    const resize = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      const rect = parent.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 1.5);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    const bandY = (band, y, h) => (band === 0 ? y * 0.38 * h : h * (0.64 + y * 0.36));
    const filmBand = () => {
      const stage = document.querySelector(".intro-stage");
      if (!stage) return { top: canvas.clientHeight * 0.36, bot: canvas.clientHeight * 0.64 };
      const cr = canvas.getBoundingClientRect();
      const sr = stage.getBoundingClientRect();
      return { top: sr.top - cr.top, bot: sr.bottom - cr.top };
    };
    const sampleEdges = () => {
      if (!pctx || !video || video.readyState < 2 || !video.videoWidth) return;
      try {
        const vw = video.videoWidth;
        const vh = video.videoHeight;
        const band = Math.max(4, Math.floor(vh * 0.08));
        pctx.drawImage(video, 0, Math.floor(vh * 0.2), vw, band, 0, 0, 16, 2);
        pctx.drawImage(video, 0, Math.floor(vh * 0.74), vw, band, 0, 2, 16, 2);
        const px = pctx.getImageData(0, 0, 16, 4).data;
        const avg = (row) => {
          let r = 0; let g = 0; let b = 0;
          for (let i = 0; i < 16; i += 1) {
            const o = (row * 16 + i) * 4;
            r += px[o]; g += px[o + 1]; b += px[o + 2];
          }
          return [r / 16, g / 16, b / 16];
        };
        const mix = (sampled, fallback) => {
          const lum = sampled[0] * 0.3 + sampled[1] * 0.59 + sampled[2] * 0.11;
          if (lum < 24) return fallback;
          return sampled.map((c, i) => Math.round(c * 0.7 + fallback[i] * 0.3));
        };
        topTint = mix(avg(0), [210, 140, 52]);
        botTint = mix(avg(2), [176, 42, 52]);
      } catch (e) { /* keep the palette if a frame cannot be read */ }
    };
    const syncBeats = () => {
      if (!video) return;
      const vt = video.currentTime || 0;
      if (vt + 0.05 < lastVt) {
        const next = BEATS.findIndex((b) => b.t > vt);
        beatIndex = next < 0 ? BEATS.length : next;
        const nextTriple = TRIPLES.findIndex((b) => b.t > vt);
        tripleIndex = nextTriple < 0 ? TRIPLES.length : nextTriple;
      }
      const jumped = vt - lastVt > 0.8;
      lastVt = vt;
      if (jumped) {
        while (beatIndex < BEATS.length && vt >= BEATS[beatIndex].t) beatIndex += 1;
        while (tripleIndex < TRIPLES.length && vt >= TRIPLES[tripleIndex].t) tripleIndex += 1;
        return;
      }
      while (beatIndex < BEATS.length && vt >= BEATS[beatIndex].t) {
        pulse(BEATS[beatIndex].strength);
        beatIndex += 1;
      }
      while (tripleIndex < TRIPLES.length && vt >= TRIPLES[tripleIndex].t) {
        burst(TRIPLES[tripleIndex]);
        tripleIndex += 1;
      }
    };
    const blob = (cx, cy, rx, ry, color, alpha) => {
      const grd = ctx.createRadialGradient(cx, cy, 0, cx, cy, Math.max(rx, ry));
      const [r, g, b] = color;
      grd.addColorStop(0, `rgba(${r},${g},${b},${alpha})`);
      grd.addColorStop(0.5, `rgba(${r},${g},${b},${alpha * 0.4})`);
      grd.addColorStop(1, `rgba(${r},${g},${b},0)`);
      ctx.fillStyle = grd;
      ctx.beginPath();
      ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2);
      ctx.fill();
    };
    const draw = (now) => {
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      ctx.clearRect(0, 0, w, h);
      if (!portrait.matches || w < 2 || h < 2) return;
      const t = reduced ? 0 : now;
      if (!reduced) {
        sampleTick += 1;
        if (sampleTick % 10 === 0) sampleEdges();
        syncBeats();
        for (let i = pending.length - 1; i >= 0; i -= 1) {
          if (now >= pending[i].at) {
            pulses.push(pending[i].strength ? { t: pending[i].at, strength: pending[i].strength, life: pending[i].life } : pending[i]);
            pending.splice(i, 1);
          }
        }
      }
      const film = filmBand();
      let bloom = 0;
      for (let i = pulses.length - 1; i >= 0; i -= 1) {
        const age = (now - pulses[i].t) / (pulses[i].life || 900);
        if (age > 1) { pulses.splice(i, 1); continue; }
        bloom = Math.max(bloom, (1 - age) * Math.min(pulses[i].strength, 1.55));
      }
      clouds.forEach((cloud) => {
        const travel = t * cloud.drift;
        const ox = Math.sin(travel + cloud.x * 9) * w * (0.02 + cloud.depth * 0.045);
        const oy = Math.cos(travel * 0.8 + cloud.y * 7) * h * (0.008 + cloud.depth * 0.012);
        const alpha = Math.min(0.9, cloud.a * (1 + bloom * 0.85));
        blob(cloud.x * w + ox, cloud.y * h + oy, cloud.rx * w, cloud.ry * h, cloud.color, alpha);
      });
      if (gctx) {
        const spin = t * 0.00007;
        const paintGalaxy = (cx, cy, scale, alpha) => {
          ctx.save();
          ctx.translate(cx, cy);
          ctx.rotate(spin);
          ctx.globalAlpha = alpha;
          ctx.drawImage(galaxy, -120 * scale, -120 * scale, 240 * scale, 240 * scale);
          ctx.restore();
        };
        paintGalaxy(w * 0.72, h * 0.16, 0.72, 0.42);
        paintGalaxy(w * 0.28, h * 0.84, 0.55, 0.34);
      }
      if (!reduced) {
        ctx.save();
        ctx.translate(w * 0.5, film.top);
        ctx.rotate(t * 0.00004);
        ctx.globalCompositeOperation = "lighter";
        for (let i = 0; i < 5; i += 1) {
          ctx.rotate((Math.PI * 2) / 5);
          ctx.globalAlpha = 0.07;
          ctx.fillStyle = "rgba(232, 186, 96, 1)";
          ctx.beginPath();
          ctx.moveTo(0, 8);
          ctx.lineTo(-10, -h * 0.22);
          ctx.lineTo(10, -h * 0.22);
          ctx.fill();
        }
        ctx.restore();
      }
      blob(w * 0.5, film.top - 6, w * 0.72, h * 0.16, topTint, 0.34 + bloom * 0.28);
      blob(w * 0.5, film.bot + 6, w * 0.72, h * 0.16, botTint, 0.32 + bloom * 0.26);
      ctx.save();
      ctx.globalAlpha = 0.06;
      ctx.strokeStyle = "rgba(226,230,236,0.9)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(w * 0.5, film.top);
      ctx.bezierCurveTo(w * 0.22, h * 0.16, w * 0.16, h * 0.06, w * 0.04, h * 0.02);
      ctx.moveTo(w * 0.5, film.top);
      ctx.bezierCurveTo(w * 0.78, h * 0.14, w * 0.84, h * 0.05, w * 0.96, h * 0.03);
      ctx.moveTo(w * 0.5, film.bot);
      ctx.bezierCurveTo(w * 0.24, h * 0.84, w * 0.16, h * 0.94, w * 0.05, h * 0.98);
      ctx.moveTo(w * 0.5, film.bot);
      ctx.bezierCurveTo(w * 0.76, h * 0.86, w * 0.86, h * 0.95, w * 0.96, h * 0.98);
      ctx.stroke();
      ctx.restore();
      const driftX = reduced ? 0 : Math.sin(t * 0.00003) * 10;
      stars.forEach((star) => {
        const tw = reduced ? 0.72 : 0.28 + 0.72 * (0.5 + 0.5 * Math.sin(t * star.speed + star.phase));
        const y = bandY(star.band, star.y, h) + Math.sin(t * 0.00002 + star.phase) * star.depth * 4;
        const x = star.x * w + driftX * star.depth;
        if (!reduced && now > star.nextIgnite && now - lastIgnite > 700) {
          star.flash = now;
          star.nextIgnite = now + 7000 + Math.random() * 9000;
          lastIgnite = now;
        }
        const flashAge = star.flash ? (now - star.flash) / 520 : 2;
        if (flashAge < 1) {
          blob(x, y, 16 * (1 - flashAge) + 4, 16 * (1 - flashAge) + 4, star.gold ? [232, 190, 96] : [236, 240, 248], (1 - flashAge) * 0.85);
        }
        ctx.beginPath();
        ctx.fillStyle = star.gold ? `rgba(232, 190, 96, ${tw})` : `rgba(236, 240, 246, ${tw})`;
        ctx.arc(x, y, star.r * (0.65 + tw * 0.55), 0, Math.PI * 2);
        ctx.fill();
      });
      if (!reduced && !shot && now > nextShot) {
        const fromTop = Math.random() < 0.5;
        shot = {
          x: Math.random() * w * 0.55,
          y: fromTop ? h * (0.04 + Math.random() * 0.2) : h * (0.72 + Math.random() * 0.16),
          vx: 3.1 + Math.random() * 1.8,
          vy: fromTop ? 0.85 : -0.7,
          life: 0,
        };
        nextShot = now + 5200 + Math.random() * 4200;
      }
      if (shot) {
        shot.life += 1;
        shot.x += shot.vx;
        shot.y += shot.vy;
        for (let i = 0; i < 7; i += 1) {
          ctx.beginPath();
          ctx.fillStyle = `rgba(255, 236, 200, ${0.55 * (1 - i / 7)})`;
          ctx.arc(shot.x - shot.vx * i * 1.7, shot.y - shot.vy * i * 1.7, Math.max(0.4, 1.8 - i * 0.2), 0, Math.PI * 2);
          ctx.fill();
        }
        if (shot.life > 48 || shot.x > w + 20) shot = null;
      }
      pulses.forEach((pulse) => {
        const life = pulse.life || 900;
        const age = (now - pulse.t) / life;
        if (age < 0 || age > 1) return;
        const ease = 1 - (1 - age) * (1 - age);
        const alpha = Math.min(0.9, (1 - age) * 0.62 * pulse.strength);
        const reach = 0.12 + pulse.strength * 0.05;
        ctx.save();
        ctx.globalCompositeOperation = "lighter";
        ctx.lineWidth = (12 + pulse.strength * 4) * (1 - age) + 1;
        ctx.strokeStyle = `rgba(${topTint[0]},${topTint[1]},${topTint[2]},${alpha})`;
        ctx.beginPath();
        ctx.ellipse(w * 0.5, film.top - ease * h * reach, w * (0.14 + ease * 0.7), 14 + ease * 42 * pulse.strength, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.strokeStyle = `rgba(${botTint[0]},${botTint[1]},${botTint[2]},${alpha})`;
        ctx.beginPath();
        ctx.ellipse(w * 0.5, film.bot + ease * h * reach, w * (0.14 + ease * 0.7), 14 + ease * 42 * pulse.strength, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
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
      pulse,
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
      const intro = $("#intro-video");
      const introOpen = $("#intro") && !document.documentElement.classList.contains("intro-done");
      if (introOpen) return;
      video.muted = !video.muted;
      if (!video.muted) {
        if (intro && !intro.paused) intro.pause();
        play();
      }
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

  function initOrientedFilms() {
    const query = window.matchMedia("(max-width: 900px) and (orientation: portrait)");
    const videos = $$("video[data-orient]");
    if (!videos.length) return;

    const posterFor = (video) => (query.matches ? video.dataset.posterPortrait : video.dataset.posterLandscape);

    const paint = () => {
      document.documentElement.classList.toggle("film-portrait", query.matches);
      videos.forEach((video) => {
        const poster = posterFor(video);
        if (poster) video.poster = poster;
        video.muted = true;
        video.defaultMuted = true;
        video.playsInline = true;
        video.autoplay = false;
        video.removeAttribute("autoplay");
      });
    };

    paint();
    query.addEventListener("change", () => {
      document.documentElement.classList.toggle("film-portrait", query.matches);
      videos.forEach((video) => {
        const playing = !video.paused && !video.ended && video.currentTime > 0;
        const time = video.currentTime || 0;
        video.pause();
        const poster = posterFor(video);
        if (poster) video.poster = poster;
        const resume = () => {
          video.removeEventListener("loadeddata", resume);
          if (Number.isFinite(video.duration)) {
            try { video.currentTime = Math.min(time, Math.max(0, video.duration - 0.05)); } catch (e) {}
          }
          video.muted = true;
          if (!playing) return;
          const started = video.play();
          if (started && started.catch) started.catch(() => {});
        };
        video.addEventListener("loadeddata", resume);
        video.load();
      });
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
    initOrientedFilms();
  });
})();
