#!/usr/bin/env python3
"""Sync dots-linux and dots-windows from dots-macos (the source of truth).

Only handles byte-identical files. Anything that intentionally diverges
(.zshrc, .gitconfig, etc.) is described in CLAUDE.md and edited by hand.

Usage:
  scripts/sync-dotfiles.py               # default: report drift, no writes
  scripts/sync-dotfiles.py --apply       # copy drifted files
  scripts/sync-dotfiles.py --apply linux # only sync one target

Idempotent: re-running with no drift is a no-op.
"""

from __future__ import annotations

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

HOME = Path.home()
SRC = HOME / "dots-macos"

# (mac-relpath, target-relpath)
IDENTICAL: dict[str, list[tuple[str, str]]] = {
    "linux": [
        (".tmux.conf", ".tmux.conf"),
        (".zshrc", ".zshrc"),
        (".config/nvim/init.lua", ".config/nvim/init.lua"),
        (".config/nvim/lazy-lock.json", ".config/nvim/lazy-lock.json"),
        ("scripts/tmux-fzf-sessions.sh", "scripts/tmux-fzf-sessions.sh"),
        ("scripts/tmux-fzf-windows.sh", "scripts/tmux-fzf-windows.sh"),
        ("scripts/tmux-fzf-pane-content.sh", "scripts/tmux-fzf-pane-content.sh"),
        ("scripts/tmux-agents.sh", "scripts/tmux-agents.sh"),
        ("scripts/tmux-agent-state.py", "scripts/tmux-agent-state.py"),
        ("scripts/agent-detection/claude.toml", "scripts/agent-detection/claude.toml"),
        ("scripts/agent-detection/claude.json", "scripts/agent-detection/claude.json"),
        ("scripts/agent-detection/LICENSE", "scripts/agent-detection/LICENSE"),
        ("scripts/tmux-rename.sh", "scripts/tmux-rename.sh"),
        ("scripts/tmux-even-columns.sh", "scripts/tmux-even-columns.sh"),
        ("scripts/tmux-copy-dragend.sh", "scripts/tmux-copy-dragend.sh"),
        ("scripts/tmux-cmdkey.sh", "scripts/tmux-cmdkey.sh"),
        ("scripts/tmux-notify.sh", "scripts/tmux-notify.sh"),
        ("scripts/tmux-lazygit.sh", "scripts/tmux-lazygit.sh"),
        ("scripts/lazygit-tmux-edit.yml", "scripts/lazygit-tmux-edit.yml"),
        ("scripts/tmux-layout-classic.sh", "scripts/tmux-layout-classic.sh"),
        ("scripts/tmux-nav.sh", "scripts/tmux-nav.sh"),
        ("scripts/setup-roblox.sh", "scripts/setup-roblox.sh"),
        ("roblox/repos.txt", "roblox/repos.txt"),
        ("roblox/CLAUDE.md", "roblox/CLAUDE.md"),
        (".config/yazi/yazi.toml", ".config/yazi/yazi.toml"),
        (".config/yazi/keymap.toml", ".config/yazi/keymap.toml"),
        (".config/yazi/theme.toml", ".config/yazi/theme.toml"),
        (".config/yazi/flavors/rose-pine.yazi/flavor.toml", ".config/yazi/flavors/rose-pine.yazi/flavor.toml"),
        (".config/yazi/flavors/rose-pine.yazi/tmtheme.xml", ".config/yazi/flavors/rose-pine.yazi/tmtheme.xml"),
        (".config/yazi/package.toml", ".config/yazi/package.toml"),
        (".config/yazi/plugins/glow.yazi/main.lua", ".config/yazi/plugins/glow.yazi/main.lua"),
        (".config/yazi/plugins/glow.yazi/rose-pine.json", ".config/yazi/plugins/glow.yazi/rose-pine.json"),
        (".claude/CLAUDE.md", ".claude/CLAUDE.md"),
        (".claude/settings.json", ".claude/settings.json"),
        (".claude/themes/rose-pine.json", ".claude/themes/rose-pine.json"),
        (".claude/statusline-command.sh", ".claude/statusline-command.sh"),
        (".claude/hooks/agent-notify.sh", ".claude/hooks/agent-notify.sh"),
        (".claude/hooks/agent-status.sh", ".claude/hooks/agent-status.sh"),
        (".claude/hooks/agent-clip.py", ".claude/hooks/agent-clip.py"),
        (".config/zsh/mux-tmux.zsh", ".config/zsh/mux-tmux.zsh"),
        (".config/zsh/00-env.zsh", ".config/zsh/00-env.zsh"),
        (".config/zsh/00-history.zsh", ".config/zsh/00-history.zsh"),
        (".config/zsh/20-prompt.zsh", ".config/zsh/20-prompt.zsh"),
        (".config/zsh/30-interactive.zsh", ".config/zsh/30-interactive.zsh"),
        (".config/zsh/50-aliases.zsh", ".config/zsh/50-aliases.zsh"),
        (".config/zsh/60-functions.zsh", ".config/zsh/60-functions.zsh"),
        (".config/zsh/80-tools.zsh", ".config/zsh/80-tools.zsh"),
        (".config/zsh/90-agent.zsh", ".config/zsh/90-agent.zsh"),
        (".config/zsh/95-session.zsh", ".config/zsh/95-session.zsh"),
        ("Library/Application Support/lazygit/config.yml", ".config/lazygit/config.yml"),
        (".config/ohmyposh/zen.toml", ".config/ohmyposh/zen.toml"),
        (".config/git/common.inc", ".config/git/common.inc"),
        (".config/git/ignore", ".config/git/ignore"),
    ],
    "windows": [
        (".config/nvim/init.lua", "AppData/Local/nvim/init.lua"),
        (".config/nvim/lazy-lock.json", "AppData/Local/nvim/lazy-lock.json"),
        ("Library/Application Support/lazygit/config.yml", "AppData/Roaming/lazygit/config.yml"),
        ("Library/Application Support/Code/User/settings.json", "AppData/Roaming/Code/User/settings.json"),
        ("Library/Application Support/Code/User/keybindings.json", "AppData/Roaming/Code/User/keybindings.json"),
        (".config/ohmyposh/zen.toml", ".config/ohmyposh/zen.toml"),
        (".config/ripgrep/rg.conf", ".config/ripgrep/rg.conf"),
        (".config/gh/config.yml", "AppData/Roaming/GitHub CLI/config.yml"),
        (".claude/CLAUDE.md", ".claude/CLAUDE.md"),
        (".claude/statusline-command.sh", ".claude/statusline-command.sh"),
        (".config/yazi/yazi.toml", ".config/yazi/yazi.toml"),
        (".config/yazi/keymap.toml", ".config/yazi/keymap.toml"),
        (".config/yazi/theme.toml", ".config/yazi/theme.toml"),
        (".config/yazi/flavors/rose-pine.yazi/flavor.toml", ".config/yazi/flavors/rose-pine.yazi/flavor.toml"),
        (".config/yazi/flavors/rose-pine.yazi/tmtheme.xml", ".config/yazi/flavors/rose-pine.yazi/tmtheme.xml"),
        (".config/yazi/package.toml", ".config/yazi/package.toml"),
        (".config/yazi/plugins/glow.yazi/main.lua", ".config/yazi/plugins/glow.yazi/main.lua"),
        (".config/yazi/plugins/glow.yazi/rose-pine.json", ".config/yazi/plugins/glow.yazi/rose-pine.json"),
        (".claude/themes/rose-pine.json", ".claude/themes/rose-pine.json"),
        (".config/git/common.inc", ".config/git/common.inc"),
        (".config/git/ignore", ".config/git/ignore"),
    ],
}

# (mac-reldir, target-reldir) — mirrored recursively, so added/removed files propagate
IDENTICAL_DIRS: dict[str, list[tuple[str, str]]] = {
    "linux": [(".config/nvim/lua", ".config/nvim/lua")],
    "windows": [(".config/nvim/lua", "AppData/Local/nvim/lua")],
}

TARGETS = {"linux": HOME / "dots-linux", "windows": HOME / "dots-windows"}


def files_equal(a: Path, b: Path) -> bool:
    if not a.exists() or not b.exists():
        return False
    return filecmp.cmp(a, b, shallow=False)


def mirror_dir(src_dir: Path, dst_dir: Path, src_rel: str, apply: bool) -> int:
    """Make dst_dir a byte-identical mirror of src_dir (copy drift, remove extras)."""
    drift = 0
    src_files = {p.relative_to(src_dir) for p in src_dir.rglob("*") if p.is_file()}
    for rel in sorted(src_files):
        s, d = src_dir / rel, dst_dir / rel
        if files_equal(s, d):
            continue
        drift += 1
        print(f"   {'copy' if apply else 'would copy'}  {src_rel}/{rel}")
        if apply:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
    if dst_dir.exists():
        for p in sorted(dst_dir.rglob("*")):
            if p.is_file() and p.relative_to(dst_dir) not in src_files:
                drift += 1
                print(f"   {'remove' if apply else 'would remove'}  {src_rel}/{p.relative_to(dst_dir)}")
                if apply:
                    p.unlink()
    return drift


def sync_target(name: str, target: Path, apply: bool) -> int:
    print(f"\n== {name}  ({target})")
    if not target.exists():
        print(f"   skipped: target dir does not exist")
        return 0

    drift = 0
    for src_rel, dst_rel in IDENTICAL[name]:
        src, dst = SRC / src_rel, target / dst_rel
        if not src.exists():
            print(f"   ! source missing: {src_rel}")
            continue
        if files_equal(src, dst):
            continue
        drift += 1
        action = "copy" if apply else "would copy"
        print(f"   {action}  {src_rel} -> {dst_rel}")
        if apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    for src_rel, dst_rel in IDENTICAL_DIRS.get(name, []):
        src = SRC / src_rel
        if not src.exists():
            print(f"   ! source missing: {src_rel}/")
            continue
        drift += mirror_dir(src, target / dst_rel, src_rel, apply)

    if drift == 0 and apply:
        print("   in sync")
    return drift


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--apply", action="store_true",
                   help="copy drifted files; default is dry-run/check")
    p.add_argument("targets", nargs="*", choices=list(TARGETS),
                   help="restrict to a subset (default: all)")
    args = p.parse_args()

    if not SRC.exists():
        print(f"source not found: {SRC}", file=sys.stderr)
        return 2

    selected = args.targets if args.targets else list(TARGETS)
    total = 0
    for name in selected:
        total += sync_target(name, TARGETS[name], args.apply)

    if not args.apply and total:
        print(f"\n{total} drift(s). Re-run with --apply to copy.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
