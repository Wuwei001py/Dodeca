# Visual Guide to Training Examples

## Quick Reference

### The Three Examples at a Glance

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXAMPLE 1: INFERENCE MODE                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  INPUT ──→ [MODEL] ──→ OUTPUT                                  │
│                                                                 │
│  What happens:                                                  │
│  • Load data → Run through model → Get predictions              │
│  • No gradients computed                                        │
│  • Fast and memory efficient                                    │
│                                                                 │
│  Output: Single prediction from quantum brain                   │
│                                                                 │
│  Code:                                                          │
│    output = titan(data_packet)                                 │
│    weights = titan.router(data_packet)                         │
│                                                                 │
│  Use: Making predictions, production deployment                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

```
┌─────────────────────────────────────────────────────────────────┐
│              EXAMPLE 2: TRAINING MODE WITH GRADIENTS            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────┐                                                │
│  │   EPOCH 1   │                                                │
│  └─────────────┘                                                │
│        │                                                         │
│        ├─→ Batch 1: INPUT ──→ [MODEL] ──→ LOSS: 0.30           │
│        │           Backward pass, update weights                │
│        │                                                         │
│        ├─→ Batch 2: INPUT ──→ [MODEL] ──→ LOSS: 0.28           │
│        │           Backward pass, update weights                │
│        │                                                         │
│        └─→ Batch 5: INPUT ──→ [MODEL] ──→ LOSS: 0.25           │
│                   Average Loss: 0.27                            │
│        │                                                         │
│  ┌─────────────┐                                                │
│  │   EPOCH 2   │                                                │
│  └─────────────┘                                                │
│        │                                                         │
│        ├─→ Batch 1: INPUT ──→ [MODEL] ──→ LOSS: 0.18           │
│        │           Average Loss: 0.14                           │
│        │                                                         │
│  ┌─────────────┐                                                │
│  │   EPOCH 3   │                                                │
│  └─────────────┘                                                │
│        │                                                         │
│        └─→ Batch 1: INPUT ──→ [MODEL] ──→ LOSS: 0.08           │
│                   Average Loss: 0.07                            │
│                                                                 │
│  Loss Curve:  0.27 ↓  0.14 ↓  0.07 ✓ (Model Learning!)         │
│                                                                 │
│  What happens:                                                  │
│  • For each batch: compute gradients, update weights            │
│  • Loss decreases over time = successful learning               │
│                                                                 │
│  Code:                                                          │
│    for epoch in range(3):                                      │
│      for batch in data:                                        │
│        loss, pred = trainer.train_step(input, target)          │
│                                                                 │
│  Use: Teaching model to solve tasks                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

```
┌─────────────────────────────────────────────────────────────────┐
│         EXAMPLE 3: INFERENCE WITH GRADIENT TRACKING             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  INPUT ──→ [MODEL] ──→ OUTPUT ──→ LOSS                         │
│    ↑                                  │                         │
│    │ (Backward)                       │                         │
│    └──────────────────────────────────┘                         │
│                                                                 │
│  Input Gradients tell us:                                       │
│  "How much does each input affect the loss?"                    │
│                                                                 │
│  Example gradient values:                                       │
│  Channel 0 (RGB-Red):    grad = 0.50  (very sensitive)        │
│  Channel 1 (RGB-Green):  grad = 0.48  (very sensitive)        │
│  Channel 2 (RGB-Blue):   grad = 0.52  (very sensitive)        │
│  Channel 3 (IR):         grad = 0.02  (not important)         │
│  Channel 4 (UV):         grad = 0.01  (not important)         │
│  Channels 5-7 (Normals): grad ≈ 0.00  (ignored)              │
│                                                                 │
│  Total Gradient Norm: 1.31                                     │
│                                                                 │
│  Code:                                                          │
│    test_input = torch.randn(1, 8, requires_grad=True)         │
│    output = titan(test_input)                                  │
│    loss = MSELoss()(output, target)                           │
│    loss.backward()                                             │
│    print(test_input.grad)  # See which inputs matter          │
│                                                                 │
│  Use: Understanding model decisions, adversarial attacks        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Detailed Process Flow

### Example 1: Simple Inference

```
START: Load Model
   ↓
CREATE INPUT
   data = torch.randn(1, 8)
   ↓
FORWARD PASS (no gradients)
   output = model(data)
   ↓
EXTRACT WEIGHTS
   weights = model.router(data)
   ↓
PRINT REPORT
   physics_logger(...)
   ↓
DONE ✓
```

**Time: ~100ms**  
**Memory: ~50MB**  
**Gradients: None**

---

### Example 2: Complete Training Loop

```
START: Create Trainer
   trainer = TitanTrainer(model, lr=0.001)
   ↓
FOR EACH EPOCH (3 times):
   ↓
   FOR EACH BATCH (5 batches):
      ↓
      1. GENERATE DATA
         input_batch = torch.randn(4, 8)
         target_batch = input_batch * 0.5
         ↓
      2. FORWARD PASS
         pred = model(input_batch)
         ↓
      3. COMPUTE LOSS
         loss = MSELoss(pred, target_batch)
         ↓
      4. BACKWARD PASS ⭐
         loss.backward()
         ↓ Computes: ∂loss/∂weight for all parameters
         ↓
      5. CLIP GRADIENTS
         clip_grad_norm(max_norm=1.0)
         ↓ Keeps gradients stable
         ↓
      6. UPDATE WEIGHTS ⭐
         optimizer.step()
         ↓ Weights: w ← w - lr * gradient
         ↓
      7. RECORD LOSS
         loss_history.append(loss)
      ↓
   PRINT EPOCH LOSS
   ↓
SHOW GRADIENT STATISTICS
   ↓
DONE ✓
```

**Time: ~5-10 seconds**  
**Memory: ~300MB**  
**Gradients: Yes (computed and used)**

---

### Example 3: Input Gradient Analysis

```
START: Create Input with Gradient Tracking
   test_input = torch.randn(1, 8, requires_grad=True)
   ↓ This enables tracking: "How does loss depend on input?"
   ↓
CREATE TARGET
   test_target = torch.randn(1, 8)
   ↓
FORWARD PASS
   output = model(test_input)
   ↓
COMPUTE LOSS
   loss = MSELoss(output, test_target)
   ↓
BACKWARD PASS ⭐
   loss.backward()
   ↓ Computes: ∂loss/∂input for all 8 channels
   ↓
EXTRACT GRADIENTS
   gradients = test_input.grad
   ↓ Shape: (1, 8) - one gradient per channel
   ↓
ANALYZE RESULTS
   print(gradients)  # See which inputs matter
   ↓
DONE ✓
```

**Time: ~200ms**  
**Memory: ~100MB**  
**Gradients: Yes (w.r.t. input)**

---

## Loss Trajectory in Training

```
Example 2 Loss over time:

Loss
  │
1.0 ├─────────────────────────────────────
    │
0.8 ├──────────
    │         \
0.6 ├──────────\
    │           \
0.4 ├────────────\──────
    │             \    \
0.2 ├───────────────\───\─────
    │                \    \
0.0 ├────────────────────\────\───────→ Time (batches)
    └──────┬────────────┬────────────
         Epoch 1     Epoch 2   Epoch 3
         (5 batches) (5)       (5)
         
    Loss at epoch end:
    Epoch 1: 0.27  ─┐
    Epoch 2: 0.14  │─ Decreasing!
    Epoch 3: 0.07  ─┘
                   This means the model is LEARNING ✓
```

If loss doesn't decrease: learning rate may be wrong, data may be bad, etc.

---

## Gradient Magnitudes

### Example 2: Parameter Gradients

```
Each parameter has a gradient showing how much it should change:

Weight in Layer 1: Current value = 0.123
Gradient = 0.005
Learning rate = 0.001

New value = 0.123 - (0.001 × 0.005) = 0.1229

Tiny change, but multiplied over thousands of weights = big improvement!
```

### Example 3: Input Gradients

```
Input channel 0 (Red): value = 0.45, gradient = 0.50
Input channel 3 (IR):  value = 0.82, gradient = 0.02

Red channel is IMPORTANT (high gradient)
IR channel is NOT important (low gradient)

This tells us what the model "cares about"
```

---

## Memory & Speed Comparison

```
┌──────────────┬────────────┬────────────┬────────────┐
│   Example    │    Time    │   Memory   │ Gradients? │
├──────────────┼────────────┼────────────┼────────────┤
│ 1: Inference │   ~100ms   │   ~50MB    │     No     │
│ 2: Training  │  ~5-10s    │  ~300MB    │     Yes    │
│ 3: Analysis  │   ~200ms   │  ~100MB    │   Yes (in) │
└──────────────┴────────────┴────────────┴────────────┘

Why different speeds?
- Inference: Just forward pass
- Training: Forward + Backward + Weight update
- Analysis: Forward + Backward (no weights to update)
```

---

## When to Use Each Example

```
╔════════════════════════════════════════════════════════════╗
║ EXAMPLE 1: INFERENCE                                       ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║ ✓ Use when:                                               ║
║   • You have a trained model                              ║
║   • You just want predictions                             ║
║   • You need fast inference                               ║
║   • You're in production                                  ║
║                                                            ║
║ ✗ Don't use when:                                         ║
║   • You need to improve the model                         ║
║   • You need to understand model decisions                ║
║                                                            ║
║ Time: ~100ms  Memory: 50MB                                 ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝

╔════════════════════════════════════════════════════════════╗
║ EXAMPLE 2: TRAINING                                        ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║ ✓ Use when:                                               ║
║   • Training from scratch                                 ║
║   • Fine-tuning on new data                               ║
║   • Learning a new task                                   ║
║   • You want to improve performance                       ║
║                                                            ║
║ ✗ Don't use when:                                         ║
║   • You just need predictions                             ║
║   • You have limited computational resources              ║
║                                                            ║
║ Time: ~5-10s  Memory: 300MB                                ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝

╔════════════════════════════════════════════════════════════╗
║ EXAMPLE 3: ANALYSIS                                        ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║ ✓ Use when:                                               ║
║   • Understanding which inputs matter                      ║
║   • Creating saliency maps                                ║
║   • Adversarial research                                  ║
║   • Sensitivity analysis                                  ║
║                                                            ║
║ ✗ Don't use when:                                         ║
║   • You just need predictions                             ║
║   • You need to train the model                           ║
║                                                            ║
║ Time: ~200ms  Memory: 100MB                                ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Code Structure Summary

### What's in the Script

```
Titan Quantum Brainv2.py
│
├─ Classes (imported once)
│  ├─ QuantumRouter (quantum routing)
│  ├─ NanoFractalNode (processing nodes ×20)
│  ├─ TitanMengerBrain (main model)
│  └─ TitanTrainer (training utilities)
│
└─ Main Execution Block (if __name__ == "__main__")
   ├─ Example 1: Inference
   ├─ Example 2: Training
   ├─ Example 3: Input Gradients
   └─ Example 4: Summary
```

### Running Everything

```bash
$ python3 "Titan Quantum Brainv2.py"

Output:
============================================================
[INFERENCE MODE]
============================================================
[... inference results ...]

============================================================
[TRAINING MODE WITH GRADIENTS]
============================================================
[... 3 epochs of training with loss decreasing ...]

============================================================
[INFERENCE WITH GRADIENT TRACKING]
============================================================
[... input gradient analysis ...]

============================================================
[GRADIENT SUPPORT SUMMARY]
============================================================
✓ Total trainable parameters: 10500
✓ Parameters with gradients: 10500
```

Takes ~2-3 minutes total, demonstrates all capabilities.

---

**Next**: Read `GRADIENT_TRAINING_GUIDE.md` for advanced techniques like custom loss functions, learning rate scheduling, and model checkpointing!
