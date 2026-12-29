#!/bin/bash
# Plasma's day/night switch leaves sounds alone, so a small user service sets them when the theme changes.
# Usage: sound_follow.sh install | remove
U="$HOME/.config/systemd/user"; BIN="$HOME/.local/bin/sweet-sounds-follow"
if [ "$1" = remove ]; then
  systemctl --user disable --now sweet-sounds.path 2>/dev/null
  rm -f "$U/sweet-sounds.path" "$U/sweet-sounds.service" "$BIN"; systemctl --user daemon-reload
  kwriteconfig6 --notify --file kdeglobals --group Sounds --key Theme --delete; exit
fi
mkdir -p "$U" "$(dirname "$BIN")"
cat > "$BIN" <<'S'
#!/bin/bash
# Sets the Sweet Day or Sweet Night sounds to match the current global theme. Other themes are left alone.
t=$(cat "$HOME/.config/kdedefaults/package" 2>/dev/null)
case "$t" in SweetDay|SweetNight) ;; *) exit 0;; esac
[ "$(kreadconfig6 --file kdeglobals --group Sounds --key Theme)" = "$t" ] || kwriteconfig6 --notify --file kdeglobals --group Sounds --key Theme "$t"
S
chmod +x "$BIN"
printf '[Unit]\nDescription=Match system sounds to Sweet Day or Sweet Night\n\n[Service]\nType=oneshot\nExecStart=%%h/.local/bin/sweet-sounds-follow\n' > "$U/sweet-sounds.service"
printf '[Unit]\nDescription=Watch for a day or night theme change\n\n[Path]\nPathChanged=%%h/.config/kdedefaults/package\n\n[Install]\nWantedBy=default.target\n' > "$U/sweet-sounds.path"
systemctl --user daemon-reload; systemctl --user enable --now sweet-sounds.path; systemctl --user start sweet-sounds.service
