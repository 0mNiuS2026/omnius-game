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


## M2 living-character and jump checkpoint — 2026-12-09

### User feedback addressed
The M1 animation pass still read as lines and circles for the limbs, with insufficient idle life, repetitive attack silhouettes, and no player-controlled jump. M2 is a focused rebuild of the character renderer and core physical movement rather than another attack-label pass.

### Implemented on branch `m2/living-character-jump-combat`
- Rebuilt Omnius with filled, layered armor forms: plated thighs and greaves, shaped boots, pelvis/abdomen, broad chest and shoulder armor, forearm plates, gauntlets, helmet/visor, and a multi-panel animated cape.
- Added continuous idle breathing, chest/core pulsing, subtle head/torso motion, cape sway, and a distinct locomotion cycle.
- Added different visual poses for jab, cross, hook, side kick, backfist, axe kick, launcher, and kick rush.
- Added player-controlled jump with takeoff, airborne state, gravity, landing compression, and mouse/touch plus controller support (Space / LB).
- Uppercut now visibly lifts Omnius while launching the enemy; enemies use filled armor silhouettes too.
- Preserved existing keyboard, mouse/touch, controller, Atomic, finisher, restart, and stage systems.

### Verification status
- Added smoke-test assertions for the player jump/landing cycle and updated the launcher pose assertion.
- Browser CI has not yet been run for this M2 branch; do not describe the implementation as tested until the workflow completes successfully.
- Physical controller input still requires a real controller/browser test.
- This is still procedural Canvas prototype art, not final production sprite animation. The intent is to establish a more readable solid-character foundation before expanding combat further.

### Next review standard
Judge the character without HUD labels: Omnius should read as a solid armored robot while idle, walking, jumping, punching, kicking, and launching an enemy. If the silhouettes still do not read, revise the art and pose timing before adding more features.


## M2 test-harness correction — 2026-12-09

- Corrected a malformed newline escape in `tests/smoke.mjs` that had placed the jump assertions inside a single-line comment.
- The smoke test now executes the Space-key jump, waits for the airborne state, and then waits for the grounded state.
- This is a test-harness correction only; it does not itself establish that jump passes. Inspect the GitHub Actions run triggered by this commit before calling M2 verified.
