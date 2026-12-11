#!/bin/bash

sudo apt update
sudo apt install libfontconfig1-dev libxcb-xfixes0-dev ncurses-term
cargo install alacritty --version 0.17.0 --locked
sudo apt remove libfontconfig1-dev libxcb-xfixes0-dev
