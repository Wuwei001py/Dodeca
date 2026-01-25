#!/usr/bin/env python3
"""
QUANTUM SPECTROMETRY GENERATOR - EXAMPLE USAGE
===============================================
Demonstrates how to use the Quantum Augmented Spectrometry Retrieval Generator
with the unified quantum brain system.

Features demonstrated:
1. Color vector creation and manipulation
2. Color-directed code flow routing
3. Spectrum memory bank operations
4. Integration with unified brain
5. Text-to-spectrum conversion

Author: Titan Quantum Brain System
"""

import torch
from datetime import datetime

print("\n" + "="*70)
print("QUANTUM SPECTROMETRY GENERATOR - EXAMPLE USAGE")
print("="*70)

# ============================================================
# EXAMPLE 1: BASIC SPECTROMETRY GENERATOR
# ============================================================

print("\n" + "-"*70)
print("EXAMPLE 1: Basic Spectrometry Generator")
print("-"*70)

from quantum_spectrometry_generator import (
    QuantumSpectrometryGenerator,
    ColorVectorRouter,
    SpectrumMemoryBank,
    create_spectral_vector,
    create_spectral_vector_from_text
)

# Create the generator
print("\n[1.1] Creating QuantumSpectrometryGenerator...")
generator = QuantumSpectrometryGenerator(
    memory_dim=256,
    feature_dim=64,
    enable_quantum=True
)
generator.eval()
print("  ✓ Generator created")

# Create a spectral vector manually
print("\n[1.2] Creating spectral vector manually...")
spectrum = create_spectral_vector(
    red=180,      # Processing intensity (0-255)
    green=150,    # Memory priority (0-255)
    blue=100,     # Retrieval mode (0-255)
    ir=120,       # Pattern matching (0-255)
    uv=80         # Exact matching (0-255)
)
print(f"  Spectrum shape: {spectrum.shape}")
print(f"  R={spectrum[0,0].item():.0f} G={spectrum[0,1].item():.0f} B={spectrum[0,2].item():.0f}")
print(f"  IR={spectrum[0,3].item():.0f} UV={spectrum[0,4].item():.0f}")

# Process through generator
print("\n[1.3] Processing through generator...")
output, info = generator(spectrum)
print(f"  Output shape: {output.shape}")
print(f"  Output norm: {info['output_norm']:.4f}")
print(f"  Routing mode: {info['routing']['retrieval_mode']}")
print(f"  Processing intensity: {info['routing']['processing_intensity']:.2f}")

# ============================================================
# EXAMPLE 2: COLOR-BASED ROUTING
# ============================================================

print("\n" + "-"*70)
print("EXAMPLE 2: Color-Based Routing")
print("-"*70)

# Create router
router = ColorVectorRouter(num_paths=8)

# Different color combinations for different routing
print("\n[2.1] Testing different color combinations...")

# High intensity (red-heavy)
high_intensity = create_spectral_vector(red=220, green=100, blue=100)
_, routing = router(high_intensity)
print(f"  High Intensity: intensity={routing['processing_intensity']:.2f}, "
      f"mode={routing['retrieval_mode']}")

# High priority (green-heavy)
high_priority = create_spectral_vector(red=100, green=220, blue=100)
_, routing = router(high_priority)
print(f"  High Priority: priority={routing['memory_priority']:.2f}, "
      f"exact_match={routing['exact_match_enabled']}")

# Fuzzy mode (blue-heavy)
fuzzy = create_spectral_vector(red=100, green=100, blue=220)
_, routing = router(fuzzy)
print(f"  Fuzzy Mode: mode={routing['retrieval_mode']}, "
      f"pattern_match={routing['pattern_match_enabled']}")

# Pattern matching (IR-heavy)
pattern = create_spectral_vector(red=100, green=100, blue=100, ir=200, uv=50)
_, routing = router(pattern)
print(f"  Pattern Matching: pattern={routing['pattern_match_enabled']}, "
      f"exact={routing['exact_match_enabled']}")

# ============================================================
# EXAMPLE 3: SPECTRUM MEMORY BANK
# ============================================================

print("\n" + "-"*70)
print("EXAMPLE 3: Spectrum Memory Bank")
print("-"*70)

# Create memory bank
memory = SpectrumMemoryBank(memory_dim=128, num_banks=8)
print("\n[3.1] Created SpectrumMemoryBank with 8 banks")

# Write data to memory based on spectrum
print("\n[3.2] Writing to memory...")
spectrum = create_spectral_vector(red=150, green=180, blue=120)
write_data = torch.randn(1, 128)
memory.write(spectrum, write_data)
print(f"  Wrote data with norm={write_data.norm().item():.4f}")

# Read from memory
print("\n[3.3] Reading from memory...")
query = torch.randn(1, 64)
read_data = memory.read(spectrum, query)
print(f"  Read data shape: {read_data.shape}")
print(f"  Read data norm: {read_data.norm().item():.4f}")

# ============================================================
# EXAMPLE 4: TEXT TO SPECTRUM CONVERSION
# ============================================================

print("\n" + "-"*70)
print("EXAMPLE 4: Text to Spectrum Conversion")
print("-"*70)

texts = [
    "AI",
    "Machine Learning",
    "Quantum computing neural networks artificial intelligence",
    "A" * 200
]

print("\n[4.1] Converting text to spectral vectors...")
for text in texts:
    spectrum = create_spectral_vector_from_text(text)
    print(f"\n  Text: '{text[:30]}{'...' if len(text) > 30 else ''}'")
    print(f"  Length: {len(text)} chars")
    print(f"  Spectrum: R={spectrum[0,0]:.0f} G={spectrum[0,1]:.0f} B={spectrum[0,2]:.0f}")
    print(f"           IR={spectrum[0,3]:.0f} UV={spectrum[0,4]:.0f}")

# ============================================================
# EXAMPLE 5: UNIFIED BRAIN INTEGRATION
# ============================================================

print("\n" + "-"*70)
print("EXAMPLE 5: Unified Brain Integration")
print("-"*70)

from unified_spectrometry_brain import (
    UnifiedSpectrometryBrain,
    SpectrometryDriver
)

print("\n[5.1] Creating UnifiedSpectrometryBrain...")
unified = UnifiedSpectrometryBrain(
    memory_dim=256,
    spec_feature_dim=64,
    enable_quantum=True
)
unified.eval()
print("  ✓ Unified brain created")

# Process text with full pipeline
print("\n[5.2] Processing text with full spectrometry pipeline...")
result = unified.process_with_spectrometry(text="Quantum AI computing")
print(f"  Input: 'Quantum AI computing'")
print(f"  Routing mode: {result['routing_info']['retrieval_mode']}")
print(f"  Processing intensity: {result['routing_info']['processing_intensity']:.2f}")
print(f"  Output shape: {result['final_output'].shape}")

# Use driver
print("\n[5.3] Using SpectrometryDriver...")
driver = SpectrometryDriver(unified)
driver_result = driver.process_text("Test quantum spectrum")
print(f"  Driver response: {driver_result['response']}")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "="*70)
print("EXAMPLE USAGE COMPLETE")
print("="*70)

print("\nKEY CONCEPTS DEMONSTRATED:")
print("  1. Color vectors control processing flow")
print("  2. Red channel = Processing intensity")
print("  3. Green channel = Memory priority")
print("  4. Blue channel = Retrieval mode (exact/fuzzy)")
print("  5. IR/UV channels = Pattern/exact matching")
print("  6. SpectrumMemoryBank indexes by color")
print("  7. Quantum enhancement via Qiskit QNN")

print("\nAPI SUMMARY:")
print("  create_spectral_vector(r, g, b, ir, uv) - Manual vector")
print("  create_spectral_vector_from_text(text) - Auto from text")
print("  generator(spectrum) - Full processing")
print("  router(spectrum) - Get routing decision")
print("  memory.read(spectrum, query) - Read memory")
print("  memory.write(spectrum, data) - Write memory")

print("\n" + "="*70)
print(f"Examples completed at: {datetime.now().isoformat()}")
print("="*70 + "\n")

