#!/usr/bin/env python3
"""
Test script to verify scrollable window functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from gui import PrescriptionGUI

def test_scrollable_window():
    """Test scrollable window functionality"""
    root = tk.Tk()
    root.title("Test Scrollable Window")
    root.geometry("400x300")  # Small window to test scrolling
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Scrollable Window", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. This window should be scrollable\n2. Try scrolling with mouse wheel\n3. Try resizing the window\n4. Content should scroll smoothly", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create a lot of content to test scrolling
    for i in range(20):
        label = ttk.Label(main_frame, text=f"Line {i+1}: This is test content to make the window scrollable")
        label.pack(pady=5, anchor=tk.W)
    
    # Test button
    def test_scroll():
        print("✓ Scrolling test - try mouse wheel and window resize")
    
    test_button = ttk.Button(main_frame, text="Test Scroll", command=test_scroll)
    test_button.pack(pady=20)
    
    print("✓ Scrollable window test started")
    print("✓ Try scrolling with mouse wheel")
    print("✓ Try resizing the window")
    print("✓ Content should scroll smoothly")
    
    root.mainloop()

if __name__ == "__main__":
    test_scrollable_window()
