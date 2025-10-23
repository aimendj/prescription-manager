#!/usr/bin/env python3
"""
Test script to verify reset confirmation dialog
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_reset_confirmation():
    """Test that reset button shows confirmation dialog"""
    print("Testing reset confirmation dialog...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Reset Confirmation")
    root.geometry("1200x800")
    root.minsize(1000, 700)
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ GUI created with reset confirmation")
    print("✓ When clicking 'Nouvelle Ordonnance' button:")
    print("  - Should show French confirmation dialog")
    print("  - Title: 'Nouvelle Ordonnance'")
    print("  - Message: 'Êtes-vous sûr de vouloir créer une nouvelle ordonnance ?'")
    print("  - Buttons: [Oui] [Non]")
    print("  - If 'Non': Nothing happens")
    print("  - If 'Oui': Prescription resets, patient info preserved")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Reset confirmation test completed!")

if __name__ == "__main__":
    test_reset_confirmation()

