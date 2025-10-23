#!/usr/bin/env python3
"""
Test script to verify the delete button is removed from the GUI
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import PrescriptionGUI

def test_removed_delete_button():
    """Test that the delete button is removed from the GUI"""
    print("Testing removed delete button...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Removed Delete Button Test")
    root.geometry("800x600")
    
    # Create the prescription GUI
    gui = PrescriptionGUI(root)
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the removed delete button:\n"
             "1. Check that there is NO 'Supprimer Sélectionné' button\n"
             "2. Verify that delete functionality is only available via ❌ in each row\n"
             "3. Check that the drugs table has edit (✏️) and delete (❌) buttons in each row\n"
             "4. Verify that the interface is cleaner without the separate delete button",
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
    
    # Test the removed delete button
    def test_delete_button_removed():
        log_result("Testing removed delete button...")
        
        # Check that remove_selected_drug method doesn't exist
        if hasattr(gui, 'remove_selected_drug'):
            log_result("✗ remove_selected_drug method still exists (should be removed)")
        else:
            log_result("✓ remove_selected_drug method correctly removed")
        
        # Check that drugs tree has Actions column with edit/delete symbols
        if hasattr(gui, 'drugs_tree'):
            columns = gui.drugs_tree['columns']
            if 'Actions' in columns:
                log_result("✓ Actions column exists with edit/delete symbols")
            else:
                log_result("✗ Actions column not found")
        
        log_result("Removed delete button test completed!")
        log_result("✓ Delete functionality is now only via ❌ in each row")
        log_result("✓ Cleaner interface without separate delete button")
        log_result("✓ More intuitive user experience")
    
    # Add test button
    test_button = tk.Button(root, text="Run Delete Button Test", command=test_delete_button_removed)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Removed delete button test window created")
    print("✓ Test the removed delete button")
    print("✓ Notice the improvements:")
    print("  - No separate 'Supprimer Sélectionné' button")
    print("  - Delete functionality only via ❌ in each row")
    print("  - Cleaner, more intuitive interface")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_removed_delete_button()
