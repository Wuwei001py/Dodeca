#!/usr/bin/env python3
"""
QUANTUM BRAIN INFERENCE SCRIPT
Use your trained Quantum Brain to make predictions on new text inputs
"""

import torch
import torch.nn as nn
import sys
import json
from datetime import datetime

print("\n" + "="*70)
print("TITAN QUANTUM BRAIN - INFERENCE ENGINE")
print("="*70)

try:
    # Import the brain
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, INPUT_DIM
    
    print("\n✓ Quantum Brain components loaded")
    
    # ============================================================
    # STEP 1: LOAD TRAINED MODEL
    # ============================================================
    print("\n[LOADING MODEL]")
    brain = TitanMengerBrain()
    
    try:
        brain.load_state_dict(torch.load('model.pt'))
        print("✓ Loaded trained model from 'model.pt'")
        model_loaded = True
    except FileNotFoundError:
        print("⚠ No trained model found - using fresh initialization")
        model_loaded = False
    
    brain.eval()  # Set to evaluation mode
    
    # ============================================================
    # STEP 2: CREATE TEXT ENCODER
    # ============================================================
    print("\n[TEXT ENCODER]")
    
    class QuantumTextEncoder(nn.Module):
        """Encode text into quantum brain input"""
        def __init__(self, output_dim=INPUT_DIM):
            super().__init__()
            self.embedding = nn.Embedding(256, 128)
            self.fc_layers = nn.Sequential(
                nn.Linear(128, 64),
                nn.ReLU(),
                nn.Linear(64, output_dim)
            )
            
        def forward(self, text):
            # Convert text to character indices
            char_indices = torch.tensor([ord(c) for c in text], dtype=torch.long)
            # Embed characters
            embedded = self.embedding(char_indices)
            # Average pooling
            avg_embedded = embedded.mean(dim=0, keepdim=True)
            # Project to brain input dimension
            output = torch.tanh(self.fc_layers(avg_embedded))
            return output
    
    encoder = QuantumTextEncoder(INPUT_DIM)
    print(f"✓ Text encoder created (output: {INPUT_DIM} dims)")
    
    # ============================================================
    # STEP 3: INFERENCE FUNCTION
    # ============================================================
    
    def predict(text_input, brain_model, text_encoder):
        """Run inference on text input"""
        with torch.no_grad():
            # Encode text
            encoded = text_encoder(text_input)
            
            # Process through brain
            output = brain_model(encoded)
            
            # Generate interpretation
            output_norm = torch.norm(output).item()
            output_mean = output.mean().item()
            output_std = output.std().item()
            output_entropy = -torch.sum(torch.softmax(output, dim=1) * torch.log(torch.softmax(output, dim=1) + 1e-8)).item()
            
            return {
                'input': text_input,
                'input_shape': str(encoded.shape),
                'output_shape': str(output.shape),
                'output_norm': output_norm,
                'output_mean': output_mean,
                'output_std': output_std,
                'output_entropy': output_entropy,
                'output_vector': output[0].numpy().tolist(),
                'timestamp': datetime.now().isoformat()
            }
    
    # ============================================================
    # STEP 4: INTERACTIVE INFERENCE LOOP
    # ============================================================
    print("\n" + "="*70)
    print("INFERENCE MODE - Enter text for quantum brain processing")
    print("="*70)
    print("\nCommands:")
    print("  • Type text to process it")
    print("  • 'batch' to run batch examples")
    print("  • 'stats' to see model statistics")
    print("  • 'save' to save inference results")
    print("  • 'exit' or 'quit' to leave")
    print("\n" + "-"*70 + "\n")
    
    inference_history = []
    
    while True:
        user_input = input("\033[96m[QUANTUM BRAIN] >> \033[0m").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() in ['exit', 'quit']:
            print("\n✓ Exiting inference engine")
            break
            
        # ========================================
        # BATCH TEST
        # ========================================
        elif user_input.lower() == 'batch':
            print("\n" + "-"*70)
            print("BATCH INFERENCE TEST")
            print("-"*70)
            
            batch_tests = [
                "Hello Quantum Brain",
                "Machine Learning",
                "Fractal Reality",
                "Quantum Computing",
                "Neural Networks",
                "Artificial Intelligence",
                "Deep Learning"
            ]
            
            batch_results = []
            for test_text in batch_tests:
                result = predict(test_text, brain, encoder)
                batch_results.append(result)
                inference_history.append(result)
                
                print(f"\n  Input: '{test_text}'")
                print(f"    Norm: {result['output_norm']:.4f}")
                print(f"    Mean: {result['output_mean']:.4f}")
                print(f"    Std:  {result['output_std']:.4f}")
                print(f"    Entropy: {result['output_entropy']:.4f}")
            
            print("\n✓ Batch test complete")
        
        # ========================================
        # MODEL STATISTICS
        # ========================================
        elif user_input.lower() == 'stats':
            print("\n" + "-"*70)
            print("MODEL STATISTICS")
            print("-"*70)
            
            total_params = sum(p.numel() for p in brain.parameters())
            trainable_params = sum(p.numel() for p in brain.parameters() if p.requires_grad)
            
            print(f"\n  Brain Architecture: Menger Sponge Lattice")
            print(f"  Total parameters: {total_params:,}")
            print(f"  Trainable parameters: {trainable_params:,}")
            print(f"  Model size: ~{total_params * 4 / 1024 / 1024:.2f} MB")
            print(f"  Input dimension: {INPUT_DIM}")
            print(f"  Model loaded: {'Yes' if model_loaded else 'No (Fresh)'}")
            print(f"  Inferences run: {len(inference_history)}")
        
        # ========================================
        # SAVE RESULTS
        # ========================================
        elif user_input.lower() == 'save':
            filename = f"inference_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            
            save_data = {
                'session_info': {
                    'timestamp': datetime.now().isoformat(),
                    'model_loaded': model_loaded,
                    'total_inferences': len(inference_history)
                },
                'inference_results': inference_history
            }
            
            with open(filename, 'w') as f:
                json.dump(save_data, f, indent=2)
            
            print(f"\n✓ Results saved to '{filename}'")
            print(f"  Total inferences: {len(inference_history)}")
        
        # ========================================
        # REGULAR INFERENCE
        # ========================================
        else:
            result = predict(user_input, brain, encoder)
            inference_history.append(result)
            
            print(f"\n[PROCESSING] '{user_input}'")
            print(f"  Output shape: {result['output_shape']}")
            print(f"  Norm: {result['output_norm']:.4f}")
            print(f"  Mean: {result['output_mean']:.4f}")
            print(f"  Std: {result['output_std']:.4f}")
            print(f"  Entropy: {result['output_entropy']:.4f}")
            
            # Interpretation
            if result['output_entropy'] > 1.5:
                status = "DIVERGENT (High uncertainty)"
                symbol = "⚡"
            elif result['output_entropy'] > 0.8:
                status = "COHERENT (Normal state)"
                symbol = "◆"
            else:
                status = "COLLAPSED (Low entropy)"
                symbol = "●"
            
            print(f"\n  Status: {symbol} {status}")
            print()
    
    # ============================================================
    # SAVE FINAL SESSION
    # ============================================================
    if inference_history:
        print("\n[SAVING SESSION]")
        final_filename = f"inference_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        session_data = {
            'session_info': {
                'timestamp': datetime.now().isoformat(),
                'model_loaded': model_loaded,
                'total_inferences': len(inference_history)
            },
            'inference_results': inference_history
        }
        
        with open(final_filename, 'w') as f:
            json.dump(session_data, f, indent=2)
        
        print(f"✓ Session saved to '{final_filename}'")
        print(f"  Total inferences: {len(inference_history)}")
    
    print("\n" + "="*70)
    print("✨ INFERENCE SESSION COMPLETE ✨")
    print("="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure all required packages are installed:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
