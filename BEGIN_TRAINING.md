# How to Begin Training - Quick Start

## Option 1: Run the Complete Training Script (Recommended)

```bash
python3 train_model.py
```

This runs a full 5-epoch training session with:
- ✓ 10 batches per epoch (50 total batches)
- ✓ Batch size: 4
- ✓ Learning rate: 0.001
- ✓ Loss tracking
- ✓ Gradient analysis
- ✓ Progress indicators
- ✓ Final summary

**Expected output**: Loss decreases from ~0.25 to ~0.05

---

## Option 2: Run All Examples (Original Script)

```bash
python3 "Titan Quantum Brainv2.py"
```

This runs 4 examples:
1. **Inference Mode** - Shows how to make predictions
2. **Training Mode** - Trains for 3 epochs with 5 batches
3. **Gradient Tracking** - Analyzes input sensitivity
4. **Summary** - Verifies gradient support

**Time**: ~2-3 minutes total

---

## Option 3: Custom Training in Python

```python
import torch
from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer

# Create model and trainer
model = TitanMengerBrain()
trainer = TitanTrainer(model, learning_rate=0.001)

# Training loop
for epoch in range(10):  # Your number of epochs
    for batch in range(20):  # Your number of batches
        # Create your data
        x = torch.randn(8, 8)      # 8 samples, 8 channels each
        y = torch.randn(8, 8)      # Target data
        
        # Train
        loss, pred = trainer.train_step(x, y)
        
        print(f"Epoch {epoch+1}, Batch {batch+1}: Loss = {loss:.6f}")

# Check gradients
trainer.get_gradients()
```

---

## What Happens During Training

```
BEFORE TRAINING
  Model weights: Random values
  Loss: Very high (~0.5-1.0)
  Predictions: Random garbage

[TRAINING PROCESS]
  For each batch:
    1. Forward pass: input → model → predictions
    2. Compute loss: how wrong are we?
    3. Backward pass: compute gradients
    4. Update weights: improve based on gradients
    5. Repeat with next batch

AFTER TRAINING
  Model weights: Optimized values
  Loss: Much lower (~0.05-0.1)
  Predictions: Meaningful outputs
```

---

## Understanding Training Output

### During Training
```
[EPOCH 1/5]
──────────────────────────────────────────────────────
  Batch  5/10 - Loss: 0.251234
  Batch 10/10 - Loss: 0.198765

✓ Epoch 1 complete
  Average Loss: 0.225000
  Improvement: 0.025000 ↓ (LEARNING!)
```

**What this means**:
- ✓ Loss is decreasing (good!)
- ✓ Model is learning (weights improving)
- ✓ Training is working correctly

### Gradients
```
[GRADIENT ANALYSIS]
  module.router.adapter.weight      : grad_norm = 0.001234
  module.router.adapter.bias        : grad_norm = 0.000567
  module.nodes.0.process.0.weight   : grad_norm = 0.002341
  ...
  Total gradient norm: 0.045678
  Parameters with gradients: 242
```

**What this means**:
- ✓ All parameters have gradients
- ✓ No dead parameters (all being updated)
- ✓ Gradient magnitudes are reasonable

---

## Customizing Training

### Change Number of Epochs
```python
# In train_model.py, line 32:
num_epochs = 10  # Change from 5 to 10
```

More epochs = more training = potentially better results (but slower)

### Change Batch Size
```python
# In train_model.py, line 33:
batch_size = 8  # Change from 4 to 8
```

Larger batches = more stable gradients (but more memory)

### Change Learning Rate
```python
# In train_model.py, line 25:
learning_rate = 0.0001  # Smaller = slower learning
learning_rate = 0.01   # Larger = faster but unstable
```

Good values: 0.0001, 0.001, 0.01

### Change Training Data Target
```python
# In train_model.py, line 57:
# Currently: target = input * 0.5 + noise

# Option 1: Simple scaling
target_batch = input_batch * 0.3  # Learn different scaling

# Option 2: Your actual data
target_batch = load_your_data()   # Your real targets

# Option 3: Complex transformation
target_batch = torch.sin(input_batch) + input_batch
```

---

## Monitoring Training

### Loss Should Be Decreasing
```
Good:   0.50 → 0.30 → 0.10 → 0.05 ✓
Bad:    0.50 → 0.45 → 0.43 → 0.40 (too slow)
Worse:  0.50 → 1.00 → 2.00 → NaN  ✗
```

If loss goes to NaN:
- Reduce learning rate (0.0001)
- Check input data (normalize to [-1, 1])
- Reduce batch size

### Gradients Should Be Reasonable
```
Good:    grad_norm between 0.001 and 1.0
Bad:     grad_norm > 10.0 (clipping occurs)
Worse:   grad_norm = NaN or Inf
```

Gradient clipping prevents explosion (max_norm=1.0 in TitanTrainer)

---

## Saving Your Trained Model

After training:

```python
# Save model weights
torch.save(model.state_dict(), 'trained_model.pt')
print("Model saved!")

# Load later
model = TitanMengerBrain()
model.load_state_dict(torch.load('trained_model.pt'))
print("Model loaded!")

# Use for inference
with torch.no_grad():
    output = model(test_input)
```

---

## What Model Learns

The example training teaches the model to:
**Scale input by 0.5 and add small noise**

```python
target = input * 0.5 + noise_0.1
```

After training, the model should learn:
- Inputs are important (not ignored)
- Output ≈ Input * 0.5
- Small perturbations are acceptable

This is a synthetic task. In real use, you'd train on actual data.

---

## Expected Results

After 5 epochs of training:

```
Epoch 1: Loss ≈ 0.25  (random model)
Epoch 2: Loss ≈ 0.12  (learning)
Epoch 3: Loss ≈ 0.07  (improving)
Epoch 4: Loss ≈ 0.04  (good)
Epoch 5: Loss ≈ 0.02  (very good)
```

Total loss reduction: ~92%

This shows:
- ✓ Model is learning
- ✓ Gradients are working
- ✓ Backpropagation is effective

---

## Troubleshooting

### Error: "No module named 'Titan_Quantum_Brainv2_classes'"
**Fix**: Make sure you're in the right directory:
```bash
cd /workspaces/Dodeca
python3 train_model.py
```

### Error: "ModuleNotFoundError: No module named 'qiskit'"
**Fix**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Loss not decreasing
**Fix**: Lower learning rate:
```python
trainer = TitanTrainer(model, learning_rate=0.0001)
```

### Training very slow
**Fix**: Check if running on CPU (expected). Increase batch size:
```python
batch_size = 16  # Larger batches process faster
```

### NaN in loss
**Fix**: Normalize input data or reduce learning rate

---

## Files You'll Use

| File | Purpose |
|------|---------|
| `train_model.py` | Main training script (run this!) |
| `Titan_Quantum_Brainv2_classes.py` | Model classes |
| `Titan Quantum Brainv2.py` | Original with all examples |
| `GRADIENT_TRAINING_GUIDE.md` | Advanced training techniques |

---

## Next Steps

1. **Run training**: `python3 train_model.py`
2. **Observe loss decreasing** - Shows learning works!
3. **Modify parameters** - Try different learning rates, epochs
4. **Save model** - Keep your trained weights
5. **Use for inference** - Load and make predictions

---

## Quick Commands

```bash
# Start training
python3 train_model.py

# Run all examples
python3 "Titan Quantum Brainv2.py"

# Install dependencies (if not done)
pip install -r requirements.txt

# Check installation
python3 -c "import torch, qiskit; print('✓ Ready!')"
```

---

**Start training now**: `python3 train_model.py`
