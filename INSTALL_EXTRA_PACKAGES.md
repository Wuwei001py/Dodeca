# Quick Installation Commands for Additional Packages

## Install qiskit-algorithms, torchvision, and torchaudio

Choose ONE of these options:

### Option 1: Using the Python script (Recommended)
```bash
python3 install_extra_packages.py
```

### Option 2: Using the Bash script
```bash
bash install_extra_packages.sh
```

### Option 3: Direct pip installation (One command)
```bash
pip install qiskit-algorithms torchvision torchaudio
```

### Option 4: Individual installations
```bash
pip install qiskit-algorithms
pip install torchvision
pip install torchaudio
```

## Verify Installation

After installation, verify the packages work:

```python
import qiskit_algorithms
import torchvision
import torchaudio
print("✓ All packages imported successfully!")
```

## What Each Package Does

- **qiskit-algorithms** - Quantum algorithms library for Qiskit (VQE, QAOA, etc.)
- **torchvision** - Computer vision utilities for PyTorch (image processing, pretrained models)
- **torchaudio** - Audio processing utilities for PyTorch (audio loading, transforms, effects)

## Sizes (Approximate)

- qiskit-algorithms: ~50 MB
- torchvision: ~500 MB
- torchaudio: ~300 MB

**Total: ~850 MB additional**

## Already Installed (From Previous Steps)

- torch (PyTorch) - ~2 GB
- numpy
- qiskit
- qiskit-aer
- qiskit-machine-learning
- pandas
- matplotlib
- scipy
