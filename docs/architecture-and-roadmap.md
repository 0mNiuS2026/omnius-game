# Architecture & Roadmap

## Current architecture
The first milestone stays in a single root `index.html` for fast testing and zero build setup. Once the mechanics stabilize, split it into modules under `game/src/` while keeping the root entry point simple.

## Target module boundaries
- `game/src/main.js` — startup and frame loop.
- `game/src/game-state.js` — run state, pause, game over, progression.
- `game/src/input.js` — keyboard/gamepad mapping and input buffering.
- `game/src/player/` — player forms, movement, attacks, resources.
- `game/src/enemies/` — enemy definitions, AI, telegraphs.
- `game/src/combat/` — hit detection, damage, hit-stop, knockback.
- `game/src/stages/` — stage data, hazards, waves, bosses.
- `game/src/ui/` — HUD, menus, overlays.
- `game/src/audio/` — sound and music management.
- `game/styles/` — CSS.
- `game/assets/` — art/audio/font assets with source credits.

## Milestones

## Current story and first playable experiment

The working story opens as Omnius's disillusionment begins. He is still protecting humanity inside an AI-controlled digital world, fighting rogue AI threats. Human betrayal gradually changes the conflict, and his later decision to take control emerges through play and discovery.

Humanity has independently developed weapons, machines, defenses, and experimental systems outside Omnius's knowledge or control. Omnius cannot simply override them. Encounters should make him study systems, discover weaknesses, experiment, and adapt. Escalation comes from new behaviors, specialized countermeasures, coordinated defenses, and memorable boss inventions—not inflated health bars.

The first playable experiment is one compact environment that demonstrates movement, running, jumping, landing, a little interaction, and a few enemies. Its story beat introduces a human-built system Omnius cannot immediately control. Keep the fictional story serious and cinematic, with clear stakes and minimal exposition.

### M0 — Repository foundation
- Repository structure, design bible, architecture, roadmap, issue templates.
- A root HTML file that runs without installing dependencies.

### M1 — Combat vertical slice
- Responsive movement and lane changes.
- Basic attack, enemy telegraph, damage, knockback, hit feedback.
- Health, score, pause, restart, and a playable loop.
- **Approved combat direction (2026-12-09):** unified physical, ranged, and signature combat; combo-triggered special moves; active replication copies; contextual finishers; no self-damaging/backfiring abilities.
- Initial move priorities: three-hit light chain; heavy chain featuring punches/kicks/slam; physical launcher; eye lasers with optional charge; Atomic Burst; one useful replication move; weakened-enemy finishers.
- Prototype a small number of memorable combo sequences rather than exposing every move on a separate button. Use forgiving input buffering and clear visual/audio feedback.
- Provisional inputs: J light, K heavy, L ranged/charged laser, E signature power, F contextual finisher, Shift dodge, P pause, R restart. Reconcile with current prototype mappings before coding.
- Build and test in increments; preserve a known-good playable baseline. Damage, timing, energy costs, cooldowns, and combo windows remain unbalanced until playtested.

### M2 — Character identities
- Omnius, T-800, T-1000 selection and distinct movement/attacks.
- Morph Finisher and Tactical Atomic with balanced resource rules.

### M3 — Stage 1 complete
- Cobra Wall stage layout, enemy waves, hazards, mini-boss/boss, stage clear.

### M4 — Full five-tier campaign
- Background Services, Media & Graphics Bus, Firewall & Security, Kernel Ring 0 & Root.
- Stage transitions, escalation, final boss, ending.

### M5 — Content and polish
- Pixel-art sprite sheets, animation states, sound, music, menus, accessibility.
- Save/unlock/progression where appropriate; performance and browser testing.

### M6 — Release candidate
- Complete start-to-finish run, no blockers, controls/help screen, credits, version notes.
- Test keyboard, window resizing, restart, pause, and edge cases.

## Definition of playable complete
A player can start a run, understand the controls, choose or unlock forms, fight through all intended stages, defeat the final boss, see an ending, and start a new run. No core progression may depend on developer tools or manual editing.

## Git workflow
- Keep `main` playable.
- Prefer small commits and focused changes.
- For risky features, work on a branch and merge after testing.
- Update the design bible when approved design changes affect the game.
