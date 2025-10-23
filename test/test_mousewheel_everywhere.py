#!/usr/bin/env python3
"""
Test script to verify mousewheel works everywhere in the window
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk
from gui import PrescriptionGUI

def test_mousewheel_everywhere():
    """Test that mousewheel works everywhere in the window"""
    root = tk.Tk()
    root.title("Test Mousewheel Everywhere")
    root.geometry("500x400")  # Small window to test scrolling
    
    # Create main frame
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)
    
    # Title
    title_label = ttk.Label(main_frame, text="Test Mousewheel Everywhere", font=('Arial', 16, 'bold'))
    title_label.pack(pady=(0, 20))
    
    # Instructions
    instructions = ttk.Label(main_frame, text="Instructions:\n1. Try scrolling with mouse wheel anywhere in the window\n2. Move cursor over different areas and scroll\n3. Should work over text, buttons, entry fields, etc.\n4. Test with small window size", 
                            font=('Arial', 10), justify=tk.LEFT)
    instructions.pack(pady=(0, 20))
    
    # Create various widgets to test mousewheel
    ttk.Label(main_frame, text="Test scrolling over this text:").pack(anchor=tk.W)
    text_widget = tk.Text(main_frame, height=3, width=50)
    text_widget.pack(fill=tk.X, pady=5)
    text_widget.insert(tk.END, "This is a text widget. Try scrolling over it.")
    
    ttk.Label(main_frame, text="Test scrolling over entry field:").pack(anchor=tk.W, pady=(10, 0))
    entry_widget = ttk.Entry(main_frame, width=50)
    entry_widget.pack(fill=tk.X, pady=5)
    entry_widget.insert(0, "This is an entry field. Try scrolling over it.")
    
    ttk.Label(main_frame, text="Test scrolling over buttons:").pack(anchor=tk.W, pady=(10, 0))
    button_frame = ttk.Frame(main_frame)
    button_frame.pack(fill=tk.X, pady=5)
    
    ttk.Button(button_frame, text="Button 1").pack(side=tk.LEFT, padx=(0, 5))
    ttk.Button(button_frame, text="Button 2").pack(side=tk.LEFT, padx=(0, 5))
    ttk.Button(button_frame, text="Button 3").pack(side=tk.LEFT)
    
    # Create a lot of content to test scrolling
    ttk.Label(main_frame, text="More content to test scrolling:").pack(anchor=tk.W, pady=(20, 0))
    for i in range(15):
        label = ttk.Label(main_frame, text=f"Line {i+1}: This is test content to make the window scrollable")
        label.pack(pady=2, anchor=tk.W)
    
    # Test button
    def test_scroll():
        print("✓ Mousewheel test - try scrolling anywhere in the window")
        print("✓ Should work over text, buttons, entry fields, etc.")
    
    test_button = ttk.Button(main_frame, text="Test Mousewheel", command=test_scroll)
    test_button.pack(pady=20)
    
    print("✓ Mousewheel everywhere test started")
    print("✓ Try scrolling with mouse wheel anywhere in the window")
    print("✓ Move cursor over different areas and scroll")
    print("✓ Should work over text, buttons, entry fields, etc.")
    
    root.mainloop()

if __name__ == "__main__":
    test_mousewheel_everywhere()
