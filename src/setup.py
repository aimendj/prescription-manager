#!/usr/bin/env python3
"""
Setup script for the Prescription Manager application.
This script handles installation and setup of the application.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\nInstalling dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                     check=True)
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def run_tests():
    """Run the test suite"""
    print("\nRunning tests...")
    try:
        result = subprocess.run([sys.executable, "test_app.py"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ All tests passed")
            return True
        else:
            print(f"❌ Tests failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Failed to run tests: {e}")
        return False

def create_shortcuts():
    """Create desktop shortcuts/aliases"""
    print("\nCreating shortcuts...")
    
    current_dir = Path(__file__).parent
    script_path = current_dir / "gui.py"
    
    if platform.system().lower() == "windows":
        # Create Windows batch file
        batch_content = f'''@echo off
cd /d "{current_dir}"
python gui.py %*
pause
'''
        batch_file = current_dir / "run_prescription.bat"
        with open(batch_file, 'w') as f:
            f.write(batch_content)
        print(f"✓ Windows batch file created: {batch_file}")
        
    elif platform.system().lower() == "darwin":
        # Create macOS shell script
        shell_content = f'''#!/bin/bash
cd "{current_dir}"
python3 gui.py "$@"
'''
        shell_file = current_dir / "run_prescription.sh"
        with open(shell_file, 'w') as f:
            f.write(shell_content)
        os.chmod(shell_file, 0o755)
        print(f"✓ macOS shell script created: {shell_file}")
    
    else:
        # Create Linux shell script
        shell_content = f'''#!/bin/bash
cd "{current_dir}"
python3 gui.py "$@"
'''
        shell_file = current_dir / "run_prescription.sh"
        with open(shell_file, 'w') as f:
            f.write(shell_content)
        os.chmod(shell_file, 0o755)
        print(f"✓ Linux shell script created: {shell_file}")

def main():
    """Main setup function"""
    print("=" * 60)
    print("Prescription Manager - Setup Script")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed at dependency installation")
        sys.exit(1)
    
    # Run tests
    if not run_tests():
        print("\n⚠️  Tests failed, but continuing with setup...")
    
    # Create shortcuts
    create_shortcuts()
    
    print("\n" + "=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print("\nTo run the application:")
    print("  python gui.py")
    print("\nOr use the shortcut:")
    if platform.system().lower() == "windows":
        print("  run_prescription.bat")
    else:
        print("  ./run_prescription.sh")
    print("\nTo build executable:")
    print("  python build.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
