#!/usr/bin/env python3
"""
TITAN QUANTUM BRAIN v2 - QUICK TEST RUNNER
Minimal test to ensure the system is working
"""

import sys
import subprocess
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command and report results"""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}\n")
    
    result = subprocess.run(cmd, shell=True, cwd=Path(__file__).parent)
    return result.returncode == 0

def main():
    print("""
╔════════════════════════════════════════════════════════════╗
║     TITAN QUANTUM BRAIN v2 - QUICK TEST RUNNER             ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    tests_passed = 0
    tests_total = 2
    
    # Test 1: Install dependencies
    if run_command(
        "python3 install_dependencies.sh",
        "TEST 1: Installing Dependencies"
    ):
        tests_passed += 1
        print("✓ Dependencies installation completed")
    else:
        print("✗ Dependencies installation failed")
    
    # Test 2: Run validation suite
    if run_command(
        "python3 debug_validation_titan.py",
        "TEST 2: Running Validation Suite"
    ):
        tests_passed += 1
        print("✓ Validation suite passed")
    else:
        print("✗ Validation suite failed")
    
    # Summary
    print(f"\n{'='*60}")
    print(f"  TEST SUMMARY: {tests_passed}/{tests_total} tests passed")
    print(f"{'='*60}\n")
    
    if tests_passed == tests_total:
        print("✨ All tests passed! The system is ready to use.")
        return 0
    else:
        print(f"⚠️  {tests_total - tests_passed} test(s) failed. Check the output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
