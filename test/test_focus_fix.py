#!/usr/bin/env python3
"""
Test script to verify the focus management fix for autocomplete
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from autocomplete_widget import DrugSelectionWidget
from drug_database import drug_db

def test_focus_management():
    """Test that focus management works properly"""
    root = tk.Tk()
    root.title("Test Focus Management")
    root.geometry("800x600")
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Focus Management - Autocomplete Fix", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. Type 'par' in the drug field\n2. Select 'Paracétamol' from dropdown\n3. Click outside the field or press Tab\n4. The form should update automatically", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(main_frame)
    drug_widget.pack(fill=tk.X, pady=10)
    
    # Add some other widgets to test focus
    ttk.Label(main_frame, text="Other Field:").pack(anchor=tk.W)
    other_entry = ttk.Entry(main_frame, width=30)
    other_entry.pack(fill=tk.X, pady=5)
    
    # Status label
    status_label = ttk.Label(main_frame, text="Status: Ready", font=('Arial', 10))
    status_label.pack(pady=10)
    
    def update_status(message):
        status_label.config(text=f"Status: {message}")
        root.update()
    
    # Test button
    def test_button_click():
        update_status("Manual update button clicked")
        drug_widget._update_drug_info_immediate()
    
    test_button = ttk.Button(main_frame, text="Test Manual Update", command=test_button_click)
    test_button.pack(pady=10)
    
    # Focus change handler
    def on_focus_change(event):
        widget_name = event.widget.winfo_class()
        if hasattr(event.widget, 'winfo_name'):
            widget_name = event.widget.winfo_name()
        update_status(f"Focus changed to: {widget_name}")
    
    # Bind focus events to all widgets
    for widget in [drug_widget.drug_entry.entry, drug_widget.presentation_combo, drug_widget.posology_entry, other_entry]:
        widget.bind('<FocusIn>', on_focus_change)
        widget.bind('<FocusOut>', on_focus_change)
    
    print("✓ Focus management test started")
    print("✓ Type 'par' and select 'Paracétamol'")
    print("✓ Click outside or press Tab to test focus out")
    
    root.mainloop()

if __name__ == "__main__":
    test_focus_management()
