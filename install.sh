#!/bin/bash
# Puts the two sound themes in your home folder. Usage: install.sh [remove]
H="$(dirname "$(readlink -f "$0")")"; D="$HOME/.local/share/sounds"
if [ "$1" = remove ]; then rm -rf "$D/SweetDay" "$D/SweetNight"; exit; fi
mkdir -p "$D"; cp -r "$H/SweetDay" "$H/SweetNight" "$D/"
