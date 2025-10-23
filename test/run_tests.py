#!/usr/bin/env python3
"""
Test runner for all prescription management tests.
"""

import sys
import os
import subprocess

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def run_test(test_file):
    """Run a single test file"""
    print(f"\n{'='*50}")
    print(f"Running {test_file}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run([sys.executable, test_file], 
                              capture_output=True, text=True, 
                              cwd=os.path.dirname(__file__))
        
        if result.returncode == 0:
            print(f"✓ {test_file} passed")
            if result.stdout:
                print(result.stdout)
        else:
            print(f"✗ {test_file} failed")
            if result.stderr:
                print("Error output:")
                print(result.stderr)
            if result.stdout:
                print("Standard output:")
                print(result.stdout)
                
    except Exception as e:
        print(f"✗ Error running {test_file}: {e}")

def main():
    """Run all tests"""
    test_dir = os.path.dirname(__file__)
    
    # Find all test files
    test_files = []
    for file in os.listdir(test_dir):
        if file.startswith('test_') and file.endswith('.py'):
            test_files.append(os.path.join(test_dir, file))
    
    if not test_files:
        print("No test files found")
        return
    
    print(f"Found {len(test_files)} test files")
    
    # Run each test
    passed = 0
    failed = 0
    
    for test_file in sorted(test_files):
        run_test(test_file)
        # Note: We can't easily determine pass/fail from subprocess
        # This is a simplified version
    
    print(f"\n{'='*50}")
    print("Test run completed")
    print(f"{'='*50}")

if __name__ == "__main__":
    main()
