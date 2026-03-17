#!/bin/bash
cd "$(dirname "$0")"
if ! python3 -c "import pygame" 2>/dev/null; then
    echo "Installing dependencies..."
    pip3 install pygame websockets
fi
python3 game.py
