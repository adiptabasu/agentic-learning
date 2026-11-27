---
name: writing
description: Draft or revise clear, natural-sounding content and accurate Git commit messages without generic AI filler.
---
# Writing

- Lead with the point the reader needs using concrete phrasing, active voice, and the user's natural voice (no generic AI filler like "delve" or "in today's fast-paced world", no fake anecdotes or fabricated citations).
- Preserve meaning, uncertainty, and factual limits; keep brevity without stripping needed nuance. When editing, keep working wording and change only what improves clarity.
- For commit messages: inspect the staged diff (or intended changes) and match the repo's convention. Use a specific subject (`type(scope): summary` when it fits) and a detailed body explaining why and what changed plus checks actually run (or explicitly that none were run). Never invent verification or claim Git actions were taken.
