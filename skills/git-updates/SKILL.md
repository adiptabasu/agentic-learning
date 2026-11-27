---
name: git-updates
description: Prepare and publish agreed learning-system or journal changes using the learner's Git policy.
---
# Git updates

- Authorization is scoped per action: staging, committing, and pushing each require explicit authorization unless the learner's request explicitly covers them.
- Inspect `git status`, branch, upstream, and staged/working diff; flag private learner data, secrets, generated files, or unrelated changes.
- Before committing or pushing, state the exact files and destination unless already authorized in the current request. Exclude private/journal data unless explicitly tracked.
- Follow the learner's commit convention (`writing` skill) with a specific subject and detailed body (why, what changed, and checks actually run). When the user wants to run Git themselves to save tokens, output ready-to-run `git add`, `git commit -m "<subject>" -m "<body>"`, and `git push <remote> <branch>` commands. Never rewrite history, force-push, invent remotes, or broaden a failed operation silently.
- After acting, report the resulting commit hash, destination, and working-tree status.
