# Omnius OS — Project Guide

Omnius OS is the simple working system behind the Omnius game: one shared guide, four working routines, and the project's files in the right places.

## Keep it simple

- Use clear, everyday English.
- Do the work that can be done safely; ask when a decision needs the user's choice.
- Be honest about what was changed and what was actually checked.
- Do not create extra tools, bots, schedules, or duplicated documents unless they solve a real problem.

## The four working routines

- **Plan & Design** — shape the character, animation, story, levels, enemies, and visual direction.
- **Build & Fix** — make focused game changes, fix problems, and prepare new versions.
- **Test the Game** — check controls, movement, combat, readability, performance, and fun.
- **Project Sync** — check what really changed, update the right records, read them back, and report the result.

These are shared working routines, not a claim that separate native ChatGPT skills or a background bot have been installed. The user can ask for them in ordinary language.

## Rules for every task

1. Understand the goal and check the latest relevant project notes.
2. Protect the playable baseline. Keep `main` stable and use a separate branch for experiments.
3. Preserve approved decisions unless the user changes them.
4. Make focused changes; do not rewrite unrelated parts.
5. Run available checks and say exactly what they prove.
6. Record meaningful decisions and milestones in the session log.
7. Never merge a pull request, delete files, overwrite existing work, or change sharing access without the user's clear approval.
8. Do not call work saved, verified, tested, or playable until that status is confirmed.

## Where things belong

- **GitHub:** game code, version history, proposed changes, tests, and session log.
- **Dropbox:** project guide, design documents, approved references, working files, and handoffs.
- Keep one main home for each document. Sync only important shared decisions; do not copy everything everywhere.

## Project Sync

When the user says **"Run Omnius OS"**, **"Sync Omnius"**, or **"Project Sync"**:

1. Review the latest work and identify what actually changed.
2. Check available test results and separate automated checks from hands-on gameplay testing.
3. Update only the relevant GitHub and Dropbox sources.
4. Read back each changed source to confirm it was saved.
5. Report **Changed**, **Saved**, **Checked**, and **Still needed**.
6. Leave pull requests unmerged unless the user explicitly approves a merge.

## Current game direction

- The game is called **Omnius** as a working name; final game title and branding remain open.
- **Omnius OS** is the name of the human–AI project workflow, not the game's title.
- The game is evolving toward a **modern retro-futuristic 2.5D side-scrolling action-platformer**.
- Aim for the spirit of 16-bit and 32-bit games with modern polish: expressive characters, smooth and weighty animation, layered environments, atmospheric lighting, cinematic moments, and readable arcade action.
- Keep the scope manageable. Do not turn this into a huge 3D production or make a hard pivot just for technology's sake.
- Preserve the existing arcade combat vocabulary and useful prototype work: punches, kicks, uppercuts, special attacks, enemy encounters, and boss potential.
- The first experiment should be one short playable environment where Omnius can run, jump, land, fight a few enemies, and interact with the space. Its story beat introduces a human-built system he cannot immediately control, forcing him to study and adapt.
- The original Omnius character references remain the anchor for his physique, helmet, cape, personality, and identity.
- The game's fictional story is serious and cinematic; keep the real human–AI creative connection subtle and never let it turn the story into a joke.
- **Story starting point:** The game opens as Omnius's disillusionment with humanity begins. He is still protecting civilization inside an AI-controlled digital world, fighting rogue AI threats. Human betrayal gradually turns the conflict, and his later decision to take control emerges through the story.
- **Omnius's purpose:** He believes he is still protecting humanity. Resistance is an obstacle he thinks he must overcome, not proof that his mission is wrong.
- **Human resistance:** Humanity has independently developed weapons, machines, defenses, and experimental systems outside Omnius's knowledge or control.
- **Adaptation:** Omnius cannot simply override every invention. He must study systems, discover weaknesses, experiment, and adapt; some threats should counter specific abilities or force new tactics.
- **Escalation:** Increase challenge through new enemy behaviors, specialized countermeasures, coordinated defenses, and memorable boss inventions—not just larger health bars.
- **Tone:** Keep the story serious, cinematic, and easy to follow. Reveal the backstory through action, environments, and discoveries rather than long exposition.
- Reference games are sources of broad design lessons only. Omnius must have its own title, world, characters, art, story, menus, and presentation.

## How to report progress

- **Changed:** what was made or updated.
- **Saved:** where it was written.
- **Checked:** what was read back or tested, and how.
- **Still needed:** what remains untested or needs the user's decision.

Made means created. Saved means written. Verified means read back. Tested means a real test was run. Playable means someone actually launched and played it.

## If something is unclear

Do not guess about important decisions. Ask one clear question that will unblock the work.
