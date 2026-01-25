#!/usr/bin/env python3
"""
DIAGNOSTIC CHECK
Check what files exist and what can be loaded
"""

import os
import json

print("\n" + "="*70)
print("DIAGNOSTIC CHECK")
print("="*70)

# Check for .pt files
print("\n[.PT FILES]")
pt_files = [f for f in os.listdir('.') if f.endswith('.pt')]
for f in pt_files:
    size = os.path.getsize(f) / 1024 / 1024
    print(f"  ✓ {f} ({size:.2f} MB)")

if not pt_files:
    print("  ✗ No .pt files found!")

# Check for JSON files
print("\n[JSON FILES]")
json_files = [f for f in os.listdir('.') if f.endswith('.json') and f != 'settings.json']
for f in json_files:
    try:
        with open(f) as file:
            data = json.load(file)
            print(f"  ✓ {f}")
    except Exception as e:
        print(f"  ✗ {f} - {str(e)[:50]}")

if not json_files:
    print("  ✗ No JSON files found!")

# Try to import components
print("\n[IMPORTS]")
try:
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain
    print("  ✓ TitanMengerBrain")
except Exception as e:
    print(f"  ✗ TitanMengerBrain - {str(e)[:50]}")

try:
    from QLM import HybridQFLM
    print("  ✓ HybridQFLM")
except Exception as e:
    print(f"  ✗ HybridQFLM - {str(e)[:50]}")

try:
    from Fractal_Packet_Driver import FractalDriver
    print("  ✓ FractalDriver")
except Exception as e:
    print(f"  ✗ FractalDriver - {str(e)[:50]}")

print("\n" + "="*70 + "\n")
