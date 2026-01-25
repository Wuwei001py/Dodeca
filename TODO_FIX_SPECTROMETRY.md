# TODO: Fix Spectrometry Test Failures

## Issue
Test 6.4 fails with shape mismatch error:
```
mat1 and mat2 shapes cannot be multiplied (1x64 and 8x8)
```

## Root Cause
In `ColorVectorRouter.get_routing_decision()`:
- Quantum QNN output shape: (1, 64)
- `path_selector` input expected: (..., 1) due to `nn.Linear(1, 8)`

## Fix Plan
- [x] Identify the issue location in ColorVectorRouter
- [ ] Add tensor squeezing/flattening before path_selector
- [ ] Run tests to verify fix

## Files to Edit
- `quantum_spectrometry_generator.py` - Fix ColorVectorRouter path selection

## Status: IN PROGRESS

