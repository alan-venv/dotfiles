#!/bin/sh

"$HOME/.cargo/bin/alacritty" "$@" &
alacritty_pid=$!

# Activate the window that belongs to this Alacritty process.
attempt=0
while [ "$attempt" -lt 50 ]; do
    window_id=$(wmctrl -lp | awk -v pid="$alacritty_pid" '$3 == pid { print $1; exit }')
    if [ -n "$window_id" ] && wmctrl -ia "$window_id"; then
        exit 0
    fi

    if ! kill -0 "$alacritty_pid" 2>/dev/null; then
        wait "$alacritty_pid"
        exit "$?"
    fi

    attempt=$((attempt + 1))
    sleep 0.1
done
