#!/usr/bin/env python3
"""
FINE-TUNING SCRIPT FOR UNIFIED SPECTROMETRY BRAIN
==================================================
- Model: RotationalSpectrometryBrain (or UnifiedSpectrometryBrain)
- 500 epochs
- 0.000010 learning rate
- 11 batches per epoch
- Flower-integrated
"""

import torch
import torch.nn as nn
import json
from datetime import datetime
import sys
import flwr as fl

print("\n" + "="*70)
print("FINE-TUNING UNIFIED SPECTROMETRY BRAIN")
print("="*70)
print(f"\n📊 Configuration:")
print(f"   • Epochs: 500")
print(f"   • Learning Rate: 0.000010")
print(f"   • Batches per Epoch: 11")
print(f"   • Total Batches: {500 * 11}")
print("="*70)

try:
    # Import model classes
    from unified_spectrometry_brain import (
        UnifiedSpectrometryBrain,
        RotationalSpectrometryBrain,
        RotationalDriver,
        INPUT_DIM
    )
    from quantum_spectrometry_generator import SPECTRAL_DIM
    
    print("\n✓ Model classes imported successfully")
    
    # ============================================================
    # FINE-TUNING TRAINER CLASS
    # ============================================================
    
    class FineTuneTrainer:
        """
        Trainer for fine-tuning the Unified Spectrometry Brain
        """
        def __init__(self, model, learning_rate=0.000010):
            self.model = model
            
            # Freeze QLM for fine-tuning (pretrained component)
            for param in model.qlm.parameters():
                param.requires_grad = False
            
            # Trainable parameters
            trainable_params = []
            frozen_params = []
            
            for name, param in model.named_parameters():
                if param.requires_grad:
                    trainable_params.append(param)
                else:
                    frozen_params.append(param)
            
            self.optimizer = torch.optim.Adam(trainable_params, lr=learning_rate)
            self.loss_fn = nn.MSELoss()
            self.loss_history = []
            
            print(f"\n  Trainable parameters: {sum(p.numel() for p in trainable_params):,}")
            print(f"  Frozen parameters: {sum(p.numel() for p in frozen_params):,}")
            print(f"  ✓ Optimizer configured with lr={learning_rate}")
        
        def train_step(self, input_data, target_data):
            """Single training step"""
            self.optimizer.zero_grad()
            
            # Forward pass
            output = self.model(brain_input=input_data)
            
            # Handle dictionary output
            if isinstance(output, dict):
                # The brain output is nested in 'brain' key -> 'features'
                if 'brain' in output and isinstance(output['brain'], dict):
                    pred = output['brain']['features']
                # Or check for final_brain
                elif 'final_brain' in output:
                    pred = output['final_brain']
                # Otherwise get the first tensor value
                else:
                    for val in output.values():
                        if isinstance(val, torch.Tensor):
                            pred = val
                            break
                    else:
                        raise TypeError(f"Could not find tensor in output dict keys: {output.keys()}")
            else:
                pred = output
            
            # Ensure pred is a tensor
            if not isinstance(pred, torch.Tensor):
                raise TypeError(f"Expected tensor prediction, got {type(pred)}")
            
            # Compute loss
            loss = self.loss_fn(pred, target_data)
            
            # Backward pass
            loss.backward()
            
            # Gradient clipping
            torch.nn.utils.clip_grad_norm_(self.model.parameters(), max_norm=1.0)
            
            # Update parameters
            self.optimizer.step()
            
            # Record loss
            self.loss_history.append(loss.item())
            
            return loss.item(), pred
        
        def get_gradients(self):
            """Print gradient statistics"""
            print("\n[GRADIENT ANALYSIS]")
            total_norm = 0.0
            param_count = 0
            
            for name, param in self.model.named_parameters():
                if param.grad is not None:
                    param_norm = param.grad.data.norm(2)
                    total_norm += param_norm.item() ** 2
                    param_count += 1
                    if param_norm.item() > 0.01:  # Only show significant gradients
                        print(f"  {name:50s}: grad_norm = {param_norm.item():.6f}")
            
            total_norm = total_norm ** 0.5
            print(f"\n  Total gradient norm: {total_norm:.6f}")
            print(f"  Parameters with gradients: {param_count}")
    
    # ============================================================
    # INITIALIZE MODEL
    # ============================================================
    
    print("\n[INITIALIZING MODEL]")
    
    # Use RotationalSpectrometryBrain for fine-tuning
    model = RotationalSpectrometryBrain(
        num_floors=3,
        rooms_per_floor=8,
        memory_dim=256,
        spec_feature_dim=64,
        enable_quantum=True
    )
    
    print("✓ Model initialized")
    
    # ============================================================
    # SETUP TRAINING
    # ============================================================
    
    # Fine-tuning parameters
    num_epochs = 500
    learning_rate = 0.000010  # 1e-5
    batches_per_epoch = 11
    batch_size = 32
    
    # Create trainer
    trainer = FineTuneTrainer(model, learning_rate=learning_rate)
    
    print(f"\n[TRAINING PARAMETERS]")
    print(f"   • Epochs: {num_epochs}")
    print(f"   • Learning Rate: {learning_rate}")
    print(f"   • Batches per Epoch: {batches_per_epoch}")
    print(f"   • Batch Size: {batch_size}")
    print(f"   • Total Training Batches: {num_epochs * batches_per_epoch}")
    
    # ============================================================
    # TRAINING LOOP
    # ============================================================
    
    print("\n" + "="*70)
    print("BEGINNING FINE-TUNING TRAINING")
    print("="*70)
    
    all_losses = []
    epoch_summaries = []
    
    model.train()
    
    for epoch in range(num_epochs):
        epoch_loss = 0.0
        
        for batch_idx in range(batches_per_epoch):
            # Generate synthetic training data
            # Create brain input [batch_size, INPUT_DIM]
            brain_input = torch.randn(batch_size, INPUT_DIM)
            
            # Create target: simple transformation
            target = brain_input * 0.5 + torch.randn_like(brain_input) * 0.1
            
            # Training step
            loss, pred = trainer.train_step(brain_input, target)
            epoch_loss += loss
            all_losses.append(loss)
        
        # Epoch summary
        avg_loss = epoch_loss / batches_per_epoch
        improvement = 0
        if epoch > 0:
            prev_avg = epoch_summaries[-1]['avg_loss']
            improvement = prev_avg - avg_loss
        
        epoch_summaries.append({
            'epoch': epoch + 1,
            'avg_loss': avg_loss,
            'improvement': improvement
        })
        
        # Progress output
        if (epoch + 1) % 50 == 0 or epoch == 0:
            print(f"Epoch {epoch+1:3d}/{num_epochs} | Avg Loss: {avg_loss:.6f} | Improvement: {improvement:.6f} ↓")
    
    # ============================================================
    # GRADIENT ANALYSIS
    # ============================================================
    
    print("\n" + "="*70)
    print("GRADIENT ANALYSIS")
    print("="*70)
    trainer.get_gradients()
    
    # ============================================================
    # SAVE MODEL
    # ============================================================
    
    print("\n" + "="*70)
    print("SAVING MODEL")
    print("="*70)
    
    # Save fine-tuned model
    torch.save(model.state_dict(), 'unified_spectrometry_finetuned.pt')
    print("✓ Fine-tuned model saved to 'unified_spectrometry_finetuned.pt'")
    
    # ============================================================
    # SAVE TRAINING REPORT
    # ============================================================
    
    report = {
        'timestamp': datetime.now().isoformat(),
        'model_type': 'RotationalSpectrometryBrain',
        'configuration': {
            'num_epochs': num_epochs,
            'learning_rate': learning_rate,
            'batches_per_epoch': batches_per_epoch,
            'batch_size': batch_size,
            'total_batches': num_epochs * batches_per_epoch,
            'num_floors': 3,
            'rooms_per_floor': 8
        },
        'training_metrics': {
            'initial_loss': float(all_losses[0]),
            'final_loss': float(all_losses[-1]),
            'loss_reduction': float(all_losses[0] - all_losses[-1]),
            'loss_reduction_percent': float((all_losses[0] - all_losses[-1]) / all_losses[0] * 100),
            'mean_loss': float(sum(all_losses) / len(all_losses)),
            'min_loss': float(min(all_losses)),
            'max_loss': float(max(all_losses)),
            'total_batches_trained': len(all_losses)
        },
        'model_info': {
            'input_dim': INPUT_DIM,
            'spectral_dim': SPECTRAL_DIM,
            'total_parameters': sum(p.numel() for p in model.parameters()),
            'trainable_parameters': sum(p.numel() for p in model.parameters() if p.requires_grad)
        },
        'flower_version': fl.__version__
    }
    
    report_filename = f"spectrometry_finetuning_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_filename, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"✓ Training report saved to '{report_filename}'")
    
    # ============================================================
    # FINAL SUMMARY
    # ============================================================
    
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
    print(f"   • unified_spectrometry_finetuned.pt")
    print(f"   • {report_filename}")
    
    print(f"\n🔧 MODEL DETAILS:")
    print(f"   • Input Dimension: {INPUT_DIM}")
    print(f"   • Spectral Dimension: {SPECTRAL_DIM}")
    print(f"   • Total Parameters: {sum(p.numel() for p in model.parameters()):,}")
    
    print("\n" + "="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure all required files are present:")
    print("  - unified_spectrometry_brain.py")
    print("  - Titan_Quantum_Brainv2_classes.py")
    print("  - quantum_spectrometry_generator.py")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error during training: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

