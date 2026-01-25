# Spectrometry Fix Plan

## Analysis Complete (2024)

### Issues Identified:
1. **Shape mismatch in ColorVectorRouter**: The quantum QNN output needs robust handling
2. **Training data generation**: Uses correct `INPUT_DIM` (8)
3. **Report filename**: Already correct in code

### Fixes Applied:
- [x] Verified INPUT_DIM import chain
- [x] Verified ColorVectorRouter shape handling (already fixed)
- [x] Verified QuantumSpectrometryGenerator forward pass (already fixed)
- [ ] Run test suite to confirm all tests pass

## Next Steps:
1. Run test_spectrometry.py to verify fixes
2. Run finetune_spectrometry.py to verify training works
3. Update TODO status

