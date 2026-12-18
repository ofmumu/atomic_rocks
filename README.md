# Atomic Rocks: website

The public site of Atomic Rocks. Served by GitHub Pages (Jekyll) at https://ofmumu.github.io/atomic_rocks/

- `index.html`: the Atomic Rocks home page, one card per app (`_layouts/default.html`).
- `groups/`: Atomic Groups (iPhone, Mac, Apple TV), with its own layout (`_layouts/groups.html`):
  - `index.html`: what the app does, pictures on each platform, and how to use it.
  - `faq.html`: built from the app repo's `Docs/FAQ.md` by `tools/faq.py`. After the FAQ changes, run
    `python3 tools/faq.py ../AtomicAudio/Docs/FAQ.md > groups/faq.html`.
  - `privacy.html` and `support.html`: the Privacy Policy and Support URLs for App Store Connect.
  - `assets/img/`: screenshots from the app's DEBUG screenshot mode (`-screenshotDemo YES`): made-up devices and
    groups, nothing from a real home.
- `assets/style.css` is shared. A new app gets its own folder and layout, like `groups/`.
- The contact address is `support_email` in `_config.yml`. Weep Hole has its own site (ofmumu/weephole).
