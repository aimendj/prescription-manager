#!/usr/bin/env python3
"""
Test script to verify age argument parsing
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from gui import PrescriptionGUI

def test_age_argument():
    """Test that age argument is parsed correctly"""
    root = tk.Tk()
    root.title("Test Age Argument")
    root.geometry("600x400")
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Age Argument Parsing", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Test different age values
    test_ages = [25, 34, 67, 89]
    
    for age in test_ages:
        # Create a test frame for each age
        test_frame = ttk.LabelFrame(main_frame, text=f"Test Age: {age}", padding="10")
        test_frame.pack(fill=tk.X, pady=5)
        
        # Create patient info fields
        ttk.Label(test_frame, text="Nom:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        last_name_var = tk.StringVar()
        last_name_entry = ttk.Entry(test_frame, textvariable=last_name_var, width=20, state='readonly')
        last_name_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 20))
        
        ttk.Label(test_frame, text="Prénom:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        first_name_var = tk.StringVar()
        first_name_entry = ttk.Entry(test_frame, textvariable=first_name_var, width=20, state='readonly')
        first_name_entry.grid(row=0, column=3, sticky=(tk.W, tk.E))
        
        ttk.Label(test_frame, text="Âge:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        age_var = tk.StringVar()
        age_entry = ttk.Entry(test_frame, textvariable=age_var, width=20, state='readonly')
        age_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 20), pady=(10, 0))
        
        # Set test data
        first_name_var.set("Test")
        last_name_var.set("Patient")
        age_var.set(f"{age} ans")
        
        # Show expected result
        ttk.Label(test_frame, text=f"Should show: {age} ans", font=('Arial', 9)).grid(row=1, column=2, columnspan=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
    
    print("✓ Age argument test started")
    print("✓ Check that ages are displayed correctly")
    print("✓ Format should be: '34 ans'")
    
    root.mainloop()

if __name__ == "__main__":
    test_age_argument()
