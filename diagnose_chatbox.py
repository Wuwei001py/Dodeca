#!/usr/bin/env python3
"""
CHATBOX DIAGNOSTIC
Check what's causing the error
"""

import sys
import os

print("\n" + "="*70)
print("CHATBOX DIAGNOSTIC")
print("="*70)

# Check Flask
print("\n[CHECKING FLASK]")
try:
    import flask
    print("✓ Flask installed")
except ImportError:
    print("✗ Flask NOT installed - run: pip install flask")
    sys.exit(1)

# Check torch
print("\n[CHECKING PYTORCH]")
try:
    import torch
    print(f"✓ PyTorch installed (version {torch.__version__})")
except ImportError:
    print("✗ PyTorch NOT installed")
    sys.exit(1)

# Check models
print("\n[CHECKING MODEL FILES]")
models_to_check = [
    'unified_quantum_brain.pt',
    'brain_finetuned.pt',
    'model.pt'
]

model_found = False
for model in models_to_check:
    if os.path.exists(model):
        size = os.path.getsize(model) / 1024 / 1024
        print(f"✓ {model} ({size:.2f} MB)")
        model_found = True
        break

if not model_found:
    print("⚠ No model files found - brain will use fresh initialization")

# Check quantum imports
print("\n[CHECKING QUANTUM COMPONENTS]")
try:
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, INPUT_DIM
    print("✓ Quantum Brain imported")
except Exception as e:
    print(f"✗ Quantum Brain error: {e}")
    sys.exit(1)

try:
    from QLM import HybridQFLM, N_QUBITS
    print("✓ QLM imported")
except Exception as e:
    print(f"✗ QLM error: {e}")
    sys.exit(1)

# Check templates
print("\n[CHECKING TEMPLATES]")
if os.path.exists('templates/chatbox.html'):
    print("✓ chatbox.html found")
else:
    print("✗ chatbox.html NOT found - create templates/ directory")
    sys.exit(1)

# Test instantiation
print("\n[TESTING INSTANTIATION]")
try:
    brain = TitanMengerBrain()
    print("✓ Brain instantiated")
except Exception as e:
    print(f"✗ Brain instantiation failed: {e}")
    sys.exit(1)

try:
    qlm = HybridQFLM()
    print("✓ QLM instantiated")
except Exception as e:
    print(f"✗ QLM instantiation failed: {e}")
    sys.exit(1)

# Test text encoding
print("\n[TESTING TEXT ENCODING]")
try:
    import torch
    
    class TestEncoder(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.embedding = torch.nn.Embedding(256, 64)
            self.fc = torch.nn.Linear(64, INPUT_DIM)
        
        def forward(self, text):
            char_indices = torch.tensor([ord(c) for c in text], dtype=torch.long)
            if len(char_indices) == 0:
                return torch.randn(1, INPUT_DIM)
            embedded = self.embedding(char_indices)
            avg_embedded = embedded.mean(dim=0, keepdim=True)
            return torch.tanh(self.fc(avg_embedded))
    
    encoder = TestEncoder()
    result = encoder("test")
    print(f"✓ Text encoding works (output shape: {result.shape})")
except Exception as e:
    print(f"✗ Text encoding failed: {e}")
    sys.exit(1)

# Test inference
print("\n[TESTING INFERENCE]")
try:
    with torch.no_grad():
        test_input = torch.randn(1, INPUT_DIM)
        brain_out = brain(test_input)
        print(f"✓ Brain inference works (output shape: {brain_out.shape})")
except Exception as e:
    print(f"✗ Brain inference failed: {e}")
    sys.exit(1)

try:
    with torch.no_grad():
        test_input = torch.randn(1, 512)
        qlm_out = qlm(test_input)
        print(f"✓ QLM inference works (output shape: {qlm_out.shape})")
except Exception as e:
    print(f"✗ QLM inference failed: {e}")
    sys.exit(1)

# All checks passed
print("\n" + "="*70)
print("✨ ALL CHECKS PASSED")
print("="*70)

print("\n[TO START CHATBOX]")
print("  python chatbox_server.py")
print("\n[THEN OPEN BROWSER]")
print("  http://localhost:5000")
print("\n" + "="*70 + "\n")
