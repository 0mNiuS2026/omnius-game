# One-time Claude Project Setup (Free plan friendly)

Making this repository public lets Claude read it, but does not automatically inject it into every new Claude chat. This document explains a one-time setup to reduce repeated manual handoff.

## Recommended: create a Claude Project once
1. In Claude, create a Project named **OMNIUS Game** (if Projects are available in your account).
2. In the Project's **Instructions** field, paste the text below.
3. Save the Project and start future OMNIUS chats inside this Project. Do not reattach the handoff file each time; the instructions tell Claude to fetch the latest public project files at the start of a chat. Claude must have web/GitHub access in the chat for live retrieval.

### Project instructions to paste

You are helping develop the OMNIUS arcade brawler. The public GitHub repository is the canonical source of truth: https://github.com/0mNiuS2026/omnius-game

At the beginning of every new conversation in this Project, retrieve and read the latest versions of these public files before answering project-specific questions or making changes:
- https://raw.githubusercontent.com/0mNiuS2026/omnius-game/main/CLAUDE.md
- https://raw.githubusercontent.com/0mNiuS2026/omnius-game/main/docs/AI_HANDOFF_2026-12-08.md
- https://raw.githubusercontent.com/0mNiuS2026/omnius-game/main/design/OMNIUS_Master_Design_Bible.md
- https://raw.githubusercontent.com/0mNiuS2026/omnius-game/main/docs/APPROVAL_AND_SAVE_WORKFLOW.md
- https://raw.githubusercontent.com/0mNiuS2026/omnius-game/main/docs/SESSION_LOG.md

If you cannot retrieve a file, say so; do not guess or claim you read it. Follow the approval-first workflow: propose, get explicit user approval, then update the relevant repository files and verify the commit. The latest approved Omnius exploration is an antenna-free muscular mechanical hero with a Vision-inspired pearl-white/silver/cool-grey/luminous-blue palette; exact colors and final model are not yet approved.

## Important limitation
This reduces repeated manual attaching, but Claude's normal web chat may not automatically fetch GitHub files unless its web search/browsing or GitHub connector is available in that chat. Project instructions are persistent guidance, not a guaranteed live sync. For truly automatic coding workflows, use Claude Code with the repository cloned/connected; Claude Code is separate from the standard Claude Free chat experience and availability may depend on plan.
