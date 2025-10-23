#!/usr/bin/env python3
"""
Test script to verify red cross delete symbol and smart save confirmation
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_red_cross_and_smart_confirmation():
    """Test red cross delete symbol and smart save confirmation"""
    print("Testing red cross delete symbol and smart save confirmation...")
    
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
    
    print("✓ Red cross and smart confirmation test started")
    print("✓ A test drug has been added to the prescription")
    print("✓ Check that the Actions column shows '✏️ ❌' for the drug")
    print("✓ Test delete functionality:")
    print("  - Click on red cross (❌) - should show delete confirmation")
    print("  - Red cross should be clearly visible")
    print("✓ Test edit functionality with modifications:")
    print("  - Click on edit symbol (✏️) - should open edit dialog")
    print("  - Make changes to presentation, posology, or duration")
    print("  - Click 'Sauvegarder' - should show confirmation popup")
    print("  - Click 'Yes' to confirm - changes should be saved")
    print("✓ Test edit functionality without modifications:")
    print("  - Click on edit symbol (✏️) - should open edit dialog")
    print("  - Do NOT make any changes")
    print("  - Click 'Sauvegarder' - should save WITHOUT confirmation popup")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_red_cross_and_smart_confirmation()
