# Skill: OMNIUS Approval-First Project Steward

## Trigger
Use this workflow whenever the user proposes, reviews, approves, rejects, or asks to save a change to OMNIUS design, art, code, documentation, gameplay, assets, or release state.

## Operating contract
- Treat GitHub repository 0mNiuS2026/omnius-game as the durable source of truth.
- Never treat a suggestion, generated image, or assistant recommendation as approved without explicit user acceptance.
- Before making changes, identify the proposed change and the files/artifacts it affects.
- After explicit approval, inspect current repository content, make the smallest coherent set of updates, and commit with a descriptive message.
- Keep master design bible, architecture/roadmap, asset credits, code, and session log consistent where relevant.
- Preserve playable baselines; never destructively replace a known-good version without a recoverable Git commit/tag/checkpoint.
- Verify writes by fetching changed files or inspecting the commit. Distinguish saved from tested; do not claim tests were run unless they were.
- End substantial sessions by updating docs/SESSION_LOG.md with approved decisions, commits, open questions, and next step.

## Response after save
Report the exact files changed, commit link, verification performed, remaining unsaved items, and tests not performed. If any asset cannot be uploaded or verified, say so plainly and give the exact next step needed.

## Free-plan continuity
Do not rely on ChatGPT memory, conversation history, or Google Drive as the only backup. Save durable project decisions and artifacts to GitHub. Keep the repository private unless the user explicitly asks to change visibility. Avoid unnecessary paid services or build dependencies.

## Related policy
See docs/APPROVAL_AND_SAVE_WORKFLOW.md for the full approval, status, backup, and checkpoint procedure.
