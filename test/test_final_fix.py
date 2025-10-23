#!/usr/bin/env python3
"""
Test script to verify the final autocomplete fix
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from autocomplete_widget import DrugSelectionWidget
from drug_database import drug_db

def test_final_behavior():
    """Test the final autocomplete behavior"""
    root = tk.Tk()
    root.title("Test Final Autocomplete Behavior")
    root.geometry("700x500")
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Final Autocomplete Behavior", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. Type 'par' in the drug field\n2. Click on 'Paracétamol' from the dropdown\n3. Focus should move to next field and form should update\n4. No manual button needed", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(main_frame)
    drug_widget.pack(fill=tk.X, pady=10)
    
    # Add some other widgets to test focus movement
    ttk.Label(main_frame, text="Other Field:").pack(anchor=tk.W, pady=(20, 5))
    other_entry = ttk.Entry(main_frame, width=30)
    other_entry.pack(fill=tk.X, pady=5)
    
    # Status label
    status_label = ttk.Label(main_frame, text="Status: Ready - Type 'par' and select from dropdown", font=('Arial', 10))
    status_label.pack(pady=10)
    
    def update_status(message):
        status_label.config(text=f"Status: {message}")
        root.update()
    
    # Track focus changes
    def on_focus_change(event):
        widget_name = event.widget.winfo_class()
        if hasattr(event.widget, 'winfo_name'):
            widget_name = event.widget.winfo_name()
        update_status(f"Focus moved to: {widget_name}")
    
    # Bind focus events
    for widget in [drug_widget.drug_entry.entry, drug_widget.presentation_combo, drug_widget.posology_entry, other_entry]:
        widget.bind('<FocusIn>', on_focus_change)
        widget.bind('<FocusOut>', on_focus_change)
    
    print("✓ Final autocomplete test started")
    print("✓ Type 'par' and click on 'Paracétamol' from dropdown")
    print("✓ Focus should move automatically and form should update")
    
    root.mainloop()

if __name__ == "__main__":
    test_final_behavior()
