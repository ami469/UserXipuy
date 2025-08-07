#!/bin/bash

SESSION_NAME="ubot"

# Kill existing session if exists
screen -S $SESSION_NAME -X quit 2>/dev/null

# Start new session
screen -dmS $SESSION_NAME bash -c 'python3 main.py; exec bash'

echo "✅ Bot started in screen session: $SESSION_NAME"
echo "📱 Attach dengan: screen -r $SESSION_NAME"