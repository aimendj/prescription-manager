#!/usr/bin/env python3
"""
Test script to verify aggressive GUI refresh works.
"""

import tkinter as tk
from autocomplete_widget import DrugSelectionWidget

def test_aggressive_refresh():
    """Test aggressive GUI refresh"""
    print("Testing Aggressive GUI Refresh...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Aggressive Refresh Test")
    root.geometry("900x600")
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(root, on_drug_selected=lambda drug: print(f"Drug selected: {drug.name}"))
    drug_widget.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=15, width=90, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """AGGRESSIVE GUI REFRESH TEST:

1. TYPE 'par' in the drug field
2. CLICK on Paracetamol from the dropdown
3. TRY THESE METHODS to update the form:
   a) Press ENTER in the drug field
   b) Press TAB in the drug field  
   c) Click outside the drug field (focus out)
   d) Type complete drug name (e.g., "Paracetamol")
4. OBSERVE: Form should update immediately with aggressive refresh
5. NO WINDOW SWITCHING should be needed

EXPECTED BEHAVIOR:
✓ Continuous refresh timer running every 100ms
✓ Multiple update methods (immediate + delayed)
✓ Aggressive refresh of all widgets
✓ Form updates immediately without switching windows
✓ Presentation dropdown is populated
✓ Posology field is filled
✓ Focus moves to presentation field after update

If form still doesn't update until you switch windows, 
the aggressive refresh approach needs further refinement.
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add test buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)
    
    def test_manual_update():
        """Test manual update with aggressive refresh"""
        drug_widget._update_drug_info()
        print("✓ Manual update with aggressive refresh triggered")
    
    def test_enter_key():
        """Test enter key simulation"""
        drug_widget.drug_entry.entry.focus()
        drug_widget._on_drug_entry_return(None)
        print("✓ Enter key simulation with aggressive refresh triggered")
    
    def test_key_release():
        """Test key release simulation"""
        drug_widget.drug_entry.set("Paracetamol")
        drug_widget._on_drug_entry_key_release(None)
        print("✓ Key release simulation with aggressive refresh triggered")
    
    def clear_all():
        """Clear all fields"""
        drug_widget._clear_fields()
        print("✓ Fields cleared")
    
    tk.Button(button_frame, text="Manual Update (Aggressive)", command=test_manual_update).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Simulate Enter (Aggressive)", command=test_enter_key).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Simulate Key Release", command=test_key_release).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Clear All", command=clear_all).pack(side=tk.LEFT, padx=5)
    
    # Add status label
    status_label = tk.Label(root, text="Status: Ready - Try typing 'par' and testing aggressive refresh", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = drug_widget.drug_entry.get()
        status_label.config(text=f"Current drug: '{current_text}' - Aggressive refresh should force immediate updates")
        root.after(1000, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    print("✓ Try typing 'par' and testing aggressive refresh")
    print("✓ Continuous refresh timer should force immediate updates")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_aggressive_refresh()
