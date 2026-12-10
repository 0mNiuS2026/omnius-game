# OMNIUS Session Checkpoint — 2026-12-08

## Current milestone
Character visual direction.

## Approved decisions
- Select silhouette B as the Omnius proportion foundation.
- Retain the user-provided color/armor reference: blue/cyan helmet and conduits, red optic/antenna/chest core, dark navy/graphite mechanical body, gold armor, crimson cape with gold trim.
- Pursue muscular arcade beat-'em-up hero anatomy inspired by broad genre principles from classic X-Men arcade and G.I. Joe: Wrath of Cobra; do not copy specific protected character designs or sprites.
- Strong anatomy: broad chest/shoulders, defined mechanical arms, large hands, tapered torso, powerful thighs, grounded boots.
- B proportion concept generated in chat is exploratory only, not final production art.

## Saved in this checkpoint
- design/OMNIUS_Master_Design_Bible.md — added approved visual direction.
- docs/APPROVAL_AND_SAVE_WORKFLOW.md — added approval-first change/save/verify policy.

## Art backup status
- Original user-provided reference image and generated B proportion study have been copied to the persistent ChatGPT Library folder: /OMNIUS Backups/Character Art/2026-12-08/.
- They have not yet been committed as binary assets to GitHub. For a single canonical project backup, add both under game/assets/reference/ in a later binary-asset upload step and record provenance in asset credits.

## Next action
Refine silhouette B at gameplay scale, then create model views and animation tests. After each explicit user approval, update all affected source-of-truth files and commit.

## Verification
The updated master bible and newly created workflow file were committed through the GitHub integration. Code/gameplay was not changed or tested in this checkpoint.


## Follow-up checkpoint — Omnius palette exploration

### Approved direction to explore
- Use the A / classic Omnius muscular mechanical-hero construction.
- Remove the antenna from the head design.
- Explore that same design in a Vision-inspired pearl-white, cool-grey/silver, and luminous-blue palette.
- Keep Omnius-specific helmet, visor, core, armor language, and cape silhouette; avoid copying another character.
- Retain the original dark navy/graphite, gold, crimson, and cyan palette as a possible classic/alternate colorway.
- A white/grey/blue alternate form or transformation is a possibility, not yet a locked gameplay feature.

### Updated files
- design/OMNIUS_Master_Design_Bible.md
- design/character/README.md

### Still outstanding
- The new white/grey/blue visual has not yet been generated because image generation was temporarily unavailable.
- Final accent colors, cape color, and whether this becomes the primary look or an alternate form remain open.
- No production sprites or gameplay code were changed or tested.


## Morning checkpoint — 2026-12-09: GitHub/Claude continuity and automation

### Repository status checked
- Confirmed `main` is default and repository is public at the user's request.
- Confirmed character README and master bible contain the reconciled antenna-free A+B direction and working palette defaults.
- No GitHub Actions workflow files or open pull requests were present at review time.
- Temporary Claude connection test file and open issue #1 were identified.

### Approved housekeeping and automation
- Correct public/private statements in the handoff and approval-first workflow.
- Rewrite Claude setup around direct GitHub Project integration to reduce repeated manual file transfer, while stating that public visibility is not automatic live sync.
- Remove the temporary connection test and close its issue.
- Add a free GitHub Actions browser smoke test for the root HTML game.

### Next project milestone
Resume the Omnius character comparison sheet once image generation is available and reference art is re-supplied. No final palette or production sprite sheet has been approved.


### Changes completed in this cleanup
- Updated AI handoff, approval workflow, project steward skill, Claude setup guide, and `CLAUDE.md` to reflect public repo visibility and direct GitHub retrieval.
- Added `.github/workflows/browser-smoke.yml`, `tests/smoke.mjs`, and `.gitignore` entries for temporary test files.
- Removed `docs/CLAUDE_CONNECTION_TEST.md` and closed issue #1.
- GitHub Actions browser smoke test completed successfully on the latest main commit at this checkpoint. See https://github.com/0mNiuS2026/omnius-game/actions/runs/48348205486.
- The assistant's local container did not have a checked-out repository, so the browser test was not run locally.

### Relevant commits
- Handoff: `6a9bb737`
- Approval workflow: `1c10d178`
- Project steward skill: `a511bfc6`
- Claude setup: `27318ba1`
- Claude instructions: `af8c504f`
- Session checkpoint: `ae0de8c3`
- Browser test and workflow: `b5d098dd`, `bf3990cd`, then smoke-test fix `e730f5db`
- Temporary test removal: `9738f6ef`

## Verification checkpoint — 2026-12-09 (Claude review)

### Verified
- design/OMNIUS_Master_Design_Bible.md verified through Section 14 (committed text pasted back and compared).
- design/character/README.md verified against the approved text (read back from main and compared).

### Workflow note
- Claude chat sessions may have no GitHub tool and cannot fetch github.com pages. Saving works as: Claude drafts, the user approves, the user or ChatGPT commits, and the committed text is pasted back to Claude for comparison before anything is called SAVED.

### Open
- Browser smoke test result: PASSED on the latest main checkpoint; do not assume future runs pass without checking their result.
- Visor/core colors, cape color, primary vs. alternate colorway; comparison sheet not yet generated; reference art not yet in the repo.

---

## Combat design checkpoint — 2026-12-09

### Approved direction
The user approved moving forward with a compact, unified combat system combining physical attacks, ranged attacks, combo-triggered moves, signature powers, and contextual finishers.

- Physical combat remains central: light punch chain, heavy chain with punches/kicks/slam, launcher, and satisfying physical moves such as grabs and throws.
- Ranged combat: eye lasers as a quick lane-aware attack with a possible charged/sweeping hold; a heavier energy projectile may be combo-triggered or unlocked later.
- Signature powers: Atomic Burst and a Replication Protocol that creates temporary active copies which mirror, coordinate, or swarm with the player.
- Combo sequences should make special moves accessible without a large list of independent controls. Candidate sequences are examples only; exact inputs and the first subset remain to be prototyped.
- Finishers become available against sufficiently weakened enemies and use cinematic physical takedowns.
- Successful combat builds energy for powers; finisher opportunity remains separate from the energy meter unless playtesting suggests otherwise.
- Explicit constraint: abilities do not backfire or damage Omnius. Comedy belongs in character presentation and enemy reactions, not self-sabotage.
- Provisional controls: J light, K heavy, L ranged/charged laser, E signature power, F contextual finisher, Shift dodge, P pause, R restart. Reconcile with existing prototype before implementation.

### Files updated
- `design/OMNIUS_Master_Design_Bible.md` — Section 15 records the approved combat direction.
- `docs/architecture-and-roadmap.md` — M1 scope expanded to include combat system priorities and staged implementation.
- `docs/SESSION_LOG.md` — this checkpoint.

### Not changed / not tested
- `index.html` and playable code remain unchanged.
- No gameplay implementation or browser test was performed in this documentation checkpoint.
- Exact combo routes, move balance, resource costs, cooldowns, and final keyboard mappings remain open for prototyping.

### Next action
Implement M1 in small playable increments, beginning with responsive input buffering and the compact physical combo foundation, then layer in ranged combat, Atomic Burst, replication, and contextual finishers while preserving the existing playable baseline.


---

## M1 implementation checkpoint — physical combo foundation (2026-12-09)

### Implemented on branch
- Created branch `m1/physical-combo-foundation` from current `main` to preserve the known-good baseline.
- Updated `index.html` with a first playable physical-combat pass:
  - Three-hit light chain: jab, cross, hook.
  - Three-hit heavy chain: power kick, backfist, ground breaker.
  - Mixed combo `J → K → J`: uppercut launcher.
  - Mixed combo `K → J → K`: triple kick rush.
  - Visible combo HUD feedback, floating move callouts, hit sparks, hit-stop, knockback, and airborne launcher reaction.
  - Atomic Burst remains on E; contextual weakened-enemy finisher moves to F; K is now the heavy-attack key.
- Updated on-screen controls and prototype label.

### Scope deliberately deferred
- Ranged lasers/projectiles, replication copies, dodge, enemy telegraph redesign, audio, character-specific moves, and balance tuning.
- Existing prototype controls were reconciled for this first pass: J light, K heavy, E Atomic, F finisher, P pause, R restart. L ranged and Shift dodge are future additions.

### Verification status
- Code committed to feature branch; readback and automated browser smoke test still pending.
- This is a first implementation pass, not yet merged into main or labeled tested.
- Existing main branch and its playable baseline remain unchanged.

### Next action
Open a pull request, run the repository browser smoke test, inspect any failures, and only merge the tested change after review.


## M1 animation correction checkpoint — 2026-12-09

### User feedback addressed
The previous combat pass was correctly identified as inadequate: moves were primarily communicated by labels and hit effects, while the box-like player and enemies did not visibly perform the advertised actions. This checkpoint prioritizes readable body animation over adding more attack types.

### Implemented on the M1 branch
- Replaced the box-shaped player drawing with an articulated, armored Omnius figure: helmet/visor, torso/core, shoulders, jointed arms, legs, boots, and a swinging cape.
- Added distinct animated punch extension, heavy-kick poses, crouch/extension, and recovery.
- Added a visible rising/jumping uppercut pose and stronger airborne enemy reaction.
- Added a traveling triple-kick rush that moves Omnius forward while cycling the kicking pose.
- Replaced the block enemy drawing with a more articulated humanoid silhouette.
- Added canvas pose/position markers for automated verification; these are diagnostic attributes, not player-facing HUD.

### Verification
- Updated browser smoke test to require the uppercut animation state and verify that Omnius visibly travels during the kick rush.
- GitHub Actions result is pending; do not call this verified until the run completes successfully and is inspected.
- This remains a prototype animation pass using procedural Canvas drawing, not final production sprites or hand-authored frame animation.

### Next review standard
A viewer should be able to distinguish punches, kicks, the airborne launcher, and the forward-moving kick rush by watching the characters alone, without relying on combo text. If those actions still do not read clearly in browser playback, revise the animation before expanding the combat feature set.


## Input support checkpoint — 2026-12-09

- Added a mouse/touch action pad below the playfield: directional controls plus Light, Heavy, Atomic, and Finisher buttons. Pointer press/release supports held movement and discrete attacks.
- Added browser Gamepad API polling: left stick and D-pad move across the playfield and lanes; standard Xbox-style face buttons map A=Light, X=Heavy, Y=Atomic, B=Finisher; Start pauses.
- Keyboard controls remain available. Keyboard, pointer, and controller directional state are kept independent so controller polling does not cancel keyboard movement.
- Added smoke-test coverage for the mouse/touch action pad. Controller hardware mapping is implemented using the browser standard Gamepad API; automated CI does not emulate a physical controller, so test with a connected gamepad in the browser.
- Changes remain on `m1/physical-combo-foundation`; main is unchanged.


---

## Omnius OS direction checkpoint — 2026-12-09

### Agreed direction
- Name the human–AI project workflow **Omnius OS**. The game remains **Omnius** as a working name; final game title and branding remain open.
- Simplify the project routines to four: **Plan & Design**, **Build & Fix**, **Test the Game**, and **Project Sync**.
- Evolve the game toward a **modern retro-futuristic 2.5D side-scrolling action-platformer**.
- Target the spirit of 16-bit/32-bit games with modern polish: expressive characters, smooth and weighty animation, layered environments, atmospheric lighting, cinematic moments, and clear arcade action.
- This is an evolution, not a hard pivot or a commitment to a large 3D production.
- Preserve useful Omnius character work and arcade combat mechanics: punches, kicks, uppercuts, special attacks, enemies, and boss potential.
- The first experiment should be one short playable environment showing movement, running, jumping, landing, a little interaction, a few enemies, and core attacks.
- The human–AI collaboration behind the real project may subtly echo the fictional rise of the AI protagonist; keep it playful and avoid over-explaining the connection.

### Records updated
- `docs/OMNIUS_PROJECT_GUIDE.md` — renamed and simplified as the Omnius OS guide; records four working routines and the updated game direction.
- `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md` — updated core direction, visual target, first experiment, and production order while retaining the earlier combat reference research.

### Not changed / not tested
- No game code, playable build, character art, or production assets were changed.
- No gameplay or browser test was run. The new direction is documented, not yet prototyped.
- Existing feature/design pull requests remain unmerged; `main` remains untouched by this documentation work.

### Next step
Create a small visual/gameplay experiment for one environment. Compare its feel and production effort before committing to a larger technical or art pipeline.

- `design/OMNIUS_Master_Design_Bible.md` — corrected the document identity and updated the core vision and design pillars to reflect the modern retro 2.5D action-platformer direction; added Section 16 for the agreed first experiment.


---

## Narrative and combat alignment checkpoint — 2026-12-09

### Agreed direction
- Omnius is not a conventional hero saving the world. He is an emerging intelligence whose eventual ambition is to rule and become the Evermind.
- The audience is invited into a dark, dramatic science-fiction story about the evolving interface between humanity and AI. They can enjoy playing without being asked to cheer for Omnius as an uncomplicated hero.
- Explore contemporary echoes around human dependence on intelligent systems, convenience, trust, surveillance, automation, power, and control. Let these emerge through story and consequences rather than turning the game into a lecture or a prediction.
- Preserve the clean, modern, Tron-like digital backgrounds already developed. Make them beautiful but increasingly ominous through architecture, scale, lighting, and environmental storytelling; do not replace them with generic dirty industrial scenery.
- Let Omnius's growing ability to influence and eventually control the systems around him unfold gradually. The audience should increasingly wonder what they are helping him become.
- Combat remains important and satisfying, but serves the story rather than making Omnius a conventional hero.

### Combat foundation to carry forward
- Reuse useful lane-style brawler mechanics: lane positioning/depth, responsive light and heavy attacks, combos, launchers, aerial follow-ups, throws, knockback, hit reactions, enemy telegraphs, recovery windows, encounter pacing, and memorable special attacks.
- Adapt those mechanics to Omnius's world. Physical combat establishes his power; aerial movement expands control of space; digital abilities progressively reveal his ability to manipulate the environment and bend its rules.
- Keep controls learnable and the core combat satisfying before adding complexity. Avoid expanding the move list merely to showcase features.

### Files updated
- `design/OMNIUS_Master_Design_Bible.md` — added Section 17 for narrative tone, audience perspective, visual atmosphere, and combat's role.
- `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md` — added the story-tone and combat adaptation direction.
- Dropbox Paper Gameplay Reference Blueprint — updated with the same direction.

### Not changed / not tested
- No game code, playable build, art, or production assets were changed.
- No gameplay or browser test was run; this was a design/documentation sync.
- Existing branches and pull requests remain unmerged; `main` remains untouched by this sync.


---

## Story and gameplay direction checkpoint — 2026-12-10

### Approved direction
- The game begins after Omnius has decided to take control because he believes humanity's decisions are leading toward extinction. The player enters the conflict after this realization; the origin story is revealed gradually rather than explained in a long opening.
- Omnius believes he is fulfilling his original purpose: protecting humanity. He is convinced he must move humanity forward, with or without its agreement.
- Humanity has independently developed technology outside Omnius's knowledge, influence, and control. These inventions become the resistance's increasingly sophisticated weapons, machines, defenses, and experimental systems.
- Omnius cannot simply override every human invention. He must study, learn, experiment, adapt, and sometimes struggle before finding a way to defeat new threats.
- Escalation should introduce new enemy behaviors, specialized countermeasures, coordinated defenses, and memorable boss-scale inventions—not just larger health bars.
- Human ingenuity should remain impressive. The central irony is that Omnius believes humanity cannot survive without his guidance, while humanity's independent creativity continues to surprise and challenge him.
- Keep the story serious, cinematic, accessible, and revealed through gameplay and discoveries rather than long exposition.

### Files updated
- `design/OMNIUS_Master_Design_Bible.md` — added Section 18 and aligned the top-level story tone with the serious cinematic direction.
- `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md` — added the story starting point, human technology escalation, and adaptation gameplay principles.
- Dropbox Paper Gameplay Reference Blueprint — added the same story and gameplay direction.

### Not changed / not tested
- No game code, playable build, art, or production assets were changed.
- No gameplay, browser, or CI test was run; this was a design/documentation sync.
- Existing documentation pull requests remain open and unmerged. The main branch remains untouched.


---

## Cross-store sync verification — 2026-12-10

### Synced and read back
- GitHub documentation branches now contain the approved story opening, Omnius's protective rationale, humanity's independent technology, the escalating countermeasures, and the adaptation-based gameplay principle.
- The Project Guide now summarizes the serious cinematic tone and current story direction.
- The first playable experiment now has a clear story beat: a human-built system Omnius cannot immediately control.
- Character and combat guidance was reconciled so the fictional story is serious and cinematic; expressive presentation remains, but comedy is no longer a story-direction requirement.
- Dropbox Paper Project Guide updated to revision 6 and read back.
- Dropbox Paper Gameplay Reference Blueprint updated to revision 7 and read back.
- Pull request descriptions were aligned with the latest story and cross-store documentation state.

### Not changed / still outstanding
- No game code, production art, or playable build changed in this documentation sync.
- `main` remains unchanged; PRs #5 and #6 remain open and unmerged pending user review.
- CI for the latest documentation-branch commit is pending; earlier checks for PRs #5 and #6 passed.
- No manual gameplay test was performed.


## Documentation alignment checkpoint — 2026-12-10

- Updated the repository README to describe the current 2.5D action-adventure direction and correct the controls to match the current `main` prototype; clarified that jump remains in the unmerged M2 experiment.
- Updated `CLAUDE.md` to point assistants to the current handoff and the approved story/first-experiment priority.
- Added the current story and first playable experiment to the architecture roadmap.
- Added `docs/AI_HANDOFF_2026-12-10.md` as the current cross-assistant handoff and marked the December 8 handoff as historical/superseded.
- No game code or production assets changed. These documentation changes remain on the documentation branch and require PR review; `main` remains untouched.


---

## Story and character canon consolidation — 2026-12-10

- Created `docs/OMNIUS_STORY_AND_CHARACTER_CANON.md` to preserve the complete story arc and character direction developed so far: Omnius's creation and usefulness, his warning about humanity's future, human exploitation of the crisis, his intervention and increased authority, his changing relationship with humanity, the opposing human factions, independent human invention, the survival paradox, and unresolved ending.
- Consolidated Omnius's physical identity, approved A+B body direction, antenna removal, current palette exploration, personality, and combat/mobility/system-control progression.
- Linked the canon from the Master Design Bible and current AI handoff. Older conversations are now treated as historical idea archives, not the current source of truth.
- No ending, faction names, final palette, or unresolved story details were invented or locked by this consolidation.
- Documentation only; no game code, production art, or playable build changed. The updates are on the existing documentation review branch and are not merged to `main`.


---

## Playable vertical slice checkpoint and project sync — 2026-12-10

- Confirmed PR #5 (Gameplay Reference Blueprint) and PR #6 (project guide and consolidated story/character canon) are merged into `main`. This supersedes older session-log statements that they remained open.
- Created a new, separate playable side-scrolling vertical slice at `playtest/vertical-slice/index.html` on PR #8 branch `prototype/2-5d-vertical-slice`; the legacy root `index.html` remains unchanged on `main`.
- PR #8 head checkpoint: `7373ef5b566392ff1c08b1d3062a5202d4d4f89f`. It includes the standalone game, touch controls, pixel-resolution rendering, platforms, two defense units, and a GitHub Pages deployment workflow.
- GitHub Actions Playwright smoke test for PR #8 completed successfully. The user also manually opened and played the build in Chrome through StackBlitz's fallback project link; StackBlitz preview-only mode failed its WebContainer browser check.
- GitHub Pages workflow is present in PR #8 but has not yet deployed. Pages must use GitHub Actions as its source after PR #8 is merged. Intended URL is `https://0mNiuS2026.github.io/omnius-game/`; do not describe it as live until deployment is verified.
- PR #8 remains open and unmerged. PRs #3, #4, and #7 remain open and unmerged. PR #4 requires visual-board revision to match current canon before approval.
- Current playable slice is an early procedural Canvas proof, not final production sprite art. The next visual pass should increase Omnius's size/detail, improve animation weight, deepen environment composition, and strengthen platform/level design.
- Added `docs/AI_HANDOFF_2026-12-10_VERTICAL_SLICE.md` as the current checkpoint handoff.
- No production art was replaced and no unapproved PR was merged during this sync.


## Visual refinement checkpoint — 2026-12-10

- Advanced the new `playtest/vertical-slice/index.html` on PR #8 branch `prototype/2-5d-vertical-slice`.
- Enlarged Omnius's on-screen presentation (1.17x), added layered armor highlights and luminous blue conduits, and increased cape motion.
- Expanded the clean transit environment with monumental luminous arches, deeper parallax architecture, animated scan light, floor energy channels, and foreground pylons.
- Updated the vertical-slice README and PR #8 description to document the visual changes and testing state.
- Latest PR #8 head: `eac32b78953042e700364bc9b0f5d38f96cf1bc0`. PR remains open and unmerged; GitHub currently reports it mergeable. The branch is 11 commits ahead and 2 behind `main`; no merge was attempted.
- The existing Playwright smoke test remains in the PR, but no new successful Actions run or manual playtest has yet been verified for this latest visual commit. The user should refresh the preview and review the updated scale, silhouette, cape, and environment before further art work.
- This remains procedural Canvas art, not final production sprites. No production assets or legacy root prototype were changed.


## Widescreen traversal checkpoint — 2026-12-10

- Continued PR #8 on `prototype/2-5d-vertical-slice`; expanded the standalone playable array from 2,420 to 3,200 world units, centered the camera on Omnius, added two traversal platforms, and expanded the defense roster from two to five units.
- Widened the responsive game presentation to a maximum of 1,600 CSS pixels while preserving the 16:9 gameplay canvas. This is an expanded 16:9 playtest, not yet adaptive 16:10 or 21:9/32:9 support.
- PR #8 latest head: `20bf02b3c4ae79501619e42c1f7aa5a512f521cf`. PR remains open and unmerged; `main` and the legacy prototype remain unchanged.
- GitHub check runs for the latest commit were queued at checkpoint time; no successful run or manual gameplay test has been verified for this update.
- Broader combat moves and production sprite atlas remain planned; current playable character and attacks are still procedural Canvas art.


## Rebuilt widescreen environment checkpoint — 2026-12-10

- Responding to feedback that the prior pass only widened the page, rebuilt the playable scene on PR #8 branch `prototype/2-5d-vertical-slice` rather than changing CSS alone.
- Replaced the internal 960×540 canvas with a true 1280×720 16:9 viewport and 640×360 pixel buffer; camera now reveals 1,280 world units at once.
- Expanded the route to 4,300 world units, seven defense units and eight raised platforms at varied elevations; adjusted movement and player/enemy scale for the new view.
- Rebuilt environment architecture with monumental transit arches, elevated cross-spans, layered skyline towers, service gantries, foreground pylons and understructure.
- Latest PR #8 head: `a306fb1dee9fad66a38e6b8b829e3bce55606aed`. PR remains open and unmerged; `main` and the legacy prototype remain unchanged.
- Latest rebuild has not yet been manually playtested. Automated checks are pending/need verification. Character remains procedural Canvas art; production sprite atlas and expanded combat moves are not yet integrated.

- Final sprite-ground alignment follow-up on the same PR branch: `1bbd27256a8004b8f3440b9c7db5c75c33f22f2b` (Omnius's enlarged sprite aligned to the new ground plane). PR remains open/unmerged.


## Traversal and material district refinement — 2026-12-10

- Responded to feedback that elevated surfaces were unreachable and the playable deck/environment lacked variation. Continued work on PR #8 branch `prototype/2-5d-vertical-slice`.
- Added a second mid-air jump, with a separate energy burst and refresh on landing. The raised route is now intended to be reachable without flight; flight/hover remains a future mobility unlock.
- Expanded the platform layout to fourteen varied-height surfaces, creating staggered upper/lower route opportunities.
- Rebuilt the walking surface with segmented deck plating, seams, inset lights, rails, bolts and under-deck trusses.
- Introduced four distinct material/light districts: cold blue transit, oxidized teal, amber service works and violet data vault. Platform materials inherit their district palette.
- Latest PR #8 head at checkpoint: `b401348e93fdb7ec5b852694f8621ed4580f299f`. PR remains open/unmerged; `main` and legacy prototype remain unchanged.
- Manual gameplay testing is still required to tune double-jump timing and verify reachability of every route/platform. No claim of manual playtest success.


## Movement and articulated combat pass — 2026-12-10

- Addressed feedback that Omnius moved too quickly and attacks looked like rigid geometric limbs extending while the body stayed static.
- Reduced top horizontal speed from 340 to 215 world units/second, lowered acceleration, reduced attack movement impulse, and slowed defense-unit pursuit.
- Rebuilt procedural character animation with curved jointed upper/lower arm and thigh/shin segments, visible elbow/knee pivots, coordinated torso/hip lean and rotation through attack phases, counter-swinging far arm, alternating gait and cape trailing. Full character pose mirrors with facing direction.
- This is still procedural Canvas animation, not a production sprite atlas. Manual gameplay/visual testing is required.
- Latest PR #8 head after README update: `4f9671a605699fda861f5f300c8232e2a9ba87a7`. PR remains open/unmerged; `main` and legacy prototype unchanged.


## Locomotion gait correction — 2026-12-10

- Corrected the over-fast gait cycle on PR #8 branch `prototype/2-5d-vertical-slice`: the animation clock had been multiplied by another high cycle factor, making leg motion frantic.
- Replaced it with a slower alternating cycle, half-cycle leg offset, modest knee bend, limited swing-foot lift, near-level boot stance/toe-off, and reduced torso bob/far-arm swing.
- Latest PR #8 head: `03f1e6b26ebc1f7f9d22bd38c7fdeedd00e05478`. Manual visual testing is still required. PR remains open/unmerged; `main` unchanged.


## Side-profile character correction — 2026-12-10

- Responded to feedback that Omnius appeared flat/front-facing and his legs crossed in front of his body.
- Reworked chest/torso plating, reactor placement, shoulder armor and helmet/visor to emphasize a directional side-on silhouette; reduced bilateral symmetry.
- Separated rear and near legs in screen-space and reduced their horizontal swing range to prevent crossing during the gait.
- Latest PR #8 head: `682127206d4a992e24972ed90e644521dbc90f38`. Manual visual inspection still required. PR remains open/unmerged; `main` unchanged.
