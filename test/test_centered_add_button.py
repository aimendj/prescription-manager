#!/usr/bin/env python3
"""
Test script to verify centered "Add Drug" button
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_centered_add_button():
    """Test centered Add Drug button layout"""
    print("Testing centered Add Drug button...")
    
    root = tk.Tk()
    root.title("Centered Add Button Test")
    root.geometry("600x200")
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(root)
    drug_widget.frame.pack(pady=20, padx=20, fill=tk.X)
    
    # Add instructions
    instructions = tk.Label(root, text="Check that the 'Ajouter Médicament' button is centered on a new line", 
                           font=('Arial', 12))
    instructions.pack(pady=10)
    
    print("✓ Centered Add Drug button test started")
    print("✓ Check that the 'Ajouter Médicament' button is:")
    print("  - On a new line (row 2)")
    print("  - Centered horizontally")
    print("  - Has proper spacing (20px top margin)")
    print("✓ The button should span across all columns")
    print("✓ Close the window when done testing")
    
    root.mainloop()

if __name__ == "__main__":
    test_centered_add_button()
