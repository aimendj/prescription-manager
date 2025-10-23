#!/usr/bin/env python3
"""
Test script to verify simple scrollbar layout without arrows
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_simple_scrollbars():
    """Test simple scrollbar layout without arrows"""
    root = tk.Tk()
    root.title("Simple Scrollbars Test")
    root.geometry("500x400")
    
    # Create canvas with scrollbars
    canvas = tk.Canvas(root)
    v_scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    h_scrollbar = ttk.Scrollbar(root, orient="horizontal", command=canvas.xview)
    scrollable_frame = ttk.Frame(canvas)
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
    
    # Simple layout - just canvas and scrollbars
    canvas.grid(row=0, column=0, sticky="nsew")
    v_scrollbar.grid(row=0, column=1, sticky="ns")
    h_scrollbar.grid(row=1, column=0, sticky="ew")
    
    # Configure grid weights
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    
    # Add content to test scrolling
    for i in range(25):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: " + "This is a long line of text that should cause horizontal scrolling when the window is narrow. " * 2)
        label.pack(pady=2, anchor=tk.W)
    
    print("✓ Simple scrollbars test started")
    print("✓ Check that scrollbars are positioned correctly:")
    print("  - Vertical scrollbar on the right side")
    print("  - Horizontal scrollbar on the bottom")
    print("  - No arrow buttons - clean layout")
    print("✓ Try scrolling with scrollbars and mouse wheel")
    
    root.mainloop()

if __name__ == "__main__":
    test_simple_scrollbars()
