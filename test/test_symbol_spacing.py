#!/usr/bin/env python3
"""
Test script to verify spacing between edit and delete symbols
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_symbol_spacing():
    """Test spacing between edit and delete symbols"""
    print("Testing symbol spacing...")
    
    # Create GUI instance
    gui = PrescriptionGUI()
    
    # Add test drug
    test_drug = Drug(
        name="Paracétamol",
        presentation="Comprimé",
        posology="1 comprimé 3 fois par jour",
        duration="7 jours"
    )
    
    # Add drug to prescription
    gui.add_drug(test_drug)
    
    print("✓ Symbol spacing test started")
    print("✓ A test drug has been added to the prescription")
    print("✓ Check that the Actions column shows '✏️    ❌' with spacing")
    print("✓ Verify that there is clear spacing between the edit and delete symbols")
    print("✓ Test that both symbols are still clickable:")
    print("  - Click on edit symbol (✏️) - should open edit dialog")
    print("  - Click on delete symbol (❌) - should show delete confirmation")
    print("✓ The spacing should make it easier to distinguish between the two symbols")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_symbol_spacing()
