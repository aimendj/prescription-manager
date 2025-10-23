#!/usr/bin/env python3
"""
Test script to verify correct doctor's name in GUI
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_gui_doctor_name():
    """Test that GUI shows correct doctor's name"""
    print("Testing GUI doctor's name...")
    
    # Create GUI instance
    gui = PrescriptionGUI()
    
    # Check doctor name
    doctor_name = gui.doctor_name.get()
    expected_name = "Dr OUNISSI Yasmina Epse DJARI"
    
    print(f"✓ GUI doctor name: {doctor_name}")
    print(f"✓ Expected name: {expected_name}")
    
    if doctor_name == expected_name:
        print("✅ Doctor name in GUI is correct!")
        return True
    else:
        print("❌ Doctor name in GUI is incorrect!")
        return False

if __name__ == "__main__":
    test_gui_doctor_name()
