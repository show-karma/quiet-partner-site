# Quietsense website

Static site for quietsense.org, served by GitHub Pages from `main`. No build step: edit the HTML and CSS directly.

- `index.html` landing page with the early partner signup form
- `what-it-does.html`, `privacy.html`, `about.html` sub pages
- `styles.css` all styles, `site.js` the signup form (posts to FormSubmit, which emails each signup)
- `img/` product screenshots, taken from the app running on made-up data

Read `STYLE.md` before writing or editing any copy.

## Guides

Guides live at `/guides/`. Sources are Markdown in `content/`:

- `content/drafts/NN-slug.md` is the queue (empty since all 50 were published at once; add new drafts here). The **Publish guides** GitHub Action moves the next 5 (lowest number first) to `content/guides/` every day at 14:00 UTC and rebuilds.
- `content/guides/NN-slug.md` are published. Edit one, then run `python3 scripts/guides.py build` to regenerate `guides/*.html`, `guides/index.html`, the guide entries in `sitemap.xml`, `llms.txt` and `llms-full.txt`.
- `python3 scripts/guides.py lint` flags phrasing that reads as machine-written.
- Needs `pip install markdown`. Pages show no dates on purpose.
