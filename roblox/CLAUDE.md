# CLAUDE.md

This folder is split into three directories by priority. **Focus your attention on `active/`.**

## `active/` — primary focus

Repos I'm actively working on. Default here for edits, searches, and reasoning unless a task explicitly points elsewhere.

- `content-processors`
- `content-understanding-platform`

## `meta/` — personal tooling

Repos about how I work rather than the work itself.

- `roblox-notes` — project notes (read/written by the notes skills)
- `skills` — personal Claude Code / Codex / Cursor skills, symlinked into `~/.claude/skills`

## Workflow

- **Always create worktrees via `bash ~/git/roblox/meta/skills/scripts/new_worktree.sh --repo <path> --branch <branch>` (`--existing` for an existing branch; run with a 600000 ms Bash timeout) — never raw `git worktree add`.** This guarantees the `<repo>-<branch>` naming convention. Starting work directly on trunk is the main source of naming drift; when opening a PR, `new-pr` will move trunk-resident work onto a feature branch first.
- **Always open PRs via the `new-pr` skill (or `edit-pr` when the work already has open PRs) — never raw `gh pr create`.** This applies when you decide to open a PR yourself, not only when asked; it guarantees the PR/branch naming conventions and stack headers.

## `context/` — background only

Repos I use occasionally. They exist to give you context (dependencies, cross-references, prior art) — **not** the primary target of work. Read them to understand `active/` code, but don't make changes here unless I explicitly ask.

- `assets-core`
- `aws`
- `bedev2-products`
- `content-documents`
- `content-signals`
- `creator-content-search`
- `creator-cu`
- `creator-cu-processors`
- `data-pipelines-creator`
- `deployment`
- `mesh-service-config`
- `models-as-a-service`
- `powerhouse-pipelines`
- `proto-schemas`
- `service-contracts`
- `smoke-alarm`
- `storage-resources`
- `ts-asset-scanning`

