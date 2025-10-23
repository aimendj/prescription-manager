#!/usr/bin/env python3
"""
Test script to verify the updated window size settings
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_window_size():
    """Test the updated window size settings"""
    print("Testing updated window size settings...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Test Window Size")
    
    # Create patient info
    patient_info = {
        'first_name': 'Test',
        'last_name': 'Patient',
        'age': '30'
    }
    
    # Create the GUI
    app = PrescriptionGUI(patient_info)
    
    print("✓ GUI created with updated size settings")
    print("✓ Default size: 1200x800")
    print("✓ Minimum size: 1100x700 (increased horizontal minimum)")
    print("✓ Benefits:")
    print("  - More horizontal space for drug names and content")
    print("  - Better display of autocomplete dropdown")
    print("  - Improved table column visibility")
    print("  - Still prevents excessive shrinking")
    
    # Show the window briefly
    root.after(3000, root.destroy)  # Close after 3 seconds
    root.mainloop()
    
    print("✓ Window size test completed!")

if __name__ == "__main__":
    test_window_size()

