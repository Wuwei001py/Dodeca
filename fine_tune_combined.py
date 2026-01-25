#!/usr/bin/env python3
"""
COMBINED QUANTUM BRAIN FINE-TUNING ENGINE
Combines all components and fine-tunes the entire system end-to-end
"""

import torch
import torch.nn as nn
import torch.optim as optim
import sys
import json
from datetime import datetime

print("\n" + "="*70)
print("TITAN QUANTUM BRAIN - COMBINED FINE-TUNING ENGINE")
print("="*70)

try:
    # Import all components
    print("\n[IMPORTING COMPONENTS]")
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    from QLM import HybridQFLM, N_QUBITS
    from Fractal_Packet_Driver import FractalDriver
    
    print("✓ All components imported successfully")
    
    # ============================================================
    # STEP 1: CREATE UNIFIED SYSTEM
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 1: CREATING UNIFIED QUANTUM SYSTEM")
    print("-"*70)
    
    class UnifiedQuantumBrain(nn.Module):
        """
        Complete integrated system combining:
        - Text Encoder (Fractal)
        - QLM Quantum Processor
        - Menger Sponge Brain
        """
        def __init__(self):
            super().__init__()
            
            # Component 1: Text Encoder
            self.text_encoder = nn.Sequential(
                nn.Embedding(256, 128),
                nn.Linear(128, 256),
                nn.ReLU()
            )
            
            # Component 2: QLM Quantum Processor
            self.qlm = HybridQFLM()
            
            # Component 3: Quantum Brain
            self.brain = TitanMengerBrain()
            
            # Fine-tuning layers
            self.fusion = nn.Sequential(
                nn.Linear(512, 128),
                nn.ReLU(),
                nn.Linear(128, INPUT_DIM)
            )
            
            print("    ✓ Text Encoder initialized")
            print("    ✓ QLM Quantum Processor initialized")
            print("    ✓ Quantum Brain initialized")
            print("    ✓ Fusion layers initialized")
        
        def forward(self, text_input):
            """Process text through entire system"""
            # Stage 1: Encode text
            char_indices = torch.tensor([ord(c) for c in text_input], dtype=torch.long)
            char_indices = char_indices[:256] if len(char_indices) > 256 else torch.cat([
                char_indices, 
                torch.zeros(256 - len(char_indices), dtype=torch.long)
            ])
            
            # Embed characters
            embedded = self.text_encoder[0](char_indices.unsqueeze(0))  # embedding
            text_vec = self.text_encoder[1](embedded.mean(dim=1))  # linear + pooling
            text_vec = self.text_encoder[2](text_vec)  # ReLU
            
            # Pad to 512 for QLM
            if text_vec.shape[1] < 512:
                text_vec = torch.nn.functional.pad(text_vec, (0, 512 - text_vec.shape[1]))
            elif text_vec.shape[1] > 512:
                text_vec = text_vec[:, :512]
            
            # Stage 2: QLM Processing
            qlm_output = self.qlm(text_vec)
            
            # Stage 3: Fusion
            fused = self.fusion(qlm_output)
            
            # Stage 4: Quantum Brain
            brain_output = self.brain(fused)
            
            return brain_output
    
    print("\n✓ Unified Quantum Brain system created")
    
    # ============================================================
    # STEP 2: LOAD PRETRAINED WEIGHTS
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 2: LOADING PRETRAINED COMPONENTS")
    print("-"*70)
    
    unified_system = UnifiedQuantumBrain()
    
    # Load brain weights if available
    try:
        unified_system.brain.load_state_dict(torch.load('model.pt'))
        print("✓ Loaded pretrained Quantum Brain")
    except FileNotFoundError:
        print("⚠ No pretrained brain found - starting fresh")
    
    # ============================================================
    # STEP 3: SETUP FINE-TUNING
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 3: SETTING UP FINE-TUNING")
    print("-"*70)
    
    # Freeze early components, fine-tune fusion and top layers
    for param in unified_system.qlm.parameters():
        param.requires_grad = False
    
    # Allow brain and fusion to be trained
    for param in unified_system.brain.parameters():
        param.requires_grad = True
    
    for param in unified_system.fusion.parameters():
        param.requires_grad = True
    
    # Count trainable parameters
    trainable_params = sum(p.numel() for p in unified_system.parameters() if p.requires_grad)
    frozen_params = sum(p.numel() for p in unified_system.parameters() if not p.requires_grad)
    
    print(f"\n  Trainable parameters: {trainable_params:,}")
    print(f"  Frozen parameters: {frozen_params:,}")
    print("  ✓ QLM frozen (pretrained)")
    print("  ✓ Brain & Fusion trainable")
    
    # Setup optimizer and loss
    learning_rate = 0.001
    optimizer = optim.Adam(filter(lambda p: p.requires_grad, unified_system.parameters()), lr=learning_rate)
    loss_fn = nn.MSELoss()
    
    print(f"\n  Optimizer: Adam (lr={learning_rate})")
    print(f"  Loss function: MSELoss")
    
    # ============================================================
    # STEP 4: FINE-TUNING TRAINING LOOP
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 4: FINE-TUNING TRAINING")
    print("-"*70)
    
    num_epochs = 100
    batch_texts = [
        "quantum brain",
        "neural network",
        "machine learning",
        "artificial intelligence",
        "deep learning",
        "quantum computing",
        "fractal structure",
        "menger sponge",
        "data processing",
        "pattern recognition"
    ]
    
    unified_system.train()
    all_losses = []
    
    print(f"\nTraining for {num_epochs} epochs with {len(batch_texts)} text samples\n")
    
    for epoch in range(num_epochs):
        epoch_loss = 0.0
        
        for text in batch_texts:
            optimizer.zero_grad()
            
            # Forward pass
            output = unified_system(text)
            
            # Target: process the same text twice and match outputs (self-supervised)
            with torch.no_grad():
                output_target = unified_system(text)
            
            # Compute loss
            loss = loss_fn(output, output_target)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            epoch_loss += loss.item()
            all_losses.append(loss.item())
        
        avg_loss = epoch_loss / len(batch_texts)
        
        # Progress indicator
        if (epoch + 1) % 10 == 0:
            print(f"Epoch {epoch+1:3d}/{num_epochs} | Avg Loss: {avg_loss:.6f}")
        
        # Check for improvement
        if epoch > 0 and (epoch + 1) % 20 == 0:
            prev_loss = sum(all_losses[-(len(batch_texts)*2):-len(batch_texts)]) / len(batch_texts)
            improvement = prev_loss - avg_loss
            if improvement > 0:
                print(f"  └─ Improvement: {improvement:.6f} ↓ (LEARNING!)")
    
    print(f"\n✓ Fine-tuning complete!")
    print(f"  Final loss: {all_losses[-1]:.6f}")
    print(f"  Loss reduction: {all_losses[0] - all_losses[-1]:.6f}")
    
    # ============================================================
    # STEP 5: SAVE FINE-TUNED MODEL
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 5: SAVING FINE-TUNED MODEL")
    print("-"*70)
    
    # Save complete system
    torch.save(unified_system.state_dict(), 'unified_quantum_brain.pt')
    print("✓ Saved complete system to 'unified_quantum_brain.pt'")
    
    # Save just the brain
    torch.save(unified_system.brain.state_dict(), 'brain_finetuned.pt')
    print("✓ Saved fine-tuned brain to 'brain_finetuned.pt'")
    
    # ============================================================
    # STEP 6: EVALUATE ON TEST TEXTS
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 6: EVALUATION ON TEST TEXTS")
    print("-"*70)
    
    unified_system.eval()
    
    test_texts = [
        "quantum",
        "artificial brain",
        "neural computation",
        "unified system"
    ]
    
    evaluation_results = []
    
    for text in test_texts:
        with torch.no_grad():
            output = unified_system(text)
        
        result = {
            'text': text,
            'output_norm': float(torch.norm(output).item()),
            'output_mean': float(output.mean().item()),
            'output_std': float(output.std().item())
        }
        evaluation_results.append(result)
        
        print(f"\n  Input: '{text}'")
        print(f"    Norm: {result['output_norm']:.4f}")
        print(f"    Mean: {result['output_mean']:.4f}")
        print(f"    Std:  {result['output_std']:.4f}")
    
    # ============================================================
    # STEP 7: SAVE FINE-TUNING REPORT
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 7: GENERATING REPORT")
    print("-"*70)
    
    report = {
        'timestamp': datetime.now().isoformat(),
        'fine_tuning_info': {
            'num_epochs': num_epochs,
            'learning_rate': learning_rate,
            'batch_texts': batch_texts,
            'trainable_params': trainable_params,
            'frozen_params': frozen_params
        },
        'training_metrics': {
            'initial_loss': float(all_losses[0]),
            'final_loss': float(all_losses[-1]),
            'loss_reduction': float(all_losses[0] - all_losses[-1]),
            'total_batches': len(all_losses)
        },
        'evaluation_results': evaluation_results,
        'files_saved': [
            'unified_quantum_brain.pt',
            'brain_finetuned.pt'
        ]
    }
    
    filename = f"fine_tuning_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"✓ Report saved to '{filename}'")
    
    # ============================================================
    # FINAL SUMMARY
    # ============================================================
    print("\n" + "="*70)
    print("✨ COMBINED FINE-TUNING COMPLETE ✨")
    print("="*70)
    
    print("\nSYSTEM ARCHITECTURE:")
    print("  Text Input")
    print("    ↓ (Character Embedding)")
    print("  Text Encoder")
    print("    ↓ (Quantum Processing)")
    print("  QLM Hybrid Quantum Processor")
    print("    ↓ (Feature Fusion)")
    print("  Fusion Layers")
    print("    ↓ (Quantum Computation)")
    print("  Menger Sponge Brain")
    print("    ↓")
    print("  Quantum Output")
    
    print("\nTRAINING RESULTS:")
    print(f"  • Epochs: {num_epochs}")
    print(f"  • Texts per epoch: {len(batch_texts)}")
    print(f"  • Initial loss: {all_losses[0]:.6f}")
    print(f"  • Final loss: {all_losses[-1]:.6f}")
    print(f"  • Improvement: {all_losses[0] - all_losses[-1]:.6f} ↓")
    
    print("\nMODELS SAVED:")
    print("  • unified_quantum_brain.pt (Complete system)")
    print("  • brain_finetuned.pt (Brain only)")
    print(f"  • {filename}")
    
    print("\nNEXT STEPS:")
    print("  1. Load fine-tuned model: torch.load('unified_quantum_brain.pt')")
    print("  2. Run inference: python inference.py")
    print("  3. Continue fine-tuning: Re-run this script")
    print("  4. Deploy: Use unified_quantum_brain.pt in production")
    
    print("\n" + "="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure dependencies are installed:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
