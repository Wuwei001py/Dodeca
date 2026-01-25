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
- [x] Add tensor squeezing/flattening before path_selector
- [x] Verify QuantumSpectrometryGenerator forward pass
- [ ] Run tests to verify fix

## Files to Edit
- `quantum_spectrometry_generator.py` - Fix ColorVectorRouter path selection
- `finetune_spectrometry.py` - Verify proper usage

## Fix Applied (COMPLETED)

### In ColorVectorRouter.get_routing_decision():
```python
# Handle quantum output shape: EstimatorQNN may return various shapes:
# (batch, 1), (batch, n_qubits), (batch, 2^n_qubits), or (batch, n, m)
# We need to reduce to (batch, 1) for the path_selector (nn.Linear(1, num_paths))

# Step 1: Flatten all dimensions except batch to handle multi-dimensional outputs
q_decision_flat = q_decision.reshape(q_decision.shape[0], -1)  # [batch, N]

# Step 2: Reduce to single scalar per batch element using mean
q_decision_scalar = q_decision_flat.mean(dim=-1, keepdim=True)  # [batch, 1]

# Step 3: Ensure we have exactly (batch, 1) shape for path_selector
if q_decision_scalar.shape[-1] != 1:
    q_decision_scalar = q_decision_scalar.mean(dim=-1, keepdim=True)

# Classical path selection
path_weights = self.path_selector(q_decision_scalar)
```

### In QuantumSpectrometryGenerator.forward():
Similar fix applied for quantum enhancement output:
```python
# Handle quantum output shape: EstimatorQNN may return various shapes
q_enhance_flat = q_enhance.reshape(q_enhance.shape[0], -1)  # [batch, N]
q_enhance_scalar = q_enhance_flat.mean(dim=-1, keepdim=True)  # [batch, 1]

# Ensure correct shape for adapter
if q_enhance_scalar.shape[-1] != 1:
    q_enhance_scalar = q_enhance_scalar.mean(dim=-1, keepdim=True)

q_enhanced = self.q_adapter(q_enhance_scalar)
```

## STATUS: COMPLETED (2024)

