# OMNIUS Approval & Save Workflow

**Purpose:** Protect project continuity and keep the GitHub repository as the durable source of truth, especially when ChatGPT conversation or usage limits interrupt work.

## The approval rule
1. **Propose** — ChatGPT describes a proposed design, feature, code, or content change and identifies every affected artifact.
2. **Review** — The user reviews the proposal or preview. Nothing is treated as approved merely because it was suggested or generated.
3. **Explicit approval** — The user says an unambiguous approval such as “Approved”, “Yes, save it”, or “Go ahead”. If scope is unclear, ask before writing.
4. **Save** — After approval, update every relevant source-of-truth artifact in GitHub: master design bible, roadmap/architecture, code, asset credits, release notes, and reference assets as applicable. Do not update unrelated files just to claim everything changed.
5. **Verify** — Read back changed files or inspect the resulting commit. Report exactly what was saved, what was not saved, commit link, and any testing not yet performed.
6. **Checkpoint** — End each meaningful work session with a short checkpoint note: current milestone, approved decisions, changed files, commit, outstanding questions, and next action.

## Status labels
- **PROPOSED:** discussed or generated, not approved; do not make it canonical.
- **APPROVED:** user explicitly accepted the direction; record in the master bible.
- **SAVED:** the approved change is committed to GitHub and verified.
- **TESTED:** the user or an available test runner actually tested it. Never label untested work as tested.
- **SUPERSEDED:** replaced by a later approved decision; retain history in Git commits and note the replacement.

## What gets updated
| Change type | Required repository updates |
|---|---|
| Character/design decision | Master bible; relevant character reference notes; roadmap if milestone changes |
| New or changed art | game/assets; asset credits; character/design notes; bible if it changes approved direction |
| Gameplay feature | index.html or relevant source; architecture/roadmap; release notes; controls/docs if affected |
| Bug fix | code; issue or bug notes where useful; release notes for meaningful fixes |
| Stage/enemy/story decision | master bible; relevant stage/enemy notes; roadmap if scope changes |

## Backup and continuity policy
- GitHub main is the canonical project record. Make small, descriptive commits after approved changes.
- The repository is currently public at the user's explicit request to support Claude access. Keep it public unless the user explicitly requests a visibility change. Anyone can view/download source. Never commit secrets, API keys, personal data, or private material. Do not require Google Drive.
- Never overwrite or delete a known-good playable version without preserving a recoverable Git commit or tagged release.
- Before risky structural changes, create a named checkpoint branch or tag and verify the current main commit.
- Keep generated explorations marked as proposals until approved. Preserve source references and document asset provenance/licensing.
- ChatGPT memory and chat history are not the project backup. Important decisions, files, and next steps must be committed to GitHub.
- At the end of a session, produce a concise checkpoint in docs/SESSION_LOG.md and commit it.

## Connected AI workflow
- Prefer connected GitHub retrieval over asking the user to copy/paste repository files.
- Claude should use its GitHub integration/Project Knowledge to read current files. Public visibility alone does not guarantee automatic context refresh into every chat.
- Verify saved changes from GitHub itself.

## Standard user-facing confirmation
After saving, state: (a) approved change, (b) exact files updated, (c) GitHub commit, (d) verification performed, (e) anything still outstanding. Never say “backed up” unless a repository commit or other durable copy was actually created and verified.
