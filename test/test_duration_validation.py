#!/usr/bin/env python3
"""
Test script to verify duration field validation and formatting
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from autocomplete_widget import DrugSelectionWidget
from drug_database import drug_db

def test_duration_validation():
    """Test duration field validation and formatting"""
    root = tk.Tk()
    root.title("Test Duration Validation")
    root.geometry("700x500")
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Duration Field Validation", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. Type 'par' in the drug field\n2. Select 'Paracétamol' from dropdown\n3. Try typing letters in duration field - should be blocked\n4. Type numbers in duration field - should work\n5. Click outside duration field - should add 'jours' suffix", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create drug selection widget
    drug_widget = DrugSelectionWidget(main_frame)
    drug_widget.pack(fill=tk.X, pady=10)
    
    # Status label
    status_label = ttk.Label(main_frame, text="Status: Ready - Test duration field validation", font=('Arial', 10))
    status_label.pack(pady=10)
    
    def update_status(message):
        status_label.config(text=f"Status: {message}")
        root.update()
    
    # Track duration field changes
    def on_duration_change(*args):
        duration = drug_widget.duration_var.get()
        update_status(f"Duration field: '{duration}'")
    
    # Bind to duration variable changes
    drug_widget.duration_var.trace('w', on_duration_change)
    
    # Test button
    def test_format_button():
        # Simulate focus out on duration field
        drug_widget._format_duration_output(None)
        update_status("Formatted duration field")
    
    test_button = ttk.Button(main_frame, text="Test Format Duration", command=test_format_button)
    test_button.pack(pady=10)
    
    print("✓ Duration validation test started")
    print("✓ Try typing letters in duration field - should be blocked")
    print("✓ Try typing numbers in duration field - should work")
    print("✓ Click outside duration field - should add 'jours' suffix")
    
    root.mainloop()

if __name__ == "__main__":
    test_duration_validation()
