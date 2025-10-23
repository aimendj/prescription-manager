#!/usr/bin/env python3
"""
Test script to verify loading popup works correctly.
"""

import tkinter as tk
import time
from autocomplete_widget import DrugSelectionWidget

def test_loading_popup():
    """Test loading popup functionality"""
    print("Testing Loading Popup...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Loading Popup Test")
    root.geometry("800x600")
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(root, on_drug_selected=lambda drug: print(f"Drug selected: {drug.name}"))
    drug_widget.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=12, width=80, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """LOADING POPUP TEST:

1. TYPE 'par' in the drug field
2. CLICK on Paracetamol from the dropdown
3. MOVE to the next field (presentation)
4. OBSERVE: Loading popup should appear with "Veuillez patienter..."
5. WAIT: Popup should disappear and fields should be filled
6. CLICK "Ajouter Médicament" button
7. OBSERVE: Loading popup should appear again during drug lookup

EXPECTED BEHAVIOR:
✓ Loading popup appears when drug lookup starts
✓ Popup shows "Veuillez patienter..." message
✓ Progress bar animates
✓ Popup disappears when lookup completes
✓ Fields are filled with drug information
✓ No freezing or unresponsive interface

If popup doesn't appear or interface freezes, there's still an issue.
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add test buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)
    
    def test_manual_lookup():
        """Test manual drug lookup with loading popup"""
        drug_widget.drug_entry.set("Paracetamol")
        # Simulate focus out to trigger lookup
        drug_widget._on_drug_entry_focus_out(None)
    
    def clear_all():
        """Clear all fields"""
        drug_widget._clear_fields()
        print("✓ Fields cleared")
    
    tk.Button(button_frame, text="Test Manual Lookup", command=test_manual_lookup).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Clear All", command=clear_all).pack(side=tk.LEFT, padx=5)
    
    # Add status label
    status_label = tk.Label(root, text="Status: Ready - Try typing 'par' and selecting Paracetamol", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = drug_widget.drug_entry.get()
        status_label.config(text=f"Current drug: '{current_text}' - Loading popup should appear during lookup")
        root.after(1000, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    print("✓ Try typing 'par' and selecting Paracetamol")
    print("✓ Loading popup should appear during drug lookup")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_loading_popup()
