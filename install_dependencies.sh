#!/bin/bash

# TITAN QUANTUM BRAIN v2 - DEPENDENCY INSTALLATION SCRIPT
# Installs all required libraries for the quantum neural network

set -e  # Exit on error

echo "╔════════════════════════════════════════════════════════════╗"
echo "║   TITAN QUANTUM BRAIN v2 - DEPENDENCY INSTALLER            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}[1/6]${NC} Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo -e "${GREEN}✓${NC} Python $PYTHON_VERSION found"
echo ""

echo -e "${YELLOW}[2/6]${NC} Upgrading pip, setuptools, and wheel..."
python3 -m pip install --upgrade pip setuptools wheel -q
echo -e "${GREEN}✓${NC} Build tools upgraded"
echo ""

echo -e "${YELLOW}[3/6]${NC} Installing core dependencies..."
echo "   - NumPy (numerical computing)"
echo "   - PyTorch (deep learning framework)"
python3 -m pip install numpy torch -q
echo -e "${GREEN}✓${NC} Core dependencies installed"
echo ""

echo -e "${YELLOW}[4/6]${NC} Installing Qiskit (quantum computing framework)..."
echo "   - qiskit (core)"
echo "   - qiskit-aer (simulator)"
echo "   - qiskit-machine-learning (ML connectors)"
python3 -m pip install qiskit qiskit-aer qiskit-machine-learning -q
echo -e "${GREEN}✓${NC} Qiskit packages installed"
echo ""

echo -e "${YELLOW}[5/6]${NC} Installing optional dependencies..."
echo "   - matplotlib (visualization)"
echo "   - pandas (data handling)"
python3 -m pip install matplotlib pandas -q
echo -e "${GREEN}✓${NC} Optional dependencies installed"
echo ""

echo -e "${YELLOW}[6/6]${NC} Verifying installations..."
python3 << 'EOF'
import sys

packages = {
    'torch': 'PyTorch',
    'numpy': 'NumPy',
    'qiskit': 'Qiskit',
    'qiskit_aer': 'Qiskit Aer',
    'qiskit_machine_learning': 'Qiskit ML',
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
    print(f"\n{len(failed)} package(s) failed to install:")
    for pkg in failed:
        print(f"  - {pkg}")
    sys.exit(1)
else:
    print("\n✓ All packages verified successfully!")
EOF

if [ $? -ne 0 ]; then
    echo ""
    echo -e "${RED}✗ Some packages failed verification${NC}"
    exit 1
fi

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║        INSTALLATION COMPLETE! ✨                           ║"
echo "║                                                            ║"
echo "║  Run the validation script:                               ║"
echo "║    python3 debug_validation_titan.py                      ║"
echo "║                                                            ║"
echo "║  Or run the main script:                                  ║"
echo "║    python3 'Titan Quantum Brainv2.py'                     ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
