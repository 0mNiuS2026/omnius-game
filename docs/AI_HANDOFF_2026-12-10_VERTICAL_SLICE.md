# Omnius — Playable Vertical Slice Handoff

**Checkpoint:** 2026-12-10  
**Current approved story/character source:** `docs/OMNIUS_STORY_AND_CHARACTER_CANON.md` on `main`  
**Current gameplay reference:** `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md` on `main`

## Current project state

- PR #5 (Gameplay Reference Blueprint) and PR #6 (project guide and consolidated story/character canon) are merged into `main`.
- `main` remains the protected playable baseline. The old root `index.html` is still the legacy lane-brawler prototype; it has not been replaced by the new game.
- PR #8 contains a separate new playable vertical slice on branch `prototype/2-5d-vertical-slice`.
- PR #8 head at this checkpoint: `7373ef5b566392ff1c08b1d3062a5202d4d4f89f`.
- PR #8 is open and unmerged. Do not merge without the user's explicit approval after review.
- PR #3 (M2 lane-brawler character/jump experiment), PR #4 (sprite comparison board), and PR #7 (browser harness for the legacy M2 prototype) remain open and unmerged. PR #4's board has older visual/personality language that conflicts with the latest canon and should be revised before any approval.

## New playable vertical slice

Location: `playtest/vertical-slice/index.html`

A self-contained Canvas game scene titled **The First Breach**. It is separate from the legacy root prototype and introduces:
- Side-scrolling movement and camera follow.
- Pixel-resolution rendering with nearest-neighbor enlargement.
- Silver armored Omnius, red visor, blue core, crimson cape.
- Layered luminous transit-array environment with parallax.
- Raised jump platforms.
- Running, jumping, landing, light and heavy attacks.
- Two defense units with health, stun, knockback and damage reactions.
- Health HUD, objective text, signal-gate endpoint, keyboard and touch controls.

This is an early procedural Canvas prototype, not final hand-authored sprite art. It is a first proof of the new playable direction, not a completed production level. Current visual review notes: increase Omnius's on-screen scale and visual detail, add weight/readability to animation, deepen environmental composition, and make platforming/level architecture more convincing.

## Browser review and hosting

- The user successfully opened and played the new vertical slice in Chrome using the StackBlitz **fallback project link**. StackBlitz's preview-only link displayed a WebContainer browser compatibility error. Chrome itself was not the issue.
- The PR #8 Playwright smoke test passed in GitHub Actions at the pull-request event checkpoint.
- A GitHub Pages deployment workflow is included at `.github/workflows/publish-playtest.yml` in PR #8. It publishes only `playtest/vertical-slice` as a static site after the PR is merged and Pages is configured to use GitHub Actions.
- Intended hosted URL after successful deployment: `https://0mnius2026.github.io/omnius-game/`. This URL is not yet a verified live deployment.
- Repository Pages setting may require one-time user setup: Settings → Pages → Build and deployment → Source → GitHub Actions.

## Safe workflow

1. Keep `main` playable and unchanged by unreviewed experiments.
2. Continue development on focused feature branches and PRs.
3. Do not merge PR #8 until the user has reviewed the build and explicitly approves.
4. Do not overwrite/delete Dropbox material without explicit approval.
5. Record meaningful checkpoints in `docs/SESSION_LOG.md`.
6. Distinguish created, saved, read-back verified, automated-tested, and manually gameplay-tested states.

## Latest visual refinement checkpoint — 2026-12-10

The current PR #8 head is `eac32b78953042e700364bc9b0f5d38f96cf1bc0`. Omnius is drawn larger with extra armor highlights and blue conduits, a more dynamic cape, and an expanded luminous transit environment with monumental arches, stronger parallax depth, animated scan light, floor channels, and foreground pylons. The change is committed to the PR branch only. No fresh successful automated run or manual playtest has yet been verified for this latest commit; the next step is to review it in the browser before continuing visual refinement.

## Current next work

After the user confirms the new scene direction, improve the new vertical slice rather than reviving the legacy lane-brawler:
1. Increase Omnius's on-screen size and create more convincing armor/cape silhouette.
2. Improve locomotion, jump, landing, attack anticipation and impact animation.
3. Add stronger environment depth and a more intentional playable platform layout.
4. Replace procedural character shapes with a small coherent sprite-sheet workflow when the proportions and animation direction are approved.
5. Preserve the serious, cinematic tone and established story canon.



## Widescreen traversal checkpoint — 2026-12-10

PR #8 latest head: `20bf02b3c4ae79501619e42c1f7aa5a512f521cf`.

The playable transit array has been expanded from 2,420 to 3,200 world units. The camera now centers Omnius, two additional platforms extend traversal, and the encounter roster now has five defense units distributed along the route. The presentation container can grow to 1,600 CSS pixels while the game remains a 16:9 canvas. This is the primary widescreen target; adaptive 16:10 and 21:9/32:9 layouts have not been implemented or verified.

The broader moveset (combos, uppercut, roundhouse, aerial attacks, grabs/throws, defense, energy and system abilities) is design scope only, not implemented. The current character is still procedural Canvas artwork. Latest automated checks were queued, and this commit has not been manually playtested. PR #8 remains open/unmerged; keep `main` playable and unchanged until explicit user approval.


## Rebuilt widescreen environment checkpoint — 2026-12-10

PR #8 latest head: `a306fb1dee9fad66a38e6b8b829e3bce55606aed`.

This is a structural rebuild, not merely a wider webpage. The internal game canvas is now 1280×720 with a 640×360 pixel buffer, preserving 16:9 and showing 1,280 world units across the camera. The route spans 4,300 units with seven defense units and eight raised platforms at varied elevations. Environment composition now includes monumental transit arches, elevated cross-spans, layered skyline towers, service gantries, foreground pylons and deeper structural layers. Player/enemy presentation and movement values were adjusted for the new viewport.

Manual gameplay testing is still required. Current Omnius art remains procedural Canvas drawing; the production sprite atlas and expanded move set are not yet implemented. PR #8 remains open/unmerged. Keep `main` and the legacy root prototype unchanged until explicit user approval.

Latest PR #8 head after sprite-ground alignment: `1bbd27256a8004b8f3440b9c7db5c75c33f22f2b`. No merge; manual gameplay test still required.


## Traversal and material district refinement — 2026-12-10

PR #8 latest head: `b401348e93fdb7ec5b852694f8621ed4580f299f`.

Added a second mid-air jump that refreshes on landing, fourteen raised platforms at varied elevations, and staggered upper/lower route opportunities. The walking deck now uses segmented structural plates, seams, inset lights, rails, bolts and under-deck trusses. Four distinct districts introduce cold blue transit, oxidized teal, amber service works and violet data-vault material/light palettes; raised platforms inherit their district's colors. Flight/hover is reserved as a future mobility upgrade; the current prototype uses double jump.

Manual testing is still required to tune the double jump and verify route/platform reachability. The character remains procedural Canvas artwork; production sprite atlas and expanded combat moves are not implemented. PR #8 remains open/unmerged; keep `main` unchanged until explicit user approval.


## Movement and articulated combat pass — 2026-12-10

PR #8 latest head: `4f9671a605699fda861f5f300c8232e2a9ba87a7`.

Horizontal top speed reduced from 340 to 215 world units/second, with lower acceleration and attack impulse; defense-unit pursuit is slower. Procedural Omnius drawing was rebuilt around curved, jointed arm and leg segments, visible elbow/knee pivots, torso and hip lean/rotation across wind-up, strike and recovery, counter-swinging far arm, alternating gait and trailing cape motion. Full pose mirrors with facing direction. This is still procedural Canvas work rather than production sprite art. Manual play/visual testing is required before considering the pass successful. PR #8 remains open/unmerged; keep `main` unchanged until explicit user approval.
