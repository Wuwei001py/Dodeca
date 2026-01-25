#!/usr/bin/env python3
"""
Install additional packages: qiskit-algorithms, torchvision, torchaudio
"""

import subprocess
import sys

def print_success(text):
    print(f"\033[92m✓ {text}\033[0m")

def print_error(text):
    print(f"\033[91m✗ {text}\033[0m")

def print_info(text):
    print(f"\033[96mℹ {text}\033[0m")

def main():
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║   Installing Additional Packages                           ║")
    print("╚════════════════════════════════════════════════════════════╝\n")
    
    packages = [
        "qiskit-algorithms",
        "torchvision",
        "torchaudio",
    ]
    
    print_info("Installing additional packages...")
    
    failed = []
    for pkg in packages:
        try:
            print_info(f"Installing {pkg}...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", pkg, "-q"
            ])
            print_success(f"{pkg} installed")
        except subprocess.CalledProcessError as e:
            print_error(f"{pkg} installation failed")
            failed.append(pkg)
    
    print("\n" + "="*60)
    print("Verifying installations...")
    print("="*60 + "\n")
    
    verify_packages = {
        'qiskit_algorithms': 'Qiskit Algorithms',
        'torchvision': 'TorchVision',
        'torchaudio': 'TorchAudio',
    }
    
    verify_failed = []
    for module, name in verify_packages.items():
        try:
            __import__(module)
            print_success(f"{name:30s} OK")
        except ImportError:
            print_error(f"{name:30s} FAILED")
            verify_failed.append(name)
    
    print()
    if verify_failed:
        print_error(f"\n{len(verify_failed)} package(s) failed verification")
        return 1
    else:
        print_success("All additional packages installed and verified!")
        return 0

if __name__ == "__main__":
    sys.exit(main())
