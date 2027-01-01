# KEYBINDS.md — keybind registry

One directional schema everywhere: **Colemak-DH `mnei`** in place of `hjkl`. This registers
every keybind across the systems that share that schema (nvim, tmux, AeroSpace) so a new
binding can be matched to the rest — plus the **⌘ shortcuts** shared by zsh, nvim and Claude Code
([below](#-shortcuts--mouse-zsh--nvim--claude-code)). Theming has a sibling registry in [`THEME.md`](./THEME.md).

## The schema

`hjkl` is replaced by **`mnei`** for every directional action, in every system:

| Key | Direction | Why not `hjkl` |
|---|---|---|
| `m` | ← left | `h`/`H` are claimed by arrow.nvim (nvim); `m` is the reachable stand-in |
| `n` | ↓ down | `n`/`e`/`i` sit on the Colemak-DH home row (QWERTY `j`/`k`/`l` positions) |
| `e` | ↑ up | |
| `i` | → right | |

Each pair swaps (`m`↔`h`, `n`↔`j`, `e`↔`k`, `i`↔`l`), so a displaced key's job moves to its partner —
consistently in **both nvim and tmux copy-mode**:

- **`j` / `J`** → repeat search forward / backward (took over from `n`/`N`).
- **`k`** → word-end motion (took over from `e`).
- **`l`** → insert, and the inner-text-object prefix (took over from `i`; nvim only).

Modifier prefix per system: **nvim** `<leader>` = Space · **tmux** prefix = `C-Space` · **AeroSpace** = `alt`.

**Hold-to-lead** (ghostty only, `scripts/karabiner-hold-leaders.py`): while right ⌘ is held, Karabiner
sends `C-Space` before every key (as F18 → ghostty `\e[9018~` → tmux `prefix2`: a real ⌃Space is the macOS
input-source switch); right ⌥ sends Space. Chain binds by keeping it held; release in any
order; no tap action. Holding replaces repeat binds: tmux has no `-r` binds (`repeat-time 0`) and
nvim no repeatable leader maps. Multi-key leader maps still work held (`<leader>t<leader>t` arrives and
`keymaps.lua` maps `<leader>{prefix}<leader>` back to `<leader>{prefix}`).

### Directional matrix (the same four keys, per context)

| Context | left | down | up | right | File |
|---|---|---|---|---|---|
| nvim cursor (n/x/o) | `m` | `n` | `e` | `i`¹ | `…/lua/config/keymaps.lua` |
| nvim windows | `<leader>m` | `<leader>n` | `<leader>e` | `<leader>i` | `…/lua/config/keymaps.lua` |
| nvim window resize | `<leader>M` | `<leader>N` | `<leader>E` | `<leader>I` | `…/lua/config/keymaps.lua` |
| tmux pane select | `‹pfx›m` | `‹pfx›n` | `‹pfx›e` | `‹pfx›i` | `.tmux.conf` |
| tmux pane resize | `‹pfx›M` | `‹pfx›N` | `‹pfx›E` | `‹pfx›I` | `.tmux.conf` |
| tmux copy-mode | `m` | `n` | `e` | `i` | `.tmux.conf` |
| lazygit (item / panel) | `m` | `n` | `e` | `i` | `Library/Application Support/lazygit/config.yml` |
| AeroSpace focus | `alt-m` | `alt-n` | `alt-e` | `alt-i` | `.config/aerospace/aerospace.toml` |
| AeroSpace join-with | `alt-shift-m` | `alt-shift-n` | `alt-shift-e` | `alt-shift-i` | `.config/aerospace/aerospace.toml` |

¹ `i`↔`l` is swapped in **every** mode (normal / visual / operator-pending), so inner text objects
use `l`: `dlw`, `cl"`, `yl(`, `vlw`, treesitter `dlf`/`vlc`. `a` objects are unchanged (`daw`, `daf`).
No visual/operator-pending map may start with `i`, or every `i` there would wait out `timeoutlen`.
AeroSpace **move-window** stays on `alt-arrows` (layout-neutral, so no letter to remap).

---

## nvim — core

`.config/nvim/lua/config/keymaps.lua`. Leader = `Space`.

| Key | Action | Mode |
|---|---|---|
| `m` `n` `e` | left / down / up (→ `h` `j` `k`) | n, x, o |
| `i` | right (→ `l`) | n, x, o |
| `l` | insert (n) · inner-text-object prefix (x, o) (→ `i`) | n, x, o |
| `j` / `J` | search repeat forward / backward (→ `n` / `N`) | n, x |
| `*` / `#` | search the word under the cursor forward / backward | n |
| `k` | word-end (→ `e`) | n, x, o |
| `<leader>m` `<leader>n` `<leader>e` `<leader>i` | focus window left / down / up / right; at nvim's edge, the next tmux pane | n |
| `<leader>M` `<leader>N` `<leader>E` `<leader>I` | resize: move the border left / down / up / right 5 cells; after `M`/`I` the other columns share the change evenly (the tree keeps its width), like tmux | n |
| `<leader>\` / `<leader>-` | new empty split right / below (a tree open fills the first empty split) | n |
| `<leader>\|` / `<leader>_` | new empty split left / above | n |
| `<leader>[` / `<leader>]` | swap the file with the previous / next file window, following it; the tree stays put | n |
| `<leader>0` · `<leader>P` · `<leader>x` | equalize windows · last window · close window and its file if shown nowhere else (unsaved → Save / Don't Save / Cancel; a tab's last window closes the tab) | n |
| `<leader>z` · `<leader>!` | zoom window (toggle, snacks.zen) · move window into its own tab | n |
| `<leader>r` | rename current file (LSP-aware, snacks.rename) | n |
| `<leader><C-r>` | reload config (options / keymaps / autocmds) | n |
| `<leader>j` | join lines (rehomed from `J`; `gJ` still joins w/o space) | n, x |
| `0` / `L` | line start (`^`) / line end (`$`) | n, x, o |
| `x` / `X` | delete char / line to black-hole register | n, x |
| `gy` / `gp` | yank to / paste from system clipboard | n,x / n |
| `<C-a>` / `<C-e>` | line start / end, like zsh | i |

**Opening a file** — from the tree, a file picker (`<leader>w` `f` `tf` `tg` `tr` `td`), `gd`/`gD`, lazygit's edit or `/get-notes` — jumps to the window already showing it (any tab), else fills the tab's first empty window (new splits start empty), else opens a new tab with the tree (`…/lua/config/tabs.lua`). In pickers, `<C-v>` / `<C-s>` / `<C-t>` still split / tab explicitly.

**Leader keys mirror tmux** (`<leader>X` ≈ `‹pfx›X`): nvim windows ↔ tmux panes, tabpages ↔ tmux
windows (bufferline shows tabpages, so each tab keeps its own splits). Unmatched tmux keys: sessions
(`s S C R K BTab`), `a`, `g` and `@` are tmux-level (they work in an nvim pane as-is); `p` (pane
numbers) has no nvim twin, so `<leader>p` stays preview; `y` stays yazi.

**Search highlights auto-clear:** `hlsearch` is on only while the last normal-mode key was a search
key (`/` `?` ⌘F `j` `J` `*` `#`); any other key turns it off (`vim.on_key` in `keymaps.lua`).

**Disabled on purpose** (accident-prone or unused — deleted / `<Nop>`'d in `keymaps.lua`):
`<C-a>`/`<C-x>` (±1 the number; n, x) · `<C-z>` (suspend) · `ZZ` / `ZQ` (quit) · `gQ` (Ex mode) ·
`&` (repeat `:s`) · `[`/`]` list pairs for arglist / tags / loclist / quickfix / buffers
(`[a ]a [A ]A [t ]t [T ]T [⌃T ]⌃T [l ]l [L ]L [⌃L ]⌃L [q ]q [Q ]Q [⌃Q ]⌃Q [b ]b [B ]B`) · syntax-node
selection (`an` `in` · `[n ]n [N ]N`) · matchit extras (`g%` `[%` `]%` `a%`; plain `%` stays) ·
nvim-recorder's `yq` / `##` (`editor.lua`).

## nvim — plugins

All under `.config/nvim/lua/plugins/`.

| Key | Action | Plugin | File |
|---|---|---|---|
| `<leader><leader>` | buffer-local keymap hints | which-key | `ui.lua` |
| `<leader>v` · `<leader>d` · `<leader>t` · `<leader>b` | groups: windows (`<C-w>` proxy) · trouble · pickers · buffer | which-key | `ui.lua` |
| `<leader>,` / `<leader>.` | prev / next tab | — | `ui.lua` |
| `<leader><` / `<leader>>` | move tab left / right | — | `ui.lua` |
| `<leader>1`…`<leader>9` | go to tab N | — | `ui.lua` |
| `<leader><Tab>` / `<leader>W` | last tab | — | `ui.lua` |
| `<leader>c` | new tab | — | `ui.lua` |
| `<leader>bp` | pick tab (jump by letter) | bufferline | `ui.lua` |
| `<leader>k` | close tab and its files shown nowhere else (unsaved → Save / Don't Save / Cancel; last tab: drop its buffer, keep the layout). Each tab's ✕ does the same; an unsaved tab shows ● in place of its icon | snacks.bufdelete | `ui.lua` |
| `<leader>w` | switch buffer (fuzzy) | snacks.picker | `ui.lua` |
| `<leader>f` | grep open buffers | snacks.picker | `ui.lua` |
| `<leader>tt` | fuzzy find in buffer | snacks.picker | `ui.lua` |
| `<leader>tg` | live grep | snacks.picker | `ui.lua` |
| `<leader>tf` | find files | snacks.picker | `ui.lua` |
| `<leader>tr` | recent files | snacks.picker | `ui.lua` |
| `<leader>td` | diagnostics | snacks.picker | `ui.lua` |
| `<leader>tn` | notifications | snacks.picker | `ui.lua` |
| `<leader>ty` | yank-ring history | yanky | `editor.lua` |
| `s` / `S` | flash jump / treesitter jump | flash | `editor.lua` |
| `H` / `h` | bookmark: global / buffer leader | arrow.nvim | `editor.lua` |
| `q` `Q` `<C-q>` `cq` `dq` | macro: rec · play · switch slot (3: a/b/c) · edit · delete-all | recorder | `editor.lua` |
| `<leader>o` | reveal / leave file tree | snacks.explorer | `navigation.lua` |
| `<leader>y` / `<leader>Y` | yazi @ current file / cwd | yazi.nvim | `navigation.lua` |
| `<leader>p` | browser preview: markdown → markdown-preview, HTML/SVG → live-preview (same router as the tree's `o`) | — | `config/preview.lua` (map in `config/keymaps.lua`) |
| `af`/`lf` · `ac`/`lc` · `as` | text-objects: function · class · scope (inner = `l`, see ¹) | ts-textobjects | `treesitter.lua` (x, o) |
| `<leader>dd` / `<leader>ds` | diagnostics / symbols | trouble | `git.lua` |

**blink.cmp** (`coding.lua`, `default` preset): `<C-Space>` complete · `<CR>` accept · `<Tab>`/`<S-Tab>`
nav or snippet jump · `<C-e>` hide · `<C-p>`/`<C-n>` prev/next.

## nvim — LSP (on attach)

nvim 0.11 built-in defaults; `gd`/`gD` added in `.config/nvim/lua/plugins/lsp.lua`.

| Key | Action |
|---|---|
| `gd` / `gD` | definition / declaration |
| `K` | hover |
| `grr` · `gri` · `grn` · `gra` | references · implementation · rename · code action |
| `gO` | document symbols |
| `[d` / `]d` · `[D` / `]D` | prev / next · first / last diagnostic |
| `<C-s>` | signature help (insert) |

---

## ⌘ shortcuts + mouse (zsh · nvim · Claude Code)

Ghostty (`.config/ghostty/config`, Mac-only) sends each ⌘ shortcut as a private sequence
`\e[9001~`…`\e[9017~`; `.tmux.conf` maps them to `User0`–`User16`, which call
`scripts/tmux-cmdkey.sh` to give the active pane its own action. Plain bytes end to end, so they
work in the Linux box's tmux over ssh too. zsh widgets: `.config/zsh/30-interactive.zsh`; nvim
`<D-…>` maps: `…/lua/config/keymaps.lua`. ⌘V is ghostty's own paste everywhere.

"Line start" means the first non-blank everywhere except Claude Code (its `C-a` goes to column 0).
Rows marked *(raw)* aren't routed through `tmux-cmdkey.sh` — the plain key passes through tmux.

| Key | zsh (at prompt) | nvim normal | nvim insert | nvim visual | Claude Code |
|---|---|---|---|---|---|
| ⌘A | select the line | select all | select all | select all | — ¹ |
| ⌘C | copy selection (OSC 52) | — | — | copy (`"+y`) | — ¹ (drag copies) |
| ⌘X | cut selection | — | — | cut (`"+d`) | — ¹ |
| ⌘Z | undo | undo | undo | — | undo (`C-_`) |
| ⇧⌘Z | redo | redo | redo | — | — ¹ |
| ⌘← / ⌘→ | line start / end | `^` / `$` | `^` / end | `^` / `g_` | line start / end (`C-a` / `C-e`) |
| ⇧← / ⇧→ *(raw)* | start / extend selection | select `vh` / `vl` | start selection | extend by a char | — ¹ |
| ⇧⌘← / ⇧⌘→ | select to line start / end | select to `^` / `g_` | same | extend to `^` / `g_` | — ¹ |
| ⌫ *(raw)* | delete char · selection | — | delete char | delete selection | delete char |
| ⌥⌫ *(raw)* | delete word · selection | — | delete word (`<C-w>`) | — | delete word |
| ⌘⌫ | delete selection, else to line start ² | delete to line start, through the cursor char ² | delete to line start ² | delete selection | delete to line start (`C-u`) |
| ⇧⌘⌫ | delete the whole command | clear the line to its indent, insert there | same | same, for the selected lines | clear input (Esc Esc; only while idle) |
| typing / paste | replaces the selection | — | — | — | — |
| ⌘S | — | write buffer | write buffer | write buffer | — |
| ⌘F | search scrollback (tmux copy-mode; `j`/`J` next/prev; Esc cancels) | `/` | `/` | `/` | — (alternate screen, no scrollback) |
| ⌘P | — | file picker | file picker | file picker | — |
| ⌘/ | — | toggle comment | toggle comment | toggle comment | — |
| ⌘] / ⌘[ | — | indent / outdent | indent / outdent | indent / outdent (keeps selection) | — |
| click | move the cursor (tmux `MouseUp1Pane` → `@click`) | move the cursor | move the cursor | — | move the cursor |
| drag | copy + clear on release (tmux) | copy on release, stays selected | — | — | copy + clear on release (tmux takes the drag) |

¹ Claude Code's input has no selection or redo — none of its keybinding actions cover them (the
`selection:*` actions only extend a mouse selection in the fullscreen transcript).
² From the first non-blank (or inside the indent), ⌘⌫ deletes the indent instead, so a second
press clears the line. In nvim normal mode it deletes exactly what ⇧⌘← would select.

Selection keys never select a line's newline (nvim's visual mode would otherwise let ⇧→ / ⌘→
step onto it, and ⌫ would join the next line), and in nvim insert mode ⇧← / ⇧⌘← at the line
start and ⇧→ / ⇧⌘→ at its end do nothing.

**Test:** `scripts/test-keybinds.py` (Mac) drives every row above end to end — ghostty's resolved
keybinds → a real tmux client on a throwaway server running `.tmux.conf` → `tmux-cmdkey.sh` →
real zsh / nvim panes and a fake Claude Code pane — including edge cases (line start / end,
indent, empty line, multi-line input, with / without a selection) and the mouse rows. Run it
after touching any of these keys; `-k <text>` runs only the matching cases.

⌥⌫ works with either Option key: ghostty binds `alt+backspace` to `\e\x7f`, since
`macos-option-as-alt = left` only covers the left one (in ghostty the right ⌥ is the held nvim leader).
In a tmux copy-mode pane, ⌘C / ⌘X copy the selection and ⌘F searches again. In any other app
(lazygit, less, …) ⌘← / ⌘→ send Home / End, ⌘⌫ sends `C-u` and ⌘F searches the scrollback.

---

## tmux

`.tmux.conf`. Prefix = `C-Space`. fzf/popup pickers are backed by `scripts/tmux-*.sh`.
`‹pfx›` below means "press prefix, then the key".

**Panes** (colemak-dh):

| Key | Action |
|---|---|
| `‹pfx›m` `‹pfx›n` `‹pfx›e` `‹pfx›i` | select pane left / down / up / right (wraps) — in an nvim pane, nvim's splits first (the tree counts as one); moving into nvim lands on its entry-edge split; a `<leader>z`-zoomed split counts as all of nvim (moves straight to the next tmux pane, zoom kept); in a tmux-zoomed nvim pane it wraps around inside nvim (`scripts/tmux-nav.sh`) |
| `‹pfx›M` `‹pfx›N` `‹pfx›E` `‹pfx›I` | resize pane left / down / up / right (5 cells); after `M`/`I` the other columns share the change evenly |
| `‹pfx›\` / `‹pfx›-` | split right / below (inherit cwd) |
| `‹pfx›\|` / `‹pfx›_` | split left / above (inherit cwd) |
| `‹pfx›[` / `‹pfx›]` | push pane backward / forward |
| `‹pfx›0` | equal-width columns (the lazygit sidebar keeps its width, vertical stacks stay stacked) |
| `‹pfx›z` | zoom pane (toggle) |
| `‹pfx›p` / `‹pfx›P` | show pane numbers / last pane |
| `‹pfx›x` | kill pane (menu) |
| `‹pfx›@` | join pane into an fzf-picked window |

**Copy-mode** (`copy-mode-vi`, mirrors the nvim swap):

| Key | Action |
|---|---|
| `m` `n` `e` `i` | cursor left / down / up / right |
| `j` / `J` | search repeat forward / backward |
| `k` | next word-end |
| ⌘C / ⌘X · ⌘F | copy selection · search again (see [⌘ shortcuts](#-shortcuts--mouse-zsh--nvim--claude-code)) |

**Windows** (lowercase = window):

| Key | Action |
|---|---|
| `‹pfx›c` | new window (inherit cwd) |
| `‹pfx›1`…`‹pfx›9` | go to window N |
| `‹pfx›w` / `‹pfx›W` | switch window (fzf) / last window |
| `‹pfx›,` / `‹pfx›.` | previous / next window |
| `‹pfx›<` / `‹pfx›>` | push window backward / forward |
| `‹pfx›r` / `‹pfx›k` | rename / kill window (popup / menu) |
| `‹pfx›Tab` | last window |

**Sessions** (uppercase = session):

| Key | Action |
|---|---|
| `‹pfx›s` / `‹pfx›S` | switch session (fzf) / last session |
| `‹pfx›C` | new / switch session (popup) |
| `‹pfx›R` / `‹pfx›K` | rename / kill session (popup / menu) |
| `‹pfx›BTab` | last session |

**Agents / misc:**

| Key | Action |
|---|---|
| `‹pfx›a` | agent picker (fzf) |
| `‹pfx›g` | toggle the lazygit sidebar (left, focused) |
| `‹pfx›f` | fuzzy-grep scrollback across panes → jump |
| `‹pfx›y` | toggle synchronize-panes |
| `‹pfx›C-r` | reload `~/.tmux.conf` |

---

## lazygit

`Library/Application Support/lazygit/config.yml` (`keybinding:`). Mirrors the nvim swap: every
default on `m`/`n`/`e`/`i`/`h`/`j`/`k`/`l` (either case) trades with its partner.

| Key | Action | Was |
|---|---|---|
| `n` / `e` | next / previous item | `j` / `k` |
| `m` / `i` | previous / next panel | `h` / `l` |
| `N` / `E` | scroll main view down / up | `J` / `K` |
| `M` / `I` | scroll main view left / right | `H` / `L` |
| `j` / `J` | next / previous search match · main view: next / previous file | `n` / `N` |
| `j` | new (branch, stash, …) | `n` |
| `k` | edit file — in tmux, opens in the window's nvim (`scripts/tmux-lazygit.sh edit`) | `e` |
| `K` | main view: edit hunk | `E` |
| `h` · `H` | rebase options menu · merge options (files) / merge into current (branches) | `m` · `M` |
| `l` | ignore file · interactive rebase · git-flow · submodule init | `i` |
| `J` | branches: move commits to new branch | `N` |
| `k` | branches: show/hide in commit graph | `e` |
| `m` / `i` | main view: previous / next hunk | `h` / `l` |
| `H` | main view: find matching diff line | `M` |

---

## AeroSpace

`.config/aerospace/aerospace.toml`. Modifier = `alt`. Focus wraps around within the workspace.

| Key | Action |
|---|---|
| `alt-m` `alt-n` `alt-e` `alt-i` | focus window left / down / up / right |
| `alt-shift-m` `alt-shift-n` `alt-shift-e` `alt-shift-i` | join-with left / down / up / right |
| `alt-←` `alt-↓` `alt-↑` `alt-→` | move window (arrows; layout-neutral) |
| `alt--` / `alt-=` | resize smart −100 / +100 |
| `alt-1`…`alt-9` | focus workspace 1–9 |
| `alt-shift-1`…`alt-shift-9` | move window to workspace 1–9 |
| `alt-/` / `alt-,` | layout tiles / accordion |
| `alt-0` | flatten workspace tree |
| `alt-f` | fullscreen |
| `alt-r` | reload config |
