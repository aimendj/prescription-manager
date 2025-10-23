#!/usr/bin/env python3
"""
Test script to verify static symbols and save confirmation
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_static_symbols_and_confirmation():
    """Test static symbols and save confirmation"""
    print("Testing static symbols and save confirmation...")
    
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
    
    print("✓ Static symbols and confirmation test started")
    print("✓ A test drug has been added to the prescription")
    print("✓ Check that the Actions column shows '✏️ 🗑️' for the drug")
    print("✓ Test hover effects:")
    print("  - Hover over symbols - cursor should change to hand pointer")
    print("  - Symbols should NOT change (stay as ✏️ 🗑️)")
    print("  - No symbol switching on hover")
    print("✓ Test edit functionality:")
    print("  - Click on edit symbol (✏️) - should open edit dialog")
    print("  - Make some changes in the edit dialog")
    print("  - Click 'Sauvegarder' - should show confirmation popup")
    print("  - Click 'Yes' to confirm - changes should be saved")
    print("  - Click 'No' to cancel - changes should be discarded")
    print("✓ Test delete functionality:")
    print("  - Click on delete symbol (🗑️) - should show delete confirmation")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_static_symbols_and_confirmation()
