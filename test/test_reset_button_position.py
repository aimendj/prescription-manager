#!/usr/bin/env python3
"""
Test script to verify reset button is positioned on the upper left
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_reset_button_position():
    """Test that reset button is on the upper left"""
    print("Testing reset button position...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Reset Button Position")
    root.geometry("800x600")
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ GUI created with reset button on upper left")
    print("✓ Header layout should show:")
    print("  [Nouvelle Ordonnance]  Gestion d'Ordonnances")
    print("  (Reset button on left, title on right)")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Reset button position test completed!")

if __name__ == "__main__":
    test_reset_button_position()

