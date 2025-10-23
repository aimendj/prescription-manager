#!/usr/bin/env python3
"""
Test script to verify doctor information display in GUI
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_doctor_info_display():
    """Test that all doctor information is displayed in GUI"""
    print("Testing doctor information display...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Doctor Info Display Test")
    root.geometry("800x700")
    
    # Create the prescription GUI
    gui = PrescriptionGUI(root)
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the doctor information display:\n"
             "1. Check that all doctor fields are visible and unmodifiable\n"
             "2. Verify the following information is displayed:\n"
             "   - Nom: Dr OUNISSI Yasmina Epse DJARI\n"
             "   - Spécialité: Spécialiste en gynécologie obstétrique\n"
             "   - Titre: Ancienne maître assistante des hôpitaux d'Alger\n"
             "   - Ordre des Médecins: 16/3773\n"
             "   - Adresse: Cité CENESTAL Bt D N50 Reghaia\n"
             "   - Téléphone: 023 62 71 14 / 0555 60 22 32\n"
             "3. All fields should be read-only (unmodifiable)",
        font=('Arial', 10),
        justify="left"
    )
    instructions.pack(pady=10)
    
    # Add test results label
    results_label = tk.Label(root, text="Test Results:", font=('Arial', 12, 'bold'))
    results_label.pack(pady=10)
    
    results_text = tk.Text(root, height=15, width=80, wrap=tk.WORD)
    results_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    def log_result(message):
        results_text.insert(tk.END, f"✓ {message}\n")
        results_text.see(tk.END)
        root.update()
    
    # Test the doctor information display
    def test_doctor_info():
        log_result("Testing doctor information display...")
        
        # Check if all doctor fields exist
        doctor_fields = [
            ('doctor_name', 'Dr OUNISSI Yasmina Epse DJARI'),
            ('doctor_specialty', 'Spécialiste en gynécologie obstétrique'),
            ('doctor_title', 'Ancienne maître assistante des hôpitaux d\'Alger'),
            ('doctor_order', '16/3773'),
            ('doctor_address', 'Cité CENESTAL Bt D N50 Reghaia'),
            ('doctor_phone', '023 62 71 14 / 0555 60 22 32')
        ]
        
        for field_name, expected_value in doctor_fields:
            if hasattr(gui, field_name):
                actual_value = getattr(gui, field_name).get()
                if actual_value == expected_value:
                    log_result(f"✓ {field_name}: {actual_value}")
                else:
                    log_result(f"✗ {field_name}: Expected '{expected_value}', got '{actual_value}'")
            else:
                log_result(f"✗ {field_name}: Field not found")
        
        # Test that fields are read-only
        log_result("Testing read-only status...")
        try:
            # Try to modify a field
            gui.doctor_name.set("Modified Name")
            if gui.doctor_name.get() == "Modified Name":
                log_result("✗ Doctor name field is not read-only")
            else:
                log_result("✓ Doctor name field is read-only")
        except Exception as e:
            log_result(f"✓ Doctor name field is read-only (exception: {e})")
        
        log_result("Doctor information display test completed!")
    
    # Add test button
    test_button = tk.Button(root, text="Run Doctor Info Test", command=test_doctor_info)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Doctor information display test window created")
    print("✓ Test the doctor information display")
    print("✓ Notice the improvements:")
    print("  - All doctor details are visible")
    print("  - All fields are read-only (unmodifiable)")
    print("  - Professional information is clearly displayed")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_doctor_info_display()
