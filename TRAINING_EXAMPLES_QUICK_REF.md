# Training Examples Quick Reference Card

## The 3 Examples in 30 Seconds

### Example 1: INFERENCE (Just Predict)
```python
# Load data
data = torch.randn(1, 8)

# Get prediction
output = model(data)
weights = model.router(data)

# That's it!
print(output)  # Your predictions
```
- **When**: You have a trained model and want predictions
- **Time**: ~100ms
- **Gradients**: None

---

### Example 2: TRAINING (Make Model Better)
```python
# Create trainer
trainer = TitanTrainer(model, learning_rate=0.001)

# Loop over epochs
for epoch in range(3):
    for batch in range(5):
        # Get data
        input_batch = torch.randn(4, 8)
        target_batch = input_batch * 0.5  # What we want
        
        # Train: Forward → Loss → Backward → Update
        loss, pred = trainer.train_step(input_batch, target_batch)
        
    print(f"Epoch {epoch+1} - Loss: {loss:.6f}")  # Should decrease!

# See gradients
trainer.get_gradients()
```
- **When**: Teaching the model to solve a task
- **Time**: ~5-10 seconds
- **Gradients**: Yes (parameter gradients)

---

### Example 3: ANALYSIS (Understand Model)
```python
# Create input for analysis
test_input = torch.randn(1, 8, requires_grad=True)
test_target = torch.randn(1, 8)

# Forward pass
output = model(test_input)
loss = nn.MSELoss()(output, test_target)

# Compute input gradients
loss.backward()

# See which inputs matter
print(test_input.grad)  # Gradient for each input channel
```
- **When**: Understanding what the model pays attention to
- **Time**: ~200ms
- **Gradients**: Yes (input gradients)

---

## Visual Comparison

```
INFERENCE          TRAINING           ANALYSIS
────────────────────────────────────────────────

Input              Input              Input
  ↓                  ↓                  ↓
Model             Model              Model
  ↓                  ↓                  ↓
Output            Loss ← Target      Loss ← Target
                    ↓                  ↓
                 Update Weights    Compute Gradients
                    ↓                  ↓
                 Better Model     Input Gradients
```

---

## Code Snippets You Can Copy

### Just Get Predictions
```python
model = TitanMengerBrain()
data = torch.randn(1, 8)
prediction = model(data)
print(prediction)
```

### Train the Model
```python
model = TitanMengerBrain()
trainer = TitanTrainer(model)

# Single training step
input_batch = torch.randn(4, 8)
target = torch.randn(4, 8)
loss, pred = trainer.train_step(input_batch, target)
```

### Analyze Inputs
```python
model = TitanMengerBrain()
test_input = torch.randn(1, 8, requires_grad=True)
output = model(test_input)
loss = nn.MSELoss()(output, torch.randn(1, 8))
loss.backward()
print("Gradients per channel:", test_input.grad)
```

---

## What Decreases When Training?

```
LOSS VALUE (from Example 2)

Epoch 1: 0.27  ← Starting point (model is random)
Epoch 2: 0.14  ← Getting better!
Epoch 3: 0.07  ← Much better! Model is learning! ✓

If it increases or stays same: something's wrong
```

---

## How to Remember Them

| Example | Purpose | Gradients? | Compute? |
|---------|---------|-----------|----------|
| 1 | Predict | ✗ | Forward only |
| 2 | Learn | ✓ (weights) | Forward + Backward |
| 3 | Understand | ✓ (inputs) | Forward + Backward |

---

## One-Liner Summary

- **Example 1**: Input → Model → Prediction (fast!)
- **Example 2**: Input → Model → Loss → Update Model (slow but learning!)
- **Example 3**: Input → Model → Loss → Analyze Input (see what matters!)

---

## Running All Examples

```bash
python3 "Titan Quantum Brainv2.py"
```

Shows all 3 examples + summary in ~2-3 minutes.

---

## Common Questions

**Q: Which example should I use?**  
A: Example 1 for predictions, Example 2 for training, Example 3 for understanding.

**Q: Why does Example 2 take longer?**  
A: Because it computes gradients and updates weights. More work = longer time.

**Q: Can I combine examples?**  
A: Yes! Use Example 3 to understand, Example 2 to train, Example 1 for production.

**Q: What are "gradients"?**  
A: Gradients tell you how much to change weights (Example 2) or how sensitive inputs are (Example 3).

**Q: Why does loss decrease?**  
A: Model is learning! Gradients show us which direction to change weights to reduce error.

---

## Key Values to Watch

### Example 2: Training Loss
```
Loss: 0.27 → 0.14 → 0.07 (Decreasing = Good!)
Loss: 0.50 → 0.45 → 0.40 (Decreasing slowly = Bad learning rate?)
Loss: 0.27 → NaN (Exploding = Very bad!)
```

### Example 3: Input Gradient Norm
```
Input Gradient Norm: 0.50 (Model is somewhat sensitive to inputs)
Input Gradient Norm: 0.01 (Model ignores inputs - bad!)
Input Gradient Norm: 10.0 (Model is VERY sensitive - gradient explosion!)
```

---

## Files to Read Next

1. **TRAINING_EXAMPLES_EXPLAINED.md** - Detailed walkthrough
2. **TRAINING_EXAMPLES_VISUAL.md** - Visual diagrams
3. **GRADIENT_TRAINING_GUIDE.md** - Advanced techniques

---

**TL;DR**: Run `python3 "Titan Quantum Brainv2.py"` to see all 3 examples!
