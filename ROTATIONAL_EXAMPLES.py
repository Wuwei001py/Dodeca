#!/usr/bin/env python3
"""
ROTATIONAL FRACTAL BRAIN - COMPREHENSIVE EXAMPLES
==================================================
Complete usage examples for the Rotational Fractal Brain system.

Contents:
1. Basic initialization and forward pass
2. Auto-rotation with different prompts
3. Manual layer rotation control
4. Rubik's cube moves demonstration
5. Training with rotation regularization
6. Integration with unified brain
7. Rotation state tracking and logging
8. Multiple rotation sequences

Author: Titan Quantum Brain System
"""

import torch
import numpy as np
from typing import Dict, List
from datetime import datetime


# ============================================================================
# EXAMPLE 1: Basic Initialization and Forward Pass
# ============================================================================

def example_1_basic_initialization():
    """
    Basic initialization and forward pass through the RotationalFractalBrain.
    
    This example demonstrates:
    - Creating a RotationalFractalBrain instance
    - Understanding the structure (floors and rooms)
    - Running a forward pass
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Basic Initialization and Forward Pass")
    print("=" * 70)
    
    # Import the class
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain with 3 floors and 8 rooms per floor
    brain = RotationalFractalBrain(
        num_floors=3,
        rooms_per_floor=8,
        enable_quantum=True
    )
    
    print(f"\n📊 Brain Structure:")
    print(f"   Total floors: {brain.num_floors}")
    print(f"   Rooms per floor: {brain.rooms_per_floor}")
    print(f"   Total rooms: {brain.num_floors * brain.rooms_per_floor}")
    
    # Show the skyscraper structure
    print(f"\n🏢 Skyscraper Structure:")
    for i, floor in enumerate(brain.skyscraper):
        print(f"   Floor {i}: {floor.num_rooms} rooms")
        for room in floor.rooms:
            print(f"      - Room {room.room_id} at {room.coords}")
    
    # Create sample input
    print(f"\n🔢 Input Specification:")
    from Titan_Quantum_Brainv2_classes import INPUT_DIM
    print(f"   Input dimension: {INPUT_DIM}")
    
    # Create random input tensor (batch_size=1, input_dim=8)
    input_tensor = torch.randn(1, INPUT_DIM)
    print(f"   Input shape: {input_tensor.shape}")
    print(f"   Input sample: {input_tensor[0, :4].tolist()}...")
    
    # Run forward pass
    print(f"\n▶️  Running Forward Pass:")
    brain.eval()  # Set to evaluation mode
    with torch.no_grad():
        output = brain(input_tensor)
    
    print(f"   Output shape: {output.shape}")
    print(f"   Output norm: {output.norm().item():.4f}")
    
    # Get routing weights
    weights = brain.router(input_tensor)
    print(f"   Routing weights shape: {weights.shape}")
    print(f"   Top 3 room weights: {weights[0, :3].tolist()}")
    
    print("\n✅ Example 1 Complete!")
    return brain


# ============================================================================
# EXAMPLE 2: Auto-Rotation with Different Prompts
# ============================================================================

def example_2_auto_rotation():
    """
    Auto-rotation based on prompt keywords.
    
    This example demonstrates:
    - How different prompts trigger different rotation patterns
    - The mapping between keywords and rotation axes
    - Observing the rotation state changes
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Auto-Rotation with Different Prompts")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    # Test prompts with different keywords
    test_prompts = [
        "Analyze this code structure",
        "Create a new function for data processing",
        "Find the bug in this algorithm",
        "Transform the data format",
        "Explain how neural networks work",
        "Review the implementation details"
    ]
    
    print("\n🔄 Testing Auto-Rotation Patterns:\n")
    
    for i, prompt in enumerate(test_prompts):
        # Get initial state
        initial_state = brain.get_rotation_state()
        initial_rots = initial_state['layer_rotations']
        
        # Apply prompt
        brain.rotate_prompt(prompt)
        
        # Get final state
        final_state = brain.get_rotation_state()
        final_rots = final_state['layer_rotations']
        
        # Calculate change
        change = [final_rots[j] - initial_rots[j] for j in range(len(initial_rots))]
        total_change = sum(abs(c) for c in change)
        
        # Determine primary axis
        axis_orients = final_state['axis_orientations']
        primary_axis = max(axis_orients, key=lambda k: abs(axis_orients[k]))
        
        print(f"[{i+1}] Prompt: \"{prompt[:40]}...\"")
        print(f"    → Primary Axis: {primary_axis.upper()}")
        print(f"    → Layer Rotations: {final_rots}")
        print(f"    → Total Change: {total_change}°")
        print()
        
        # Reset for next test (optional)
        # brain.reset_rotations()
    
    # Show rotation pattern reference
    print("\n📖 Rotation Pattern Reference:")
    print("   • 'Analyze', 'Review', 'Check' → Z-axis (in-plane)")
    print("   • 'Create', 'Build', 'Make' → X-axis (side view)")
    print("   • 'Find', 'Search', 'Look' → Y-axis (front view)")
    print("   • 'Transform', 'Convert' → X+Y combined")
    print("   • 'Explain', 'Describe' → Gentle Z (30°)")
    
    print("\n✅ Example 2 Complete!")
    return brain


# ============================================================================
# EXAMPLE 3: Manual Layer Rotation Control
# ============================================================================

def example_3_manual_rotation():
    """
    Manual control of layer rotations.
    
    This example demonstrates:
    - Rotating specific layers manually
    - Using the RubiksRotationEngine API
    - Combining manual and auto-rotation
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Manual Layer Rotation Control")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    print("\n🔧 Manual Rotation Operations:\n")
    
    # Get engine reference
    engine = brain.engine
    
    # Initial state
    print("[INITIAL STATE]")
    state = engine.get_rotation_state()
    print(f"   Layer rotations: {state['layer_rotations']}")
    print(f"   Axis orientations: {state['axis_orientations']}")
    print(f"   Total operations: {state['total_operations']}")
    
    # Rotate specific layer
    print("\n[ROTATE LAYER 0 around Z-axis by 90°]")
    engine.rotate_layer(0, 'z', 90)
    state = engine.get_rotation_state()
    print(f"   Layer rotations: {state['layer_rotations']}")
    
    # Rotate all layers
    print("\n[ROTATE ALL LAYERS around X-axis by 45°]")
    engine.rotate_all_layers('x', 45)
    state = engine.get_rotation_state()
    print(f"   Layer rotations: {state['layer_rotations']}")
    print(f"   X-axis orientation: {state['axis_orientations']['x']}°")
    
    # Cycle layers
    print("\n[CYCLE LAYERS UP]")
    floors_before = [f.level for f in engine.floors]
    engine.cycle_layers('up')
    floors_after = [f.level for f in engine.floors]
    print(f"   Before: {floors_before}")
    print(f"   After:  {floors_after}")
    
    # Perform Rubik's cube move
    print("\n[RUBIK'S MOVE: Top face clockwise]")
    engine.rubik_move('top', 'clockwise')
    state = engine.get_rotation_state()
    print(f"   Total operations: {state['total_operations']}")
    
    # Reset rotations
    print("\n[RESET TO IDENTITY]")
    engine.reset_rotations()
    state = engine.get_rotation_state()
    print(f"   Layer rotations: {state['layer_rotations']}")
    print(f"   Total operations: {state['total_operations']}")
    
    # Show API reference
    print("\n📖 Manual Rotation API:")
    print("   engine.rotate_layer(layer_idx, axis, degrees)")
    print("   engine.rotate_all_layers(axis, degrees)")
    print("   engine.cycle_layers(direction)  # 'up' or 'down'")
    print("   engine.rubik_move(face, direction)  # face: 'top', 'bottom', 'front', 'back', 'left', 'right'")
    print("   engine.reset_rotations()")
    print("   engine.get_rotation_state()")
    print("   engine.set_rotation_state(state)")
    
    print("\n✅ Example 3 Complete!")
    return brain


# ============================================================================
# EXAMPLE 4: Rubik's Cube Moves Demonstration
# ============================================================================

def example_4_rubik_moves():
    """
    Demonstration of Rubik's cube style moves.
    
    This example demonstrates:
    - Understanding the Rubik's cube analogy
    - Performing moves on different faces
    - Visualizing the effect of moves
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Rubik's Cube Moves Demonstration")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    engine = brain.engine
    
    print("\n🎲 Rubik's Cube Face Mapping:\n")
    print("   Face      → Axis    → Layers Affected")
    print("   ──────────────────────────────────────")
    print("   'top'     → Z-axis  → All layers")
    print("   'bottom'  → Z-axis  → All layers")
    print("   'front'   → Y-axis  → Bottom half")
    print("   'back'    → Y-axis  → Top half")
    print("   'left'    → X-axis  → Left half")
    print("   'right'   → X-axis  → Right half")
    
    # Demonstrate moves
    print("\n🎯 Performing Sequential Moves:\n")
    
    moves = [
        ('top', 'clockwise'),
        ('front', 'clockwise'),
        ('right', 'counter_clockwise'),
        ('bottom', 'clockwise'),
        ('back', 'clockwise')
    ]
    
    state = engine.get_rotation_state()
    print(f"   Initial total operations: {state['total_operations']}")
    
    for i, (face, direction) in enumerate(moves):
        engine.rubik_move(face, direction)
        state = engine.get_rotation_state()
        print(f"   [{i+1}] {face:6s} {direction:16s} → Ops: {state['total_operations']}")
    
    # Show final state
    print("\n📊 Final State:")
    state = engine.get_rotation_state()
    print(f"   Layer rotations: {state['layer_rotations']}")
    print(f"   Axis orientations: {state['axis_orientations']}")
    print(f"   Total operations: {state['total_operations']}")
    
    # Reset and try a full sequence
    print("\n🔄 Reset and Try 'Solve' Sequence:")
    engine.reset_rotations()
    
    # Standard Rubik's cube notation for a simple move
    solve_sequence = [
        ('top', 'clockwise'),
        ('right', 'clockwise'),
        ('top', 'counter_clockwise'),
        ('right', 'counter_clockwise'),
        ('top', 'clockwise'),
        ('top', 'clockwise'),
        ('right', 'clockwise'),
        ('top', 'counter_clockwise'),
        ('right', 'counter_clockwise')
    ]
    
    for face, direction in solve_sequence:
        engine.rubik_move(face, direction)
    
    state = engine.get_rotation_state()
    print(f"   After 'solve' sequence:")
    print(f"   Layer rotations: {state['layer_rotations']}")
    print(f"   Total operations: {state['total_operations']}")
    
    print("\n✅ Example 4 Complete!")
    return brain


# ============================================================================
# EXAMPLE 5: Training with Rotation Regularization
# ============================================================================

def example_5_training_with_rotation():
    """
    Training the RotationalFractalBrain with rotation regularization.
    
    This example demonstrates:
    - Setting up training with RotationalTrainer
    - Using rotation regularization to penalize excessive rotation
    - Monitoring training progress
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 5: Training with Rotation Regularization")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import (
        RotationalFractalBrain, RotationalTrainer, INPUT_DIM
    )
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    
    # Create trainer with learning rate and rotation penalty
    trainer = RotationalTrainer(
        model=brain,
        learning_rate=0.001
    )
    
    # Configure rotation regularization
    trainer.rotation_loss_weight = 0.01  # Weight for rotation penalty
    
    print("\n🏋️ Training Configuration:")
    print(f"   Learning rate: {trainer.optimizer.param_groups[0]['lr']}")
    print(f"   Rotation loss weight: {trainer.rotation_loss_weight}")
    print(f"   Optimizer: {type(trainer.optimizer).__name__}")
    
    # Generate synthetic training data
    print("\n📊 Generating Training Data:")
    batch_size = 8
    num_epochs = 5
    
    input_data = torch.randn(batch_size, INPUT_DIM)
    target_data = torch.randn(batch_size, INPUT_DIM)
    
    print(f"   Batch size: {batch_size}")
    print(f"   Input shape: {input_data.shape}")
    print(f"   Target shape: {target_data.shape}")
    print(f"   Epochs: {num_epochs}")
    
    # Training loop
    print("\n▶️  Training Progress:\n")
    
    for epoch in range(num_epochs):
        # Apply random rotation for this step
        prompts = [
            "Analyze", "Create", "Find", "Transform", "Explain"
        ]
        import random
        prompt = random.choice(prompts)
        
        # Train step
        loss, output = trainer.train_step(
            input_data, 
            target_data,
            prompt=prompt
        )
        
        # Get status
        status = trainer.get_status()
        
        if (epoch + 1) % 1 == 0:
            print(f"   Epoch {epoch+1}/{num_epochs} | Loss: {loss:.6f} | "
                  f"Avg Loss: {status['avg_loss']:.6f} | "
                  f"Rot Ops: {status['rotation_state']['total_operations']}")
    
    # Final status
    print("\n📊 Final Training Status:")
    status = trainer.get_status()
    print(f"   Current loss: {status['current_loss']:.6f}")
    print(f"   Average loss: {status['avg_loss']:.6f}")
    print(f"   Total training steps: {len(trainer.loss_history)}")
    print(f"   Final rotation ops: {status['rotation_state']['total_operations']}")
    
    # Plot loss history
    print("\n📈 Loss History:")
    print(f"   {trainer.loss_history}")
    
    print("\n✅ Example 5 Complete!")
    return brain, trainer


# ============================================================================
# EXAMPLE 6: Integration with Unified Brain
# ============================================================================

def example_6_unified_integration():
    """
    Integration with the unified spectrometry brain.
    
    This example demonstrates:
    - Creating RotationalSpectrometryBrain
    - Using RotationalDriver for simplified API
    - Processing text with auto-rotation
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Integration with Unified Brain")
    print("=" * 70)
    
    from unified_spectrometry_brain import (
        RotationalSpectrometryBrain, RotationalDriver
    )
    
    print("\n🔗 Creating Integrated System:\n")
    
    # Create rotational spectrometry brain
    brain = RotationalSpectrometryBrain(
        num_floors=3,
        rooms_per_floor=8,
        memory_dim=256,
        spec_feature_dim=64,
        enable_quantum=True
    )
    
    print(f"   ✓ RotationalSpectrometryBrain created")
    print(f"   ✓ Floors: {brain.brain.num_floors}")
    print(f"   ✓ Rooms per floor: {brain.brain.rooms_per_floor}")
    
    # Create driver
    driver = RotationalDriver(brain)
    print(f"   ✓ RotationalDriver created")
    
    # Test prompts
    test_texts = [
        "Analyze the code structure",
        "Create a new database schema",
        "Find all references to this function"
    ]
    
    print("\n📝 Processing Text with Auto-Rotation:\n")
    
    for text in test_texts:
        print(f"Input: \"{text}\"")
        
        # Process with driver (auto-rotates based on prompt)
        result = driver.process_text(text)
        
        # Show results
        print(f"   → Rotation state: {result['rotation_state']['layer_rotations']}")
        print(f"   → Processing intensity: {result['routing_info']['processing_intensity']:.2f}")
        print(f"   → Retrieval mode: {result['routing_info']['retrieval_mode']}")
        print()
    
    # Manual rotation demo
    print("🔧 Manual Rotation via Driver:")
    print("   Rotating layer 0 around Z-axis by 90°...")
    driver.manual_rotate(0, 'z', 90)
    
    rot_state = brain.get_rotation_state()
    print(f"   New layer rotations: {rot_state['layer_rotations']}")
    
    print("\n✅ Example 6 Complete!")
    return brain, driver


# ============================================================================
# EXAMPLE 7: Rotation State Tracking and Logging
# ============================================================================

def example_7_state_tracking():
    """
    Rotation state tracking and logging.
    
    This example demonstrates:
    - Getting detailed rotation state
    - Tracking state over time
    - Using the physics logger
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 7: Rotation State Tracking and Logging")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    # Create state history
    state_history = []
    
    print("\n📋 Tracking Rotation State Over Time:\n")
    
    # Apply sequence of rotations
    prompts = [
        "Analyze this",
        "Create that",
        "Find something",
        "Transform data"
    ]
    
    for i, prompt in enumerate(prompts):
        # Get state before
        before_state = brain.get_rotation_state()
        
        # Apply rotation
        brain.rotate_prompt(prompt)
        
        # Get state after
        after_state = brain.get_rotation_state()
        
        # Calculate change
        layer_change = [
            after_state['layer_rotations'][j] - before_state['layer_rotations'][j]
            for j in range(len(before_state['layer_rotations']))
        ]
        
        # Store in history
        state_history.append({
            'step': i + 1,
            'prompt': prompt,
            'state': after_state.copy(),
            'change': layer_change
        })
        
        print(f"[Step {i+1}] Prompt: \"{prompt}\"")
        print(f"         Layers: {after_state['layer_rotations']}")
        print(f"         Change: {layer_change}")
        print()
    
    # Show detailed state for each room
    print("🏢 Detailed Room States:")
    print("-" * 50)
    
    for floor_idx, floor in enumerate(brain.skyscraper):
        print(f"\nFloor {floor_idx}:")
        for room in floor.rooms:
            info = room.get_rotation_info()
            rot_euler = info['rotation_euler']
            print(f"   Room {room.room_id}: Euler={rot_euler}")
    
    # Export state history
    print("\n📊 State History Summary:")
    print(f"   Total steps: {len(state_history)}")
    print(f"   Total operations: {state_history[-1]['state']['total_operations']}")
    
    # Calculate statistics
    all_changes = []
    for entry in state_history:
        all_changes.extend(entry['change'])
    
    print(f"   Mean layer change: {np.mean(all_changes):.2f}°")
    print(f"   Max layer change: {np.max(all_changes):.2f}°")
    
    # Using the physics logger
    print("\n🔬 Physics Logger Output:")
    from Titan_Quantum_Brainv2_classes import rotational_physics_logger
    
    input_vec = torch.randn(1, 8)
    weights = brain.router(input_vec)
    rotational_physics_logger(input_vec, weights, engine=brain.engine, brain=brain)
    
    print("\n✅ Example 7 Complete!")
    return brain, state_history


# ============================================================================
# EXAMPLE 8: Multiple Rotation Sequences
# ============================================================================

def example_8_rotation_sequences():
    """
    Demonstrating multiple rotation sequences.
    
    This example demonstrates:
    - Creating rotation sequences for different tasks
    - Resetting between sequences
    - Comparing sequence effects
    """
    print("\n" + "=" * 70)
    print("EXAMPLE 8: Multiple Rotation Sequences")
    print("=" * 70)
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    # Define different rotation sequences
    sequences = {
        'analysis_mode': [
            ('prompt', 'Analyze code'),
            ('prompt', 'Review structure'),
            ('prompt', 'Check logic')
        ],
        'creative_mode': [
            ('prompt', 'Create new feature'),
            ('prompt', 'Build component'),
            ('prompt', 'Generate solution')
        ],
        'search_mode': [
            ('prompt', 'Find bug'),
            ('prompt', 'Search error'),
            ('prompt', 'Look for issue')
        ],
        'transformation_mode': [
            ('prompt', 'Transform data'),
            ('prompt', 'Convert format'),
            ('prompt', 'Change structure')
        ]
    }
    
    results = {}
    
    print("\n🔄 Running Different Rotation Sequences:\n")
    
    for seq_name, sequence in sequences.items():
        print(f"[{seq_name.upper().replace('_', ' ')}]")
        
        # Reset brain
        brain.reset_rotations()
        initial_state = brain.get_rotation_state()
        
        # Apply sequence
        for action, value in sequence:
            if action == 'prompt':
                brain.rotate_prompt(value)
            elif action == 'rotate':
                parts = value.split()
                layer_idx = int(parts[0])
                axis = parts[1]
                degrees = int(parts[2])
                brain.engine.rotate_layer(layer_idx, axis, degrees)
        
        final_state = brain.get_rotation_state()
        
        # Store results
        results[seq_name] = {
            'initial': initial_state,
            'final': final_state,
            'total_rotation': sum(abs(r) for r in final_state['layer_rotations'])
        }
        
        print(f"   Initial: {initial_state['layer_rotations']}")
        print(f"   Final:   {final_state['layer_rotations']}")
        print(f"   Total:   {results[seq_name]['total_rotation']}° rotation")
        print()
    
    # Compare sequences
    print("\n📊 Sequence Comparison:")
    print("-" * 50)
    print(f"{'Sequence':<20} {'Total Rotation':>15} {'Operations':>12}")
    print("-" * 50)
    
    for seq_name, data in results.items():
        print(f"{seq_name:<20} {data['total_rotation']:>12}° {final_state['total_operations']:>12}")
    
    # Show axis preferences
    print("\n🎯 Axis Preferences by Mode:")
    for seq_name, data in results.items():
        axis_orients = data['final']['axis_orientations']
        dominant = max(axis_orients, key=lambda k: abs(axis_orients[k]))
        print(f"   {seq_name:<20} → {dominant.upper()}-axis")
    
    # Custom sequence example
    print("\n🎨 Custom Sequence (Manual + Auto):")
    brain.reset_rotations()
    
    # Manual rotations
    brain.engine.rotate_layer(0, 'z', 90)
    brain.engine.rotate_layer(1, 'x', 45)
    
    # Auto rotation
    brain.rotate_prompt("Find the error")
    
    state = brain.get_rotation_state()
    print(f"   After custom sequence: {state['layer_rotations']}")
    print(f"   Total operations: {state['total_operations']}")
    
    print("\n✅ Example 8 Complete!")
    return brain, results


# ============================================================================
# MAIN DEMONSTRATION
# ============================================================================

def run_all_examples():
    """
    Run all examples in sequence.
    """
    print("\n" + "=" * 70)
    print("ROTATIONAL FRACTAL BRAIN - COMPREHENSIVE EXAMPLES")
    print("=" * 70)
    print("\nThis file contains 8 examples demonstrating various aspects")
    print("of the Rotational Fractal Brain system.")
    print("\nRunning all examples...")
    
    examples = [
        ("Basic Initialization", example_1_basic_initialization),
        ("Auto-Rotation", example_2_auto_rotation),
        ("Manual Rotation", example_3_manual_rotation),
        ("Rubik's Cube Moves", example_4_rubik_moves),
        ("Training with Rotation", example_5_training_with_rotation),
        ("Unified Integration", example_6_unified_integration),
        ("State Tracking", example_7_state_tracking),
        ("Rotation Sequences", example_8_rotation_sequences)
    ]
    
    for i, (name, func) in enumerate(examples):
        print(f"\n{'='*70}")
        print(f"EXAMPLE {i+1}/8: {name}")
        print(f"{'='*70}")
        try:
            func()
        except Exception as e:
            print(f"\n⚠️  Example failed: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 70)
    print("ALL EXAMPLES COMPLETED")
    print("=" * 70)


# --- QUICK TEST ---

def quick_test():
    """Quick test of core functionality"""
    print("\n[QUICK TEST]\n")
    
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    brain = RotationalFractalBrain(num_floors=2, rooms_per_floor=4)
    brain.eval()
    
    # Test rotation
    brain.rotate_prompt("Analyze this")
    state = brain.get_rotation_state()
    print(f"✓ Rotation after 'Analyze': {state['layer_rotations']}")
    
    # Test forward pass
    import torch
    x = torch.randn(1, 8)
    with torch.no_grad():
        out = brain(x)
    print(f"✓ Forward pass: output shape {out.shape}")
    
    # Test reset
    brain.reset_rotations()
    state = brain.get_rotation_state()
    print(f"✓ Reset: {state['layer_rotations']}")
    
    print("\n✅ Quick test passed!\n")


# --- MAIN ---

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--quick':
            quick_test()
        elif sys.argv[1] == '--example':
            # Run specific example
            idx = int(sys.argv[2]) - 1 if len(sys.argv) > 2 else 0
            examples = [
                example_1_basic_initialization,
                example_2_auto_rotation,
                example_3_manual_rotation,
                example_4_rubik_moves,
                example_5_training_with_rotation,
                example_6_unified_integration,
                example_7_state_tracking,
                example_8_rotation_sequences
            ]
            if 0 <= idx < len(examples):
                examples[idx]()
            else:
                print(f"Invalid example index: {idx}")
        else:
            print("Usage: python ROTATIONAL_EXAMPLES.py [--quick | --example N]")
    else:
        run_all_examples()

