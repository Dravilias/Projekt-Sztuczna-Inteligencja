#!/bin/sh
cd "$(dirname "$0")" || exit 1
if [ ! -d .venv ]; then
    echo "Pierwsze uruchomienie - instaluję potrzebne rzeczy, chwilę to potrwa..."
    python3 -m venv .venv || exit 1
fi
.venv/bin/python -m pip install -q -r requirements.txt
.venv/bin/python agent.py
