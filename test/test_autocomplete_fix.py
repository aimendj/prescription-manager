#!/usr/bin/env python3
"""
Test script to verify autocomplete works without freezing.
"""

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_autocomplete_no_freeze():
    """Test that autocomplete works without freezing"""
    print("Testing Autocomplete No-Freeze...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Autocomplete No-Freeze Test")
    root.geometry("800x600")
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(root, on_drug_selected=lambda drug: print(f"Drug selected: {drug.name}"))
    drug_widget.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=15, width=80, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """AUTOCOMPLETE NO-FREEZE TEST:

1. TYPE 'par' in the drug field
2. CLICK on Paracetamol from the dropdown
3. CHECK that presentation and posology are filled automatically
4. CLICK "Ajouter Médicament" button
5. VERIFY the drug is added to the prescription list

EXPECTED BEHAVIOR:
✓ No freezing when selecting from autocomplete
✓ Presentation dropdown is populated
✓ Posology is filled automatically
✓ "Add Drug" button works
✓ Drug appears in the prescription list

If any step freezes or fails, the autocomplete is still causing issues.
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add status label
    status_label = tk.Label(root, text="Status: Ready - Try typing 'par' and selecting Paracetamol", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = drug_widget.drug_entry.get()
        status_label.config(text=f"Current drug: '{current_text}' - Should work without freezing")
        root.after(1000, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    print("✓ Try typing 'par' and selecting Paracetamol")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_autocomplete_no_freeze()
