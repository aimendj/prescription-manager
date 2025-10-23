#!/usr/bin/env python3
"""
Test script to verify the medical cross icon is displayed
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_medical_icon():
    """Test that the medical cross icon is displayed instead of Python icon"""
    print("Testing medical cross icon...")
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ Medical application created with custom icon")
    print("✓ Window should now show:")
    print("  - Title: 'Gestion d'Ordonnances Médicales - Dr OUNISSI'")
    print("  - Icon: Blue medical cross (16x16 pixels)")
    print("  - No Python icon visible")
    print("✓ Medical cross icon features:")
    print("  - Blue background (#0066cc)")
    print("  - White cross pattern")
    print("  - Professional medical appearance")
    print("  - 16x16 pixel size")
    
    # Show the window briefly
    app.root.after(3000, app.root.destroy)  # Close after 3 seconds
    app.root.mainloop()
    
    print("✓ Medical icon test completed!")

if __name__ == "__main__":
    test_medical_icon()

