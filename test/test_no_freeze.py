#!/usr/bin/env python3
"""
Test script to verify autocomplete doesn't freeze text editing.
"""

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_no_freeze():
    """Test that autocomplete doesn't freeze text editing"""
    print("Testing No-Freeze Autocomplete...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("No-Freeze Test")
    root.geometry("600x500")
    
    # Create autocomplete entry
    entry = AutocompleteEntry(root, width=50)
    entry.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=12, width=70, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """NO-FREEZE TEST INSTRUCTIONS:

1. TYPE 'par' - Should show Paracetamol suggestion
2. CLICK on Paracetamol to select it
3. TRY TO EDIT the text (this should NOT freeze):
   ✓ Use Backspace to delete characters
   ✓ Use Delete to remove characters  
   ✓ Use arrow keys to move cursor
   ✓ Type new characters
   ✓ Select text with mouse and delete
   ✓ Use Ctrl+A to select all, then type

4. CONTINUE TYPING - Autocomplete should work again

EXPECTED BEHAVIOR:
- No freezing when editing text
- Normal text editing works
- Autocomplete works with new text
- Smooth, responsive interface

If the interface freezes or becomes unresponsive,
the autocomplete is still interfering with text editing.
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add test buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)
    
    def clear_entry():
        entry.clear()
        print("✓ Entry cleared")
    
    def test_text():
        entry.set("Test text")
        print("✓ Test text set")
    
    def show_status():
        current_text = entry.get()
        print(f"Current text: '{current_text}'")
    
    tk.Button(button_frame, text="Clear", command=clear_entry).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Set Test Text", command=test_text).pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Show Status", command=show_status).pack(side=tk.LEFT, padx=5)
    
    # Add status label
    status_label = tk.Label(root, text="Status: Ready - Try typing 'par' then editing", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = entry.get()
        status_label.config(text=f"Current: '{current_text}' - Should be editable without freezing")
        root.after(1000, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    print("✓ Try typing 'par' then editing the text")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_no_freeze()
