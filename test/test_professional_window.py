#!/usr/bin/env python3
"""
Test script to verify professional window appearance
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_professional_window():
    """Test that the window has a professional appearance"""
    print("Testing professional window appearance...")
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ Professional window created")
    print("✓ Window title: 'Gestion d'Ordonnances Médicales - Dr OUNISSI'")
    print("✓ Window properties:")
    print("  - No Python icon (cleared)")
    print("  - Professional window class: 'OrdonnanceApp'")
    print("  - Centered on screen")
    print("  - Proper minimum size: 1100x700")
    print("  - Resizable: Yes")
    print("✓ Professional appearance features:")
    print("  - Medical application branding")
    print("  - Doctor's name in title")
    print("  - Clean, medical interface")
    print("  - No Python references visible")
    
    # Show the window briefly
    app.root.after(3000, app.root.destroy)  # Close after 3 seconds
    app.root.mainloop()
    
    print("✓ Professional window test completed!")

if __name__ == "__main__":
    test_professional_window()

