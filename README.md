# OMNIUS // Character & Combat Test

A browser-based arcade lane-brawler set inside a computer system. This repository is the source of truth for the game, its design, code, assets, and release notes.

## Play the current review build
Open the browser playtest directly in StackBlitz: [Launch Omnius M2 Character & Combat Test](https://stackblitz.com/github/0mNiuS2026/omnius-game/tree/review/browser-playtest?title=Omnius%20M2%20Character%20%26%20Combat%20Test). No repository download or local HTML launch is required. The page is a focused character/combat sandbox, not yet the approved final side-scrolling level. The game code remains versioned in this repository.

## Project principles
- Keep the first playable version in HTML, CSS, and JavaScript so it is easy to run and iterate on.
- Build toward a complete, replayable game with clear controls, enemy variety, stage progression, and a beginning/end.
- Keep game rules and decisions in the design bible; update it when decisions change.
- Use original or properly licensed art, audio, and fonts. Record asset sources in `game/assets/ASSET_CREDITS.md`.
- Make changes in small, testable increments and keep the main branch playable.

## Repository map
- `index.html` — current browser-playable prototype / entry point.
- `game/src/` — future separated JavaScript modules.
- `game/styles/` — game styling.
- `game/assets/` — art, audio, fonts, and asset credits.
- `design/OMNIUS_Master_Design_Bible.md` — canonical game vision and design decisions.
- `docs/architecture-and-roadmap.md` — implementation architecture and milestones.
- `releases/` — version notes and release checklists.

## Controls in the current prototype
- Move: **A/D** or **←/→**
- Change lane: **W/S** or **↑/↓**
- Attack: **J** or **Space**
- Tactical Atomic: **E** (cooldown)
- Morph Finisher: **K** (when available)
- Pause: **P**
- Restart: **R**

## Development workflow
1. Describe the change or bug in an issue or chat.
2. Make a focused change and test it in the browser.
3. Keep the design bible and roadmap in sync when design decisions change.
4. Commit with a message that explains the change.

## Free hosting
GitHub Pages can host the static browser game at no cost for eligible repository/settings. In the repository, open **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/(root)`, then save. The site will use `index.html`.
