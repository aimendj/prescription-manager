#!/usr/bin/env python3
"""
Test script to verify edit drug functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI
from models import Drug

def test_edit_drug_functionality():
    """Test edit drug functionality"""
    print("Testing edit drug functionality...")
    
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
    
    print("✓ Edit drug functionality test started")
    print("✓ A test drug has been added to the prescription")
    print("✓ Check that the drugs table now has an 'Actions' column")
    print("✓ Check that each drug row shows '✏️' (edit symbol) in the Actions column")
    print("✓ Click on the edit symbol (✏️) in the Actions column to test the edit dialog")
    print("✓ The edit dialog should allow modifying:")
    print("  - Présentation (editable)")
    print("  - Posologie (editable)")
    print("  - Durée (editable)")
    print("  - Médicament (read-only)")
    print("✓ Test saving and canceling changes")
    print("✓ Close the application when done testing")
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    test_edit_drug_functionality()
