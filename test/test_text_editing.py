#!/usr/bin/env python3
"""
Test script to verify text editing works correctly in autocomplete.
"""

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_text_editing():
    """Test text editing functionality"""
    print("Testing Text Editing in Autocomplete...")
    
    # Create a simple test window
    root = tk.Tk()
    root.title("Text Editing Test")
    root.geometry("500x400")
    
    # Create autocomplete entry
    entry = AutocompleteEntry(root, width=40)
    entry.pack(pady=20)
    
    # Add instructions
    instructions = tk.Text(root, height=8, width=60, wrap=tk.WORD)
    instructions.pack(pady=10)
    
    instructions_text = """Instructions for testing text editing:

1. Type 'par' to see Paracetamol suggestion
2. Click on Paracetamol to select it
3. Try to edit the text:
   - Use Backspace to delete characters
   - Use Delete to remove characters
   - Use arrow keys to move cursor
   - Type new characters
4. The field should be fully editable after selection

Expected behavior:
- After selecting a drug, you should be able to edit the text normally
- Backspace and Delete should work
- Arrow keys should move the cursor
- You should be able to type new characters
- The autocomplete should work again with new text
"""
    
    instructions.insert(tk.END, instructions_text)
    instructions.config(state=tk.DISABLED)
    
    # Add a clear button for testing
    def clear_entry():
        entry.clear()
        print("✓ Entry cleared")
    
    clear_button = tk.Button(root, text="Clear Entry", command=clear_entry)
    clear_button.pack(pady=10)
    
    # Add a status label
    status_label = tk.Label(root, text="Status: Ready for testing", fg="green")
    status_label.pack(pady=5)
    
    def update_status():
        current_text = entry.get()
        status_label.config(text=f"Current text: '{current_text}'")
        root.after(100, update_status)
    
    update_status()
    
    print("✓ Test window created")
    print("✓ Instructions displayed")
    print("✓ Status monitoring active")
    
    # Run the test window
    root.mainloop()

if __name__ == "__main__":
    test_text_editing()
