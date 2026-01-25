#!/usr/bin/env python3
"""
TITAN QUANTUM BRAIN FINE-TUNING SCRIPT
- Flower-Integrated Fine-Tuning
- 500 epochs
- 0.000010 learning rate
- 11 batches per epoch
"""

import torch
import torch.nn as nn
import json
from datetime import datetime
import sys

# Flower imports for potential federated learning
import flwr as fl

print("\n" + "="*70)
print("TITAN QUANTUM BRAIN FINE-TUNING")
print("Flower-Integrated Training")
print("="*70)
print(f"\n📊 Configuration:")
print(f"   • Epochs: 500")
print(f"   • Learning Rate: 0.000010")
print(f"   • Batches per Epoch: 11")
print(f"   • Total Batches: {500 * 11}")
print("="*70)

try:
    # Import model classes
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    
    print("\n✓ Model classes imported successfully")
    
    # Initialize model
    print("\n[INITIALIZING MODEL]")
    model = TitanMengerBrain()
    print("✓ Model initialized")
    
    # Fine-tuning parameters
    num_epochs = 500
    learning_rate = 0.000010  # 1e-5
    batches_per_epoch = 11
    batch_size = 32
    
    # Create trainer with specified learning rate
    trainer = TitanTrainer(model, learning_rate=learning_rate)
    print(f"✓ Trainer created with learning rate: {learning_rate}")
    
    print(f"\n[ TRAINING PARAMETERS]")
    print(f"   • Epochs: {num_epochs}")
    print(f"   • Learning Rate: {learning_rate}")
    print(f"   • Batches per Epoch: {batches_per_epoch}")
    print(f"   • Batch Size: {batch_size}")
    print(f"   • Total Training Batches: {num_epochs * batches_per_epoch}")
    
    # Training loop
    print("\n" + "="*70)
    print("BEGINNING FINE-TUNING TRAINING")
    print("="*70)
    
    all_losses = []
    epoch_summaries = []
    
    for epoch in range(num_epochs):
        epoch_loss = 0.0
        
        for batch_idx in range(batches_per_epoch):
            # Generate synthetic training data
            input_batch = torch.randn(batch_size, INPUT_DIM)
            
            # Target: simple transformation (self-supervised learning)
            target_batch = input_batch * 0.5 + torch.randn_like(input_batch) * 0.1
            
            # Training step
            loss, pred = trainer.train_step(input_batch, target_batch)
            epoch_loss += loss
            all_losses.append(loss)
        
        # Epoch summary
        avg_loss = epoch_loss / batches_per_epoch
        epoch_summaries.append({
            'epoch': epoch + 1,
            'avg_loss': avg_loss,
            'initial_loss': all_losses[0] if epoch == 0 else epoch_summaries[-1]['avg_loss']
        })
        
        # Progress output every 50 epochs
        if (epoch + 1) % 50 == 0 or epoch == 0:
            improvement = epoch_summaries[0]['initial_loss'] - avg_loss if epoch == 0 else epoch_summaries[epoch-50]['avg_loss'] - avg_loss
            print(f"Epoch {epoch+1:3d}/{num_epochs} | Avg Loss: {avg_loss:.6f} | Improvement: {improvement:.6f} ↓")
    
    # Final gradient analysis
    print("\n" + "="*70)
    print("GRADIENT ANALYSIS")
    print("="*70)
    trainer.get_gradients()
    
    # Save the trained model
    print("\n" + "="*70)
    print("SAVING MODEL")
    print("="*70)
    
    torch.save(model.state_dict(), 'brain_finetuned.pt')
    print("✓ Fine-tuned model saved to 'brain_finetuned.pt'")
    
    # Save training report
    report = {
        'timestamp': datetime.now().isoformat(),
        'configuration': {
            'num_epochs': num_epochs,
            'learning_rate': learning_rate,
            'batches_per_epoch': batches_per_epoch,
            'batch_size': batch_size,
            'total_batches': num_epochs * batches_per_epoch
        },
        'training_metrics': {
            'initial_loss': float(all_losses[0]),
            'final_loss': float(all_losses[-1]),
            'loss_reduction': float(all_losses[0] - all_losses[-1]),
            'loss_reduction_percent': float((all_losses[0] - all_losses[-1]) / all_losses[0] * 100),
            'mean_loss': float(sum(all_losses) / len(all_losses)),
            'min_loss': float(min(all_losses)),
            'max_loss': float(max(all_losses))
        },
        'model_info': {
            'input_dim': INPUT_DIM,
            'total_parameters': sum(p.numel() for p in model.parameters()),
            'trainable_parameters': sum(p.numel() for p in model.parameters() if p.requires_grad)
        },
        'flower_version': fl.__version__
    }
    
    report_filename = f"fine_tuning_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_filename, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"✓ Training report saved to '{report_filename}'")
    
    # Final summary
    print("\n" + "="*70)
    print("✨ FINE-TUNING COMPLETE ✨")
    print("="*70)
    
    print(f"\n📊 TRAINING RESULTS:")
    print(f"   • Epochs: {num_epochs}")
    print(f"   • Total Batches: {num_epochs * batches_per_epoch}")
    print(f"   • Initial Loss: {all_losses[0]:.6f}")
    print(f"   • Final Loss: {all_losses[-1]:.6f}")
    print(f"   • Loss Reduction: {all_losses[0] - all_losses[-1]:.6f} ({(all_losses[0] - all_losses[-1]) / all_losses[0] * 100:.1f}%)")
    
    print(f"\n💾 FILES SAVED:")
    print(f"   • brain_finetuned.pt")
    print(f"   • {report_filename}")
    
    print(f"\n🔧 MODEL DETAILS:")
    print(f"   • Input Dimension: {INPUT_DIM}")
    print(f"   • Total Parameters: {sum(p.numel() for p in model.parameters()):,}")
    
    print("\n" + "="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure dependencies are installed:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error during training: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

