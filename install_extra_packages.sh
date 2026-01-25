#!/bin/bash
# Install additional packages: qiskit-algorithms, torchvision, torchaudio

echo "Installing additional packages..."
echo ""
echo "Installing qiskit-algorithms..."
pip install qiskit-algorithms -q

echo "Installing torchvision..."
pip install torchvision -q

echo "Installing torchaudio..."
pip install torchaudio -q

echo ""
echo "✓ All packages installed successfully!"
echo ""
echo "Verifying installations..."
python3 << 'EOF'
import sys

packages = {
    'qiskit_algorithms': 'Qiskit Algorithms',
    'torchvision': 'TorchVision',
    'torchaudio': 'TorchAudio',
}

failed = []
for module, name in packages.items():
    try:
        __import__(module)
        print(f"✓ {name:25s} OK")
    except ImportError:
        print(f"✗ {name:25s} FAILED")
        failed.append(name)

if failed:
    print(f"\n{len(failed)} package(s) failed:")
    for pkg in failed:
        print(f"  - {pkg}")
    sys.exit(1)
else:
    print("\n✓ All packages verified!")
EOF
