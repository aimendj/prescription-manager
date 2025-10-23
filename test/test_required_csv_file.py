#!/usr/bin/env python3
"""
Test script to verify the application requires LISTE_MEDICAMENTS_ORDONNANCE.csv
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path

def test_required_csv_file():
    """Test that the application requires the specific CSV file"""
    print("Testing required CSV file functionality...")
    
    # Create a temporary directory to test without the CSV file
    with tempfile.TemporaryDirectory() as temp_dir:
        print(f"✓ Created temporary directory: {temp_dir}")
        
        # Change to temp directory
        original_cwd = os.getcwd()
        os.chdir(temp_dir)
        
        try:
            # Try to import the runtime database (should fail)
            sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
            
            print("✓ Attempting to load runtime database without CSV file...")
            try:
                from runtime_drug_database import drug_db
                print("✗ ERROR: Database loaded without CSV file - this should not happen!")
                return False
            except FileNotFoundError as e:
                print(f"✓ Expected error caught: {e}")
                return True
            except Exception as e:
                print(f"✗ Unexpected error: {e}")
                return False
                
        finally:
            # Restore original directory
            os.chdir(original_cwd)
    
    print("✓ Required CSV file test completed successfully!")

if __name__ == "__main__":
    success = test_required_csv_file()
    if success:
        print("\n✅ All tests passed!")
        print("✓ Application correctly requires LISTE_MEDICAMENTS_ORDONNANCE.csv")
        print("✓ Error is raised when CSV file is not found")
    else:
        print("\n❌ Tests failed!")
        sys.exit(1)
