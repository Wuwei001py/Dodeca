# 🧠 TITAN QUANTUM BRAIN v2 - DEBUG & VALIDATION TOOLKIT

## 📦 What's Been Created For You

I've created a comprehensive debug, validation, and setup toolkit for your Titan Quantum Brain. Here's what you now have:

### 1. **debug_validation_titan.py** ⭐ (Main Validation Suite)
   - **Purpose**: Comprehensive testing of all components
   - **Tests**: 8 different validation checks
   - **Usage**: `python3 debug_validation_titan.py`
   - **What it checks**:
     - ✓ All dependencies installed
     - ✓ All imports work correctly
     - ✓ Model structure is valid
     - ✓ Forward pass execution
     - ✓ Batch processing (1, 4, 8, 16)
     - ✓ Gradient flow for training
     - ✓ Menger Sponge topology correctness
     - ✓ Output properties (NaN/Inf checks)

### 2. **Titan_Quantum_Brainv2_classes.py** (Refactored Model)
   - Extracted all classes for modular testing
   - Same functionality as original
   - Can be imported independently
   - Includes: `QuantumRouter`, `NanoFractalNode`, `TitanMengerBrain`

### 3. **install_dependencies.py** (Dependency Installer)
   - **Purpose**: Install all required packages
   - **Cross-platform**: Works on Windows, macOS, Linux
   - **Usage**: `python3 install_dependencies.py`
   - **Installs**:
     - PyTorch (deep learning)
     - NumPy (numerical computing)
     - Qiskit (quantum computing)
     - Qiskit Aer (quantum simulator)
     - Qiskit ML (quantum-classical connectors)
     - Optional: matplotlib, pandas, scipy

### 4. **requirements.txt** (Pip Requirements)
   - **Purpose**: Standard Python requirements file
   - **Usage**: `pip install -r requirements.txt`
   - **Alternative method** for installing dependencies

### 5. **install_dependencies.sh** (Bash Installer)
   - Bash-based installation script
   - For Linux/macOS users
   - Usage: `bash install_dependencies.sh`

### 6. **SETUP_DEBUG_GUIDE.md** (Comprehensive Documentation)
   - Complete setup instructions
   - Architecture overview
   - Debugging guide
   - Common issues & solutions
   - Performance tips
   - Physics concepts explained

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
# Choose ONE of these:
python3 install_dependencies.py          # Recommended (cross-platform)
# OR
pip install -r requirements.txt
# OR
bash install_dependencies.sh             # Linux/macOS only
```

### Step 2: Run Validation
```bash
python3 debug_validation_titan.py
```

This will test everything and show you exactly what works and what needs attention.

### Step 3: Run Your Model
```bash
python3 "Titan Quantum Brainv2.py"
```

## 📊 What the Validation Script Provides

The validation script gives you detailed output like:

```
============================================================
  STEP 1: DEPENDENCY CHECK
============================================================
✓ torch                        -> PyTorch - Deep Learning Framework
✓ numpy                        -> NumPy - Numerical Computing
✓ qiskit                       -> Qiskit - Quantum Computing
...
```

And detailed statistics at the end:

```
VALIDATION SUMMARY
================

✓ PASS - Dependency Check
✓ PASS - Import Validation
✓ PASS - Model Structure
✓ PASS - Forward Pass
✓ PASS - Batch Processing
✓ PASS - Gradient Flow
✓ PASS - Menger Topology
✓ PASS - Output Properties

ALL VALIDATION TESTS PASSED! ✨
```

## 🔧 Architecture Components

### QuantumRouter
- **Role**: Decision-making quantum circuit
- **Qubits**: 4 (configurable)
- **Function**: Routes data to appropriate fractal nodes
- **Output**: Probability distribution over 20 nodes

### NanoFractalNode (×20 nodes)
- **Role**: Individual processing unit
- **Structure**: Linear(8→64) → SiLU → Linear(64→8)
- **Arrangement**: Menger Sponge fractal topology
- **Input/Output**: 8-channel data

### TitanMengerBrain (Main Model)
- **Role**: Orchestrates everything
- **Components**: Quantum router + 20 nodes + output gate
- **Topology**: Menger Sponge Level 1 (20/27 active nodes)
- **Processing**: Mixture of Experts via quantum routing

## 📋 Dependency List

| Package | Purpose | Required? |
|---------|---------|-----------|
| torch | Deep learning | **Yes** |
| numpy | Numerical computing | **Yes** |
| qiskit | Quantum framework | **Yes** |
| qiskit-aer | Quantum simulator | **Yes** |
| qiskit-machine-learning | QML connectors | **Yes** |
| pandas | Data handling | Optional |
| matplotlib | Visualization | Optional |
| scipy | Scientific computing | Optional |

## 🐛 Troubleshooting

### Issue: ImportError when running validation
**Solution**: Run the dependency installer first
```bash
python3 install_dependencies.py
```

### Issue: "No module named 'qiskit'"
**Solution**: Install Qiskit
```bash
pip install qiskit qiskit-aer qiskit-machine-learning
```

### Issue: CUDA/GPU compatibility
**Solution**: Ensure CUDA matches your PyTorch version
```bash
python3 -c "import torch; print(torch.cuda.is_available())"
```

### Issue: Slow quantum simulation
**Note**: This is normal for quantum simulators. For speed:
- Use fewer qubits (reduce NUM_QUBITS)
- Process smaller batches
- Use GPU if available

## 📁 File Structure After Setup

```
/workspaces/Dodeca/
├── Titan Quantum Brainv2.py                    (Original - unchanged)
├── Titan_Quantum_Brainv2_classes.py            (Refactored for testing)
├── debug_validation_titan.py                   (Main validation suite)
├── install_dependencies.py                     (Python installer)
├── install_dependencies.sh                     (Bash installer)
├── requirements.txt                            (Pip requirements)
├── run_tests.py                                (Quick test runner)
├── SETUP_DEBUG_GUIDE.md                        (Detailed documentation)
└── DEBUG_VALIDATION_TOOLKIT_README.md           (This file)
```

## 💡 Example Usage

```python
import torch
from Titan_Quantum_Brainv2_classes import TitanMengerBrain

# Initialize the model
model = TitanMengerBrain()

# Create input data (batch_size=4, channels=8)
input_data = torch.randn(4, 8)

# Process through the model
with torch.no_grad():
    output = model(input_data)

print(f"Input shape:  {input_data.shape}")   # torch.Size([4, 8])
print(f"Output shape: {output.shape}")       # torch.Size([4, 8])
```

## 🎯 Next Steps

1. **Install dependencies**
   ```bash
   python3 install_dependencies.py
   ```

2. **Validate everything**
   ```bash
   python3 debug_validation_titan.py
   ```

3. **Use the model**
   ```bash
   python3 "Titan Quantum Brainv2.py"
   ```

4. **Integrate into your project**
   - Import from `Titan_Quantum_Brainv2_classes.py`
   - Or modify the original file as needed

## 📞 File Descriptions

| File | Type | Purpose |
|------|------|---------|
| debug_validation_titan.py | Script | Comprehensive validation suite |
| Titan_Quantum_Brainv2_classes.py | Module | Importable model classes |
| install_dependencies.py | Script | Cross-platform dependency installer |
| install_dependencies.sh | Script | Bash-based installer |
| requirements.txt | Config | Standard pip requirements file |
| SETUP_DEBUG_GUIDE.md | Docs | Detailed setup & debug guide |
| DEBUG_VALIDATION_TOOLKIT_README.md | Docs | This file |

## ✨ Key Features

✅ **Comprehensive Testing** - 8 different validation checks  
✅ **Cross-Platform** - Works on Windows, macOS, Linux  
✅ **Detailed Output** - Color-coded, easy-to-read results  
✅ **Error Detection** - Catches NaN, Inf, shape mismatches  
✅ **Performance Metrics** - Statistics for outputs  
✅ **Gradient Validation** - Ensures training-readiness  
✅ **Topology Verification** - Confirms Menger Sponge structure  

## 🎓 Learning Resources

- **Physics Concepts**: See SETUP_DEBUG_GUIDE.md
- **Architecture Details**: See Titan_Quantum_Brainv2_classes.py comments
- **Qiskit Tutorial**: https://qiskit.org/
- **PyTorch Documentation**: https://pytorch.org/

---

**Created**: January 2026  
**Status**: Ready for Testing ✨  
**Version**: v2.0 with Debug Toolkit

**Start here**: `python3 install_dependencies.py`
