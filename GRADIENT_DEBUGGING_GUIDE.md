# Gradient Not Found - Troubleshooting Guide

## The Issue

You're seeing **"No gradients found"** or **"No module named"** errors. Here's why and how to fix it.

---

## Common Causes

### 1. **Gradients Cleared After Training Step** ✗
```python
# WRONG - Gradients are cleared after optimizer.step()
loss.backward()
optimizer.step()
trainer.get_gradients()  # ✗ EMPTY - gradients already cleared!
```

### 2. **Checking Gradients Too Late** ✗
```python
# WRONG - Gradients were cleared long ago
for epoch in range(10):
    loss.backward()
    optimizer.step()

# Later...
trainer.get_gradients()  # ✗ EMPTY
```

### 3. **Model in Eval Mode** ✗
```python
# WRONG
model.eval()  # Disables gradient computation
output = model(input_data)
loss.backward()  # ✗ No gradients!
```

### 4. **Parameters Don't Require Gradients** ✗
```python
# WRONG
for param in model.parameters():
    param.requires_grad = False  # ✗ This disables gradients!
```

---

## The Fix

### **Immediate Fix: Use Updated TitanTrainer**

The updated `TitanTrainer` class now **stores gradients** from the last training step, so you can check them anytime:

```python
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer

model = TitanMengerBrain()
trainer = TitanTrainer(model, learning_rate=0.001)

# Train one step
input_data = torch.randn(4, 8)
target_data = torch.randn(4, 8)
loss, output = trainer.train_step(input_data, target_data)

# Now you can check gradients anytime (even after optimizer.step())
trainer.get_gradients()  # ✓ Works!
```

The new `TitanTrainer` does this automatically:
- ✓ Ensures `requires_grad=True` on all parameters
- ✓ Stores gradient information after backprop
- ✓ Provides detailed gradient diagnostics

---

## What Changed in TitanTrainer

### Before (Old Code)
```python
def get_gradients(self):
    for name, param in self.model.named_parameters():
        if param.grad is not None:
            param_norm = param.grad.data.norm(2)
            print(f"  {name}: grad_norm = {param_norm.item():.6f}")
```

**Problem**: Only works if gradients still exist in `.grad` (they get cleared by `optimizer.zero_grad()`)

### After (New Code)
```python
def train_step(self, input_data, target_data):
    # ... forward, backward, clip ...
    
    # Store gradient info BEFORE optimizer clears it
    self.last_gradients = {}
    for name, param in self.model.named_parameters():
        if param.grad is not None:
            self.last_gradients[name] = param.grad.data.norm(2).item()
    
    # ... optimizer.step() clears gradients ...

def get_gradients(self):
    # Use stored gradients if available
    if self.last_gradients is not None:
        for name, grad_norm in self.last_gradients.items():
            print(f"  {name}: grad_norm = {grad_norm:.6f}")
```

**Solution**: Stores gradient norms before they're cleared, so you can check them later!

---

## Testing Gradients

### Option 1: Use the Debug Script
```bash
python3 debug_gradients.py
```

This runs 5 tests:
1. ✓ Check all parameters have `requires_grad=True`
2. ✓ Test forward pass
3. ✓ Test backward pass
4. ✓ Test trainer class
5. ✓ Test multiple training steps

### Option 2: Quick Manual Test
```python
import torch
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer

model = TitanMengerBrain()
trainer = TitanTrainer(model, learning_rate=0.001)

# One training step
x = torch.randn(4, 8)
y = torch.randn(4, 8)
loss, _ = trainer.train_step(x, y)

# Check gradients
print(f"Loss: {loss:.6f}")
trainer.get_gradients()  # Should show gradients!
```

---

## Gradient Computation Checklist

✓ All model parameters have `requires_grad=True`
```python
for param in model.parameters():
    assert param.requires_grad, "Parameter requires_grad is False!"
```

✓ Model is in training mode (for models with dropout/batchnorm)
```python
model.train()  # Enable dropout, etc.
```

✓ Gradients are checked immediately or stored
```python
loss.backward()
trainer.get_gradients()  # Check NOW (before optimizer.step())
```

✓ No tensor detaching in the forward pass
```python
# WRONG: output = output.detach()
# RIGHT: output = output (keep gradient flow)
```

✓ Loss is connected to model output
```python
loss = mse_loss(model(input), target)
loss.backward()  # Gradients flow back through model
```

---

## Expected Gradient Output

After running the trainer, you should see:

```
[GRADIENT ANALYSIS]
  Gradients from last training step:
    module.router.adapter.weight        : grad_norm = 0.001234
    module.router.adapter.bias          : grad_norm = 0.000567
    module.nodes.0.process.0.weight     : grad_norm = 0.002341
    module.nodes.0.process.0.bias       : grad_norm = 0.001234
    ...
  
  Total gradient norm: 0.045678
  Parameters with gradients: 242/242
```

**Good signs**:
- ✓ All parameters have gradients
- ✓ Gradient norms are reasonable (0.00001 to 10.0)
- ✓ No NaN or Inf values

**Bad signs**:
- ✗ No gradients found
- ✗ All gradients are zero
- ✗ NaN or Inf in gradients
- ✗ Only some parameters have gradients

---

## What Gradient Norms Mean

| Gradient Norm | Meaning |
|---|---|
| 0.0 | No learning (dead parameter) |
| 0.00001 - 0.001 | Very small gradients (slow learning) |
| 0.001 - 0.1 | Normal gradients (good!) |
| 0.1 - 1.0 | Large gradients (learning quickly) |
| > 10.0 | Too large (gradient clipping kicks in) |
| NaN / Inf | Numerical instability (reduce learning rate) |

---

## How to Use Updated TitanTrainer

```python
import torch
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer

# Create model and trainer
model = TitanMengerBrain()
trainer = TitanTrainer(model, learning_rate=0.001)

# Training loop
for epoch in range(5):
    for batch in range(10):
        x = torch.randn(8, 8)
        y = torch.randn(8, 8)
        
        # One training step
        loss, pred = trainer.train_step(x, y)
        print(f"Loss: {loss:.6f}")
    
    # Check gradients (even after many steps)
    trainer.get_gradients()
```

---

## Summary

| Before | After |
|--------|-------|
| ✗ Could only check gradients immediately after backward | ✓ Can check anytime using `trainer.get_gradients()` |
| ✗ Gradients disappeared after `optimizer.step()` | ✓ Stores gradient info from last training step |
| ✗ No guarantee all params required gradients | ✓ Forces all parameters to have `requires_grad=True` |
| ✗ No diagnostics if gradients missing | ✓ Explains why gradients are missing |

**Run this to verify everything works:**
```bash
python3 debug_gradients.py
```

**Expected output**: All 5 tests pass ✓

---

## Still Having Issues?

### If you see "No gradients found" even after fixing:

1. **Check input data is numeric**:
   ```python
   assert torch.is_tensor(input_data), "Input must be a tensor"
   assert input_data.dtype in [torch.float32, torch.float64], "Input must be float"
   ```

2. **Check loss is not zero**:
   ```python
   loss, _ = trainer.train_step(x, y)
   print(f"Loss value: {loss}")  # Should be > 0
   ```

3. **Check model output shape**:
   ```python
   output = model(torch.randn(4, 8))
   print(f"Output shape: {output.shape}")  # Should be [4, 8]
   ```

4. **Run the debug script**:
   ```bash
   python3 debug_gradients.py
   ```

---

**Last Resort**: If gradients still aren't working, run:
```bash
python3 debug_gradients.py 2>&1 | head -100
```

This will show exactly where the problem is!
