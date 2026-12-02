# Profile README maintenance

This repository is the profile repository for [@walou444](https://github.com/walou444).

## Before updating

- Keep the public identity as **Kloups / Kloups Studio**.
- Keep the public location at country level: **France**. Do not add a city.
- Verify every external URL before adding it; do not infer project URLs.
- Keep image `alt` text meaningful and prefer relative paths for repository assets.
- Check the README in both GitHub light and dark themes.
- Treat third-party analytics and icon images as optional enhancements. The linked profile and project descriptions must remain useful if a service is unavailable.

The banner is a standalone SVG at [`assets/banner.svg`](assets/banner.svg), so it can be edited without introducing a JavaScript build step.

## Visual system

- Keep the near-black, cream and electric-blue (`#3155E7`) palette from the Kloups Studio cards; each project card may add its own accent.
- Keep section headings concise and pair them with a single meaningful emoji; do not restore the slash-prefixed heading style.
- Project cards in the README are `assets/card-*.png` at 2172 × 724 (3:1), shown two per row.
- Link each card through Markdown in `README.md`, with descriptive alt text and the verified destination URL.
- SVG animations must remain decorative, lightweight and readable when motion is reduced or unavailable. Do not add embedded JavaScript, external font dependencies or CSS files.

## Generated assets

Everything the README shows (except the Kloups Studio banner) lives in `assets/` and is built by scripts in `tools/`, with no third-party image service:

- `python tools/build_assets.py` rebuilds `hero.svg`, the `btn-*.svg` buttons and `stack.svg`. Shared colours and helpers are in `tools/da.py`.
- `tools/card-droidsuit.html` is the source of `card-droidsuit.png`; the render command is at the top of the file.
- `tools/activity.py` builds `activity.svg` from the real GitHub contribution calendar. The `Refresh activity panel` workflow runs it every day and commits only when the panel changes. If the API call fails, the previous panel is kept: never edit its numbers by hand.

The SVGs embed a subset of Plus Jakarta Sans (`tools/fonts/`, SIL Open Font License) so they render the same for every visitor. Technology icons in `tools/icons/` come from skillicons (MIT).

Before publishing visual changes, validate SVGs as XML, check that every `assets/` reference exists, and inspect the README in both GitHub light and dark themes.
