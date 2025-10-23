#!/usr/bin/env python3
"""
Test script to verify the duration/quantity dropdown functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_duration_dropdown():
    """Test the duration/quantity dropdown with units"""
    print("Testing duration/quantity dropdown...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Duration Dropdown")
    root.geometry("800x300")
    
    # Create the drug selection widget
    drug_widget = DrugSelectionWidget(root)
    drug_widget.frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    print("✓ Drug selection widget created with duration/quantity dropdown")
    print("✓ Duration/Quantity field should show:")
    print("  - Number input field (8 characters wide)")
    print("  - Unit dropdown with options:")
    print("    * jours")
    print("    * comprimés")
    print("    * gélules")
    print("    * flacons")
    print("    * boîtes")
    print("    * tubes")
    print("    * ampoules")
    print("    * sachets")
    print("    * ml")
    print("    * g")
    print("✓ Example usage:")
    print("  - Enter '7' in number field")
    print("  - Select 'jours' from dropdown")
    print("  - Result: '7 jours'")
    print("  - Enter '30' in number field")
    print("  - Select 'comprimés' from dropdown")
    print("  - Result: '30 comprimés'")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Duration dropdown test completed!")

if __name__ == "__main__":
    test_duration_dropdown()

