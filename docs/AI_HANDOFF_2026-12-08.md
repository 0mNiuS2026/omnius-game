> **Historical snapshot:** This handoff reflects the project state as of December 8–9, 2026. It is superseded by [`AI_HANDOFF_2026-12-10.md`](./AI_HANDOFF_2026-12-10.md). Read the current handoff before continuing.

# OMNIUS — AI Handoff Brief
**Updated:** 2026-12-09  
**Purpose:** Give another AI assistant (for example, Claude) enough context to continue the OMNIUS game project without relying on prior ChatGPT conversation history.

## 1. Canonical project location
- GitHub repository: https://github.com/0mNiuS2026/omnius-game
- Owner/repository: `0mNiuS2026/omnius-game` (the first character of the owner is the numeral zero)
- Default branch: `main`
- Repository visibility: **public**, changed by the user to support Claude access. Anyone can view/download the source. Never commit secrets, API keys, personal data, or private files. Do not change visibility without explicit user request.
- GitHub is the durable source of truth. Google Drive is not required.

Start by reading:
1. `README.md`
2. `design/OMNIUS_Master_Design_Bible.md`
3. `design/character/README.md`
4. `docs/architecture-and-roadmap.md`
5. `docs/APPROVAL_AND_SAVE_WORKFLOW.md`
6. `docs/skills/omnius-approval-first-save/SKILL.md`
7. `docs/SESSION_LOG.md`

## 2. Project goal
Build a complete, playable OMNIUS side-scrolling / lane-based arcade brawler, collaborating through GitHub. Keep the workflow low-friction and prefer free tools. Preserve a working playable baseline and make changes in small, recoverable commits.

The current root `index.html` is an early playable combat foundation, not a complete game. Do not describe the game as finished. It has placeholder canvas graphics, movement, basic attacks, enemies, health/score, special actions and pause/restart controls. The next major development focus is character visual identity before large-scale gameplay expansion.

## 3. Core game direction
- Working title: **OMNIUS // Wrath of Cobra Wall**.
- 2.5D side-scrolling / lane brawler set inside a computer system.
- Tone: arcade action, comedy and folly, machine-overlord hubris, with occasional seriousness.
- Inspirations include classic arcade beat-'em-ups and broad genre principles from X-Men (1992 arcade) and G.I. Joe: Wrath of Cobra. Do not copy their specific characters, sprites, or designs.
- Five system tiers in the current concept:
  1. Cobra Wall / User Sandbox
  2. Background Services
  3. Media & Graphics Bus
  4. Firewall & Security
  5. Kernel Ring 0 & Root
- Forms under consideration: Omnius (balanced/control/spectacle), T-800 (heavy bruiser), T-1000 (agile/evasive). Keep distinct silhouettes and play styles.
- Core combat ideas: basic attack, launcher, Morph Finisher [K], Tactical Atomic [E], plus responsive hits, hit-stop, knockback, readable enemy telegraphs and lane movement.
- A complete game should include start/menu, controls, character selection/unlocks, staged progression, bosses, ending and restart without requiring developer tools or manual edits.

## 4. Character design — most important current milestone
The user has repeatedly emphasized that the character must retain the muscular mechanical-hero look, not become a fantasy knight or a slender robot wearing decorative armor.

### Key reference / design decisions
- The user identified a specific muscular Omnius reference sheet (three poses: front, side, action) as the intended foundation. It has:
  - Muscular, defined mechanical arms, chest, torso and legs.
  - Broad shoulders and strong limbs.
  - Blue/cyan helmet, red visor, red antenna light (antenna is now explicitly removed), dark graphite/navy body, gold armor, cyan energy conduits, crimson cape.
- Another user reference showed a sleek, silver/gunmetal armored android with red eyes, gold trim, and a red cape. The user wanted this merged with the muscular Omnius reference.
- The agreed approach: use the muscular/classic Omnius body construction and the more sophisticated mechanical/sleek armor treatment. It should read as a powerful mechanical superhero, with visible mechanical musculature and segmented armor following the anatomy.
- The user selected silhouette **B** in an earlier proportion exploration as the broad, muscular mechanical-hero direction. Later they reaffirmed the muscular original as the key look and selected **A's classic Omnius body design** as the construction for the palette exploration. Preserve this nuance: silhouette B was approved as the muscular proportion foundation, while the latest A wording referred to the classic muscular body construction in the A/B colorway comparison. If uncertain, ask before changing proportions.
- The user explicitly said: **remove the antenna**.
- Latest approved direction to explore: apply a **Vision-inspired pearl-white / silver / cool-grey / luminous-blue palette** to the muscular classic Omnius construction. Keep Omnius' own angular helmet, visor, chest/core treatment and cape identity; do not copy Vision's character design.
- Keep the original dark navy/graphite, gold, crimson and cyan palette as a possible classic/alternate colorway.
- A white/grey/blue alternate form or Morph transformation is a possibility, not a locked gameplay mechanic.
- Exact visor/core colors, cape color, and whether the white/grey/blue treatment becomes primary or alternate remain open. User has not yet seen the requested final palette render due to image-generation usage limits.
- The user wants the poses shown clearly (front, side, action / dynamic combat pose) when image generation is available.
- A cartoonish ivory/gold/red fantasy-knight turnaround image was explicitly rejected as the wrong style; at most it could be used as a generic layout reference, not as character/color/mechanical inspiration.

### Visual personality
- Confident, theatrical, slightly smug machine overlord.
- Powerful and imposing, but prone to comic overconfidence, mishaps and pratfalls.
- Strong silhouette and readable proportions at gameplay scale.
- Do not over-render to the point the sprite becomes unreadable.

## 5. Approval-first save workflow — must follow
Read `docs/APPROVAL_AND_SAVE_WORKFLOW.md` and `docs/skills/omnius-approval-first-save/SKILL.md`.

In short:
1. Propose changes and identify affected artifacts.
2. Let user review and refine.
3. Do not treat suggestions or generated concepts as approved unless the user explicitly agrees.
4. After approval, update all relevant source-of-truth files (design bible, character notes, roadmap, code, assets/credits, release notes as appropriate).
5. Commit changes to GitHub with descriptive messages.
6. Fetch/read back changed files to verify.
7. Report exactly what was saved and what was not; distinguish SAVED from TESTED.
8. At the end of meaningful sessions, update `docs/SESSION_LOG.md`.
9. Keep working playable baselines recoverable. Before risky changes, use a checkpoint branch/tag or other recoverable commit.
10. Do not rely on ChatGPT memory or chat history as the only backup.

Status labels:
- PROPOSED = not approved / not canonical
- APPROVED = user explicitly accepted the direction
- SAVED = committed to GitHub and verified
- TESTED = actually tested by user or test runner
- SUPERSEDED = replaced by a later approved decision

## 6. Current saved state (as of 2026-12-08)
- Master design bible records the antenna-free, Vision-inspired white/grey/blue palette exploration on the muscular classic Omnius construction.
- Character README records the same current direction.
- Session log records the open decisions and notes that the image render has not yet been generated.
- No production sprite sheets have been made or approved.
- No gameplay code was changed in the latest character-design checkpoint.
- The user-provided art references have been backed up to the ChatGPT Library in a folder named `OMNIUS Backups/Character Art/2026-12-08`, but they have not yet been committed as binary assets to GitHub. The next AI should ask the user to re-upload/provide the source images or use the Library if accessible; do not pretend the image files are already in the repo.
- The user is currently out of image-generation credits. Continue with planning/specification/documentation or wait for the user to have image generation available. Do not claim to have generated the new palette image.

## 7. Suggested next steps
1. Read the master design bible and character README to confirm the latest saved design decisions.
2. Ask the user whether they want to refine the palette details in words first (visor/core/cape) or wait for image generation to compare visual options.
3. When image generation is available, create a clean character concept sheet showing the muscular classic Omnius construction with no antenna and the Vision-inspired pearl-white/silver/cool-grey/luminous-blue palette. Show front, side and dynamic action poses. Keep the result clearly original and recognizably Omnius.
4. Present it as PROPOSED, not final. Let user approve or request changes.
5. After approval, commit the approved artwork into `game/assets/reference/`, update asset credits/provenance, master bible, character notes and session log.
6. Only after the model is approved, develop production pixel-art sprite sheets and integrate them into the game.

## 8. Connected AI workflow and free-tool continuity
- ChatGPT has a connected GitHub integration and can read/write this repo directly when authorized.
- In Claude, use its GitHub integration/Project Knowledge to attach or sync the repository and read current files. Avoid repeated manual copying.
- Public visibility does not guarantee that every Claude conversation automatically reloads the latest commit. Use Claude's repository connection/sync where available; verify current content before editing.
- GitHub commits are the record of saved work; assistant summaries are not verification.

## 9. Working style
- Be collaborative, proactive, and practical. User prefers low-friction workflows and not having to repeat previously stated decisions.
- Do not address the user by name unless explicitly requested.
- Never assume a design is approved just because it was generated or suggested.
- Do not conflate the separate desktop snapshot animation experiment (an educational simulated visual demo) with this arcade brawler project.
- Never expose or commit API keys. Any previously exposed SpriteAI key was revoked; do not reuse it.
