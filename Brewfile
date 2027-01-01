# file location: ${HOME}/dots-macos/Brewfile
# Usage: brew bundle install --file=~/dots-macos/Brewfile

# Install all casks to /Applications and adopt any existing app already present
cask_args appdir: "/Applications", fontdir: "/Library/Fonts", adopt: true

# ---- Taps ----
tap "coder/coder", trusted: true
tap "felixkratz/formulae", trusted: true
tap "haimgel/tools", trusted: true
tap "hashicorp/tap", trusted: true
tap "jandedobbeleer/oh-my-posh", trusted: true
tap "nikitabobko/tap", trusted: true
tap "noahelhadedy/tap", trusted: true

# ---- Formulae ----
brew "aria2"
brew "astroterm"
brew "awscli"
brew "black"
brew "btop"
brew "cbonsai"
brew "chafa"
brew "curl"
brew "duti"
brew "epubcheck"
brew "eza"
brew "fd"
brew "felixkratz/formulae/borders", trusted: true
brew "ffmpeg"
brew "fzf"
brew "gh"
brew "ghostscript"
brew "git-crypt"
brew "git-extras"
brew "git-lfs"
brew "git"
brew "glow"
brew "go-task"
brew "go"
brew "grep"
brew "grpcurl"
brew "haimgel/tools/display_switch", trusted: true, start_service: true
brew "hashicorp/tap/nomad", trusted: true
brew "hashicorp/tap/vault", trusted: true
brew "imagemagick"
brew "jandedobbeleer/oh-my-posh/oh-my-posh", trusted: true
brew "jq"
brew "lazygit"
brew "libtiff"
brew "luarocks"
brew "m1ddc"
brew "neovim"
brew "openjdk"
brew "php"
brew "poppler"
brew "prettier"
brew "protobuf"
brew "resvg"
brew "ripgrep"
brew "rsync"
brew "ruby"
brew "ruff"
brew "rustup"
brew "sd"
brew "sevenzip"
brew "stow"
brew "tectonic"
brew "temporal"
brew "tlrc"
brew "tmux"
brew "topgrade"
brew "trash"
brew "tree-sitter-cli"
brew "tree-sitter"
brew "tree"
brew "uv"
brew "watchman"
brew "wget"
brew "yazi"
brew "yt-dlp"
brew "zoxide"

# ---- Casks ----
cask "alcove"
cask "aldente"
cask "alfred"
cask "alt-tab"
cask "appcleaner"
cask "asana"
cask "bettertouchtool"
cask "bitwarden"
cask "blackhole-2ch"
cask "calibre"
cask "clop"
cask "coder/coder/coder-desktop"
cask "discord"
cask "noahelhadedy/tap/double-shot"
cask "finicky"
cask "font-jetbrains-mono-nerd-font"
cask "ghostty"
cask "git-credential-manager"
cask "google-gemini"
cask "grok-build-app"
cask "iina"
cask "istherenet"
cask "karabiner-elements"
cask "keyboardcleantool"
cask "kindle-comic-converter"
cask "kitty"
cask "linearmouse"
cask "lookaway"
cask "miniconda"
cask "monitorcontrol"
cask "nikitabobko/tap/aerospace"
cask "obsidian"
cask "postman-agent"
cask "shottr"
cask "spotify"
cask "steam"
cask "wechat"
cask "wootility"

# ---- Intentionally NOT casks (installed manually) ----
# Flaky as brew casks — prefer direct install:
#   docker (Docker Desktop), lghub (Logitech G Hub), tencent-meeting
# Company-managed via Jamf (don't let brew own these):
#   1password, claude, google-chrome, visual-studio-code, zoom, rider
# App Store purchases — the cask is a direct-download build that would
# require repurchase:
#   yoink (Yoink 2)
