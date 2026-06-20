# Design assets — Rehoboth Bay Pride 2026

This folder regenerates the event's marketing images so they stay consistent and are easy to update next year.

## How it works
`build_assets.py` composites pixel-accurate text over the AI-illustrated source scenes in `scenes/`
and writes the final files the website + social posts use, into `../images/`:

- `event-poster.jpg` — the portrait event poster (1600×2400)
- `og-image.jpg` — link-preview / Open Graph card (1200×630)
- `social-announcement.jpg` — square Instagram/Facebook graphic (1080×1080)

All event copy (year, **anniversary number**, date, location, tagline) lives in the `CONFIG`
dict at the top of `build_assets.py`. Change it there and re-run:

```bash
cd rehoboth-bay-pride/design
pip install pillow qrcode
python3 build_assets.py
```

> **Anniversary note:** `CONFIG["annual"]` is set to `"8th"` per the 2026 request. Last year's (2025)
> poster was also branded "8th Annual" — if 2025 was truly the 8th, change this to `"9th"` and re-run.

The merch product images (`../images/neptune-tee.jpg`, `../images/rico-tote.jpg`) and the
gallery vignettes were generated from the same illustrated scenes.

## Fonts
Bundled in `fonts/` and used by the build script (all SIL Open Font License 1.1):
- **Titan One** — display title
- **Anton** — condensed headlines / dates
- **Baloo 2** — body / details

Source illustrations in `scenes/` were AI-generated in the event's established retro tiki cartoon style.
Replace `scenes/poster-scene.png` / `scenes/cover-scene.png` with new art any year and re-run to refresh everything.
