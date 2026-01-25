#!/usr/bin/env python3
"""
ROTATION MECHANICS TEST SUITE
==============================
Comprehensive tests for Rotational Fractal Brain mechanics.

Tests Include:
1. Individual room rotation
2. Floor rotation (Rubik's cube style)
3. Layer cycling (up/down)
4. Rotation state persistence
5. Rotation regularization in training
6. Rotation-aware routing

Author: Titan Quantum Brain System
"""

import torch
import torch.nn as nn
import numpy as np
import unittest
from typing import Dict, List
import math


class TestRotationalRoom(unittest.TestCase):
    """Tests for RotationalRoom class"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import RotationalRoom, INPUT_DIM
        
        self.room = RotationalRoom(coords=(0, 0, 0), room_id=0)
        self.input_dim = INPUT_DIM
        self.test_input = torch.randn(1, self.input_dim)
        
    def test_initialization(self):
        """Test room initialization"""
        self.assertEqual(self.room.room_id, 0)
        self.assertEqual(self.room.coords, (0, 0, 0))
        self.assertEqual(self.room.floor_level, 0)
        
        # Check rotation matrix is identity
        rot_matrix = self.room.get_rotation_matrix()
        expected = torch.eye(3)
        self.assertTrue(torch.allclose(rot_matrix, expected, atol=1e-5))
        
    def test_rotation_x_axis(self):
        """Test rotation around X axis"""
        initial_rot = self.room.get_rotation_matrix().clone()
        
        # Rotate 90 degrees around X
        self.room.rotate('x', math.radians(90))
        
        rot_matrix = self.room.get_rotation_matrix()
        
        # Check that rotation matrix is no longer identity
        self.assertFalse(torch.allclose(rot_matrix, initial_rot, atol=1e-5))
        
        # Verify it's a valid rotation matrix (orthogonal)
        R = rot_matrix.detach()
        self.assertTrue(torch.allclose(R @ R.T, torch.eye(3), atol=1e-5))
        
    def test_rotation_y_axis(self):
        """Test rotation around Y axis"""
        self.room.rotate('y', math.radians(90))
        rot_matrix = self.room.get_rotation_matrix()
        
        R = rot_matrix.detach()
        self.assertTrue(torch.allclose(R @ R.T, torch.eye(3), atol=1e-5))
        
    def test_rotation_z_axis(self):
        """Test rotation around Z axis"""
        self.room.rotate('z', math.radians(90))
        rot_matrix = self.room.get_rotation_matrix()
        
        R = rot_matrix.detach()
        self.assertTrue(torch.allclose(R @ R.T, torch.eye(3), atol=1e-5))
        
    def test_rotation_accumulation(self):
        """Test that rotations accumulate correctly"""
        # Initial rotation
        rot1 = self.room.get_rotation_matrix().clone()
        
        # Second rotation
        self.room.rotate('z', math.radians(90))
        rot2 = self.room.get_rotation_matrix().clone()
        
        # Third rotation
        self.room.rotate('z', math.radians(90))
        rot3 = self.room.get_rotation_matrix().clone()
        
        # Each rotation should change the matrix
        self.assertFalse(torch.allclose(rot1, rot2, atol=1e-5))
        self.assertFalse(torch.allclose(rot2, rot3, atol=1e-5))
        
        # 180 degrees should give different matrix than 90
        self.assertFalse(torch.allclose(rot1, rot3, atol=1e-5))
        
    def test_rotation_history(self):
        """Test rotation history tracking"""
        self.room.rotate('x', math.radians(45))
        self.room.rotate('y', math.radians(30))
        
        history = self.room.rotation_history
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]['axis'], 'x')
        self.assertEqual(history[0]['angle'], math.radians(45))
        self.assertEqual(history[1]['axis'], 'y')
        self.assertEqual(history[1]['angle'], math.radians(30))
        
    def test_get_rotation_info(self):
        """Test rotation info dictionary"""
        self.room.rotate('z', math.radians(90))
        info = self.room.get_rotation_info()
        
        self.assertEqual(info['room_id'], 0)
        self.assertEqual(info['position'], (0, 0, 0))
        self.assertEqual(info['floor_level'], 0)
        self.assertIn('rotation_matrix', info)
        self.assertIn('rotation_euler', info)
        self.assertEqual(info['num_rotations'], 1)
        
    def test_forward_pass(self):
        """Test forward pass through room"""
        self.room.eval()
        with torch.no_grad():
            output = self.room(self.test_input)
            
        self.assertEqual(output.shape, self.test_input.shape)
        
    def test_forward_pass_with_rotation(self):
        """Test forward pass with rotation applied"""
        self.room.rotate('z', math.radians(45))
        self.room.eval()
        
        with torch.no_grad():
            output = self.room(self.test_input, apply_rotation=True)
            
        self.assertEqual(output.shape, self.test_input.shape)


class TestSkyscraperFloor(unittest.TestCase):
    """Tests for SkyscraperFloor class"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import RotationalRoom, SkyscraperFloor, INPUT_DIM
        
        self.input_dim = INPUT_DIM
        self.test_input = torch.randn(1, self.input_dim)
        
        # Create rooms for floor
        rooms = [RotationalRoom(coords=(i, 0, 0), room_id=i) for i in range(4)]
        self.floor = SkyscraperFloor(level=0, rooms=rooms)
        
    def test_floor_initialization(self):
        """Test floor initialization"""
        self.assertEqual(self.floor.level, 0)
        self.assertEqual(self.floor.num_rooms, 4)
        self.assertEqual(self.floor.floor_rotation, 0)
        
    def test_rotate_floor_z(self):
        """Test rotating entire floor around Z axis"""
        initial_rotations = [r.get_rotation_matrix() for r in self.floor.rooms]
        
        self.floor.rotate_floor(axis='z', degrees=90)
        
        # Check that all rooms were rotated
        for i, room in enumerate(self.floor.rooms):
            rot = room.get_rotation_matrix()
            self.assertFalse(torch.allclose(rot, initial_rotations[i], atol=1e-5))
            
        # Check floor rotation state
        self.assertEqual(self.floor.floor_rotation, 90)
        
    def test_rotate_floor_x(self):
        """Test rotating entire floor around X axis"""
        self.floor.rotate_floor(axis='x', degrees=45)
        
        for room in self.floor.rooms:
            rot = room.get_rotation_matrix()
            R = rot.detach()
            self.assertTrue(torch.allclose(R @ R.T, torch.eye(3), atol=1e-5))
            
    def test_rotate_floor_accumulates(self):
        """Test that floor rotations accumulate"""
        self.assertEqual(self.floor.floor_rotation, 0)
        
        self.floor.rotate_floor('z', 90)
        self.assertEqual(self.floor.floor_rotation, 90)
        
        self.floor.rotate_floor('z', 90)
        self.assertEqual(self.floor.floor_rotation, 180)
        
        self.floor.rotate_floor('z', 90)
        self.assertEqual(self.floor.floor_rotation, 270)
        
        self.floor.rotate_floor('z', 90)
        self.assertEqual(self.floor.floor_rotation, 0)  # Wraps around
        
    def test_rubik_rotate_clockwise(self):
        """Test Rubik's cube style clockwise rotation"""
        initial_positions = self.floor.position_map.clone()
        
        self.floor.rubik_rotate('clockwise')
        
        new_positions = self.floor.position_map
        # Clockwise should shift positions
        expected = torch.roll(initial_positions, shifts=1, dims=0)
        self.assertTrue(torch.equal(new_positions, expected))
        
    def test_rubik_rotate_counter_clockwise(self):
        """Test Rubik's cube style counter-clockwise rotation"""
        initial_positions = self.floor.position_map.clone()
        
        self.floor.rubik_rotate('counter_clockwise')
        
        new_positions = self.floor.position_map
        # Counter-clockwise should shift positions opposite
        expected = torch.roll(initial_positions, shifts=-1, dims=0)
        self.assertTrue(torch.equal(new_positions, expected))
        
    def test_floor_forward_pass(self):
        """Test forward pass through floor"""
        self.floor.eval()
        with torch.no_grad():
            output = self.floor(self.test_input)
            
        self.assertEqual(output.shape, self.test_input.shape)
        
    def test_get_floor_info(self):
        """Test floor info dictionary"""
        info = self.floor.get_floor_info()
        
        self.assertEqual(info['level'], 0)
        self.assertEqual(info['num_rooms'], 4)
        self.assertEqual(info['floor_rotation'], 0)
        self.assertIn('room_positions', info)
        self.assertIn('rooms', info)
        self.assertEqual(len(info['rooms']), 4)


class TestRubiksRotationEngine(unittest.TestCase):
    """Tests for RubiksRotationEngine class"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import (
            RotationalRoom, SkyscraperFloor, RubiksRotationEngine, INPUT_DIM
        )
        
        self.input_dim = INPUT_DIM
        self.num_floors = 3
        self.engine = RubiksRotationEngine(num_floors=self.num_floors)
        
        # Create floors with rooms
        for level in range(self.num_floors):
            rooms = [RotationalRoom(coords=(i, 0, level), room_id=level*4+i) 
                    for i in range(4)]
            floor = SkyscraperFloor(level=level, rooms=rooms)
            self.engine.add_floor(floor)
            
    def test_engine_initialization(self):
        """Test engine initialization"""
        self.assertEqual(self.engine.num_floors, 3)
        self.assertEqual(len(self.engine.floors), 3)
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [0, 0, 0])
        self.assertEqual(state['total_operations'], 0)
        
    def test_rotate_layer(self):
        """Test rotating a specific layer"""
        self.engine.rotate_layer(0, 'z', 90)
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['layer_rotations'][0], 90)
        self.assertEqual(state['total_operations'], 1)
        
    def test_rotate_all_layers(self):
        """Test rotating all layers simultaneously"""
        self.engine.rotate_all_layers('x', 45)
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [45, 45, 45])
        self.assertEqual(state['axis_orientations']['x'], 45)
        
    def test_cycle_layers_up(self):
        """Test cycling layers up"""
        initial_floors = [f.level for f in self.engine.floors]
        
        self.engine.cycle_layers('up')
        
        new_floors = [f.level for f in self.engine.floors]
        # Up should move top floor to bottom
        expected = [initial_floors[-1]] + initial_floors[:-1]
        self.assertEqual(new_floors, expected)
        
    def test_cycle_layers_down(self):
        """Test cycling layers down"""
        initial_floors = [f.level for f in self.engine.floors]
        
        self.engine.cycle_layers('down')
        
        new_floors = [f.level for f in self.engine.floors]
        # Down should move bottom floor to top
        expected = initial_floors[1:] + [initial_floors[0]]
        self.assertEqual(new_floors, expected)
        
    def test_rubik_move_top(self):
        """Test Rubik's cube move on top face"""
        self.engine.rubik_move('top', 'clockwise')
        
        state = self.engine.get_rotation_state()
        # top face affects all layers (3) + 1 extra operation = 4
        self.assertEqual(state['total_operations'], 4)
        
    def test_rubik_move_bottom(self):
        """Test Rubik's cube move on bottom face"""
        self.engine.rubik_move('bottom', 'counter_clockwise')
        
        state = self.engine.get_rotation_state()
        # bottom face affects all layers (3) + 1 extra operation = 4
        self.assertEqual(state['total_operations'], 4)
        
    def test_rubik_move_front(self):
        """Test Rubik's cube move on front face"""
        self.engine.rubik_move('front', 'clockwise')
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['total_operations'], 1)
        
    def test_reset_rotations(self):
        """Test resetting all rotations"""
        # Apply some rotations
        self.engine.rotate_layer(0, 'z', 90)
        self.engine.rotate_layer(1, 'x', 45)
        self.engine.rotate_all_layers('y', 30)
        
        # Reset
        self.engine.reset_rotations()
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [0, 0, 0])
        self.assertEqual(state['axis_orientations'], {'x': 0, 'y': 0, 'z': 0})
        self.assertEqual(state['total_operations'], 0)
        
    def test_set_rotation_state(self):
        """Test setting rotation state"""
        new_state = {
            'layer_rotations': [90, 180, 270],
            'axis_orientations': {'x': 90, 'y': 90, 'z': 90},
            'total_operations': 5
        }
        
        self.engine.set_rotation_state(new_state)
        
        state = self.engine.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [90, 180, 270])
        self.assertEqual(state['total_operations'], 5)
        
    def test_engine_forward_pass(self):
        """Test forward pass through engine"""
        self.engine.eval()
        test_input = torch.randn(1, self.input_dim)
        
        with torch.no_grad():
            # Single floor
            output = self.engine(test_input, floor_idx=0)
            self.assertEqual(output.shape, test_input.shape)
            
            # All floors
            output = self.engine(test_input, floor_idx=None)
            self.assertEqual(output.shape, test_input.shape)


class TestRotationalFractalBrain(unittest.TestCase):
    """Tests for RotationalFractalBrain class"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain, INPUT_DIM
        
        self.input_dim = INPUT_DIM
        self.brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
        
    def test_brain_initialization(self):
        """Test brain initialization"""
        self.assertEqual(self.brain.num_floors, 3)
        self.assertEqual(self.brain.rooms_per_floor, 8)
        
        # Check skyscraper was built
        self.assertEqual(len(self.brain.skyscraper), 3)
        
        # Check rooms per floor
        for floor in self.brain.skyscraper:
            self.assertEqual(floor.num_rooms, 8)
            
    def test_rotate_prompt_analyze(self):
        """Test 'Analyze' prompt triggers Z-axis rotation"""
        self.brain.rotate_prompt("Analyze this code")
        
        state = self.brain.get_rotation_state()
        # Should have Z-axis rotation
        self.assertNotEqual(state['layer_rotations'], [0, 0, 0])
        
    def test_rotate_prompt_create(self):
        """Test 'Create' prompt triggers X-axis rotation"""
        self.brain.rotate_prompt("Create a new function")
        
        state = self.brain.get_rotation_state()
        # Should have some rotation
        self.assertNotEqual(state['layer_rotations'], [0, 0, 0])
        
    def test_rotate_prompt_find(self):
        """Test 'Find' prompt triggers Y-axis rotation"""
        self.brain.rotate_prompt("Find the bug")
        
        state = self.brain.get_rotation_state()
        self.assertNotEqual(state['layer_rotations'], [0, 0, 0])
        
    def test_rotate_prompt_transform(self):
        """Test 'Transform' prompt triggers combined rotation"""
        self.brain.rotate_prompt("Transform the data")
        
        state = self.brain.get_rotation_state()
        # Combined rotations should result in more total rotation
        total_rot = sum(abs(r) for r in state['layer_rotations'])
        self.assertGreater(total_rot, 90)  # More than single axis
        
    def test_rotate_prompt_explain(self):
        """Test 'Explain' prompt triggers gentle rotation"""
        self.brain.rotate_prompt("Explain how this works")
        
        state = self.brain.get_rotation_state()
        # Should be gentle (30 degree Z rotation)
        z_rot = abs(state['layer_rotations'][-1]) if state['layer_rotations'] else 0
        self.assertEqual(z_rot, 30)
        
    def test_rotate_prompt_default(self):
        """Test default prompt triggers random rotation"""
        initial_state = self.brain.get_rotation_state()
        
        self.brain.rotate_prompt("Random text")
        
        final_state = self.brain.get_rotation_state()
        # Should have changed from initial
        self.assertNotEqual(initial_state['layer_rotations'], 
                          final_state['layer_rotations'])
        
    def test_reset_rotations(self):
        """Test resetting all rotations"""
        # Apply multiple rotations
        self.brain.rotate_prompt("Analyze this")
        self.brain.rotate_prompt("Create that")
        self.brain.rotate_prompt("Find something")
        
        self.brain.reset_rotations()
        
        state = self.brain.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [0, 0, 0])
        self.assertEqual(state['total_operations'], 0)
        
    def test_set_rotation_state(self):
        """Test setting specific rotation state"""
        target_state = {
            'layer_rotations': [90, 90, 90],
            'axis_orientations': {'x': 90, 'y': 0, 'z': 0},
            'total_operations': 3
        }
        
        self.brain.set_rotation_state(target_state)
        
        state = self.brain.get_rotation_state()
        self.assertEqual(state['layer_rotations'], [90, 90, 90])
        
    def test_brain_forward_pass(self):
        """Test forward pass through brain"""
        self.brain.eval()
        test_input = torch.randn(1, self.input_dim)
        
        with torch.no_grad():
            output = self.brain(test_input)
            
        self.assertEqual(output.shape, test_input.shape)
        
    def test_brain_forward_pass_with_rotations(self):
        """Test forward pass with rotations applied"""
        self.brain.rotate_prompt("Analyze this")
        self.brain.eval()
        
        test_input = torch.randn(1, self.input_dim)
        
        with torch.no_grad():
            output = self.brain(test_input, apply_rotations=True)
            
        self.assertEqual(output.shape, test_input.shape)
        
    def test_multiple_rotation_sequence(self):
        """Test multiple consecutive rotations"""
        prompts = [
            "Analyze this",
            "Create a new function",
            "Find the bug",
            "Transform the data",
            "Explain the result"
        ]
        
        states = []
        for prompt in prompts:
            self.brain.rotate_prompt(prompt)
            states.append(self.brain.get_rotation_state())
            
        # Each rotation should have changed the state
        for i, state in enumerate(states):
            self.assertGreater(state['total_operations'], 0)
            
        # States should be different
        for i in range(len(states) - 1):
            self.assertNotEqual(states[i]['layer_rotations'], 
                              states[i+1]['layer_rotations'])


class TestRotationRegularization(unittest.TestCase):
    """Tests for rotation regularization in training"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import (
            RotationalFractalBrain, RotationalTrainer, INPUT_DIM
        )
        
        self.input_dim = INPUT_DIM
        self.brain = RotationalFractalBrain(num_floors=2, rooms_per_floor=4)
        self.trainer = RotationalTrainer(model=self.brain, learning_rate=0.001)
        
    def test_rotation_penalty_calculation(self):
        """Test rotation penalty calculation"""
        # Apply rotations
        self.brain.rotate_prompt("Transform this")
        
        state = self.brain.get_rotation_state()
        penalty = self.trainer._compute_rotation_penalty(state)
        
        # Penalty should be positive when rotations exist
        self.assertGreater(penalty, 0)
        
    def test_training_step_with_rotation(self):
        """Test training step with prompt-based rotation"""
        test_input = torch.randn(1, self.input_dim)
        target = torch.randn(1, self.input_dim)
        
        initial_loss = self.trainer.loss_history.copy()
        
        loss, output = self.trainer.train_step(
            test_input, target, prompt="Analyze this"
        )
        
        self.assertIsNotNone(loss)
        self.assertEqual(output.shape, test_input.shape)
        
        # Loss history should have increased
        self.assertGreater(len(self.trainer.loss_history), len(initial_loss))
        
    def test_training_without_prompt(self):
        """Test training step without prompt"""
        test_input = torch.randn(1, self.input_dim)
        target = torch.randn(1, self.input_dim)
        
        loss, output = self.trainer.train_step(test_input, target)
        
        self.assertIsNotNone(loss)
        self.assertEqual(output.shape, test_input.shape)
        
    def test_rotation_loss_weight(self):
        """Test that rotation loss weight affects total loss"""
        # High weight should penalize rotations more
        self.trainer.rotation_loss_weight = 1.0
        
        test_input = torch.randn(1, self.input_dim)
        target = torch.randn(1, self.input_dim)
        
        self.brain.rotate_prompt("Transform this")
        loss_high, _ = self.trainer.train_step(test_input, target, prompt="Analyze that")
        
        # Now with low weight
        self.trainer.rotation_loss_weight = 0.001
        loss_low, _ = self.trainer.train_step(test_input, target, prompt="Analyze that")
        
        # Both should complete without error
        self.assertIsNotNone(loss_high)
        self.assertIsNotNone(loss_low)


class TestRotationAwareRouter(unittest.TestCase):
    """Tests for RotationAwareRouter class"""
    
    def setUp(self):
        """Set up test fixtures"""
        from Titan_Quantum_Brainv2_classes import RotationAwareRouter, INPUT_DIM
        
        self.input_dim = INPUT_DIM
        self.router = RotationAwareRouter(num_rooms=8, num_floors=2)
        self.test_input = torch.randn(1, self.input_dim)
        
    def test_router_initialization(self):
        """Test router initialization"""
        self.assertEqual(self.router.num_rooms, 8)
        self.assertEqual(self.router.num_floors, 2)
        
    def test_router_without_rotation_state(self):
        """Test router without rotation state"""
        self.router.eval()
        with torch.no_grad():
            weights = self.router(self.test_input)
            
        self.assertEqual(weights.shape[1], 8)
        self.assertTrue(torch.allclose(weights.sum(dim=-1), torch.ones(1), atol=1e-5))
        
    def test_router_with_rotation_state(self):
        """Test router with rotation state"""
        rotation_state = {
            'layer_rotations': [90, 90],
            'total_operations': 2
        }
        
        self.router.eval()
        with torch.no_grad():
            weights = self.router(self.test_input, rotation_state=rotation_state)
            
        self.assertEqual(weights.shape[1], 8)
        self.assertTrue(torch.allclose(weights.sum(dim=-1), torch.ones(1), atol=1e-5))


# --- INTEGRATION TESTS ---

class TestIntegration(unittest.TestCase):
    """Integration tests for the complete rotation system"""
    
    def test_full_rotation_workflow(self):
        """Test complete workflow: create brain, rotate, process"""
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain, INPUT_DIM
        
        brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
        brain.eval()
        
        test_input = torch.randn(1, INPUT_DIM)
        
        # Initial state
        state1 = brain.get_rotation_state()
        
        # Rotate with prompts
        prompts = ["Analyze code", "Create function", "Find bug"]
        for prompt in prompts:
            brain.rotate_prompt(prompt)
            
        state2 = brain.get_rotation_state()
        
        # Process data
        with torch.no_grad():
            output = brain(test_input)
            
        # Verify
        self.assertNotEqual(state1['layer_rotations'], state2['layer_rotations'])
        self.assertEqual(output.shape, test_input.shape)
        
    def test_rotation_persistence_across_forward(self):
        """Test that rotations persist across multiple forward passes"""
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain, INPUT_DIM
        
        brain = RotationalFractalBrain(num_floors=2, rooms_per_floor=4)
        brain.eval()
        
        test_input = torch.randn(1, INPUT_DIM)
        
        # Apply rotation
        brain.rotate_prompt("Transform data")
        state_after_rotation = brain.get_rotation_state()
        
        # Multiple forward passes
        with torch.no_grad():
            for _ in range(5):
                output = brain(test_input)
                
        # State should be unchanged
        state_after_forward = brain.get_rotation_state()
        self.assertEqual(state_after_rotation['layer_rotations'],
                        state_after_forward['layer_rotations'])


# --- TEST RUNNER ---

def run_tests(verbose: int = 2):
    """
    Run all tests.
    
    Args:
        verbose: Verbosity level (1=low, 2=high)
    """
    print("\n" + "=" * 70)
    print("ROTATIONAL FRACTAL BRAIN - TEST SUITE")
    print("=" * 70 + "\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    test_classes = [
        TestRotationalRoom,
        TestSkyscraperFloor,
        TestRubiksRotationEngine,
        TestRotationalFractalBrain,
        TestRotationRegularization,
        TestRotationAwareRouter,
        TestIntegration
    ]
    
    for test_class in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(test_class))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=verbose)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)
    
    if result.wasSuccessful():
        print("\n✅ ALL TESTS PASSED!")
    else:
        print("\n❌ SOME TESTS FAILED")
        if result.failures:
            print("\n--- FAILURES ---")
            for test, traceback in result.failures:
                print(f"\n{test}:")
                print(traceback)
        if result.errors:
            print("\n--- ERRORS ---")
            for test, traceback in result.errors:
                print(f"\n{test}:")
                print(traceback)
    
    print("\n" + "=" * 70)
    
    return result.wasSuccessful()


def run_quick_tests():
    """Run a quick subset of critical tests"""
    print("\n[QUICK TEST MODE]\n")
    
    from Titan_Quantum_Brainv2_classes import (
        RotationalFractalBrain, INPUT_DIM
    )
    
    # Quick sanity checks
    brain = RotationalFractalBrain(num_floors=2, rooms_per_floor=4)
    brain.eval()
    
    test_input = torch.randn(1, INPUT_DIM)
    
    print("✓ Brain initialization")
    
    # Test rotation
    brain.rotate_prompt("Analyze this")
    state = brain.get_rotation_state()
    assert state['layer_rotations'] != [0, 0], "Rotation should have changed"
    print("✓ Prompt rotation")
    
    # Test forward pass
    with torch.no_grad():
        output = brain(test_input)
    assert output.shape == test_input.shape, "Output shape should match input"
    print("✓ Forward pass")
    
    # Test reset
    brain.reset_rotations()
    state = brain.get_rotation_state()
    assert state['layer_rotations'] == [0, 0], "Rotations should be reset"
    print("✓ Reset functionality")
    
    print("\n✅ Quick tests passed!\n")


# --- MAIN ---

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--quick':
        run_quick_tests()
    else:
        success = run_tests(verbose=2)
        sys.exit(0 if success else 1)

