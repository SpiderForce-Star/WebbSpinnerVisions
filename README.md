# Webb Spinner Visions

Studio site for [webbspinnervisions.net](https://webbspinnervisions.net) — GitHub Pages from `main`, `CNAME` preserved.

Option A look: void black, chrome type, a single red filament, the spider web as structure. Static HTML, CSS, and JS. The homepage is advertising, with a full-screen studio-film intro on the first view of a session. Website samples live on `work.html`, including Roux's Creole Cafe in Gallatin. Promotional videos live on `video.html`. Logo and animation live on `logo.html`, including a practice concept logo reveal for ACI Building Systems (shared with ACI, not a client project), a Bottom View Farm logo reveal, and the Roux's Creole Cafe entrance film. The Bottom View Farm promo and the Roux's entrance film are also on `video.html`. Hosting setup lives on `hosting.html`. AI consulting for company operations is `ai.html`. `services.html` and `marketing.html` redirect home. On a phone in portrait the intro keeps the full film frame and fills the space around it with a retro nebula and starfield. A few web strands stay as a faint accent. Portrait does not play a second video. The Roux's film uses its portrait cut on a portrait phone and its landscape cut on a wide screen, and it does not autoplay.

The intro uses `videos/wsv-globe-hero.mp4`, the red spider with the gold globe. The framed film on the homepage uses `videos/wsv-world-video.mp4` (the walk into the entrance film) with a cinematic trailer score: a varied horn theme that turns when the woman is fully in frame, louder drums, and a continuous tutti climax. Both are fast-start H.264. The hero stays muted until the intro has finished.

```
python scripts/build_site.py
```

Regenerates every page from `scripts/build_site.py`. Edit the generator, then rebuild. Do not invent prices, clients, metrics, or quotes.
