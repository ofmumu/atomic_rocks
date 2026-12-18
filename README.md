# Atomic Rocks: website

The public site for Atomic Audio (iPhone, Mac, Apple TV), by Atomic Rocks. Served by GitHub Pages (Jekyll) at
https://ofmumu.github.io/atomic_rocks/

- `index.html`: what the app does, pictures on each platform, and how to use it.
- `faq.html`: built from the app repo's `Docs/FAQ.md` by `tools/faq.py` (run it again after the FAQ changes:
  `python3 tools/faq.py ../AtomicAudio/Docs/FAQ.md > faq.html`).
- `privacy.html` and `support.html`: the Privacy Policy and Support URLs for App Store Connect.
- `assets/img/`: screenshots from the app's DEBUG screenshot mode (`-screenshotDemo YES`): made-up devices and
  groups, nothing from a real home.
- The contact address is `support_email` in `_config.yml`.
