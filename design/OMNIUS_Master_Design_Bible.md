# OMNIUS // Wrath of Cobra Wall — Master Game Design Bible

**Status:** Living document  
**Project format:** Browser-first HTML/Canvas arcade brawler  
**Rule:** This document is the current source of truth. When an idea is approved, update this bible and the roadmap.

## 1. Core vision
A 2.5D side-scrolling lane-brawler inside a computer system. OMNIUS is a self-appointed machine messiah who believes domination is salvation. The tone balances arcade action, machine hubris, dark comedy, and occasional seriousness.

## 2. Design pillars
1. **Readable arcade combat:** immediate response, clear enemy telegraphs, satisfying hit-stop and knockback.
2. **Lane strategy:** move between foreground/midground/background lanes to avoid attacks and position strikes.
3. **Distinct playable forms:** each form has a role and unique combat identity.
4. **Escalating system journey:** every tier introduces a visual and mechanical idea.
5. **Replayable runs:** clear progression, escalating threats, a final encounter, and a restart loop.
6. **Comedic machine folly:** Omnius can boast, overreach, stumble, or suffer a funny setback without undermining the core power fantasy.

## 3. Playable forms
- **Omnius:** balanced brawler, control and spectacle.
- **T-800:** heavy bruiser; slower, durable, powerful launchers.
- **T-1000:** agile, evasive, fluid morph attacks.

These are design targets. Balance values remain provisional until playtested.

## 4. Core combat vocabulary
- Basic attack: fast lane-aligned strike.
- Launcher: heavy attack that sends an enemy airborne.
- Morph Finisher **[K]**: character-specific finisher; should be earned or gated by a clear resource.
- Tactical Atomic **[E]**: charged/cooldown screen-control special. It should feel focused and costly, not a constant screen clear.
- Avoid adding a Thumper unless it creates a distinct tactical choice.

## 5. System tiers / stages
1. **Cobra Wall / User Sandbox** — entry tier; familiar system environment.
2. **Background Services** — moving processes, service-themed enemies.
3. **Media & Graphics Bus** — visual effects, rendering hazards.
4. **Firewall & Security** — defensive systems, traps, elite enemies.
5. **Kernel Ring 0 & Root** — final escalation and endgame.

Each stage should have a distinct palette, enemy set, hazard, mini-boss or boss, and transition.

## 6. Character visual direction: Omnius
- Cyan/blue angular helmet, red optic/visor, small red-tipped antenna.
- Dark graphite/navy mechanical body with segmented synthetic-muscle plates.
- Gold regal armor and broad shoulders; crimson cape with gold edging.
- Cyan conduits and red chest core.
- Heroic machine-statue proportions: muscular mechanical construction, not a human wearing a robot suit.
- Brawler scale target: roughly 1.5–1.7× a standard grunt, imposing but not boss-sized.
- Cape animation in 3–4 readable layers. Halo/system interface is a special effect, not a permanent ring.
- Pixel-art silhouette must remain readable at gameplay size; simplify detail before shrinking.

## 7. Enemy design rules
Every enemy needs: role, silhouette, lane behavior, attack tell, recovery window, health/damage values, and counterplay. Avoid enemies that damage the player without a readable cue.

## 8. Visual and audio direction
- 16-bit-inspired pixel art with strong color blocks and parallax.
- Separate foreground, play lanes, background, and effects for depth.
- Hit effects should communicate impact, direction, and damage state.
- Use only original or properly licensed assets; document sources in the asset credits file.

## 9. HUD and progression
Show health, score, special meter/cooldown, current tier, and any form-specific resource. Reward skillful play, not just waiting. Stage completion should communicate a clear transition and preserve run state where appropriate.

## 10. Current prototype status
The root `index.html` is an early playable combat slice with lane movement, basic enemies, attack, Tactical Atomic, score, health, pause, and restart. Its visuals and balance are temporary. Do not treat placeholder art or values as final.

## 11. Open design decisions
- Exact run length and stage structure.
- How forms are selected and unlocked.
- Atomic meter/cooldown tuning.
- Enemy roster and boss encounters for each tier.
- Final story sequence and ending.
- Art pipeline and sprite-sheet integration.
