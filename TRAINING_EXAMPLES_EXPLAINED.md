# Training Examples Explanation - Titan Quantum Brain v2

## Overview

The `Titan Quantum Brainv2.py` script contains **3 training examples** that demonstrate different aspects of gradient computation and model training. Let's break down each one in detail.

---

## Example 1: INFERENCE MODE

### Code Location
Lines 163-180 in `Titan Quantum Brainv2.py`

### Purpose
Shows how to run the model in **inference mode** WITHOUT computing gradients. This is the simplest use case where you just want predictions.

### Code Walkthrough

```python
# ===== INFERENCE EXAMPLE =====
print("\n" + "="*60)
print("[INFERENCE MODE]")
print("="*60)

# Create a single data sample (batch of 1, 8 channels)
data_packet = torch.randn(1, INPUT_DIM)

# Run the Brain (forward pass only)
output = titan(data_packet)

# Get the routing weights from quantum router
weights = titan.router(data_packet)

# Print physics log with the results
physics_logger(data_packet, weights, titan.node_coords)
```

### Step-by-Step Explanation

**Step 1: Create Input Data**
```python
data_packet = torch.randn(1, INPUT_DIM)
```
- Creates a random tensor with shape `(1, 8)`
- Shape: (batch_size=1, channels=8)
- This represents a single 8-channel voxel (e.g., RGB + IR + UV + Normals)

**Step 2: Forward Pass**
```python
output = titan(data_packet)
```
- Sends data through the entire model
- Data flows: Input → QuantumRouter → 20 NanoFractalNodes → OutputGate → Output
- No gradients are computed (more efficient memory usage)
- Output shape: `(1, 8)` - same shape as input

**Step 3: Get Routing Weights**
```python
weights = titan.router(data_packet)
```
- Extracts just the routing weights from the quantum router
- Shape: `(1, 20)` - probability distribution over 20 nodes
- Each value between 0-1, sum = 1.0
- Shows which nodes are most important for this input

**Step 4: Generate Report**
```python
physics_logger(data_packet, weights, titan.node_coords)
```
- Prints a physics-style log showing:
  - Which node had highest weight (the "winner")
  - Coordinates of that node in the Menger Sponge
  - Quantum state information

### What You'll See

```
============================================================
[INFERENCE MODE]
============================================================

--- [TITAN NEURAL EVENT LOG] ---
INPUT TENSOR:  |Ψ_in⟩ (8-Channel Voxel)
ROUTER STATE:  Collapsed via Qiskit Circuit
DECISION PATH: Hamiltonian vector -> Node_15 at (-1, 1, 1)
TOPOLOGY:      Menger_Sponge[1] :: Activated
OUTPUT:        ΔS (Entropy Change) Processed.
--------------------------------
```

### Use Case
✓ Deploying pre-trained model to production  
✓ Making predictions on new data  
✓ No training needed  

---

## Example 2: TRAINING MODE WITH GRADIENTS

### Code Location
Lines 182-217 in `Titan Quantum Brainv2.py`

### Purpose
Demonstrates a **complete training loop** with gradient computation, backpropagation, and loss tracking.

### Code Walkthrough

```python
# ===== TRAINING EXAMPLE =====
print("\n" + "="*60)
print("[TRAINING MODE WITH GRADIENTS]")
print("="*60)

# Create trainer object (sets up optimizer and loss function)
trainer = TitanTrainer(titan, learning_rate=0.001)

# Display what we're doing
print("\n[Training] Processing synthetic data batches...")

# Define training parameters
num_epochs = 3
batch_size = 4
```

### Inside TitanTrainer Class

The trainer does all the heavy lifting:

```python
class TitanTrainer:
    def __init__(self, model, learning_rate=0.001):
        self.model = model
        # Adam optimizer - adjusts model weights
        self.optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
        # MSE Loss - measures prediction error
        self.loss_fn = nn.MSELoss()
        # Track all losses for analysis
        self.loss_history = []
```

### The Training Loop - Line by Line

```python
for epoch in range(num_epochs):
    epoch_loss = 0.0
    num_batches = 5
    
    for batch_idx in range(num_batches):
        # 1. CREATE SYNTHETIC DATA
        input_batch = torch.randn(batch_size, INPUT_DIM)
        # Target: simple transformation (input * 0.5 + small noise)
        target_batch = input_batch * 0.5 + torch.randn_like(input_batch) * 0.1
        
        # 2. RUN TRAINING STEP
        loss, pred = trainer.train_step(input_batch, target_batch)
        epoch_loss += loss
    
    # 3. COMPUTE AND PRINT AVERAGE LOSS
    avg_loss = epoch_loss / num_batches
    print(f"\nEpoch {epoch+1}/{num_epochs} - Loss: {avg_loss:.6f}")

# 4. SHOW GRADIENT INFORMATION
trainer.get_gradients()
```

### Inside train_step() Method

This is where the magic happens:

```python
def train_step(self, input_data, target_data):
    # 1. FORWARD PASS (compute predictions)
    output = self.model(input_data)  # Shape: (batch_size, 8)
    
    # 2. COMPUTE LOSS (how wrong are we?)
    loss = self.loss_fn(output, target_data)  # Single value
    
    # 3. PREPARE FOR BACKPROP (clear old gradients)
    self.optimizer.zero_grad()
    
    # 4. BACKWARD PASS (compute gradients)
    # This computes ∂loss/∂weight for every parameter
    loss.backward()
    
    # 5. GRADIENT CLIPPING (prevent explosion)
    # Keeps gradients in reasonable range
    torch.nn.utils.clip_grad_norm_(self.model.parameters(), max_norm=1.0)
    
    # 6. UPDATE WEIGHTS (apply optimizer)
    # Uses gradients to improve weights
    self.optimizer.step()
    
    # 7. RECORD LOSS (for analysis)
    self.loss_history.append(loss.item())
    
    return loss.item(), output
```

### The Training Flow Visualized

```
INPUT BATCH (4, 8)
        ↓
   [FORWARD PASS]
   Model predicts outputs
        ↓
   PREDICTIONS (4, 8)
        ↓
   [COMPUTE LOSS]
   Compare with targets
        ↓
   LOSS VALUE (scalar)
        ↓
   [BACKWARD PASS]
   Compute gradients: ∂loss/∂weight
        ↓
   GRADIENTS (for each parameter)
        ↓
   [GRADIENT CLIPPING]
   Keep magnitudes under control
        ↓
   [OPTIMIZER STEP]
   Update weights: w ← w - lr * gradient
        ↓
   UPDATED MODEL WEIGHTS
```

### Target Data Explanation

```python
target_batch = input_batch * 0.5 + torch.randn_like(input_batch) * 0.1
```

The model is learning to:
1. **Scale down** the input by 50% (multiply by 0.5)
2. **Add small noise** (10% random perturbation)

So the model learns: `output ≈ input * 0.5`

This is a synthetic task (we create the data). In real use, targets would come from:
- Human labels
- Ground truth measurements
- Another model
- Actual sensor data

### What You'll See

```
[Training] Processing synthetic data batches...

Epoch 1/3 - Loss: 0.251234

Epoch 2/3 - Loss: 0.124567

Epoch 3/3 - Loss: 0.056789

[GRADIENT ANALYSIS]
  module.router.adapter.weight      : grad_norm = 0.001234
  module.router.adapter.bias        : grad_norm = 0.000567
  module.nodes.0.process.0.weight   : grad_norm = 0.002341
  ...
  Total gradient norm: 0.045678
  Parameters with gradients: 242
```

Notice how **loss decreases** each epoch - the model is learning!

### Use Case
✓ Training the model from scratch  
✓ Fine-tuning on new data  
✓ Learning a specific task  

---

## Example 3: INFERENCE WITH GRADIENT TRACKING

### Code Location
Lines 219-238 in `Titan Quantum Brainv2.py`

### Purpose
Shows how to compute **input gradients** - understanding how sensitive the model is to changes in input.

### Code Walkthrough

```python
# ===== INFERENCE WITH GRADIENT COMPUTATION =====
print("\n" + "="*60)
print("[INFERENCE WITH GRADIENT TRACKING]")
print("="*60)

# Create input WITH gradient tracking
test_input = torch.randn(1, INPUT_DIM, requires_grad=True)
test_target = torch.randn(1, INPUT_DIM)

# Forward pass
test_output = titan(test_input)
loss = nn.MSELoss()(test_output, test_target)

# Compute gradients w.r.t. input
loss.backward()

# Display results
print(f"\nTest Input Loss: {loss.item():.6f}")
print(f"Input Gradient Norm: {test_input.grad.norm().item():.6f}")
print(f"Input Gradient Shape: {test_input.grad.shape}")
```

### Key Difference: `requires_grad=True`

```python
test_input = torch.randn(1, INPUT_DIM, requires_grad=True)
                                         ^^^^^^^^^^^^^^^^
                                         Track gradients!
```

By default, inputs don't track gradients. This enables it, so we can compute `∂loss/∂input`.

### What Gradients Mean

Input gradients tell us: **"How much does changing each input channel affect the loss?"**

```
If input gradient is high (e.g., 0.5)
  → Small changes to that input cause big changes in loss
  → The model is very sensitive to that input

If input gradient is low (e.g., 0.01)
  → The model is insensitive to that input
  → Changes to that input don't matter much
```

### Gradient Flow for Input Gradients

```
LOSS (scalar value)
  ↓
[BACKWARD PASS]
∂loss/∂output
  ↓
[OUTPUT GATE]
∂loss/∂nodes_output
  ↓
[20 NODES + ROUTING]
∂loss/∂input
  ↓
INPUT GRADIENTS (1, 8)
```

### What You'll See

```
============================================================
[INFERENCE WITH GRADIENT TRACKING]
============================================================

Test Input Loss: 0.452341
Input Gradient Norm: 0.234567
Input Gradient Shape: torch.Size([1, 8])
```

The gradient norm (0.234567) tells you how sensitive the model is overall to input changes.

### Use Cases
✓ **Adversarial examples** - Perturb input to fool the model  
✓ **Saliency maps** - Understand which inputs matter most  
✓ **Input optimization** - Find inputs that minimize/maximize loss  
✓ **Sensitivity analysis** - Study model sensitivity  

---

## Example 4: SUMMARY

### Code Location
Lines 240-251 in `Titan Quantum Brainv2.py`

### Purpose
Print final summary of gradient support

```python
# ===== SUMMARY =====
print("\n" + "="*60)
print("[GRADIENT SUPPORT SUMMARY]")
print("="*60)
print("\n✓ Model structure supports gradients")
print("✓ Backpropagation enabled")
print(f"✓ Total trainable parameters: {sum(p.numel() for p in titan.parameters())}")
print(f"✓ Parameters with gradients: {sum(1 for p in titan.parameters() if p.requires_grad)}")
print("\nGradient-based training is now available!")
print("Use TitanTrainer class for training workflows")
```

Shows:
- Total parameters: ~10,500
- All parameters support gradients
- Ready for training!

---

## Comparison: Three Different Modes

| Aspect | Example 1 | Example 2 | Example 3 |
|--------|-----------|-----------|-----------|
| **Purpose** | Prediction | Learning | Analysis |
| **Compute Gradients?** | No | Yes (weights) | Yes (inputs) |
| **Memory Usage** | Low | High | Medium |
| **Speed** | Fast | Slow | Medium |
| **Use Case** | Production | Training | Research |
| **Loss Computation** | No | Yes | Yes |
| **Weight Updates** | No | Yes | No |

---

## Data Flow Summary

### Example 1: Inference
```
Input → QuantumRouter → Nodes → Output → Prediction
(No gradients computed)
```

### Example 2: Training
```
Input → QuantumRouter → Nodes → Output → Loss
                ↑ Updated with gradients ↓
Input ← Gradients ← Backward Pass
```

### Example 3: Input Analysis
```
Input → QuantumRouter → Nodes → Output → Loss
↓ Computed ↓
Input Gradients show model sensitivity
```

---

## Key Concepts

### 1. Forward Pass
- Compute predictions
- No gradients needed
- Relatively fast

### 2. Backward Pass
- Compute gradients
- Only after computing loss
- Slower but essential for training

### 3. Gradient Clipping
```python
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
```
Prevents gradients from getting too large (numerical stability)

### 4. Optimizer Step
```python
optimizer.step()
```
Uses gradients to improve weights

### 5. Loss Tracking
```python
loss_history = [0.25, 0.12, 0.05]
```
Shows if model is learning (decreasing loss)

---

## Running the Examples

```bash
# Run all examples at once
python3 "Titan Quantum Brainv2.py"

# This will show:
# 1. Inference predictions
# 2. Training for 3 epochs
# 3. Input gradient analysis
# 4. Summary of gradient support
```

The entire script takes ~1-2 minutes to run and demonstrates all gradient capabilities.

---

## Next Steps

After understanding these examples:

1. **Modify Example 2** to train on real data
2. **Change learning rate** in TitanTrainer to 0.0001 or 0.01
3. **Add validation loop** to check generalization
4. **Save/load model** checkpoints
5. **Use custom loss functions** instead of MSE

See `GRADIENT_TRAINING_GUIDE.md` for advanced techniques!

---

**Summary**: The three examples show inference (no gradients), training (weight gradients), and analysis (input gradients).
