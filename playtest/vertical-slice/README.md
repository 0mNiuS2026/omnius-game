# Omnius — The First Breach

A standalone playable side-scrolling vertical slice exploring the new 2.5D direction. It is intentionally separate from the legacy prototype in the repository root. The primary playtest canvas is widescreen 16:9, with a responsive presentation container up to 1,600 CSS pixels wide.

## Play
Open the StackBlitz browser project from the PR review link. The root Vite script serves this folder as the app root, so the preview opens the game at `index.html`.

## Controls
- Move: A/D or Left/Right arrows
- Jump: Space
- Light strike: J
- Heavy strike: K
- Restart: R
- Touch controls are available on narrow screens.

## Scope
An expanded transit-array route with five defense units, five raised traversal platforms, jump, basic attacks, enemy reactions, health, and a signal-gate endpoint. The world spans 3,200 game units; the camera centers Omnius to reveal more environment around him. This is a first gameplay/visual prototype, not final production sprite art or the complete level.


## Latest visual pass

- Omnius is drawn at a larger on-screen scale, with additional armor highlights and blue energy conduits.
- Cape motion is more dynamic.
- The transit environment now includes monumental arches, stronger parallax depth, animated scan light, and foreground pylons.
- This remains procedural Canvas art, not final production sprite art.
- The latest visual pass needs a fresh manual playtest after automated checks complete.


## Widescreen traversal checkpoint

- Primary target: 16:9. The responsive page can expand to 1,600 CSS pixels; the canvas remains 16:9 and artwork is not stretched to simulate wider gameplay.
- The camera centers Omnius and the transit array is extended to 3,200 world units, with five defense units and five raised platforms.
- 16:10, 21:9 and 32:9 adaptive camera layouts are future work and have not been implemented or verified.
- The expanded route has not yet been manually playtested. Current character art and combat remain procedural Canvas work, not a production sprite atlas.
