#!/usr/bin/env python3
"""
DEBUG SCRIPT - Verify Gradients Are Working
Tests if the model is computing and storing gradients properly
"""

import torch
import torch.nn as nn
import sys

print("\n" + "="*80)
print("GRADIENT DEBUG SCRIPT - TITAN QUANTUM BRAIN")
print("="*80)

try:
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    print("\n✓ Model classes imported successfully")
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    sys.exit(1)

# ==================== TEST 1: CHECK PARAMETERS ====================
print("\n" + "="*80)
print("TEST 1: Check All Parameters Require Gradients")
print("="*80)

model = TitanMengerBrain()
print("\nChecking model parameters:")
total_params = 0
requires_grad_count = 0

for name, param in model.named_parameters():
    requires_grad_count += 1 if param.requires_grad else 0
    total_params += 1
    status = "✓" if param.requires_grad else "✗"
    print(f"  {status} {name:40s}: shape={str(param.shape):20s} requires_grad={param.requires_grad}")

print(f"\n✓ Total parameters: {total_params}")
print(f"✓ Parameters with requires_grad=True: {requires_grad_count}/{total_params}")

if requires_grad_count != total_params:
    print("⚠ WARNING: Some parameters don't require gradients!")
else:
    print("✓ All parameters ready for training")

# ==================== TEST 2: CHECK FORWARD PASS ====================
print("\n" + "="*80)
print("TEST 2: Test Forward Pass")
print("="*80)

try:
    test_input = torch.randn(2, INPUT_DIM)
    print(f"\nInput shape: {test_input.shape}")
    print(f"Input requires_grad: {test_input.requires_grad}")
    
    output = model(test_input)
    print(f"\n✓ Forward pass successful!")
    print(f"  Output shape: {output.shape}")
    print(f"  Output requires_grad: {output.requires_grad}")
    
    if output.requires_grad:
        print("  ✓ Output has gradient tracking enabled")
    else:
        print("  ✗ WARNING: Output gradient tracking disabled!")
        
except Exception as e:
    print(f"\n✗ Forward pass failed: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 3: TEST BACKWARD PASS ====================
print("\n" + "="*80)
print("TEST 3: Test Backward Pass (Gradient Computation)")
print("="*80)

try:
    # Clear any existing gradients
    model.zero_grad()
    
    # Forward pass
    test_input = torch.randn(2, INPUT_DIM)
    output = model(test_input)
    
    # Compute loss
    loss = nn.MSELoss()(output, torch.randn_like(output))
    print(f"\nLoss computed: {loss.item():.6f}")
    print(f"Loss requires_grad: {loss.requires_grad}")
    
    # Backward pass
    print("\nComputing gradients (backward pass)...")
    loss.backward()
    print("✓ Backward pass successful!")
    
    # Check gradients
    gradient_found = False
    print("\nChecking computed gradients:")
    
    for name, param in model.named_parameters():
        if param.grad is not None:
            grad_norm = param.grad.norm().item()
            print(f"  ✓ {name:40s}: grad_norm = {grad_norm:.6f}")
            gradient_found = True
    
    if not gradient_found:
        print("  ✗ NO GRADIENTS FOUND!")
        print("\n  This is a problem. The model should have gradients after backward()")
    else:
        print("\n✓ Gradients computed successfully!")
        
except Exception as e:
    print(f"\n✗ Backward pass failed: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 4: TEST TRAINER ====================
print("\n" + "="*80)
print("TEST 4: Test Training Step with Trainer")
print("="*80)

try:
    model2 = TitanMengerBrain()
    trainer = TitanTrainer(model2, learning_rate=0.001)
    
    # Single training step
    input_data = torch.randn(4, INPUT_DIM)
    target_data = torch.randn(4, INPUT_DIM)
    
    print(f"\nRunning training step...")
    print(f"  Input shape: {input_data.shape}")
    print(f"  Target shape: {target_data.shape}")
    
    loss, output = trainer.train_step(input_data, target_data)
    
    print(f"\n✓ Training step successful!")
    print(f"  Loss: {loss:.6f}")
    print(f"  Output shape: {output.shape}")
    
    # Check gradients immediately after training
    print("\nGradients after training:")
    trainer.get_gradients()
    
except Exception as e:
    print(f"\n✗ Training step failed: {e}")
    import traceback
    traceback.print_exc()

# ==================== TEST 5: TEST MULTIPLE STEPS ====================
print("\n" + "="*80)
print("TEST 5: Multiple Training Steps")
print("="*80)

try:
    model3 = TitanMengerBrain()
    trainer3 = TitanTrainer(model3, learning_rate=0.001)
    
    print(f"\nRunning 5 training steps...")
    losses = []
    
    for step in range(5):
        input_data = torch.randn(4, INPUT_DIM)
        target_data = torch.randn(4, INPUT_DIM)
        loss, _ = trainer3.train_step(input_data, target_data)
        losses.append(loss)
        print(f"  Step {step+1}: Loss = {loss:.6f}")
    
    print(f"\n✓ All training steps successful!")
    print(f"  Loss history: {losses}")
    
    # Final gradient check
    print("\nGradients after multiple steps:")
    trainer3.get_gradients()
    
except Exception as e:
    print(f"\n✗ Multiple steps failed: {e}")
    import traceback
    traceback.print_exc()

# ==================== SUMMARY ====================
print("\n" + "="*80)
print("DEBUG SUMMARY")
print("="*80)

print("\n✓ Gradient debugging complete!")
print("\nKey findings:")
print(f"  1. Model parameters: {total_params} total, {requires_grad_count} trainable")
print(f"  2. Forward pass: {'✓ Working' if 'output' in locals() else '✗ Failed'}")
print(f"  3. Backward pass: {'✓ Working' if 'gradient_found' in locals() and gradient_found else '✗ Failed'}")
print(f"  4. Trainer: {'✓ Working' if 'trainer' in locals() else '✗ Failed'}")

print("\nIf you see 'NO GRADIENTS FOUND', the issue is:")
print("  • Model parameters might not have requires_grad=True")
print("  • Detached tensors are being used")
print("  • Model is in eval() mode")
print("  • Loss is not connected to model output")

print("\n" + "="*80 + "\n")
