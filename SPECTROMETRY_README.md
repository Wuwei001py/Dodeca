# Quantum Augmented Spectrometry Retrieval Generator

## Overview

The **Quantum Augmented Spectrometry Retrieval Generator** is a quantum-enhanced model that uses color-based vectors to direct code flow for increased memory efficiency and processing speed. It integrates seamlessly with the Titan Quantum Brain system.

## Features

### 1. Color-Based Vector Routing
The system uses an 8-dimensional spectral vector where each component controls processing behavior:

| Channel | Range | Purpose |
|---------|-------|---------|
| Red (R) | 0-255 | Processing Intensity - Higher values = more computational resources |
| Green (G) | 0-255 | Memory Priority - Higher values = more memory allocation |
| Blue (B) | 0-255 | Retrieval Mode - Low=exact, High=fuzzy matching |
| IR | 0-255 | Pattern Matching Weight - Long-range similarity |
| UV | 0-255 | Exact Matching Weight - Short-range precision |
| NormX/Y/Z | 0-1 | Surface normals for spatial context |

### 2. Quantum Enhancement
- Uses Qiskit EstimatorQNN for quantum routing decisions
- 4-qubit quantum circuit with entanglement
- Variational layers for learned routing

### 3. Spectrum Memory Bank
- 16 memory banks indexed by spectral signatures
- Each bank optimized for specific spectral patterns
- Color-directed read/write operations

## Architecture

```
Input (Color Vector)
    ↓
ColorVectorRouter → Determines processing path
    ↓
SpectralFeatureExtractor → Extracts meaningful features
    ↓
SpectrumMemoryBank → Indexed memory operations
    ↓
Quantum Enhancement → Qiskit QNN processing
    ↓
Output Generator → Final processed output
```

## Usage

### Basic Usage

```python
from quantum_spectrometry_generator import (
    QuantumSpectrometryGenerator,
    create_spectral_vector
)

# Create generator
generator = QuantumSpectrometryGenerator(
    memory_dim=256,
    feature_dim=64,
    enable_quantum=True
)

# Create spectral vector
spectrum = create_spectral_vector(
    red=180,    # Processing intensity
    green=150,  # Memory priority
    blue=100,   # Retrieval mode
    ir=120,     # Pattern matching
    uv=80       # Exact matching
)

# Process
output, info = generator(spectrum)
```

### Text to Spectrum

```python
from quantum_spectrometry_generator import create_spectral_vector_from_text

# Convert text to spectrum based on characteristics
spectrum = create_spectral_vector_from_text("Your text here")

# Longer, complex text gets higher red (processing intensity)
# Higher vocabulary diversity gets higher green (memory priority)
```

### Unified Brain Integration

```python
from unified_spectrometry_brain import (
    UnifiedSpectrometryBrain,
    SpectrometryDriver
)

# Create unified brain
unified = UnifiedSpectrometryBrain()

# Process text with full pipeline
result = unified.process_with_spectrometry(text="Quantum AI computing")

# Use driver for simplified API
driver = SpectrometryDriver(unified)
result = driver.process_text("Your text")
```

## Files

| File | Description |
|------|-------------|
| `quantum_spectrometry_generator.py` | Core spectrometry model |
| `unified_spectrometry_brain.py` | Integration with unified brain |
| `test_spectrometry.py` | Test suite |
| `example_spectrometry.py` | Usage examples |

## Integration with QLM

The system integrates with the existing QLM (Quantum Language Model) for enhanced processing:

```python
from unified_spectrometry_brain import SpectrumQLMProcessor

qlm_processor = SpectrumQLMProcessor()
processed, info = qlm_processor(spectrum)
```

## Routing Decisions

The ColorVectorRouter makes decisions based on threshold comparisons:

- **Processing Intensity**: `red > 128` → High intensity mode
- **Memory Priority**: `green > 128` → High priority
- **Retrieval Mode**: `blue > 128` → Fuzzy, else Exact
- **Pattern Match**: `ir > 128` → Enabled
- **Exact Match**: `uv > 128` → Enabled

## Memory Banks

| Bank Range | Optimization |
|------------|--------------|
| 0-3 | High-intensity processing (Red-heavy) |
| 4-7 | High-priority memory (Green-heavy) |
| 8-11 | Fuzzy retrieval (Blue-heavy) |
| 12-15 | Pattern matching (IR/UV-heavy) |

## API Reference

### QuantumSpectrometryGenerator

```python
QuantumSpectrometryGenerator(
    memory_dim: int = 256,    # Memory dimension
    feature_dim: int = 64,    # Feature dimension
    enable_quantum: bool = True  # Enable quantum processing
)
```

**Forward pass:**
```python
output, info = generator(spectrum, query=None, write_data=None)
```

### ColorVectorRouter

```python
path_weights, routing_info = router(spectrum)
```

Returns:
- `path_weights`: Tensor [batch, num_paths] - path selection weights
- `routing_info`: Dict with processing metadata

### SpectrumMemoryBank

```python
# Read
read_output = memory.read(spectrum, query)

# Write
memory.write(spectrum, data)

# Combined
output = memory(spectrum, query, write_data=None)
```

## Performance

The color-based routing provides:
- **Faster routing** through learned threshold comparisons
- **Memory efficiency** via spectrum-indexed banks
- **Quantum advantage** for complex routing decisions
- **Scalability** through parallel memory bank access

## Next Steps

1. Run tests: `python test_spectrometry.py`
2. Try examples: `python example_spectrometry.py`
3. Integrate with existing applications
4. Fine-tune on domain-specific data

## License

Part of the Titan Quantum Brain System.

