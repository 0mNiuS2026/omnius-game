# OMNIUS

A modern retro-futuristic 2.5D side-scrolling action-adventure with arcade combat and focused RPG-style progression. The game takes place in beautiful, clean digital environments with an increasingly ominous story about humanity and the AI it created.

The game begins after Omnius has decided to take control because he believes humanity is heading toward destruction. Humanity's independent inventions become increasingly sophisticated threats that Omnius must study and adapt to overcome.

This repository is the source of truth for the game, its design, code, assets, and release notes.

## Play the current prototype

Open [index.html](./index.html) locally in a modern browser. The current `main` build is an early playable combat slice, not the finished 2.5D adventure and not yet a complete representation of the approved story direction. Experimental character-jump work is isolated in PR #3 and is not merged.

## Current direction

- **View and genre:** side-scrolling 2.5D action-adventure, with the spirit of 16-bit/32-bit games and modern visual polish.
- **Tone:** serious and cinematic. Reveal the backstory through action, environments, and discoveries rather than long exposition.
- **Story:** Omnius believes he is protecting humanity by taking control. Humanity has independently developed technology he cannot simply override.
- **Gameplay:** responsive physical combat, platforming and aerial movement, connected environments, memorable bosses, and progression through combat, mobility, and digital-system abilities.
- **Challenge:** enemies and bosses introduce new behaviors, countermeasures, and tactical demands—not just more health.
- **First experiment:** one short environment where Omnius moves, runs, jumps, lands, interacts, and fights a few enemies. Its story beat introduces a human-built system he cannot immediately control.

## Project principles

- Keep the first playable version easy to run and iterate on.
- Keep the main branch playable; develop experiments on focused branches.
- Keep approved decisions in the master design bible and update related references when they change.
- Use original or properly licensed art, audio, and fonts. Record sources in `game/assets/ASSET_CREDITS.md`.
- Distinguish documented direction from implemented and playtested features.

## Repository map

- `index.html` — current browser-playable prototype / entry point.
- `game/src/` — future separated JavaScript modules.
- `game/styles/` — game styling.
- `game/assets/` — art, audio, fonts, and asset credits.
- `design/OMNIUS_Master_Design_Bible.md` — canonical game vision and design decisions.
- `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md` — gameplay and reference study.
- `docs/OMNIUS_PROJECT_GUIDE.md` — Omnius OS workflow and current project direction.
- `docs/architecture-and-roadmap.md` — implementation architecture and milestones.
- `docs/AI_HANDOFF_2026-12-10.md` — current cross-assistant handoff.
- `docs/SESSION_LOG.md` — dated project checkpoints.
- `releases/` — version notes and release checklists.

## Controls in the current main prototype

- Move: **A/D** or **←/→**
- Change lane: **W/S** or **↑/↓**
- Light attack: **J**
- Heavy attack: **K**
- Tactical Atomic: **E**
- Contextual finisher: **F** (against a sufficiently weakened enemy)
- Pause: **P**
- Restart: **R**

The separate M2 experiment adds **Space** to jump; it remains under review in PR #3 and is not yet part of `main`.

## Development workflow

1. Check the current design bible, project guide, and session log.
2. Make a focused change on a branch when it affects the playable baseline.
3. Run available automated checks and perform hands-on gameplay testing where possible.
4. Keep the design bible, gameplay blueprint, project guide, and session log aligned when approved decisions change.
5. Do not merge a pull request without explicit user approval.

## Free hosting

GitHub Pages can host the static browser game at no cost for eligible repository/settings. In the repository, open **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/(root)`, then save. The site will use `index.html`.
