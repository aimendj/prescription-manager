#!/usr/bin/env python3
"""
Test script to verify automatic unfocus when selecting from autocomplete
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from autocomplete_widget import DrugSelectionWidget
from drug_database import drug_db

def test_auto_unfocus():
    """Test that selecting from autocomplete automatically unfocuses"""
    root = tk.Tk()
    root.title("Test Auto Unfocus")
    root.geometry("600x400")
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Auto Unfocus - Select Drug from Dropdown", font=('Arial', 14, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. Type 'par' in the drug field\n2. Click on 'Paracétamol' from the dropdown\n3. The form should update automatically without needing Tab or click outside", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(main_frame)
    drug_widget.pack(fill=tk.X, pady=10)
    
    # Status label
    status_label = ttk.Label(main_frame, text="Status: Ready - Type 'par' and select from dropdown", font=('Arial', 10))
    status_label.pack(pady=10)
    
    def update_status(message):
        status_label.config(text=f"Status: {message}")
        root.update()
    
    # Override the focus out handler to show status
    original_handler = drug_widget._on_drug_entry_focus_out
    
    def custom_focus_out_handler(event):
        update_status("Focus out triggered - Form should update automatically!")
        original_handler(event)
    
    drug_widget.drug_entry.entry.unbind('<FocusOut>')
    drug_widget.drug_entry.entry.bind('<FocusOut>', custom_focus_out_handler)
    
    print("✓ Auto unfocus test started")
    print("✓ Type 'par' and click on 'Paracétamol' from dropdown")
    print("✓ Should automatically unfocus and update form")
    
    root.mainloop()

if __name__ == "__main__":
    test_auto_unfocus()
