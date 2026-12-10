# OMNIUS Project Instructions for Claude

This repository is the canonical source of truth for the OMNIUS game. When a GitHub tool is connected, fetch the current default branch and the active design branches before making changes. Do not assume that `main` contains documentation that is still under review in an open pull request.

Before planning or changing anything, read:

1. `docs/AI_HANDOFF_2026-12-10.md` (current cross-assistant handoff)
2. `design/OMNIUS_Master_Design_Bible.md`
3. `docs/GAMEPLAY_REFERENCE_BLUEPRINT.md`
4. `docs/OMNIUS_PROJECT_GUIDE.md`
5. `design/character/README.md`
6. `docs/architecture-and-roadmap.md`
7. `docs/APPROVAL_AND_SAVE_WORKFLOW.md`
8. `docs/SESSION_LOG.md`

## Current priority

Build toward one short, polished playable environment that demonstrates the approved modern retro-futuristic 2.5D action-adventure direction. It should show Omnius moving, running, jumping, landing, interacting with the environment, and fighting a few enemies. Its memorable story beat should introduce a human-built system Omnius cannot immediately control.

The fictional story is serious and cinematic. The game begins after Omnius has decided to take control because he believes humanity is heading toward destruction. Humanity has independently developed weapons, machines, defenses, and experimental systems outside Omnius's knowledge or control. He must study, experiment, and adapt to overcome them. Reveal the backstory through gameplay and discoveries, not long exposition.

Preserve the clean, modern, Tron-like digital environments. Keep the muscular mechanical Omnius design, antenna removed, with the current white/silver/blue palette exploration and classic colorway recorded in the master bible. The exact final palette and production sprite art remain open.

## GitHub access and saving

The repository is public at the user's request. Public visibility does not guarantee every chat can read it; if no GitHub tool is available, ask for the relevant current files rather than claiming access. Never commit secrets, API keys, private data, or personal information. Do not change repository visibility without explicit request.

## Approval and saving

Follow `docs/APPROVAL_AND_SAVE_WORKFLOW.md` and `docs/skills/omnius-approval-first-save/SKILL.md`:
- Do not treat suggestions or generated concepts as approved without explicit user agreement.
- After approval, update all relevant docs/code/assets and commit with descriptive messages.
- Never merge a pull request without explicit user approval.
- Preserve a playable baseline; use branches and PRs for risky work.
- Distinguish SAVED from TESTED. Never claim tests were run if they were not.
- Record meaningful decisions and milestones in `docs/SESSION_LOG.md`.

## Repository

Public repo: https://github.com/0mNiuS2026/omnius-game
Current handoff: https://github.com/0mNiuS2026/omnius-game/blob/docs/omnius-project-guide/docs/AI_HANDOFF_2026-12-10.md
