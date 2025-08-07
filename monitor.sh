#!/bin/bash

SESSION_NAME="ubot"

while true; do
    if ! screen -list | grep -q "$SESSION_NAME"; then
        echo "❌ Bot session mati! Restarting..."
        screen -dmS $SESSION_NAME bash -c 'python3 main.py; exec bash'
        echo "✅ Bot restarted at $(date)"
    else
        echo "✅ Bot running at $(date)"
    fi
    sleep 60  # Check every minute
done