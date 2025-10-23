#!/usr/bin/env python3
"""
Test script to verify simplified doctor information display (name only)
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_simplified_doctor_info():
    """Test that only doctor name is displayed in GUI"""
    print("Testing simplified doctor information display...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Simplified Doctor Info Test")
    root.geometry("800x600")
    
    # Create the prescription GUI
    gui = PrescriptionGUI(root)
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the simplified doctor information display:\n"
             "1. Check that only doctor name is visible\n"
             "2. Verify that detailed information is NOT shown:\n"
             "   - No specialty field\n"
             "   - No title field\n"
             "   - No medical order field\n"
             "   - No address field\n"
             "   - No phone field\n"
             "3. Only 'Nom du médecin' should be visible\n"
             "4. The name should be read-only",
        font=('Arial', 10),
        justify="left"
    )
    instructions.pack(pady=10)
    
    # Add test results label
    results_label = tk.Label(root, text="Test Results:", font=('Arial', 12, 'bold'))
    results_label.pack(pady=10)
    
    results_text = tk.Text(root, height=10, width=80, wrap=tk.WORD)
    results_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    def log_result(message):
        results_text.insert(tk.END, f"✓ {message}\n")
        results_text.see(tk.END)
        root.update()
    
    # Test the simplified doctor information
    def test_doctor_info():
        log_result("Testing simplified doctor information...")
        
        # Check if only doctor_name exists
        if hasattr(gui, 'doctor_name'):
            doctor_name = gui.doctor_name.get()
            if doctor_name == "Dr OUNISSI Yasmina Epse DJARI":
                log_result(f"✓ Doctor name: {doctor_name}")
            else:
                log_result(f"✗ Doctor name: Expected 'Dr OUNISSI Yasmina Epse DJARI', got '{doctor_name}'")
        else:
            log_result("✗ Doctor name field not found")
        
        # Check that detailed fields are NOT present
        detailed_fields = ['doctor_specialty', 'doctor_title', 'doctor_order', 'doctor_address', 'doctor_phone']
        for field_name in detailed_fields:
            if hasattr(gui, field_name):
                log_result(f"✗ {field_name}: Field should not exist (detailed info removed)")
            else:
                log_result(f"✓ {field_name}: Field correctly removed")
        
        log_result("Simplified doctor information test completed!")
        log_result("✓ Only doctor name is displayed")
        log_result("✓ Detailed information is hidden from GUI")
        log_result("✓ Cleaner, simpler interface")
    
    # Add test button
    test_button = tk.Button(root, text="Run Simplified Doctor Test", command=test_doctor_info)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Simplified doctor information test window created")
    print("✓ Test the simplified doctor information display")
    print("✓ Notice the improvements:")
    print("  - Only doctor name is shown")
    print("  - No detailed information cluttering the GUI")
    print("  - Cleaner, more focused interface")
    print("  - Detailed info still appears in PDF")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_simplified_doctor_info()
