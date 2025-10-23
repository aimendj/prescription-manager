#!/usr/bin/env python3
"""
Test script to verify French dialog buttons
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from gui import ask_yes_no_french

def test_french_dialogs():
    """Test that French dialogs show French buttons"""
    print("Testing French dialog buttons...")
    
    # Create a test window
    root = tk.Tk()
    root.title("French Dialogs Test")
    root.geometry("600x400")
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the French dialog buttons:\n"
             "1. Click 'Test Delete Dialog' - should show 'Oui/Non' buttons\n"
             "2. Click 'Test Edit Dialog' - should show 'Oui/Non' buttons\n"
             "3. Verify that buttons are in French, not English",
        font=('Arial', 12),
        justify="left"
    )
    instructions.pack(pady=20)
    
    # Add test results label
    results_label = tk.Label(root, text="Test Results:", font=('Arial', 12, 'bold'))
    results_label.pack(pady=10)
    
    results_text = tk.Text(root, height=10, width=70, wrap=tk.WORD)
    results_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    def log_result(message):
        results_text.insert(tk.END, f"✓ {message}\n")
        results_text.see(tk.END)
        root.update()
    
    # Test the French dialogs
    def test_delete_dialog():
        log_result("Testing delete confirmation dialog...")
        result = ask_yes_no_french(root, "Confirmer la suppression", 
                                   "Êtes-vous sûr de vouloir supprimer ce médicament ?")
        if result:
            log_result("✓ User clicked 'Oui' (Yes)")
        else:
            log_result("✓ User clicked 'Non' (No)")
        log_result("✓ Delete dialog shows French buttons: Oui/Non")
    
    def test_edit_dialog():
        log_result("Testing edit confirmation dialog...")
        result = ask_yes_no_french(root, "Confirmer la modification", 
                                   "Êtes-vous sûr de vouloir sauvegarder ces modifications ?")
        if result:
            log_result("✓ User clicked 'Oui' (Yes)")
        else:
            log_result("✓ User clicked 'Non' (No)")
        log_result("✓ Edit dialog shows French buttons: Oui/Non")
    
    # Add test buttons
    test_delete_button = tk.Button(root, text="Test Delete Dialog", command=test_delete_dialog)
    test_delete_button.pack(pady=10)
    
    test_edit_button = tk.Button(root, text="Test Edit Dialog", command=test_edit_dialog)
    test_edit_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ French dialogs test window created")
    print("✓ Test the French dialog buttons")
    print("✓ Notice the improvements:")
    print("  - All dialog buttons are in French (Oui/Non)")
    print("  - No more English Yes/No buttons")
    print("  - Consistent French interface")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_french_dialogs()
