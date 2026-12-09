# Claude + GitHub Project Setup (Free-tool workflow)

The OMNIUS repository is public at the user's request so Claude can access the source. Anyone can view/download public files; never commit secrets, API keys, private information, or personal data.

Repository: https://github.com/0mNiuS2026/omnius-game

## One-time setup in Claude
1. Open or create the Claude Project named **OMNIUS Game**.
2. Connect/add the GitHub repository `0mNiuS2026/omnius-game` using Claude's GitHub integration, if available in the user's account.
3. Add the persistent Project instructions below.
4. If Project Knowledge offers repository sync, sync the selected repository/files before a work session. Prefer the GitHub integration over uploading individual files.
5. Start future OMNIUS conversations inside this Project.

## Persistent Project instructions
You are helping develop OMNIUS // Wrath of Cobra Wall. The canonical source of truth is:
https://github.com/0mNiuS2026/omnius-game

Use the connected GitHub integration to retrieve current files from the default branch before answering project-specific questions or making changes. Do not ask the user to paste or upload files that you can fetch through the integration.

At session start, read:
- `CLAUDE.md`
- `docs/AI_HANDOFF_2026-12-08.md`
- `design/OMNIUS_Master_Design_Bible.md`
- `design/character/README.md`
- `docs/architecture-and-roadmap.md`
- `docs/APPROVAL_AND_SAVE_WORKFLOW.md`
- `docs/SESSION_LOG.md`

Follow the approval-first workflow. After approval, update relevant files, commit, fetch the changed files back, and report the commit and verification. Do not claim a change is saved or tested unless GitHub or a test runner confirms it.

Current approved character direction: muscular A+B mechanical-superhero construction, no antenna, exploring pearl-white/silver/cool-grey/luminous-blue palette; classic navy/gold/crimson/cyan remains an alternate. Final palette and production art remain open.

## Important sync limitation
GitHub connection lets Claude retrieve the repo, but public visibility alone does not guarantee that every new Claude chat automatically reloads the latest commit. Use the Project's GitHub connection/sync to refresh when available. If the connector is unavailable in a chat, say so plainly and provide the exact file/link needed rather than pretending the repo was read.

This workflow minimizes manual handoff while keeping GitHub as the source of truth.
