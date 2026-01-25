#!/usr/bin/env python
"""
Diagnose what's wrong
"""

import sys
print("Python: {0}".format(sys.version))

# Test each import separately
print("\n1. Testing Flask...")
try:
    from flask import Flask
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))
    sys.exit(1)

print("2. Testing render_template...")
try:
    from flask import render_template
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))
    sys.exit(1)

print("3. Testing request/jsonify...")
try:
    from flask import request, jsonify
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))
    sys.exit(1)

print("4. Testing torch...")
try:
    import torch
    print("   OK")
except Exception as e:
    print("   WARNING: {0}".format(e))

print("5. Testing json...")
try:
    import json
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))

print("6. Testing datetime...")
try:
    from datetime import datetime
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))

print("7. Testing random...")
try:
    import random
    print("   OK")
except Exception as e:
    print("   ERROR: {0}".format(e))

print("\nAll imports OK - Server should work")
