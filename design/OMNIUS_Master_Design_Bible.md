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
*Classic palette. See Sections 13–14 for the current direction.*

- Cyan/blue angular helmet and red optic/visor. **Antenna removed (2026-12-08); do not restore unless the user reopens this decision.** Helmet color may change under the palette exploration in Section 14.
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
- Final palette details (visor/core color, cape color, primary vs. alternate colorway) — see Section 14.


## 12. Approved visual direction — character model milestone (2026-12-08)
**Status:** Approved direction; detailed model remains in development.

- Silhouette **B** is the chosen foundation: broad, imposing, muscular mechanical-hero proportions.
- Primary color/armor reference: user-provided Omnius character sheet — blue/cyan helmet and energy conduits; red optic and chest core (antenna removed; see Section 13); dark navy/graphite body; warm gold armor; crimson cape with gold edging.
- Visual inspiration: classic side-scrolling arcade beat-'em-ups, especially the muscular heroic anatomy, bold readable silhouettes, expressive poses, and physical impact associated with X-Men (1992 arcade game) and G.I. Joe: Wrath of Cobra. Borrow broad principles only; do not reproduce their characters, sprites, or specific designs.
- Anatomy: broad chest and shoulders; defined mechanical pectorals/deltoids; substantial upper arms and forearms; large expressive hands; tapered armored torso; powerful thighs; grounded boots. Armor follows and emphasizes the mechanical anatomy.
- Personality: theatrical, confident machine overlord; powerful but capable of comic overconfidence, mishaps, and pratfalls.
- The generated B proportion study is exploratory, not final production art. The user-provided character sheet remains the primary visual/color guide.
- Next art milestone: refine B at actual gameplay scale, then produce front/side/back/three-quarter model views and animation tests before production sprite sheets.
- Apply the same principle across the roster: distinct physiques and silhouettes, not merely recolors or weapon swaps.


## 13. Approved design exploration — classic silhouette with Vision-inspired palette (2026-12-08)
**Status:** Approved direction to explore; final colors and production model sheet are not yet locked.

- Preserve the **A / classic Omnius body design**: muscular arcade-hero anatomy, broad shoulders, powerful limbs, segmented mechanical musculature, regal armor construction, and flowing cape.
- Apply a **Vision-inspired white/grey/blue palette** to that same underlying design: pearl white and cool silver outer armor, layered graphite or cool-grey mechanical recesses/joints, and luminous blue energy accents. Keep the result recognizably Omnius rather than copying another character.
- **Remove the antenna** from the head design. Do not add it back in future explorations unless the user reopens that decision.
- Retain Omnius-specific identity cues during the palette exploration: angular helmet and red visor, distinctive chest/core treatment, gold used selectively only if it supports the revised palette, and the characteristic cape silhouette. Exact visor/core colors and cape color remain open for visual comparison.
- Keep the original dark navy/graphite, gold, crimson, and cyan classic palette as a possible alternate/classic colorway rather than discarding it.
- Longer-term possibility: the white/grey/blue treatment may become an alternate form or transformation while the classic palette remains the primary identity. This is a proposed direction to test, not a finalized gameplay mechanic.
- Next step: generate and compare the merged A+B build (see Section 14) in the white/grey/blue palette, with no antenna, before locking the final palette or producing production sprites.


## 14. Reconciliation: A+B merge and open palette items (2026-12-08)
**Status:** Approved by the user on 2026-12-08 for the A+B merge and antenna removal. Palette values below are working defaults, not locked. This section resolves the A/B ambiguity between Sections 12 and 13.

- **Body:** a merge of B and A. B supplies the broad, imposing, muscular silhouette and proportions. A supplies the classic Omnius construction: segmented mechanical musculature, regal armor, and flowing cape.
- **Antenna:** removed.
- **Palette exploration (working defaults, not locked):** pearl-white/silver/cool-grey armor over a dark graphite undersuit, luminous blue conduits and chest core, red visor, crimson cape, and gold used sparingly.
- **Classic palette:** navy/graphite, gold, crimson and cyan stays as an alternate colorway.
- **Readability:** use a dark outline and graphite recesses so the white armor stays legible at gameplay scale.
- **Still open:** visor/core colors, cape color, whether white/grey/blue is primary or alternate, and whether a white form is a Morph transformation (not a locked mechanic).
- **Assets:** no concept sheet has been generated yet. The reference images are not in the repo; the user will re-supply them.
