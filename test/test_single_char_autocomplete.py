#!/usr/bin/env python3
"""
Test script to verify single character autocomplete with top 3 results
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from drug_database import drug_db

def test_single_char_autocomplete():
    """Test single character autocomplete functionality"""
    print("Testing single character autocomplete...")
    
    # Test drug database search directly
    print("✓ Testing drug database search:")
    
    # Test with single character 'p'
    results_p = drug_db.search_drugs('p', limit=3)
    print(f"  - Search 'p': {len(results_p)} results")
    for drug in results_p:
        print(f"    * {drug.name}")
    
    # Test with single character 'a'
    results_a = drug_db.search_drugs('a', limit=3)
    print(f"  - Search 'a': {len(results_a)} results")
    for drug in results_a:
        print(f"    * {drug.name}")
    
    # Test with single character 'i'
    results_i = drug_db.search_drugs('i', limit=3)
    print(f"  - Search 'i': {len(results_i)} results")
    for drug in results_i:
        print(f"    * {drug.name}")
    
    print("\n✓ Single character autocomplete test started")
    print("✓ Create GUI instance")
    
    # Create GUI instance
    gui = PrescriptionGUI()
    
    print("✓ Test autocomplete with single characters:")
    print("  - Type 'p' in the drug field - should show top 3 drugs starting with 'p'")
    print("  - Type 'a' in the drug field - should show top 3 drugs starting with 'a'")
    print("  - Type 'i' in the drug field - should show top 3 drugs starting with 'i'")
    print("✓ Verify that autocomplete works with just 1 character")
    print("✓ Verify that only top 3 results are shown")
    print("✓ Test selecting from the dropdown")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_single_char_autocomplete()
