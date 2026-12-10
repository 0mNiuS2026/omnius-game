# Omnius — The First Breach

A standalone playable side-scrolling vertical slice exploring the new 2.5D direction. It is intentionally separate from the legacy prototype in the repository root. The primary playtest canvas is a true 1280×720 widescreen 16:9 viewport, with a responsive presentation container up to 1,600 CSS pixels wide. The camera reveals 1,280 world units across the scene rather than enlarging the old 960-unit view.

## Play
Open the StackBlitz browser project from the PR review link. The root Vite script serves this folder as the app root, so the preview opens the game at `index.html`.

## Controls
- Move: A/D or Left/Right arrows
- Jump / double jump: Space (press again while airborne)
- Light strike: J
- Heavy strike: K
- Restart: R
- Touch controls are available on narrow screens.

## Scope
A redesigned transit megastructure with seven defense units, eight elevated traversal platforms, jump, basic attacks, enemy reactions, health, and a signal-gate endpoint. The world spans 4,300 game units; the 1280×720 camera centers Omnius to reveal more environment around him. Traversal now crosses multiple elevations, exposed service spans, suspended bridge structures and monumental transit arches. This is a first gameplay/visual prototype, not final production sprite art or the complete level.


## Latest visual pass

- Omnius is drawn at a larger on-screen scale, with additional armor highlights and blue energy conduits.
- Cape motion is more dynamic.
- The transit environment now includes monumental arches, stronger parallax depth, animated scan light, and foreground pylons.
- This remains procedural Canvas art, not final production sprite art.
- The latest visual pass needs a fresh manual playtest after automated checks complete.


## Rebuilt environment checkpoint

- Replaced the previous 960×540 internal viewport with a true 1280×720 canvas and 640×360 pixel buffer, preserving the 16:9 ratio.
- Expanded the level to 4,300 world units, seven defense units and eight raised platforms with varied elevations.
- Rebuilt the background around monumental transit arches, elevated cross-spans, layered skyline towers, service gantries and foreground pylons. This is a structural/environment redesign, not just a wider page.
- Updated character/enemy presentation and movement scale for the new viewport.
- Latest rebuild still needs manual playtesting; the current character remains procedural artwork.

## Widescreen traversal checkpoint

- Primary target: 16:9. The responsive page can expand to 1,600 CSS pixels; the canvas remains 16:9 and artwork is not stretched to simulate wider gameplay.
- The camera centers Omnius and the transit array is extended to 3,200 world units, with five defense units and five raised platforms.
- 16:10, 21:9 and 32:9 adaptive camera layouts are future work and have not been implemented or verified.
- The expanded route has not yet been manually playtested. Current character art and combat remain procedural Canvas work, not a production sprite atlas.


## Traversal and environment refinement

- Added a true second mid-air jump with a separate burst effect. The second jump refreshes on landing on either the main deck or a raised platform.
- Added fourteen elevated platforms at varied heights, creating staggered upper and lower traversal opportunities rather than a single row of obstacles.
- Reworked the main walking surface into segmented structural deck plates with visible seams, inset lights, bolts, rails and deep under-deck trusses.
- Added four distinct transit districts with separate material palettes: cold blue transit, oxidized teal, amber-lit service works and violet data-vault architecture. Raised platforms inherit their district's material and lighting accents.
- Flight/hover remains a future mobility unlock; the current playtest uses double jump so the elevated route is reachable without introducing a permanent flight ability yet.
- Manual playtesting is still required to tune the jumps and validate every route.


## Movement and articulated combat pass

- Reduced Omnius's top movement speed from 340 to 215 world units/second and lowered horizontal acceleration. Attack input adds less horizontal impulse. Defense-unit pursuit speed is reduced as well.
- Replaced the rigid arm/leg extension poses with curved, jointed limb animation: upper arm and forearm articulate around a visible elbow; thighs and shins bend around knee pivots; fists and boots follow the animated wrist/ankle positions.
- Added coordinated torso lean and rotation during wind-up, strike and recovery. The shoulder line, chest, waist and hips now move together instead of leaving the body static while a limb sticks out.
- Added a counter-swinging far arm, alternating leg gait, and cape trailing motion during locomotion. The full character pose is mirrored with facing direction.
- The animation is still procedural Canvas work, not a final hand-authored sprite atlas. Manual visual and control testing is needed to assess whether the new articulation reads naturally.


## Locomotion gait correction

- Replaced the previous high-frequency leg cycle (which multiplied an already advancing animation clock by another large factor) with a slower alternating gait cycle.
- The legs now move half a cycle apart: one foot swings while the other supports, with modest knee bend, limited foot lift, and a near-level boot through stance/toe-off.
- Reduced torso bob and far-arm counter-swing so movement reads as a weighted walk rather than frantic limb oscillation.
- Heavy kick remains a separate attack pose; this pass is specifically a locomotion correction. Manual visual testing is still required.


## Side-profile character correction

- Reworked the torso, chest plating, reactor placement, shoulder armor and helmet/visor into a directional side-on silhouette rather than a symmetrical front-facing design.
- Reduced visible bilateral chest/abdomen symmetry so the body reads in profile as Omnius facing along the level.
- Separated rear and near legs in screen-space and reduced their horizontal swing range to prevent the feet crossing through each other during the gait.
- Kept the side-on pose mirrored when Omnius changes direction.
- This remains procedural character art; manual visual inspection is needed to judge the profile and leg separation.
