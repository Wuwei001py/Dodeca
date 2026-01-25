#!/usr/bin/env python3
"""
CHATBOX SETUP
Install Flask and run the chatbox server
"""

import subprocess
import sys

print("\n" + "="*70)
print("QUANTUM BRAIN CHATBOX - SETUP")
print("="*70)

# Check if Flask is installed
try:
    import flask
    print("\n✓ Flask already installed")
except ImportError:
    print("\n[INSTALLING FLASK]")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
    print("✓ Flask installed")

print("\n" + "="*70)
print("✨ SETUP COMPLETE")
print("="*70)

print("\n[TO START THE CHATBOX]")
print("\n  python chatbox_server.py")

print("\n[THEN OPEN IN BROWSER]")
print("\n  http://localhost:5000")

print("\n[FEATURES]")
print("  • Chat with Quantum Brain")
print("  • Real-time energy metrics")
print("  • Quantum state visualization")
print("  • Save conversations")
print("  • View statistics")

print("\n" + "="*70 + "\n")
