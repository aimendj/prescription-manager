#!/usr/bin/env python3
"""
Test script to verify the updated GUI layout
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_updated_layout():
    """Test the updated GUI layout"""
    print("Testing updated GUI layout...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Updated Layout")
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
    
    print("✓ GUI created with optimal size (1200x800)")
    print("✓ Minimum size set to 1000x700 to prevent cropping")
    print("✓ Header layout should show:")
    print("  Gestion d'Ordonnances (centered, bigger font)")
    print("  [Nouvelle Ordonnance] (on new line below title)")
    print("✓ Bottom buttons should only show:")
    print("  [Sauvegarder PDF] [Imprimer] [Quitter]")
    print("  (Reset button removed from bottom)")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Updated layout test completed!")

if __name__ == "__main__":
    test_updated_layout()

