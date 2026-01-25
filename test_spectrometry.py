#!/usr/bin/env python3
"""
SPECTROMETRY GENERATOR TEST SUITE
=================================
Tests for color-based routing, memory retrieval, and QLM integration.
"""

import torch
import numpy as np
from datetime import datetime

print("\n" + "="*70)
print("QUANTUM SPECTROMETRY GENERATOR - TEST SUITE")
print("="*70)

# ============================================================
# TEST UTILITIES
# ============================================================

class TestColors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def test_section(name):
    print(f"\n{TestColors.HEADER}{TestColors.BOLD}")
    print("="*60)
    print(f"TEST: {name}")
    print("="*60)
    print(TestColors.ENDC)

def test_pass(test_name):
    print(f"  {TestColors.OKGREEN}✓{TestColors.ENDC} {test_name}")

def test_fail(test_name, error):
    print(f"  {TestColors.FAIL}✗{TestColors.ENDC} {test_name}")
    print(f"    {TestColors.WARNING}Error: {error}{TestColors.ENDC}")

# ============================================================
# TEST IMPORTS
# ============================================================

test_section("IMPORTING COMPONENTS")

tests_passed = 0
tests_failed = 0

try:
    from quantum_spectrometry_generator import (
        QuantumSpectrometryGenerator,
        ColorVectorRouter,
        SpectrumMemoryBank,
        SpectralFeatureExtractor,
        create_spectral_vector,
        create_spectral_vector_from_text,
        SPECTRAL_DIM
    )
    test_pass("Import QuantumSpectrometryGenerator and components")
    imports_ok = True
except Exception as e:
    test_fail("Import components", str(e))
    imports_ok = False
    tests_failed += 1

try:
    from unified_spectrometry_brain import (
        UnifiedSpectrometryBrain,
        SpectrometryDriver,
        SpectrumQLMProcessor
    )
    test_pass("Import unified brain components")
    unified_imports_ok = True
except Exception as e:
    test_fail("Import unified brain components", str(e))
    unified_imports_ok = False
    tests_failed += 1

if not imports_ok:
    print(f"\n{TestColors.FAIL}Cannot continue without imports{TestColors.ENDC}")
    exit(1)

# ============================================================
# TEST 1: COLOR VECTOR ROUTING
# ============================================================

test_section("COLOR VECTOR ROUTING TESTS")

print("\n[Test 1.1] Creating ColorVectorRouter...")
try:
    router = ColorVectorRouter(num_paths=8)
    router.eval()
    test_pass("ColorVectorRouter created successfully")
    tests_passed += 1
except Exception as e:
    test_fail("Create ColorVectorRouter", str(e))
    tests_failed += 1

print("\n[Test 1.2] Testing routing with high-intensity spectrum...")
try:
    high_intensity = create_spectral_vector(red=220, green=100, blue=100)
    path_weights, routing_info = router(high_intensity)
    
    assert path_weights.shape == (1, 8), "Path weights shape mismatch"
    assert 'processing_intensity' in routing_info, "Missing processing_intensity"
    assert routing_info['processing_intensity'] > 0.5, "High intensity should be > 0.5"
    
    test_pass(f"High-intensity routing: intensity={routing_info['processing_intensity']:.2f}")
    tests_passed += 1
except Exception as e:
    test_fail("High-intensity routing test", str(e))
    tests_failed += 1

print("\n[Test 1.3] Testing routing with high-priority memory...")
try:
    high_priority = create_spectral_vector(red=100, green=220, blue=100)
    path_weights, routing_info = router(high_priority)
    
    assert 'memory_priority' in routing_info, "Missing memory_priority"
    assert routing_info['memory_priority'] > 0.5, "High priority should be > 0.5"
    
    test_pass(f"High-priority routing: priority={routing_info['memory_priority']:.2f}")
    tests_passed += 1
except Exception as e:
    test_fail("High-priority routing test", str(e))
    tests_failed += 1

print("\n[Test 1.4] Testing fuzzy retrieval mode...")
try:
    fuzzy = create_spectral_vector(red=100, green=100, blue=220)
    path_weights, routing_info = router(fuzzy)
    
    assert routing_info['retrieval_mode'] == 'fuzzy', "Should be fuzzy mode"
    
    test_pass(f"Fuzzy retrieval mode: {routing_info['retrieval_mode']}")
    tests_passed += 1
except Exception as e:
    test_fail("Fuzzy retrieval test", str(e))
    tests_failed += 1

print("\n[Test 1.5] Testing exact match mode...")
try:
    exact = create_spectral_vector(red=100, green=100, blue=30)
    path_weights, routing_info = router(exact)
    
    assert routing_info['retrieval_mode'] == 'exact', "Should be exact mode"
    
    test_pass(f"Exact match mode: {routing_info['retrieval_mode']}")
    tests_passed += 1
except Exception as e:
    test_fail("Exact match test", str(e))
    tests_failed += 1

# ============================================================
# TEST 2: SPECTRUM MEMORY BANK
# ============================================================

test_section("SPECTRUM MEMORY BANK TESTS")

print("\n[Test 2.1] Creating SpectrumMemoryBank...")
try:
    memory = SpectrumMemoryBank(memory_dim=128, num_banks=8)
    memory.eval()
    test_pass("SpectrumMemoryBank created successfully")
    tests_passed += 1
except Exception as e:
    test_fail("Create SpectrumMemoryBank", str(e))
    tests_failed += 1

print("\n[Test 2.2] Testing bank selection based on spectrum...")
try:
    spectrum = create_spectral_vector(red=200, green=100, blue=100)
    bank_weights = memory.get_bank_for_spectrum(spectrum)
    
    assert bank_weights.shape == (1, 8), "Bank weights shape mismatch"
    assert torch.all(bank_weights >= 0), "Bank weights should be non-negative"
    assert torch.all(bank_weights <= 1), "Bank weights should be <= 1"
    assert abs(bank_weights.sum().item() - 1.0) < 0.01, "Bank weights should sum to 1"
    
    test_pass(f"Bank selection: weights sum={bank_weights.sum().item():.3f}")
    tests_passed += 1
except Exception as e:
    test_fail("Bank selection test", str(e))
    tests_failed += 1

print("\n[Test 2.3] Testing memory read operation...")
try:
    spectrum = create_spectral_vector(red=150, green=150, blue=150)
    query = torch.randn(1, 64)
    
    read_output = memory.read(spectrum, query)
    
    assert read_output.shape == (1, 128), "Read output shape mismatch"
    
    test_pass(f"Memory read: output shape={read_output.shape}")
    tests_passed += 1
except Exception as e:
    test_fail("Memory read test", str(e))
    tests_failed += 1

print("\n[Test 2.4] Testing memory write operation...")
try:
    spectrum = create_spectral_vector(red=100, green=200, blue=100)
    write_data = torch.randn(1, 128)
    
    memory.write(spectrum, write_data)
    
    test_pass("Memory write operation completed")
    tests_passed += 1
except Exception as e:
    test_fail("Memory write test", str(e))
    tests_failed += 1

# ============================================================
# TEST 3: SPECTRAL FEATURE EXTRACTOR
# ============================================================

test_section("SPECTRAL FEATURE EXTRACTOR TESTS")

print("\n[Test 3.1] Creating SpectralFeatureExtractor...")
try:
    extractor = SpectralFeatureExtractor(output_dim=64)
    extractor.eval()
    test_pass("SpectralFeatureExtractor created successfully")
    tests_passed += 1
except Exception as e:
    test_fail("Create SpectralFeatureExtractor", str(e))
    tests_failed += 1

print("\n[Test 3.2] Testing feature extraction...")
try:
    spectrum = create_spectral_vector(red=128, green=200, blue=80, ir=150, uv=100)
    features = extractor(spectrum)
    
    assert features.shape == (1, 64), f"Expected shape (1, 64), got {features.shape}"
    
    test_pass(f"Feature extraction: output shape={features.shape}")
    tests_passed += 1
except Exception as e:
    test_fail("Feature extraction test", str(e))
    tests_failed += 1

# ============================================================
# TEST 4: QUANTUM SPECTROMETRY GENERATOR
# ============================================================

test_section("QUANTUM SPECTROMETRY GENERATOR TESTS")

print("\n[Test 4.1] Creating QuantumSpectrometryGenerator...")
try:
    generator = QuantumSpectrometryGenerator(
        memory_dim=128,
        feature_dim=64,
        enable_quantum=True
    )
    generator.eval()
    test_pass("QuantumSpectrometryGenerator created successfully")
    tests_passed += 1
except Exception as e:
    test_fail("Create QuantumSpectrometryGenerator", str(e))
    tests_failed += 1

print("\n[Test 4.2] Testing full forward pass...")
try:
    spectrum = create_spectral_vector(red=160, green=180, blue=120)
    output, info = generator(spectrum)
    
    assert output.shape == (1, 64), f"Expected output shape (1, 64), got {output.shape}"
    assert 'routing' in info, "Missing routing info"
    assert 'output_norm' in info, "Missing output norm"
    
    test_pass(f"Full forward pass: output shape={output.shape}, norm={info['output_norm']:.4f}")
    tests_passed += 1
except Exception as e:
    test_fail("Full forward pass test", str(e))
    tests_failed += 1

# ============================================================
# TEST 5: TEXT TO SPECTRUM CONVERSION
# ============================================================

test_section("TEXT TO SPECTRUM CONVERSION TESTS")

print("\n[Test 5.1] Testing create_spectral_vector_from_text...")
try:
    text1 = "Quantum computing is revolutionary"
    text2 = "AI"
    text3 = "A" * 100
    
    spec1 = create_spectral_vector_from_text(text1)
    spec2 = create_spectral_vector_from_text(text2)
    spec3 = create_spectral_vector_from_text(text3)
    
    assert spec1.shape == spec2.shape == spec3.shape == (1, SPECTRAL_DIM), "Shape mismatch"
    assert spec3[0, 0].item() > spec2[0, 0].item(), "Longer text should have higher red"
    
    test_pass(f"Text to spectrum conversion: short={text2}, long={len(text3)} chars")
    tests_passed += 1
except Exception as e:
    test_fail("Text to spectrum test", str(e))
    tests_failed += 1

# ============================================================
# TEST 6: INTEGRATION TESTS
# ============================================================

if unified_imports_ok:
    test_section("INTEGRATION TESTS")
    
    print("\n[Test 6.1] Creating UnifiedSpectrometryBrain...")
    try:
        unified = UnifiedSpectrometryBrain(
            memory_dim=128,
            spec_feature_dim=64,
            enable_quantum=True
        )
        unified.eval()
        test_pass("UnifiedSpectrometryBrain created successfully")
        tests_passed += 1
    except Exception as e:
        test_fail("Create UnifiedSpectrometryBrain", str(e))
        tests_failed += 1
    
    print("\n[Test 6.2] Testing text processing pipeline...")
    try:
        result = unified.process_with_spectrometry(text="Hello quantum world")
        
        assert 'final_output' in result, "Missing final output"
        assert 'routing_info' in result, "Missing routing info"
        
        test_pass(f"Text pipeline: output shape={result['final_output'].shape}")
        tests_passed += 1
    except Exception as e:
        test_fail("Text pipeline test", str(e))
        tests_failed += 1
    
    print("\n[Test 6.3] Testing text-to-spectrum conversion...")
    try:
        spectrum = unified.text_to_spectrum("Test text")
        
        assert spectrum.shape == (1, SPECTRAL_DIM), "Spectrum shape mismatch"
        assert 0 <= spectrum[0, 0].item() <= 255, "Red channel out of range"
        assert 0 <= spectrum[0, 1].item() <= 255, "Green channel out of range"
        assert 0 <= spectrum[0, 2].item() <= 255, "Blue channel out of range"
        
        test_pass(f"Text-to-spectrum: R={spectrum[0,0]:.0f} G={spectrum[0,1]:.0f} B={spectrum[0,2]:.0f}")
        tests_passed += 1
    except Exception as e:
        test_fail("Text-to-spectrum test", str(e))
        tests_failed += 1
    
    print("\n[Test 6.4] Testing SpectrometryDriver...")
    try:
        driver = SpectrometryDriver(unified)
        result = driver.process_text("Quantum driver test")
        
        assert 'response' in result, "Missing driver response"
        
        test_pass(f"Driver response generated successfully")
        tests_passed += 1
    except Exception as e:
        test_fail("Driver test", str(e))
        tests_failed += 1

# ============================================================
# TEST SUMMARY
# ============================================================

total_tests = tests_passed + tests_failed

print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print(f"\n{TestColors.OKGREEN}Passed: {tests_passed}{TestColors.ENDC}")
print(f"{TestColors.FAIL}Failed: {tests_failed}{TestColors.ENDC}")
print(f"Total: {total_tests}")

if tests_failed == 0:
    print(f"\n{TestColors.OKGREEN}{TestColors.BOLD}ALL TESTS PASSED{TestColors.ENDC}")
else:
    print(f"\n{TestColors.FAIL}{TestColors.BOLD}SOME TESTS FAILED{TestColors.ENDC}")
    
print("\n" + "="*70)
print(f"Test completed at: {datetime.now().isoformat()}")
print("="*70)

print(f"\nTest status: {'SUCCESS' if tests_failed == 0 else 'PARTIAL'}")

