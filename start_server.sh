#!/bin/bash
cd /workspaces/Dodeca
pkill -f chatbox_server
sleep 2
python3 chatbox_server_v2.py
