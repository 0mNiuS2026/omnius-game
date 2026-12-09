# OMNIUS Project Instructions for Claude

This repository is the canonical source of truth for the OMNIUS game. In sessions where a GitHub tool is connected, fetch the current default branch at the start. In chat sessions without one, Claude cannot read or write the repository: ask the user to paste or attach the files listed below, and never claim to have read a file that was not provided.

Before planning or changing anything, read:

1. `docs/AI_HANDOFF_2026-12-08.md`
2. `design/OMNIUS_Master_Design_Bible.md`
3. `design/character/README.md`
4. `docs/architecture-and-roadmap.md`
5. `docs/APPROVAL_AND_SAVE_WORKFLOW.md`
6. `docs/SESSION_LOG.md`

## Current priority
Continue the character design milestone. The current approved direction is an antenna-free, muscular mechanical-superhero Omnius, based on the classic body construction, exploring a Vision-inspired pearl-white / silver / cool-grey / luminous-blue palette. Keep Omnius' original identity and do not copy Vision or other existing characters. The exact palette and cape/core accents remain open; the new image is not yet generated or approved.

## GitHub access and saving
The repository is public at the user's request. Public visibility does not give every Claude chat the ability to read it; some sessions have no GitHub tool and cannot fetch github.com pages. In that case Claude drafts complete file contents and commit messages, the user or another assistant with repo access (for example ChatGPT) commits them, and the committed text is pasted back so Claude can compare it to the approved text before reporting SAVED. Never commit secrets, API keys, private data, or personal information. Do not change repository visibility without the user's explicit request.

## Approval and saving
Follow `docs/APPROVAL_AND_SAVE_WORKFLOW.md` and `docs/skills/omnius-approval-first-save/SKILL.md`:
- Do not treat suggestions or generated concepts as approved without the user's explicit agreement.
- After approval, update all relevant docs/code/assets, commit with a descriptive message, and verify changed files.
- Distinguish SAVED from TESTED. Never claim tests were run if they were not.
- Preserve a playable baseline and log meaningful sessions in `docs/SESSION_LOG.md`.

## Repository
Public repo: https://github.com/0mNiuS2026/omnius-game
Handoff: https://github.com/0mNiuS2026/omnius-game/blob/main/docs/AI_HANDOFF_2026-12-08.md
