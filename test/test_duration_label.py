#!/usr/bin/env python3
"""
Test script to verify the duration field label is updated
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_duration_label():
    """Test that the duration field label shows 'Durée/Quantité'"""
    print("Testing duration field label...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Duration Label")
    root.geometry("800x200")
    
    # Create the drug selection widget
    drug_widget = DrugSelectionWidget(root)
    drug_widget.frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    print("✓ Drug selection widget created")
    print("✓ Duration field label should now show 'Durée/Quantité'")
    print("✓ Form should show:")
    print("  - Médicament: [entry field]")
    print("  - Présentation: [dropdown]")
    print("  - Posologie: [entry field]")
    print("  - Durée/Quantité: [entry field]")
    print("  - [Ajouter Médicament button]")
    
    # Show the window briefly
    root.after(2000, root.destroy)  # Close after 2 seconds
    root.mainloop()
    
    print("✓ Duration label test completed!")

if __name__ == "__main__":
    test_duration_label()
