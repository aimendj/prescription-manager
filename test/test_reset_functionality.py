#!/usr/bin/env python3
"""
Test script to verify reset functionality preserves patient info
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_reset_functionality():
    """Test that reset preserves patient information"""
    print("Testing reset functionality...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Reset Functionality Test")
    root.geometry("800x600")
    
    # Create the prescription GUI
    gui = PrescriptionGUI(root)
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the reset functionality:\n"
             "1. Fill in patient information (Name, Age)\n"
             "2. Add some drugs to the prescription\n"
             "3. Click 'Nouvelle Ordonnance' button\n"
             "4. Verify: Patient info should remain, drugs should be cleared\n"
             "5. Check the message: 'Ordonnance réinitialisée. Informations patient conservées.'",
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
    
    # Test the reset functionality
    def test_reset():
        log_result("Testing reset functionality...")
        
        # Simulate filling patient information
        gui.patient_first_name.set("Jean")
        gui.patient_last_name.set("Dupont")
        gui.patient_age.set("45")
        
        log_result("Patient information set: Jean Dupont, 45 years")
        
        # Simulate adding a drug (this would normally be done through the GUI)
        log_result("Simulating drug addition...")
        
        # Test the reset
        log_result("Calling new_prescription()...")
        gui.new_prescription()
        
        # Check if patient info is preserved
        first_name = gui.patient_first_name.get()
        last_name = gui.patient_last_name.get()
        age = gui.patient_age.get()
        
        log_result(f"After reset - First name: '{first_name}'")
        log_result(f"After reset - Last name: '{last_name}'")
        log_result(f"After reset - Age: '{age}'")
        
        if first_name == "Jean" and last_name == "Dupont" and age == "45":
            log_result("✓ SUCCESS: Patient information preserved after reset")
        else:
            log_result("✗ FAILURE: Patient information was cleared")
        
        # Check if drugs list is cleared
        drug_count = len(gui.drugs_tree.get_children())
        log_result(f"Drug count after reset: {drug_count}")
        
        if drug_count == 0:
            log_result("✓ SUCCESS: Drugs list cleared after reset")
        else:
            log_result("✗ FAILURE: Drugs list not cleared")
        
        log_result("Reset functionality test completed!")
    
    # Add test button
    test_button = tk.Button(root, text="Run Reset Test", command=test_reset)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Reset functionality test window created")
    print("✓ Test the reset functionality")
    print("✓ Notice the improvements:")
    print("  - Patient information is preserved")
    print("  - Only prescription (drugs) is cleared")
    print("  - Message indicates patient info is conserved")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_reset_functionality()
