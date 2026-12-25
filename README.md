# Wild Meridian, LLC: parent company site

Static one-page site for wildmeridianusa.com. Plain HTML/CSS, no framework. Hosted on Netlify (project `wild-meridian`).

## Layout
- `site/` – generated output; this is what Netlify publishes (`netlify.toml`, no build command).
- `build/build.py` – generates everything in `site/` (pages, CSS, brand SVGs, fonts).
- `site/bright-and-early/` – the exception: hand-written microsite and privacy policy for the Bright & Early app, not generated. The app links to `/bright-and-early/privacy`, so keep that address working.
- `build/assets/` – source images (TrueNote icon).
- `build/check.py`, `build/dark.py` – Playwright checks: overflow, broken images, links, contrast, light/dark screenshots.

## Edit and deploy
```
cd build && npm install        # fonts (@fontsource), first time only
python3 build.py               # regenerates ../site
git add -A && git commit && git push   # Netlify redeploys from main
```

## Adding an app
Add an entry to `APPS` in `build/build.py`. First Light is in the list with `hidden: True`; remove that flag to show it. Set `url` to link to the app's own site.

Brand: Pine #26382E, Canvas #F0ECE2, Sandstone #A89A80, Red Clay #9D5038. Fonts: Manrope, Newsreader, IBM Plex Mono.
