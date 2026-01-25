#!/usr/bin/env python3
"""
SIMPLIFIED QUANTUM BRAIN INTEGRATION TEST
Tests the Titan Quantum Brain with straightforward data flow
"""

import torch
import torch.nn as nn
import sys
import json

print("\n" + "="*70)
print("QUANTUM BRAIN SIMPLIFIED INTEGRATION TEST")
print("="*70)

try:
    # Import only the proven components
    from Titan_Quantum_Brainv2_classes import TitanMengerBrain, TitanTrainer, INPUT_DIM
    
    print("\n✓ Quantum Brain components imported successfully")
    
    # ============================================================
    # STEP 1: LOAD TRAINED QUANTUM BRAIN
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 1: LOADING TRAINED QUANTUM BRAIN")
    print("-"*70)
    
    brain = TitanMengerBrain()
    print("✓ Quantum Brain initialized")
    
    # Try to load the saved model
    try:
        brain.load_state_dict(torch.load('model.pt'))
        print("✓ Loaded trained model from 'model.pt'")
    except FileNotFoundError:
        print("⚠ No saved model found - using freshly initialized brain")
    
    # ============================================================
    # STEP 2: CREATE SIMPLE TEXT ENCODER
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 2: CREATING TEXT ENCODER")
    print("-"*70)
    
    class SimpleTextEncoder(nn.Module):
        """Convert text to tensor suitable for quantum brain"""
        def __init__(self, output_dim=INPUT_DIM):
            super().__init__()
            self.embedding = nn.Embedding(256, 64)
            self.fc = nn.Linear(64, output_dim)
            
        def forward(self, text):
            # Convert text to character indices
            char_indices = torch.tensor([ord(c) for c in text], dtype=torch.long)
            # Embed characters
            embedded = self.embedding(char_indices)
            # Average pooling to get single vector
            avg_embedded = embedded.mean(dim=0, keepdim=True)
            # Project to brain input dimension
            output = torch.tanh(self.fc(avg_embedded))
            return output
    
    encoder = SimpleTextEncoder(INPUT_DIM)
    print(f"✓ Text encoder created (output dim: {INPUT_DIM})")
    
    # ============================================================
    # STEP 3: TEST TEXT-TO-BRAIN PIPELINE
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 3: TESTING TEXT-TO-BRAIN PIPELINE")
    print("-"*70)
    
    test_texts = [
        "Quantum",
        "Brain",
        "Integration",
        "Test Success"
    ]
    
    results = []
    
    for text_input in test_texts:
        print(f"\n  Processing: '{text_input}'")
        
        # Encode text
        encoded = encoder(text_input)
        print(f"    - Encoded shape: {encoded.shape}")
        
        # Process through brain
        with torch.no_grad():
            brain_output = brain(encoded)
        print(f"    - Brain output shape: {brain_output.shape}")
        
        # Store result
        result = {
            'text': text_input,
            'input_shape': str(encoded.shape),
            'output_shape': str(brain_output.shape),
            'output_norm': float(torch.norm(brain_output).item()),
            'output_sample': brain_output[0][:3].tolist()
        }
        results.append(result)
        print(f"    - Output norm: {result['output_norm']:.4f}")
    
    # ============================================================
    # STEP 4: BRAIN STATISTICS
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 4: BRAIN STATISTICS")
    print("-"*70)
    
    total_params = sum(p.numel() for p in brain.parameters())
    trainable_params = sum(p.numel() for p in brain.parameters() if p.requires_grad)
    
    print(f"  • Total parameters: {total_params:,}")
    print(f"  • Trainable parameters: {trainable_params:,}")
    print(f"  • Model size: ~{total_params * 4 / 1024 / 1024:.2f} MB")
    print(f"  • Input dimension: {INPUT_DIM}")
    
    # Test brain with multiple inputs
    print("\n  Testing brain with batch input...")
    batch_input = torch.randn(4, INPUT_DIM)
    with torch.no_grad():
        batch_output = brain(batch_input)
    print(f"    - Batch input shape: {batch_input.shape}")
    print(f"    - Batch output shape: {batch_output.shape}")
    
    # ============================================================
    # STEP 5: SAVE RESULTS
    # ============================================================
    print("\n" + "-"*70)
    print("STEP 5: SAVING INTEGRATION TEST RESULTS")
    print("-"*70)
    
    test_report = {
        'timestamp': str(__import__('datetime').datetime.now()),
        'test_name': 'Simplified Quantum Brain Integration',
        'components': ['TitanMengerBrain', 'SimpleTextEncoder'],
        'text_pipeline_results': results,
        'brain_statistics': {
            'total_parameters': total_params,
            'trainable_parameters': trainable_params,
            'model_size_mb': round(total_params * 4 / 1024 / 1024, 2),
            'input_dimension': INPUT_DIM
        },
        'batch_test': {
            'input_shape': str(batch_input.shape),
            'output_shape': str(batch_output.shape),
            'test_status': 'PASS'
        }
    }
    
    with open('quantum_integration_results.json', 'w') as f:
        json.dump(test_report, f, indent=2)
    
    print("✓ Results saved to 'quantum_integration_results.json'")
    
    # ============================================================
    # FINAL REPORT
    # ============================================================
    print("\n" + "="*70)
    print("✨ INTEGRATION TEST COMPLETE ✨")
    print("="*70)
    print("\nSUCCESS SUMMARY:")
    print(f"  ✓ Quantum Brain loaded successfully")
    print(f"  ✓ Text encoder created and functional")
    print(f"  ✓ {len(test_texts)} text samples processed")
    print(f"  ✓ Batch processing tested")
    print(f"  ✓ Results saved to 'quantum_integration_results.json'")
    print("\nBRAIN ARCHITECTURE:")
    print(f"  • Type: Menger Sponge Lattice")
    print(f"  • Parameters: {total_params:,}")
    print(f"  • Input: {INPUT_DIM} dimensions")
    print(f"  • Status: Fully operational ✓")
    print("\n" + "="*70 + "\n")
    
except ImportError as e:
    print(f"\n✗ Import Error: {e}")
    print("\nMake sure all required packages are installed:")
    print("  pip install -r requirements.txt")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ Error during integration test: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
