#!/usr/bin/env python3
"""
TITAN QUANTUM BRAIN - STANDALONE TRAINING SCRIPT
Run training on your local machine
"""

import torch
import torch.nn as nn
import sys

print("\n" + "="*70)
print("TITAN QUANTUM BRAIN v2 - TRAINING SESSION INITIATED")
print("="*70)

try:
    # Import the model and trainer
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    print("\n✓ Model classes imported successfully")
    
    # Initialize model
    print("\n[INITIALIZING MODEL]")
    model = TitanMengerBrain()
    print("✓ Model initialized")
    
    # Create trainer
    print("\n[SETTING UP TRAINER]")
    learning_rate = 0.0005
    trainer = TitanTrainer(model, learning_rate=learning_rate)
    print(f"✓ Trainer created with learning rate: {learning_rate}")
    
    # Training parameters
    print("\n[TRAINING PARAMETERS]")
    num_epochs = 500
    batch_size = 32
    batches_per_epoch = 11
    
    print(f"  • Epochs: {num_epochs}")
    print(f"  • Batch size: {batch_size}")
    print(f"  • Batches per epoch: {batches_per_epoch}")
    print(f"  • Total batches: {num_epochs * batches_per_epoch}")
    
    # Training loop
    print("\n" + "="*70)
    print("BEGINNING TRAINING LOOP")
    print("="*70)
    
    all_losses = []
    
    for epoch in range(num_epochs):
        epoch_loss = 0.0
        
        print(f"\n[EPOCH {epoch+1}/{num_epochs}]")
        print("-" * 70)
        
        for batch_idx in range(batches_per_epoch):
            # Generate synthetic training data
            input_batch = torch.randn(batch_size, INPUT_DIM)
            
            # Target: simple transformation (input scaled by 0.5 + noise)
            target_batch = input_batch * 0.5 + torch.randn_like(input_batch) * 0.1
            
            # Training step
            loss, pred = trainer.train_step(input_batch, target_batch)
            epoch_loss += loss
            all_losses.append(loss)
            
            # Progress indicator
            if (batch_idx + 1) % 5 == 0:
                print(f"  Batch {batch_idx+1:2d}/{batches_per_epoch} - Loss: {loss:.6f}")
        
        # Epoch summary
        avg_loss = epoch_loss / batches_per_epoch
        print(f"\n✓ Epoch {epoch+1} complete")
        print(f"  Average Loss: {avg_loss:.6f}")
        
        # Check for improvement
        if epoch > 0:
            prev_loss = sum(all_losses[-(batches_per_epoch*2):-batches_per_epoch]) / batches_per_epoch
            improvement = prev_loss - avg_loss
            if improvement > 0:
                print(f"  Improvement: {improvement:.6f} ↓ (LEARNING!)")
            else:
                print(f"  Change: {improvement:.6f} (plateauing)")
    
    # Show gradient analysis
    print("\n" + "="*70)
    print("GRADIENT ANALYSIS AFTER TRAINING")
    print("="*70)
    trainer.get_gradients()
    
    # Final summary
    print("\n" + "="*70)
    print("TRAINING COMPLETE - FINAL SUMMARY")
    print("="*70)
    
    print(f"\n✓ Training finished successfully!")
    print(f"  • Total epochs: {num_epochs}")
    print(f"  • Total batches: {num_epochs * batches_per_epoch}")
    print(f"  • Initial loss: {all_losses[0]:.6f}")
    print(f"  • Final loss: {all_losses[-1]:.6f}")
    # Save the trained model
    torch.save(model.state_dict(), 'model.pt')
    print("\n✓ Model saved to 'model.pt'")
    
    # Save training data/losses
    import json
    training_data = {
        'all_losses': all_losses,
        'num_epochs': num_epochs,
        'batch_size': batch_size,
        'batches_per_epoch': batches_per_epoch,
        'learning_rate': learning_rate,
        'initial_loss': float(all_losses[0]),
        'final_loss': float(all_losses[-1])
    }
    with open('training_data.json', 'w') as f:
        json.dump(training_data, f)
    print("✓ Training data saved to 'training_data.json'")
    print(f"  • Loss reduction: {all_losses[0] - all_losses[-1]:.6f}")
    print(f"  • Reduction %: {((all_losses[0] - all_losses[-1]) / all_losses[0] * 100):.1f}%")
    
    # Loss curve
    print(f"\n[LOSS TRAJECTORY]")
    print("  Loss over epochs:")
    for epoch in range(num_epochs):
        epoch_losses = all_losses[epoch*batches_per_epoch:(epoch+1)*batches_per_epoch]
        avg = sum(epoch_losses) / len(epoch_losses)
        bar_length = int(avg * 30)
        bar = "█" * bar_length
        print(f"    Epoch {epoch+1}: {bar} {avg:.6f}")
    
    # Model statistics
    print(f"\n[MODEL STATISTICS]")
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    
    print(f"  • Total parameters: {total_params:,}")
    print(f"  • Trainable parameters: {trainable_params:,}")
    print(f"  • Model size: ~{total_params * 4 / 1024 / 1024:.1f} MB")
    
    # Training statistics
    print(f"\n[TRAINING STATISTICS]")
    print(f"  • Loss history length: {len(all_losses)}")
    print(f"  • Mean loss: {sum(all_losses) / len(all_losses):.6f}")
    print(f"  • Min loss: {min(all_losses):.6f}")
    print(f"  • Max loss: {max(all_losses):.6f}")
    
    print("\n" + "="*70)
    print("✨ TRAINING SESSION COMPLETE ✨")
    print("="*70)
    print("\nNext steps:")
    print("  1. Save model: torch.save(model.state_dict(), 'model.pt')")
    print("  2. Load model: model.load_state_dict(torch.load('model.pt'))")
    print("  3. Use for inference: output = model(test_input)")
    print("\nFor more details, see GRADIENT_TRAINING_GUIDE.md")
    print("="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure to run:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error during training: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
