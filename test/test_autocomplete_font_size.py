#!/usr/bin/env python3
"""
Test script to verify autocomplete font size
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_autocomplete_font_size():
    """Test autocomplete font size"""
    print("Testing autocomplete font size...")
    
    root = tk.Tk()
    root.title("Autocomplete Font Size Test")
    root.geometry("400x200")
    
    # Create autocomplete entry
    autocomplete = AutocompleteEntry(root)
    autocomplete.entry.pack(pady=20, padx=20, fill=tk.X)
    
    # Add some instructions
    instructions = tk.Label(root, text="Type 'par' to see autocomplete suggestions", font=('Arial', 12))
    instructions.pack(pady=10)
    
    print("✓ Autocomplete font size test started")
    print("✓ Type 'par' in the entry field to see autocomplete suggestions")
    print("✓ Verify that the font size in the dropdown is larger (12pt)")
    print("✓ The font should match the rest of the application")
    print("✓ Close the window when done testing")
    
    root.mainloop()

if __name__ == "__main__":
    test_autocomplete_font_size()
