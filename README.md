# Blitz Squad
Arcade hero-battler / zombie-runner web game (original art, music and story). Hosted on GitHub Pages and shipped to Google Play as a Trusted Web Activity (PWA).

- `index.html` – the public / Google Play build (no admin panel, no real-money offers, PWA).
- `player_latest.html` – the Claude-artifact player edition it is built from; `tools/make_editions.py` rebuilds `index.html` (and `base.html`).
- `art/` – game art · `icons/` – app icons · `manifest.webmanifest`, `sw.js` – PWA · `privacy.html` – privacy policy.
- `.well-known/assetlinks.json` – add the file from PWABuilder so the Android app opens full-screen.
