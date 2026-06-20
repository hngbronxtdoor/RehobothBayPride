# AGENTS.md

## Cursor Cloud specific instructions

This repository is a **static website** (the `rehoboth-bay-pride/` folder) — plain
HTML/CSS/JS with **no build step, no package manager, and no dependencies**. There is
nothing to compile, lint, or bundle.

### Running the site (dev server)

Serve the `rehoboth-bay-pride/` directory with any static file server. Python is
pre-installed and is the simplest option:

```bash
cd rehoboth-bay-pride
python3 -m http.server 8080
```

Then open `http://localhost:8080/`. The entry point is `index.html`; `script.js`
provides all interactivity (mobile nav, gallery lightbox, merch add-to-cart,
newsletter alert, Apple Wallet pass download, confetti).

### Non-obvious notes

- **Serve from inside `rehoboth-bay-pride/`**, not the repo root. All asset paths
  (`styles.css`, `script.js`, `/images/...`, `/passes/...`) are relative to that folder.
- **No tests, lint, or build commands exist** — there is no test/lint/build tooling in
  this repo. Verification is manual via the browser.
- **`.pkpass` MIME type:** `python3 -m http.server` serves `passes/*.pkpass` as
  `application/octet-stream`. The correct `application/vnd.apple.pkpass` type is only
  applied in production by Netlify via the `_headers` file. This does not affect local
  development.
- **`passes/*.sh` and `passes/create-pkpass.py`** are one-off Apple Wallet pass build
  tools (require macOS/`openssl` + Apple Developer certs). They are **not** part of the
  website dev loop and should not be run for normal development.
- **Pre-existing content quirks** (not environment problems, do not "fix" as part of
  setup): some merchandise images (`images/neptune-tee.jpg`, `images/rico-tote.jpg`) are
  tiny placeholder files that may not render, and `images/event-poster.jpg` is ~9 MB.
- The Apple Wallet "Add to Wallet" button only triggers a download on iOS user agents;
  on desktop it shows an informational modal by design.
