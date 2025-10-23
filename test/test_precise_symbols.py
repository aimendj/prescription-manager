#!/usr/bin/env python3
"""
Test script to verify precise symbol detection and delete functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_precise_symbols():
    """Test precise symbol detection and delete functionality"""
    print("Testing precise symbol detection and delete functionality...")
    
    # Create GUI instance
    gui = PrescriptionGUI()
    
    # Add test drugs
    test_drug1 = Drug(
        name="Paracétamol",
        presentation="Comprimé",
        posology="1 comprimé 3 fois par jour",
        duration="7 jours"
    )
    
    test_drug2 = Drug(
        name="Amoxicilline",
        presentation="Gélule",
        posology="1 gélule matin et soir",
        duration="10 jours"
    )
    
    # Add drugs to prescription
    gui.add_drug(test_drug1)
    gui.add_drug(test_drug2)
    
    print("✓ Precise symbols test started")
    print("✓ Two test drugs have been added to the prescription")
    print("✓ Check that the Actions column shows '✏️ 🗑️' for each drug")
    print("✓ Test hover effects:")
    print("  - Hover over the edit symbol (✏️) - should change to 🔧")
    print("  - Hover over the delete symbol (🗑️) - should show hand cursor")
    print("  - Hover detection should be precise (only on symbols)")
    print("✓ Test click functionality:")
    print("  - Click on edit symbol (✏️) - should open edit dialog")
    print("  - Click on delete symbol (🗑️) - should show delete confirmation")
    print("✓ Test delete confirmation:")
    print("  - Click 'Yes' to confirm deletion")
    print("  - Click 'No' to cancel deletion")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_precise_symbols()
