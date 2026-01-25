#!/usr/bin/env python3
"""
TITAN QUANTUM BRAIN v2 - DEPENDENCY INSTALLER
Cross-platform installation script (works on Windows, macOS, Linux)
"""

import subprocess
import sys
import os
from pathlib import Path

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    """Print a formatted header"""
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}{Colors.ENDC}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def check_python_version():
    """Verify Python version is 3.10+"""
    print_header("STEP 1: CHECKING PYTHON VERSION")
    
    version_info = sys.version_info
    version_str = f"{version_info.major}.{version_info.minor}.{version_info.micro}"
    
    print_info(f"Python version: {version_str}")
    
    if version_info.major < 3 or (version_info.major == 3 and version_info.minor < 10):
        print_error(f"Python 3.10 or higher required (you have {version_str})")
        return False
    
    print_success(f"Python {version_str} is compatible")
    return True

def upgrade_pip():
    """Upgrade pip, setuptools, and wheel"""
    print_header("STEP 2: UPGRADING PIP & BUILD TOOLS")
    
    try:
        print_info("Upgrading pip, setuptools, wheel...")
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "--upgrade",
            "pip", "setuptools", "wheel", "-q"
        ])
        print_success("Pip and build tools upgraded")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to upgrade pip: {e}")
        return False

def install_core_deps():
    """Install NumPy and PyTorch"""
    print_header("STEP 3: INSTALLING CORE DEPENDENCIES")
    
    packages = {
        "numpy": "NumPy - Numerical Computing",
        "torch": "PyTorch - Deep Learning Framework",
    }
    
    print_info("Installing core dependencies...")
    
    try:
        for pkg, desc in packages.items():
            print_info(f"  Installing {pkg}...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", pkg, "-q"
            ])
            print_success(f"  {desc}")
        
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install core dependencies: {e}")
        return False

def install_quantum_deps():
    """Install Qiskit packages"""
    print_header("STEP 4: INSTALLING QISKIT (QUANTUM FRAMEWORK)")
    
    packages = [
        ("qiskit", "Qiskit Core"),
        ("qiskit-aer", "Qiskit Aer - Quantum Simulator"),
        ("qiskit-algorithms", "Qiskit Algorithms - Quantum Algorithms"),
        ("qiskit-machine-learning", "Qiskit ML - ML Connectors"),
    ]
    
    try:
        for pkg, desc in packages:
            print_info(f"  Installing {pkg}...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", pkg, "-q"
            ])
            print_success(f"  {desc}")
        
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install Qiskit packages: {e}")
        return False

def install_optional_deps():
    """Install optional but recommended packages"""
    print_header("STEP 5: INSTALLING OPTIONAL DEPENDENCIES")
    
    packages = [
        ("torchvision", "TorchVision - Computer Vision"),
        ("torchaudio", "TorchAudio - Audio Processing"),
        ("matplotlib", "Matplotlib - Visualization"),
        ("pandas", "Pandas - Data Processing"),
        ("scipy", "SciPy - Scientific Computing"),
    ]
    
    print_info("Installing optional dependencies...")
    
    for pkg, desc in packages:
        try:
            print_info(f"  Installing {pkg}...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", pkg, "-q"
            ])
            print_success(f"  {desc}")
        except subprocess.CalledProcessError:
            print_warning(f"  {pkg} installation failed (optional, continuing...)")
    
    return True

def verify_installations():
    """Verify all packages are installed"""
    print_header("STEP 6: VERIFYING INSTALLATIONS")
    
    required = {
        'torch': 'PyTorch',
        'numpy': 'NumPy',
        'qiskit': 'Qiskit',
        'qiskit_aer': 'Qiskit Aer',
        'qiskit_algorithms': 'Qiskit Algorithms',
        'qiskit_machine_learning': 'Qiskit ML',
        'torchvision': 'TorchVision',
        'torchaudio': 'TorchAudio',
    }
    
    failed = []
    
    for module, name in required.items():
        try:
            __import__(module)
            print_success(f"{name:30s} ✓ Installed")
        except ImportError:
            print_error(f"{name:30s} ✗ Failed")
            failed.append(name)
    
    if failed:
        print_error(f"\n{len(failed)} package(s) failed verification:")
        for pkg in failed:
            print(f"  - {pkg}")
        return False
    
    print_success("All packages verified successfully!")
    return True

def main():
    """Main installation flow"""
    print(f"\n{Colors.BOLD}{Colors.HEADER}")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║   TITAN QUANTUM BRAIN v2 - DEPENDENCY INSTALLER            ║")
    print("║          Cross-Platform Setup Tool                         ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"{Colors.ENDC}\n")
    
    steps = [
        ("Python Version Check", check_python_version),
        ("Upgrade Pip", upgrade_pip),
        ("Install Core Dependencies", install_core_deps),
        ("Install Quantum Framework", install_quantum_deps),
        ("Install Optional Packages", install_optional_deps),
        ("Verify Installations", verify_installations),
    ]
    
    passed = 0
    failed_step = None
    
    for i, (step_name, step_func) in enumerate(steps, 1):
        try:
            result = step_func()
            if result:
                passed += 1
            else:
                failed_step = step_name
                break
        except Exception as e:
            print_error(f"Exception in {step_name}: {e}")
            failed_step = step_name
            break
    
    # Summary
    print_header("INSTALLATION SUMMARY")
    
    if failed_step is None:
        print_success("ALL STEPS COMPLETED SUCCESSFULLY! ✨")
        print(f"\n{Colors.BOLD}Next steps:{Colors.ENDC}")
        print("  1. Run the validation suite:")
        print("     python3 debug_validation_titan.py")
        print("  2. Execute the main script:")
        print("     python3 'Titan Quantum Brainv2.py'")
        print()
        return 0
    else:
        print_error(f"Installation failed at: {failed_step}")
        print(f"\n{Colors.BOLD}Troubleshooting:{Colors.ENDC}")
        print("  1. Check internet connection")
        print("  2. Try upgrading pip: python3 -m pip install --upgrade pip")
        print("  3. Check disk space (packages require ~2GB)")
        print("  4. Run with verbose output: remove '-q' flags")
        print()
        return 1

if __name__ == "__main__":
    sys.exit(main())
