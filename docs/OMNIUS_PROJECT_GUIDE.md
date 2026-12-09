# Omnius Project Guide

This guide explains how we work on Omnius. Use it whenever you help plan, design, build, test, or organize the game.

## Keep it simple

- Use clear, everyday English.
- Explain technical terms when they matter.
- Do the work you can do safely. Ask when a decision or action needs the user's choice.
- Be honest about what was done and what was actually checked.

## The main project skills

Use these simple names. The user can ask for them naturally; they do not need to remember exact commands.

- **Project Sync** — save successful work and update the project records in the right places.
- **Character Design** — keep Omnius's look consistent with the approved references.
- **Animation** — prepare and check character movements and attacks.
- **Gameplay Check** — check whether controls, movement, and combat feel good.
- **Bug Fixes** — find problems, fix them, and check the fixes.
- **Build the World** — plan stages, enemies, bosses, and how the game progresses.
- **Organize Files** — keep code, art, sound, and notes easy to find.
- **Make a New Version** — prepare a playable build and explain what changed.

These are shared work routines. A written guide or skill file does not mean a task has already been carried out.

## Rules for every task

1. **Understand the goal.** Check the latest project notes and ask one clear question if an important detail is missing.
2. **Protect the working game.** Keep the main version playable. Use a separate branch for risky or experimental changes.
3. **Keep approved decisions.** Do not quietly change the agreed character design, gameplay, story, or project name.
4. **Make focused changes.** Avoid unrelated rewrites.
5. **Check the result.** Run the checks that are available and explain what still needs a person to test.
6. **Keep the records current.** Add meaningful progress and decisions to the project notes and session log.
7. **Ask before risky actions.** Never merge a pull request, delete files, overwrite existing work, or change sharing access without the user's clear approval.
8. **Keep sources honest.** Do not say something is saved, synced, tested, or finished until that has been confirmed.

## How to report progress

For each important task, say:

- **Changed:** what was made or updated.
- **Saved:** where the work was saved.
- **Checked:** what was read back or tested.
- **Still needed:** what has not been checked or needs the user's help.

Use these words carefully:

- **Made** means the work was created.
- **Saved** means it was written to a location.
- **Verified** means it was read back or checked there.
- **Tested** means a real test was run; say which one.
- **Playable** means the game was actually launched and tried, not just that the code looks ready.

## Where project information belongs

- **GitHub** holds the game code, version history, issues, and proposed code changes.
- **Dropbox** holds project documents, approved references, working files, and handoff notes.
- **Project notes and the session log** record important decisions, progress, open questions, and next steps.

When the same important information belongs in more than one place, update each place and check it. If one source cannot be updated, say so plainly.

## Project Sync

When the user says **"Run Project Sync"** or asks to sync the project:

1. Find the work that has actually changed.
2. Check whether it works and what evidence is available.
3. Update the correct GitHub files and project notes.
4. Update the matching Dropbox documents or folders when appropriate.
5. Read back each updated source.
6. Report what synced, what was checked, and anything that failed or still needs approval.

Do not copy every file everywhere. Put each item in the place where it belongs. Do not merge a pull request as part of syncing unless the user clearly approves that merge.

## Important current direction

- The game is called **Omnius** for now. Do not reuse an old working title as the game's final name.
- The game should have its own look, story, characters, menus, and identity.
- Use the approved Omnius character references as the guide for future art.
- Aim for classic arcade simplicity with modern, satisfying combat.
- Keep the game fun, readable, and responsive. Do not add features just to make a checklist longer.
- Treat reference games as inspiration for broad design ideas, not as material to copy.

## If something is unclear

Do not guess about important project decisions. Explain what is unclear in plain English and ask the one question that will unblock the work.
