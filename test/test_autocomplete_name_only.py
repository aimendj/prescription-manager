#!/usr/bin/env python3
"""
Test script to verify autocomplete shows only drug names
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_autocomplete_name_only():
    """Test autocomplete shows only drug names"""
    print("Testing autocomplete name-only display...")
    
    root = tk.Tk()
    root.title("Autocomplete Name Only Test")
    root.geometry("500x300")
    
    # Create autocomplete entry
    autocomplete = AutocompleteEntry(root)
    autocomplete.entry.pack(pady=20, padx=20, fill=tk.X)
    
    # Add instructions
    instructions = tk.Label(root, text="Type 'par' to see autocomplete suggestions", font=('Arial', 12))
    instructions.pack(pady=10)
    
    # Add expected behavior info
    expected = tk.Label(root, text="Expected: Only drug names (e.g., 'Paracétamol'), no presentations", 
                       font=('Arial', 10), fg='blue')
    expected.pack(pady=5)
    
    print("✓ Autocomplete name-only test started")
    print("✓ Type 'par' in the entry field to see autocomplete suggestions")
    print("✓ Verify that only drug names are shown (e.g., 'Paracétamol')")
    print("✓ Verify that presentations are NOT shown in the dropdown")
    print("✓ The presentation will be selected separately from a dropdown")
    print("✓ Close the window when done testing")
    
    root.mainloop()

if __name__ == "__main__":
    test_autocomplete_name_only()
