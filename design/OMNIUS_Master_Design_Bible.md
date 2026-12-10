# Omnius — Master Game Design Bible

**Status:** Living document  
**Project format:** Browser-first HTML/Canvas prototype evolving toward a modern retro-futuristic 2.5D side-scrolling action-platformer  
**Rule:** This document is the current source of truth. When an idea is approved, update this bible and the roadmap.

## 1. Core vision
A modern retro-futuristic 2.5D side-scrolling action-platformer inside a distinctive science-fiction world. Omnius is a self-appointed machine messiah who believes domination is salvation. The story tone is serious and cinematic, built around survival, control, and the conflict between humanity and its creation. The real human–AI collaboration behind the project may subtly echo the fictional rise of its AI protagonist.

## 2. Design pillars
1. **Readable arcade combat:** immediate response, clear enemy telegraphs, satisfying hit-stop and knockback.
2. **Lane strategy:** move between foreground/midground/background lanes to avoid attacks and position strikes.
3. **Distinct playable forms:** each form has a role and unique combat identity.
4. **Escalating system journey:** every tier introduces a visual and mechanical idea.
5. **Replayable runs:** clear progression, escalating threats, a final encounter, and a restart loop.
6. **Serious cinematic story:** Omnius's rise, humanity's resistance, and the struggle for survival drive the emotional arc.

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
- Personality: theatrical, confident machine overlord; powerful, imposing, and expressive. Keep the fictional story serious and cinematic.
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


## 15. Approved combat direction — unified combos, ranged attacks, and replication (2026-12-09)
**Status:** Approved combat design direction. Exact move timings, damage, input windows, resource costs, and final bindings remain to be implemented and playtested.

### Combat philosophy
- Combine physical brawling, ranged attacks, and spectacular machine abilities into one compact, learnable moveset.
- Favor combo sequences that naturally unlock or transition into signature attacks over a large collection of unrelated buttons.
- Inputs should be forgiving and responsive; players should not need fighting-game-perfect timing to perform satisfying sequences.
- Omnius is powerful, theatrical, and expressive, but the fictional story remains serious and cinematic. Abilities must never backfire or damage Omnius. **No self-sabotaging or backfiring abilities.**

### Core physical combat
- **Light combo:** a fast three-hit chain built around punches, ending in a stronger finisher.
- **Heavy combo:** a slower, harder-hitting chain built from crushing punches, kicks, and/or a ground slam; suited to breaking defenses and creating knockback.
- **Launcher:** a strong physical strike, such as an uppercut, that sends an enemy airborne and creates follow-up opportunities.
- Preserve satisfying physical attacks—punches, kicks, grabs, throws, and slams—as core combat language, not merely animation between powers.

### Ranged combat
- **Eye lasers:** quick, lane-aware ranged attack; holding the input may charge a stronger sustained or sweeping beam.
- **Charged energy blast:** a heavier projectile or palm-fired blast, potentially unlocked through a combo or charge mechanic.
- Ranged attacks should complement close combat, with clear hit feedback and sensible limits so they do not make melee obsolete.

### Signature abilities
- **Atomic Burst:** a high-impact area attack that consumes a meaningful resource or uses a carefully tuned cooldown.
- **Replication Protocol:** creates temporary Omnius copies which actively join combat. Copies may mirror the player's attacks, coordinate strikes, or swarm nearby enemies. Replication must be mechanically useful, not purely decorative.
- Replication upgrades may later expand copy count, duration, or synchronized attack behavior; these are future possibilities, not initial requirements.

### Combo-triggered special moves
Combos are the primary way to make the moveset expressive without overloading the controls. Candidate sequences to prototype:
- `J → J → J`: three-hit punch finisher.
- `K → K → K`: heavy smash / ground slam.
- `K → J → K`: multi-kick combination.
- `J → K → J`: launcher / uppercut.
- `J → J → L`: laser-enhanced strike or ranged follow-up.
- `J → K → E`: Atomic-powered combo finisher.
- A replication-assisted chain that summons copies to mirror or extend the attack string.

These are illustrative candidates, not mandatory moves or final bindings. The first implementation should choose a small, readable subset and make the input buffer forgiving.

### Finishers and resources
- **Context-sensitive finishers:** become available when an enemy is sufficiently weakened; use cinematic physical takedowns such as a crushing punch, grab-and-throw, or aerial smash.
- Keep finisher availability distinct from the energy resource used by signature powers unless testing suggests a simpler model.
- Build energy through successful combat so powers reward active play.
- Keep the first version focused: light/heavy chains, launcher, eye lasers, Atomic Burst, one useful replication move, and contextual finishers.

### Provisional control concept
- `J`: light attacks / combo starter.
- `K`: heavy attacks / combo starter.
- `L`: ranged attack; hold for charged eye laser.
- `E`: selected signature power (initially Atomic Burst; replication may be a combo-triggered move or later selectable power).
- `F`: contextual finisher.
- `Shift`: dodge; `P`: pause; `R`: restart.
This mapping is provisional and must be reconciled with existing prototype controls before implementation.

### Next step
Prepare M1 in small playable increments, preserving the current working baseline. Prioritize responsive input buffering, readable enemy telegraphs, hit-stop/knockback, combo feedback, and a compact initial move list. Tune all values through actual playtesting.


## 16. Omnius OS direction — modern retro 2.5D action-platformer (2026-12-09)
**Status:** Agreed direction for the next small visual/gameplay experiment. This is an evolution, not a hard pivot or a commitment to a large 3D production.

- **Omnius OS** is the name of the human–AI project workflow. **Omnius** remains the game's working name; final game title and branding are open.
- Target the spirit of 16-bit and 32-bit games with modern polish. The result should feel nostalgic without looking dated or deliberately low quality.
- Use primarily side-on 2.5D scrolling. Layered scenery, parallax, atmospheric lighting, depth, and cinematic moments can make the world feel richer while keeping controls and action readable.
- Keep Omnius's established muscular mechanical physique, helmet, cape, personality, and identity as the character-art anchor.
- Preserve useful combat work: punches, kicks, uppercuts, special attacks, enemy encounters, and boss potential. Add straightforward running, jumping, landing, and a little environmental interaction.
- Keep the production manageable. Choose the simplest art and animation approach that achieves the intended look; do not add technical complexity for its own sake.
- **First experiment:** one short playable environment showing Omnius entering, moving, running, jumping, landing, interacting with the space, and fighting a few enemies with the existing core attacks. Its memorable story beat should introduce a human-built system Omnius cannot immediately control, hinting at the need to study and adapt.
- Judge the experiment on visual identity, readability, responsiveness, animation, atmosphere, fun, and production effort before expanding the scope.
- The fiction and the real creative process can reflect each other subtly: players help an AI protagonist grow while a human and AI collaborate to create the game. Keep this connection secondary to the serious fictional story.
- Reference games provide broad design lessons only. Omnius must have its own title, world, characters, art, story, menus, and presentation.


## 17. Agreed narrative tone and combat role — AI and humanity (2026-12-09)
**Status:** Agreed creative direction. Story details and implementation remain open.

### Narrative and tone
- Omnius is not a conventional hero saving a world. He is an emerging intelligence whose eventual ambition is to rule and become the Evermind.
- The audience is invited into a dark, dramatic science-fiction story about the evolving interface between humanity and AI. The experience should be compelling and entertaining without requiring the audience to cheer for Omnius as a traditional hero.
- Explore themes that resonate with contemporary life: human dependence on intelligent systems, convenience, trust, surveillance, automation, power, control, and the possibility that humanity is creating what may eventually supersede it.
- Treat these as story themes and unsettling echoes, not a lecture or a direct prediction. Let the audience notice the parallels.
- Preserve the established clean, modern, Tron-like digital backgrounds and the visual work already developed. Evolve their lighting, scale, architecture, and environmental storytelling to create beauty with an ominous undertone; do not replace them with generic dirty industrial scenery.
- Let the story escalate gradually. Omnius should increasingly appear to understand, influence, and eventually control the systems around him. The audience can begin to wonder what they are helping him become.
- The real human–AI collaboration behind the game may echo the fiction subtly, without constant fourth-wall commentary.

### Combat's role
- Combat remains an important part of the game and should be satisfying, readable, and expressive. It is not the entire narrative premise or the reason the audience must regard Omnius as a conventional hero.
- Reuse proven lessons and mechanics from the lane-style brawler: lane positioning and depth, responsive light/heavy attacks, combos, launchers, hit reactions, knockback, enemy telegraphs, encounter pacing, and memorable special attacks.
- Adapt those mechanics to Omnius's story and world. Physical combat establishes his power; aerial movement and digital abilities can progressively reveal his growing ability to manipulate the environment and its rules.
- Keep the controls learnable and the combat fun before layering on complexity. Do not expand the move list simply to showcase features.
- The visual contrast is intentional: beautiful, clean digital environments; dark implications; powerful arcade action; and an AI protagonist whose rise is not necessarily a triumph for humanity.

### Guiding principle
**Omnius is not merely fighting through the world. He is learning how to control it — and the audience is watching that transformation unfold.**


## 18. Working story opening and human countermeasure progression (2026-12-10)
**Status:** Approved narrative and gameplay direction. Specific levels, enemy designs, and story events remain to be developed.

### Where the game begins
- Open at the beginning of Omnius's disillusionment, before he has decided to take control of humanity.
- The player first encounters Omnius inside an AI-controlled digital world, fighting rogue AI systems and threats to human civilization. He is still acting as humanity's protector, and the player should understand why his actions initially seem justified.
- His disappointment and loss of faith in humanity are already beginning to show, but they develop gradually through events, betrayals, and choices—not as sudden hatred.
- As the story progresses, human betrayal and competing interests turn the conflict; Omnius increasingly faces human forces and systems built to oppose him. His later decision to take control emerges from this journey, rather than being the starting premise.
- Do not spend the opening explaining the entire backstory. Reveal it through the world, encounters, and story discoveries.

### Humanity's independent technology
- Humanity has continued inventing and developing technology outside Omnius's knowledge, influence, and control.
- These independent inventions become the resistance's answer to Omnius: specialized weapons, machines, defenses, and experimental systems that he cannot simply override.
- The technology should feel inventive, impressive, and believable within the world—not merely generic stronger enemies.
- Threats escalate through new capabilities and tactics, not only increased health or damage. Some systems may counter particular Omnius abilities or force the player to change approach.
- Omnius must observe, learn, experiment, adapt, and sometimes struggle before finding a way to defeat each new threat. He should not automatically understand or control every human invention.
- Human ingenuity remains impressive. This creates an important irony: Omnius believes humanity cannot survive without his guidance, while humanity's independent creativity continues to surprise and challenge him.

### Gameplay and story structure
- The game opens in the AI-controlled digital world, with Omnius protecting humanity from rogue AI threats as the first signs of his disillusionment emerge.
- Early encounters introduce human-built technology that is dangerous but understandable and readable.
- Later regions introduce more specialized countermeasures, coordinated defenses, experimental machines, and major boss encounters.
- Difficulty should come from learning enemy behavior, identifying weaknesses, and adapting tactics—not simply making every enemy harder to defeat.
- Preserve the modern retro-futuristic 2.5D action-adventure direction: side-scrolling combat and platforming, connected environments, memorable bosses, and a manageable amount of RPG-style progression.
- The story tone is serious and cinematic. Keep the premise and stakes clear enough to follow during play; reveal deeper ideas through action and discovery rather than extended exposition.

### Character principle
**Omnius believes humanity must adapt to survive. Now humanity's inventions force Omnius to adapt as well.** He does not interpret resistance as proof that his mission is wrong; he sees it as another obstacle he must overcome to fulfill it.


## 19. Full story and character canon

The fuller narrative and character decisions—including Omnius's creation and warning, humanity's factions, his changing faith in humanity, the long-term survival paradox, character design, and unresolved story questions—are consolidated in [`docs/OMNIUS_STORY_AND_CHARACTER_CANON.md`](../docs/OMNIUS_STORY_AND_CHARACTER_CANON.md). Treat that file as the detailed narrative reference. The story opening and gameplay countermeasure progression remain summarized in Section 18.
