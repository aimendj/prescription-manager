#!/usr/bin/env python3
"""
Test script to verify the dropdown visual improvements.
"""

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_dropdown_visual():
    """Test the visual appearance of the dropdown"""
    print("Testing Dropdown Visual Improvements...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Dropdown Visual Test")
    root.geometry("400x300")
    
    # Create autocomplete entry
    entry = AutocompleteEntry(root, width=30)
    entry.pack(pady=20)
    
    # Add some instructions
    instructions = tk.Label(root, text="Type 'par', 'ibu', or 'amox' to test the dropdown", 
                          font=('Arial', 12))
    instructions.pack(pady=10)
    
    # Add a test button to show suggestions manually
    def show_test_suggestions():
        # Simulate typing to show suggestions
        entry.var.set("par")
        entry._on_change()
    
    test_button = tk.Button(root, text="Test Dropdown (type 'par')", 
                           command=show_test_suggestions)
    test_button.pack(pady=10)
    
    print("✓ Test window created")
    print("✓ Instructions: Type 'par', 'ibu', or 'amox' to see the improved dropdown")
    print("✓ The dropdown should now fill the entire frame without small rectangles")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_dropdown_visual()
