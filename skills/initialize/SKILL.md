---
name: initialize
description: Set up this learning system for an AI agent host, or prepare an existing learning repository to use it. Use when choosing a host, checking skill discovery paths, or adapting a repository structure.
---
# Initialize the learning system

## Clarify
Ask in one concise batch only for unstated choices:
1. Host application (e.g., Abacus AI Agent, OpenAI Codex, Claude Code—if VS Code, which extension/agent). Keep model name separate from host.
2. Fresh setup or adapting an existing repo (if existing, which root to inspect and what to preserve).
3. Whether a personal journal/workspace is wanted now and what Git tracking policy to use.

## Inspect and verify
- Inspect the repo tree, applicable `AGENTS.md`, and `skills/AGENTS.md` (do not read the full `README.md` or unrelated docs).
- Current documented host folders: Abacus AI Agent (`.abacusai/skills/`, `/skill-name`), Codex (`.agents/skills/`, picker or `$skill-name`), Claude Code (`.claude/skills/`, `/skill-name`). Re-check official docs only when adding an unlisted host or verifying version-specific changes; state uncertainty if unconfirmed.
- Run `python3 scripts/sync_skills.py --host <host>` (check mode) to inspect missing or conflicting skill copies.

## Propose and apply
- Present the host, verified native path/invocation, sync check results, exact files to add/copy/move (with a path map if adapting an existing repo), and Git policy. Wait for approval before modifying files.
- Keep canonical sources in `skills/<name>/SKILL.md`. After approval, run `python3 scripts/sync_skills.py --host <host> --write` (inspect conflicts before `--force`; never delete files or rewrite identical copies).
- Never initialize Git, commit, push, install extensions, or alter global config without separate authorization. Report resulting tree/diff and note that file placement alone does not verify UI command discovery.
