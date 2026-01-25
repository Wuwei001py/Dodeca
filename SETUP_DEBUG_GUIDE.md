# TITAN QUANTUM BRAIN v2 - SETUP & DEBUG GUIDE

## 📋 Overview

This guide helps you set up and debug the Titan Quantum Brain v2 - a quantum-classical hybrid neural network using Qiskit and PyTorch.

## 🚀 Quick Start

### 1. Install Dependencies

Choose ONE of these methods:

**Option A: Using requirements.txt (Recommended)**
```bash
pip install -r requirements.txt
```

**Option B: Using the installation script**
```bash
bash install_dependencies.sh
```

**Option C: Manual installation**
```bash
pip install numpy torch qiskit qiskit-aer qiskit-machine-learning pandas matplotlib scipy
```

### 2. Run Validation Tests

After installation, run the comprehensive validation suite:
```bash
python3 debug_validation_titan.py
```

This will test:
- ✓ All dependencies are installed
- ✓ Imports work correctly
- ✓ Model can be instantiated
- ✓ Forward pass works
- ✓ Batch processing works
- ✓ Gradients flow properly
- ✓ Menger Sponge topology is correct
- ✓ Output properties are valid

### 3. Run the Main Script

Once validation passes, run the main quantum brain:
```bash
python3 "Titan Quantum Brainv2.py"
```

## 📦 Required Dependencies

| Package | Purpose | Version |
|---------|---------|---------|
| **numpy** | Numerical computing | ≥1.24.0 |
| **torch** | Deep learning framework | ≥2.0.0 |
| **qiskit** | Quantum computing | ≥0.43.0 |
| **qiskit-aer** | Quantum simulator | ≥0.13.0 |
| **qiskit-machine-learning** | QML connectors | ≥0.7.0 |
| pandas | Data processing | ≥2.0.0 |
| matplotlib | Visualization | ≥3.7.0 |

## 🔧 Architecture Overview

### Components

1. **QuantumRouter** - Decision-making unit
   - Uses Qiskit quantum circuit
   - Routes data to appropriate fractal nodes
   - Implements entanglement-based routing

2. **NanoFractalNode** - Processing unit
   - 8-channel input processor
   - Neural network: Linear → SiLU → Linear
   - 20 nodes arranged in Menger Sponge topology

3. **TitanMengerBrain** - Main model
   - Orchestrates quantum routing
   - Distributes data to nodes via mixture of experts
   - Outputs processed 8-channel data

### Configuration Parameters

```python
INPUT_DIM = 8       # 8-Channel Voxel (RGB, IR, UV, Normals)
HIDDEN_DIM = 64     # Hidden layer dimension
NUM_QUBITS = 4      # Number of qubits for routing
```

## 📊 Input/Output Specifications

- **Input**: Tensor of shape `(batch_size, 8)` with float values
- **Output**: Tensor of shape `(batch_size, 8)` with processed values
- **Routing Weights**: Shape `(batch_size, 20)` - probability distribution over nodes

## 🐛 Debugging

### Common Issues

**Issue 1: ImportError for quantum packages**
```
Solution: pip install qiskit qiskit-aer qiskit-machine-learning
```

**Issue 2: PyTorch/CUDA compatibility**
```
Solution: Make sure CUDA toolkit matches your PyTorch version
         Run: python3 -c "import torch; print(torch.__version__)"
```

**Issue 3: Slow quantum circuit execution**
```
Solution: This is normal for the simulator. Consider:
         - Using fewer qubits (reduce NUM_QUBITS)
         - Using AerSimulator with noise models for faster execution
```

**Issue 4: Out of memory**
```
Solution: Reduce batch size or model size
         - Decrease INPUT_DIM or HIDDEN_DIM
         - Reduce batch size during processing
```

### Debug Script Output

The validation script (`debug_validation_titan.py`) provides:

1. **Dependency Check** - Verifies all packages are installed
2. **Import Validation** - Tests all imports work
3. **Model Structure** - Validates model instantiation
4. **Forward Pass** - Tests single data point
5. **Batch Processing** - Tests multiple batch sizes
6. **Gradient Flow** - Ensures backpropagation works
7. **Menger Topology** - Validates spatial structure
8. **Output Properties** - Checks for NaN/Inf values

## 📈 Performance Tips

1. **Use GPU**: If available, PyTorch will automatically use GPU
   ```python
   device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
   model = model.to(device)
   ```

2. **Batch Processing**: Process multiple samples at once
   ```python
   batch = torch.randn(32, 8)  # 32 samples
   output = model(batch)
   ```

3. **Inference Mode**: Disable gradients for inference
   ```python
   with torch.no_grad():
       output = model(data)
   ```

## 🔬 Physics Concepts

### Quantum Routing
- Each input is encoded onto a quantum circuit
- Entanglement creates correlations between qubits
- Measurement collapses the state to determine routing weights

### Menger Sponge Topology
- Fractal structure where nodes are arranged in 3D space
- Nodes occupy corners and edges, avoiding center and face centers
- Total of 20 active nodes from 27 positions in 3×3×3 grid

### Mixture of Experts
- Each node is a specialist ("expert") in processing certain data patterns
- Quantum router determines the importance of each expert
- Final output is a weighted combination of all expert outputs

## 📝 File Structure

```
/workspaces/Dodeca/
├── Titan Quantum Brainv2.py              # Main script (original)
├── Titan_Quantum_Brainv2_classes.py      # Extracted classes (for testing)
├── debug_validation_titan.py              # Comprehensive test suite
├── install_dependencies.sh                # Auto-install script
├── requirements.txt                       # Pip requirements
├── run_tests.py                           # Quick test runner
└── SETUP_DEBUG_GUIDE.md                   # This file
```

## 🚨 Error Codes

| Code | Meaning | Solution |
|------|---------|----------|
| 1 | Missing dependencies | Run: `pip install -r requirements.txt` |
| 2 | Import failed | Check Python version (≥3.10) |
| 3 | Model instantiation failed | Check memory and GPU availability |
| 4 | Forward pass failed | Check input shape and values |
| 5 | NaN in output | Check for numerical instability |

## 💡 Example Usage

```python
import torch
from Titan_Quantum_Brainv2_classes import TitanMengerBrain

# Initialize model
model = TitanMengerBrain()

# Create sample data (batch of 4, 8 channels)
data = torch.randn(4, 8)

# Inference
with torch.no_grad():
    output = model(data)

print(f"Input shape: {data.shape}")
print(f"Output shape: {output.shape}")
print(f"Output range: [{output.min():.4f}, {output.max():.4f}]")
```

## 📞 Support

For issues:
1. Run the validation script: `python3 debug_validation_titan.py`
2. Check the error output
3. Review the "Common Issues" section above
4. Verify all dependencies are installed: `pip list | grep -E "torch|qiskit|numpy"`

## 🎯 Next Steps

After successful setup:
1. Integrate the model into your pipeline
2. Implement training loop if needed
3. Export model for deployment
4. Monitor performance metrics

---

**Created**: January 2026  
**Framework**: PyTorch + Qiskit  
**Status**: Ready for Testing ✨
