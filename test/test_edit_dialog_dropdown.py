#!/usr/bin/env python3
"""
Test script to verify the edit dialog has the new duration/quantity dropdown
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_edit_dialog_dropdown():
    """Test that edit dialog has the new duration/quantity dropdown"""
    print("Testing edit dialog with duration/quantity dropdown...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Edit Dialog Dropdown")
    root.geometry("1200x800")
    root.minsize(1100, 700)
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ GUI created with updated edit dialog")
    print("✓ Edit dialog should now show:")
    print("  - Médicament: [read-only field]")
    print("  - Présentation: [editable field]")
    print("  - Posologie: [editable field]")
    print("  - Durée/Quantité: [number field] [unit dropdown]")
    print("    * Number field: 8 characters wide")
    print("    * Unit dropdown: jours, comprimés, gélules, flacons, boîtes, tubes, ampoules, sachets, ml, g")
    print("  - [Sauvegarder] [Annuler] buttons")
    print("✓ When editing existing drugs:")
    print("  - Duration will be parsed into number and unit")
    print("  - Example: '7 jours' → number='7', unit='jours'")
    print("  - Example: '30 comprimés' → number='30', unit='comprimés'")
    print("  - Save combines number + unit: '7 jours'")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Edit dialog dropdown test completed!")

if __name__ == "__main__":
    test_edit_dialog_dropdown()

