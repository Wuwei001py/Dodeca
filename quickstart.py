python /workspaces/Dodeca/chatbox_simple.pypython3 /workspaces/Dodeca/chatbox_debug.pypython /workspaces/Dodeca/start_chatbox.py#!/usr/bin/env python3
bash /workspaces/Dodeca/run.shcd /workspaces/Dodeca && python chatbox_mini.py"""
QUICK START: Install dependencies and launch chatbox server
"""

import subprocess
import sys
import time
import os

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX - QUICK START")
print("="*70)

# Check Flask
print("\n[1] Checking Flask installation...")
try:
    import flask
    print("✓ Flask is installed")
except ImportError:
    print("✗ Flask not found. Installing...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "flask>=2.3.0", "-q"])
    print("✓ Flask installed")

# Check PyTorch
print("[2] Checking PyTorch...")
try:
    import torch
    print(f"✓ PyTorch {torch.__version__} installed")
except ImportError:
    print("✗ PyTorch not found")
    sys.exit(1)

# Check Qiskit
print("[3] Checking Qiskit...")
try:
    import qiskit
    print(f"✓ Qiskit {qiskit.__version__} installed")
except ImportError:
    print("✗ Qiskit not found")
    sys.exit(1)

# Kill any existing servers
print("\n[4] Stopping any existing servers...")
os.system("pkill -f chatbox_server")
time.sleep(2)

# Launch server
print("[5] Launching Quantum Brain Chatbox Server...\n")
print("="*70)

os.chdir("/workspaces/Dodeca")
os.system("python3 chatbox_simple.py")
