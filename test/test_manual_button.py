#!/usr/bin/env python3
"""
Test script to verify manual button approach works.
"""

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_manual_button():
    """Test manual button approach"""
    print("Testing Manual Button Approach...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Manual Button Test")
    root.geometry("900x600")
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(root, on_drug_selected=lambda drug: print(f"Drug selected: {drug.name}"))
    drug_widget.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=15, width=90, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """MANUAL BUTTON APPROACH TEST:

1. TYPE 'par' in the drug field
2. CLICK on Paracetamol from the dropdown
3. CLICK the "✓" button next to the drug field
4. OBSERVE: Form should update immediately
5. NO WINDOW SWITCHING should be needed

EXPECTED BEHAVIOR:
✓ Manual button click triggers immediate update
✓ Presentation dropdown is populated
✓ Posology field is filled
✓ Focus moves to presentation field after update
✓ Console shows "✓ Drug updated: [drug name]"

This is the most reliable method since it's a direct button click
that bypasses all the tkinter event loop issues.
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add test buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)
    
    def test_manual_update():
        """Test manual update button"""
        drug_widget._update_drug_info_immediate()
        print("✓ Manual update button clicked")
    
    def test_enter_key():
        """Test enter key simulation"""
        drug_widget.drug_entry.entry.focus()
        drug_widget._on_drug_entry_return(None)
        print("✓ Enter key simulation triggered")
    
    def clear_all():
        """Clear all fields"""
        drug_widget._clear_fields()
        print("✓ Fields cleared")
    
    tk.Button(button_frame, text="Manual Update Button", command=test_manual_update).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Simulate Enter", command=test_enter_key).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Clear All", command=clear_all).pack(side=tk.LEFT, padx=5)
    
    # Add status label
    status_label = tk.Label(root, text="Status: Ready - Try typing 'par' and clicking the ✓ button", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = drug_widget.drug_entry.get()
        status_label.config(text=f"Current drug: '{current_text}' - Click the ✓ button to update")
        root.after(1000, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    print("✓ Try typing 'par' and clicking the ✓ button")
    print("✓ Manual button should work reliably")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_manual_button()
