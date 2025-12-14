#!/usr/bin/env python3
"""
Setup script for Quantum Gates project
Automates environment setup and dependency installation
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Execute a shell command with error handling"""
    print(f"[INFO] {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"[SUCCESS] {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] {description} failed: {e.stderr}")
        return False

def check_python_version():
    """Verify Python version compatibility"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("[ERROR] Python 3.8 or higher required")
        print(f"[INFO] Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"[OK] Python version {version.major}.{version.minor}.{version.micro}")
    return True

def setup_environment():
    """Complete environment setup for quantum gates project"""
    print("=" * 60)
    print("Quantum Gates Project Setup")
    print("Student: Hashim Mabtuk Habtur (g202312650)")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Create virtual environment if it doesn't exist
    if not os.path.exists("venv"):
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            return False
    else:
        print("[INFO] Virtual environment already exists")
    
    # Determine activation script based on OS
    if sys.platform == "win32":
        activate_script = "venv\\Scripts\\activate"
        pip_command = "venv\\Scripts\\pip"
    else:
        activate_script = "source venv/bin/activate"
        pip_command = "venv/bin/pip"
    
    # Upgrade pip
    if not run_command(f"{pip_command} install --upgrade pip", "Upgrading pip"):
        return False
    
    # Install requirements
    if os.path.exists("requirements.txt"):
        if not run_command(f"{pip_command} install -r requirements.txt", "Installing Python dependencies"):
            return False
    else:
        print("[ERROR] requirements.txt not found")
        return False
    
    # Verify installations
    print("[INFO] Verifying installations...")
    verification_commands = [
        f"{pip_command} show qiskit",
        f"{pip_command} show jupyter",
        f"{pip_command} show matplotlib"
    ]
    
    for cmd in verification_commands:
        if not run_command(cmd, f"Verifying {cmd.split()[-1]}"):
            print(f"[WARNING] {cmd.split()[-1]} verification failed")
    
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print("\nTo start working:")
    print("1. Activate virtual environment:")
    if sys.platform == "win32":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Launch Jupyter notebook:")
    print("   jupyter notebook quantum_experiments_clean.ipynb")
    print("\nFor presentation mode:")
    print("   - Clear all outputs before presenting")
    print("   - Run cells sequentially during demonstration")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = setup_environment()
    sys.exit(0 if success else 1)