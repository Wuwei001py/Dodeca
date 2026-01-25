#!/usr/bin/env python3
"""
VALIDATE ROTATION PATTERNS
==========================
Validates that prompt-based rotation patterns work correctly.

Tests:
1. "Analyze" → Z-axis rotation
2. "Create" → X-axis rotation
3. "Find" → Y-axis rotation
4. "Transform" → Combined rotation
5. "Explain" → Gentle rotation
6. Default (random) rotation

Author: Titan Quantum Brain System
"""

import torch
import numpy as np
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class RotationTestResult:
    """Result of a rotation pattern test"""
    prompt: str
    expected_axis: str
    expected_angle: float
    actual_rotation: Dict
    passed: bool
    details: str


class RotationPatternValidator:
    """
    Validates prompt-based rotation patterns for the Rotational Fractal Brain.
    
    Usage:
        from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
        from validate_rotation_patterns import RotationPatternValidator
        
        brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
        validator = RotationPatternValidator(brain)
        
        # Run all tests
        results = validator.run_all_tests()
        
        # Check specific pattern
        result = validator.test_analyze_pattern()
    """
    
    def __init__(self, brain=None, verbose: bool = True):
        """
        Initialize validator.
        
        Args:
            brain: RotationalFractalBrain instance (optional)
            verbose: Whether to print detailed output
        """
        self.brain = brain
        self.verbose = verbose
        self.results: List[RotationTestResult] = []
        
    def set_brain(self, brain):
        """Set the brain to validate"""
        self.brain = brain
        
    def _print(self, msg: str):
        """Print message if verbose"""
        if self.verbose:
            print(msg)
            
    def _reset_brain(self):
        """Reset brain to initial state"""
        if self.brain:
            self.brain.reset_rotations()
            
    def _get_axis_from_rotation(self, rotation_dict: Dict) -> Tuple[str, float]:
        """
        Determine the primary rotation axis and angle from rotation state.
        
        Returns:
            Tuple of (axis, angle)
        """
        layer_rots = rotation_dict.get('layer_rotations', [])
        axis_orients = rotation_dict.get('axis_orientations', {'x': 0, 'y': 0, 'z': 0})
        
        # Find the axis with the largest rotation
        max_angle = 0
        primary_axis = 'none'
        
        for axis, angle in axis_orients.items():
            if abs(angle) > max_angle:
                max_angle = abs(angle)
                primary_axis = axis
                
        # Also check layer rotations
        if not layer_rots:
            return primary_axis, max_angle
            
        # Layer rotations can differ from axis orientations
        # Return the axis with most consistent layer rotation
        return primary_axis, max_angle
        
    def _test_pattern(self, prompt: str, expected_axis: str, 
                      expected_angle: float, tolerance: float = 5.0) -> RotationTestResult:
        """
        Test a single rotation pattern.
        
        Args:
            prompt: The prompt to test
            expected_axis: Expected rotation axis ('x', 'y', 'z')
            expected_angle: Expected rotation angle in degrees
            tolerance: Acceptable deviation in degrees
            
        Returns:
            RotationTestResult
        """
        if self.brain is None:
            return RotationTestResult(
                prompt=prompt,
                expected_axis=expected_axis,
                expected_angle=expected_angle,
                actual_rotation={},
                passed=False,
                details="No brain set"
            )
            
        # Reset to clean state
        self._reset_brain()
        
        # Get initial state
        initial_state = self.brain.get_rotation_state()
        initial_rots = initial_state['layer_rotations']
        
        # Apply prompt
        self.brain.rotate_prompt(prompt)
        
        # Get final state
        final_state = self.brain.get_rotation_state()
        final_rots = final_state['layer_rotations']
        
        # Calculate rotation change
        rot_change = [final_rots[i] - initial_rots[i] for i in range(len(initial_rots))]
        
        # Determine actual axis and angle
        axis_orients = final_state.get('axis_orientations', {'x': 0, 'y': 0, 'z': 0})
        
        # Find dominant axis change
        axis_changes = {
            'x': sum(abs(rot_change[i]) for i in range(len(rot_change)) if i % 3 == 0),
            'y': sum(abs(rot_change[i]) for i in range(len(rot_change)) if i % 3 == 1),
            'z': sum(abs(rot_change[i]) for i in range(len(rot_change)) if i % 3 == 2)
        }
        
        actual_axis = max(axis_changes, key=axis_changes.get)
        actual_angle = axis_changes[actual_axis]
        
        # Check if it matches expected
        passed = (
            actual_axis == expected_axis and 
            abs(actual_angle - expected_angle) <= tolerance
        )
        
        details = (
            f"Expected: {expected_axis}-axis, {expected_angle}° | "
            f"Actual: {actual_axis}-axis, {actual_angle}° | "
            f"Change: {rot_change}"
        )
        
        return RotationTestResult(
            prompt=prompt,
            expected_axis=expected_axis,
            expected_angle=expected_angle,
            actual_rotation=final_state,
            passed=passed,
            details=details
        )
    
    def test_analyze_pattern(self) -> RotationTestResult:
        """
        Test "Analyze" prompt triggers Z-axis rotation.
        
        Expected: 90° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Analyze this code structure",
            expected_axis='z',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_review_pattern(self) -> RotationTestResult:
        """
        Test "Review" prompt triggers Z-axis rotation.
        
        Expected: 90° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Review the implementation",
            expected_axis='z',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_check_pattern(self) -> RotationTestResult:
        """
        Test "Check" prompt triggers Z-axis rotation.
        
        Expected: 90° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Check the logic",
            expected_axis='z',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_create_pattern(self) -> RotationTestResult:
        """
        Test "Create" prompt triggers X-axis rotation.
        
        Expected: 90° rotation around X-axis
        """
        result = self._test_pattern(
            prompt="Create a new function",
            expected_axis='x',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_build_pattern(self) -> RotationTestResult:
        """
        Test "Build" prompt triggers X-axis rotation.
        
        Expected: 90° rotation around X-axis
        """
        result = self._test_pattern(
            prompt="Build a new component",
            expected_axis='x',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_make_pattern(self) -> RotationTestResult:
        """
        Test "Make" prompt triggers X-axis rotation.
        
        Expected: 90° rotation around X-axis
        """
        result = self._test_pattern(
            prompt="Make it faster",
            expected_axis='x',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_generate_pattern(self) -> RotationTestResult:
        """
        Test "Generate" prompt triggers X-axis rotation.
        
        Expected: 90° rotation around X-axis
        """
        result = self._test_pattern(
            prompt="Generate a report",
            expected_axis='x',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_find_pattern(self) -> RotationTestResult:
        """
        Test "Find" prompt triggers Y-axis rotation.
        
        Expected: 90° rotation around Y-axis
        """
        result = self._test_pattern(
            prompt="Find the bug in this code",
            expected_axis='y',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_search_pattern(self) -> RotationTestResult:
        """
        Test "Search" prompt triggers Y-axis rotation.
        
        Expected: 90° rotation around Y-axis
        """
        result = self._test_pattern(
            prompt="Search for the error",
            expected_axis='y',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_look_pattern(self) -> RotationTestResult:
        """
        Test "Look" prompt triggers Y-axis rotation.
        
        Expected: 90° rotation around Y-axis
        """
        result = self._test_pattern(
            prompt="Look at the data",
            expected_axis='y',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_query_pattern(self) -> RotationTestResult:
        """
        Test "Query" prompt triggers Y-axis rotation.
        
        Expected: 90° rotation around Y-axis
        """
        result = self._test_pattern(
            prompt="Query the database",
            expected_axis='y',
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def test_transform_pattern(self) -> RotationTestResult:
        """
        Test "Transform" prompt triggers combined rotation.
        
        Expected: 45° rotation around both X and Y axes
        Total: 90° combined
        """
        result = self._test_pattern(
            prompt="Transform the data format",
            expected_axis='combined',
            expected_angle=90,  # 45° X + 45° Y = 90° total
            tolerance=15  # Allow more tolerance for combined rotations
        )
        self.results.append(result)
        return result
        
    def test_convert_pattern(self) -> RotationTestResult:
        """
        Test "Convert" prompt triggers combined rotation.
        
        Expected: 45° rotation around both X and Y axes
        """
        result = self._test_pattern(
            prompt="Convert the output",
            expected_axis='combined',
            expected_angle=90,
            tolerance=15
        )
        self.results.append(result)
        return result
        
    def test_change_pattern(self) -> RotationTestResult:
        """
        Test "Change" prompt triggers combined rotation.
        
        Expected: 45° rotation around both X and Y axes
        """
        result = self._test_pattern(
            prompt="Change the configuration",
            expected_axis='combined',
            expected_angle=90,
            tolerance=15
        )
        self.results.append(result)
        return result
        
    def test_explain_pattern(self) -> RotationTestResult:
        """
        Test "Explain" prompt triggers gentle rotation.
        
        Expected: 30° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Explain how this works",
            expected_axis='z',
            expected_angle=30
        )
        self.results.append(result)
        return result
        
    def test_describe_pattern(self) -> RotationTestResult:
        """
        Test "Describe" prompt triggers gentle rotation.
        
        Expected: 30° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Describe the process",
            expected_axis='z',
            expected_angle=30
        )
        self.results.append(result)
        return result
        
    def test_teach_pattern(self) -> RotationTestResult:
        """
        Test "Teach" prompt triggers gentle rotation.
        
        Expected: 30° rotation around Z-axis
        """
        result = self._test_pattern(
            prompt="Teach me about this",
            expected_axis='z',
            expected_angle=30
        )
        self.results.append(result)
        return result
        
    def test_default_pattern(self) -> RotationTestResult:
        """
        Test default (random) rotation pattern.
        
        Expected: Any rotation between 0-90° around any axis
        """
        # Reset to clean state
        self._reset_brain()
        
        if self.brain is None:
            result = RotationTestResult(
                prompt="random text",
                expected_axis='any',
                expected_angle=45,
                actual_rotation={},
                passed=False,
                details="No brain set"
            )
            self.results.append(result)
            return result
            
        # Get initial state
        initial_state = self.brain.get_rotation_state()
        initial_rots = initial_state['layer_rotations']
        
        # Apply random prompt
        self.brain.rotate_prompt("some random text that matches nothing")
        
        # Get final state
        final_state = self.brain.get_rotation_state()
        final_rots = final_state['layer_rotations']
        
        # Calculate rotation change
        rot_change = [abs(final_rots[i] - initial_rots[i]) for i in range(len(initial_rots))]
        total_change = sum(rot_change)
        
        # Default should trigger some rotation
        passed = total_change > 0
        
        details = (
            f"Default pattern triggered rotation | "
            f"Total change: {total_change}° | "
            f"Per layer: {rot_change}"
        )
        
        result = RotationTestResult(
            prompt="random text",
            expected_axis='any',
            expected_angle=45,
            actual_rotation=final_state,
            passed=passed,
            details=details
        )
        self.results.append(result)
        return result
        
    def test_multi_keyword_pattern(self) -> RotationTestResult:
        """
        Test prompt with multiple keywords.
        
        First keyword should take precedence.
        """
        # "Create" should take precedence over "Find"
        result = self._test_pattern(
            prompt="Create and find a solution",
            expected_axis='x',  # Create → X-axis
            expected_angle=90
        )
        self.results.append(result)
        return result
        
    def run_all_tests(self) -> List[RotationTestResult]:
        """
        Run all rotation pattern tests.
        
        Returns:
            List of test results
        """
        self._print("\n" + "=" * 70)
        self._print("ROTATION PATTERN VALIDATION")
        self._print("=" * 70)
        
        self.results = []
        
        # Test all patterns
        test_methods = [
            # Analyze patterns (Z-axis)
            self.test_analyze_pattern,
            self.test_review_pattern,
            self.test_check_pattern,
            
            # Create patterns (X-axis)
            self.test_create_pattern,
            self.test_build_pattern,
            self.test_make_pattern,
            self.test_generate_pattern,
            
            # Find patterns (Y-axis)
            self.test_find_pattern,
            self.test_search_pattern,
            self.test_look_pattern,
            self.test_query_pattern,
            
            # Transform patterns (combined)
            self.test_transform_pattern,
            self.test_convert_pattern,
            self.test_change_pattern,
            
            # Explain patterns (gentle Z)
            self.test_explain_pattern,
            self.test_describe_pattern,
            self.test_teach_pattern,
            
            # Default pattern
            self.test_default_pattern,
            
            # Multi-keyword
            self.test_multi_keyword_pattern
        ]
        
        for test_func in test_methods:
            result = test_func()
            status = "✅ PASS" if result.passed else "❌ FAIL"
            self._print(f"\n[{status}] {result.prompt}")
            self._print(f"        {result.details}")
            
        return self.results
        
    def get_summary(self) -> Dict:
        """
        Get summary of test results.
        
        Returns:
            Summary dictionary
        """
        total = len(self.results)
        passed = sum(1 for r in self.results if r.passed)
        failed = total - passed
        
        # Group by category
        categories = {
            'analyze': [],
            'create': [],
            'find': [],
            'transform': [],
            'explain': [],
            'default': []
        }
        
        for r in self.results:
            if r.expected_axis == 'z' and r.expected_angle == 90:
                categories['analyze'].append(r)
            elif r.expected_axis == 'x':
                categories['create'].append(r)
            elif r.expected_axis == 'y':
                categories['find'].append(r)
            elif r.expected_axis == 'combined':
                categories['transform'].append(r)
            elif r.expected_angle == 30:
                categories['explain'].append(r)
            else:
                categories['default'].append(r)
        
        return {
            'total_tests': total,
            'passed': passed,
            'failed': failed,
            'success_rate': (passed / total * 100) if total > 0 else 0,
            'categories': {
                cat: {
                    'total': len(results),
                    'passed': sum(1 for r in results if r.passed)
                }
                for cat, results in categories.items()
            },
            'failed_tests': [r for r in self.results if not r.passed]
        }
        
    def print_summary(self):
        """Print formatted summary of test results"""
        summary = self.get_summary()
        
        self._print("\n" + "=" * 70)
        self._print("VALIDATION SUMMARY")
        self._print("=" * 70)
        
        self._print(f"\n📊 OVERALL RESULTS")
        self._print(f"   Total Tests: {summary['total_tests']}")
        self._print(f"   Passed: {summary['passed']}")
        self._print(f"   Failed: {summary['failed']}")
        self._print(f"   Success Rate: {summary['success_rate']:.1f}%")
        
        self._print(f"\n📁 BY CATEGORY")
        for cat, data in summary['categories'].items():
            rate = (data['passed'] / data['total'] * 100) if data['total'] > 0 else 0
            cat_name = cat.upper()
            self._print(f"   {cat_name:12s}: {data['passed']:2d}/{data['total']:2d} ({rate:5.1f}%)")
            
        if summary['failed_tests']:
            self._print(f"\n❌ FAILED TESTS")
            for r in summary['failed_tests']:
                self._print(f"   - {r.prompt}")
                self._print(f"     Expected: {r.expected_axis}-axis, {r.expected_angle}°")
                self._print(f"     {r.details}")
        
        self._print("\n" + "=" * 70)
        
        if summary['failed'] == 0:
            self._print("\n✅ ALL PATTERNS VALIDATED SUCCESSFULLY!\n")
        else:
            self._print(f"\n⚠️  {summary['failed']} PATTERNS NEED ATTENTION\n")
            
    def benchmark_rotation_consistency(self, num_trials: int = 10) -> Dict:
        """
        Test that the same prompt produces consistent rotations.
        
        Args:
            num_trials: Number of times to repeat each test
            
        Returns:
            Benchmark results
        """
        self._print("\n" + "=" * 70)
        self._print("ROTATION CONSISTENCY BENCHMARK")
        self._print("=" * 70)
        
        test_prompts = [
            "Analyze this code",
            "Create a function",
            "Find the bug",
            "Transform the data"
        ]
        
        results = {}
        
        for prompt in test_prompts:
            self._print(f"\nTesting: '{prompt}'")
            rotation_results = []
            
            for trial in range(num_trials):
                self._reset_brain()
                self.brain.rotate_prompt(prompt)
                state = self.brain.get_rotation_state()
                rotation_results.append(state['layer_rotations'].copy())
                
            # Calculate consistency
            rotations_array = np.array(rotation_results)
            means = np.mean(rotations_array, axis=0)
            stds = np.std(rotations_array, axis=0)
            
            # Check if all rotations are the same
            all_same = all(
                np.allclose(r, rotation_results[0])
                for r in rotation_results
            )
            
            results[prompt] = {
                'rotations': rotation_results,
                'mean': means.tolist(),
                'std': stds.tolist(),
                'consistent': all_same
            }
            
            status = "✅ CONSISTENT" if all_same else "⚠️  VARIABLE"
            self._print(f"   {status} | Mean: {means} | Std: {stds}")
            
        return results


# --- STANDALONE VALIDATION FUNCTIONS ---

def validate_single_pattern(prompt: str, brain) -> RotationTestResult:
    """
    Validate a single rotation pattern.
    
    Args:
        prompt: The prompt to test
        brain: RotationalFractalBrain instance
        
    Returns:
        RotationTestResult
    """
    validator = RotationPatternValidator(brain, verbose=False)
    return validator._test_pattern(prompt, 'unknown', 0)


def validate_patterns_from_list(prompts: List[str], brain) -> List[RotationTestResult]:
    """
    Validate multiple rotation patterns from a list.
    
    Args:
        prompts: List of prompts to test
        brain: RotationalFractalBrain instance
        
    Returns:
        List of RotationTestResult
    """
    validator = RotationPatternValidator(brain, verbose=False)
    results = []
    
    for prompt in prompts:
        result = validator._test_pattern(prompt, 'unknown', 0)
        results.append(result)
        
    return results


# --- MAIN DEMO ---

def run_validation_demo():
    """Run demonstration of rotation pattern validation"""
    print("\n" + "=" * 70)
    print("ROTATION PATTERN VALIDATION - DEMONSTRATION")
    print("=" * 70 + "\n")
    
    # Import brain
    from Titan_Quantum_Brainv2_classes import RotationalFractalBrain
    
    # Create brain
    print("[1/3] Creating RotationalFractalBrain...")
    brain = RotationalFractalBrain(num_floors=3, rooms_per_floor=8)
    brain.eval()
    
    # Create validator
    print("[2/3] Running validation tests...")
    validator = RotationPatternValidator(brain, verbose=True)
    
    # Run all tests
    results = validator.run_all_tests()
    
    # Print summary
    print("\n[3/3] Generating summary...")
    validator.print_summary()
    
    # Run consistency benchmark
    print("\n" + "-" * 70)
    print("CONSISTENCY BENCHMARK")
    print("-" * 70)
    benchmark_results = validator.benchmark_rotation_consistency(num_trials=5)
    
    print("\n" + "=" * 70)
    print("VALIDATION COMPLETE")
    print("=" * 70)
    
    return results, benchmark_results


# --- MAIN ---

if __name__ == "__main__":
    run_validation_demo()

