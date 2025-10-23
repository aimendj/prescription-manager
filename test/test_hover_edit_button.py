#!/usr/bin/env python3
"""
Test script to verify hover effects on edit button
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_hover_edit_button():
    """Test hover effects on edit button"""
    print("Testing hover effects on edit button...")
    
    # Create GUI instance
    gui = PrescriptionGUI()
    
    # Add a test drug
    test_drug = Drug(
        name="Paracétamol",
        presentation="Comprimé",
        posology="1 comprimé 3 fois par jour",
        duration="7 jours"
    )
    
    # Add drug to prescription
    gui.add_drug(test_drug)
    
    print("✓ Hover edit button test started")
    print("✓ A test drug has been added to the prescription")
    print("✓ Check that the drugs table shows '✏️' in the Actions column")
    print("✓ Hover over the edit symbol (✏️) in the Actions column")
    print("✓ Expected hover effects:")
    print("  - Cursor should change to hand pointer")
    print("  - Edit symbol should change to '🔧' (wrench)")
    print("  - Visual feedback should be immediate")
    print("✓ Move cursor away from the symbol")
    print("  - Symbol should change back to '✏️'")
    print("  - Cursor should return to normal")
    print("✓ Click on the edit symbol to test the edit dialog")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_hover_edit_button()
