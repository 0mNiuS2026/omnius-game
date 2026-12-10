# OMNIUS — Current AI Handoff
**Updated:** 2026-12-10  
**Purpose:** Current continuation brief for any assistant working on the Omnius game.

## Canonical project location
- Repository: https://github.com/0mNiuS2026/omnius-game
- Default branch: `main`
- GitHub is the durable source of truth for code, design decisions, tests, and session history.
- Dropbox holds the shared Project Guide and Gameplay Reference Blueprint Paper documents, references, working files, and handoffs.

Read the current master design bible, gameplay blueprint, project guide, architecture roadmap, approval-first workflow, character README, and session log before making material changes.

## Game direction
Omnius is evolving into a **modern retro-futuristic 2.5D side-scrolling action-adventure with focused RPG elements**. Aim for the spirit of 16-bit/32-bit games with modern polish, expressive and weighty animation, layered scenery, luminous digital architecture, atmospheric lighting, and cinematic moments. This is an evolution of the existing prototype, not a commitment to a huge 3D production.

Keep the clean, modern, Tron-like digital environments. Do not replace them with generic dirty industrial scenery.

## Detailed story and character reference
- Read `docs/OMNIUS_STORY_AND_CHARACTER_CANON.md` for the consolidated narrative arc, character psychology and visual direction, factions, long-term paradox, progression expression, and unresolved questions.
- This canon supersedes older chat drafts as the current reference. Older conversations may be consulted for a specific idea, but should not silently override approved decisions.

## Approved story direction
- The fictional story is serious and cinematic, with simple, clear stakes and deeper themes revealed through play.
- The game opens at the beginning of Omnius's disillusionment, while he is still protecting humanity inside an AI-controlled digital world and fighting rogue AI threats. Human betrayal gradually changes the conflict; his later decision to take control emerges through the story.
- Omnius believes he is still protecting humanity. He sees resistance as an obstacle to overcome, not proof that his mission is wrong.
- Humanity has independently developed weapons, machines, defenses, and experimental systems outside Omnius's knowledge, influence, and control.
- Omnius cannot simply override every invention. He must study systems, discover weaknesses, experiment, and adapt. Some human technologies should counter specific abilities or force new tactics.
- Escalation should introduce new enemy behaviors, specialized countermeasures, coordinated defenses, and memorable boss-scale inventions—not just larger health bars.
- Human ingenuity should remain impressive. Omnius believes humanity cannot survive without his guidance, while humanity's independent creativity continues to surprise and challenge him.
- The first playable environment should introduce a human-built system Omnius cannot immediately control.

## Gameplay
- Side-scrolling action and platforming, with connected environments and revisits where useful.
- Core combat remains physical and readable: light/heavy chains, launcher, throws/slams, ranged options, Atomic Burst, replication, and contextual finishers as they are implemented and tested.
- Omnius develops through combat, mobility, and digital-system abilities.
- Controls should remain learnable; enemy variety and tactical adaptation matter more than bloated stats or move lists.
- The first experiment should be short and polished before expanding scope.

## Character direction
- Preserve the muscular mechanical-superhero construction: broad shoulders, substantial limbs, mechanical musculature, regal armor, and cape.
- Antenna removed.
- Current palette exploration: pearl-white/silver/cool-grey armor, dark graphite recesses, luminous blue conduits/core, red visor, crimson cape, and sparing gold. Classic navy/graphite, gold, crimson, and cyan remains an alternate colorway.
- Exact palette, cape/core accents, final gameplay-scale model, and production sprite art remain open. Do not call concept exploration final production art.

## Current repository and review state
- `main` remains the known playable browser prototype and has not been changed by the latest documentation sync.
- PR #2 (M1 animated combat and input support) is merged.
- PR #3 (M2 living character and jump) is open; it remains procedural Canvas art, not final sprites. Automated smoke test passed for its latest known commit; physical gamepad testing remains manual.
- PR #4 (sprite direction comparison board) is open and is a proposal, not approved final sprite art.
- PR #5 (Gameplay Reference Blueprint) is open and contains the latest story/gameplay documentation.
- PR #6 (Project Guide, Master Design Bible, Session Log, README, roadmap, and current handoff alignment) is open and contains the latest project documentation.
- Do not merge any open PR without explicit user approval.

## Omnius OS workflow
Use four routines: **Plan & Design**, **Build & Fix**, **Test the Game**, and **Project Sync**. Keep work on demand; no background bot or scheduled watcher is required.

Approval-first rules:
- Keep `main` playable.
- Use branches/PRs for risky changes.
- Never merge without explicit approval.
- Never overwrite/delete Dropbox material or change sharing without approval.
- Preserve existing mechanics when changing art.
- Record meaningful checkpoints in `docs/SESSION_LOG.md`.
- Report accurately what was created, saved, read back, CI-tested, and manually tested.

## Latest sync state — 2026-12-10
- GitHub documentation branches contain the approved story opening, human technology progression, adaptation gameplay, and serious cinematic tone.
- Dropbox Paper Project Guide is revision 6.
- Dropbox Paper Gameplay Reference Blueprint is revision 7.
- These Paper documents were read back after updating.
- Latest documentation-branch CI runs were still in progress at the time of this handoff; check Actions before claiming they passed.
- No game code, production art, or playable build changed in this documentation sync.
- `main` remains unchanged; PRs #5 and #6 remain open and unmerged.

## Next step
Create the first short playable environment experiment. Make its human-built countermeasure a clear, exciting gameplay obstacle that requires Omnius to learn and adapt. Test the feel and readability before expanding the world or production pipeline.
