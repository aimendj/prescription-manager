#!/usr/bin/env python3
"""
Test script to verify compact scrollbar layout
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_compact_scrollbars():
    """Test compact scrollbar layout"""
    root = tk.Tk()
    root.title("Compact Scrollbars Test")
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
    
    # Create compact arrow buttons
    v_up_arrow = ttk.Button(root, text="▲", width=1, command=lambda: canvas.yview_scroll(-1, "units"))
    v_down_arrow = ttk.Button(root, text="▼", width=1, command=lambda: canvas.yview_scroll(1, "units"))
    h_left_arrow = ttk.Button(root, text="◀", width=1, command=lambda: canvas.xview_scroll(-1, "units"))
    h_right_arrow = ttk.Button(root, text="▶", width=1, command=lambda: canvas.xview_scroll(1, "units"))
    
    # Compact layout
    canvas.grid(row=0, column=0, sticky="nsew")
    v_scrollbar.grid(row=0, column=1, sticky="ns")
    h_scrollbar.grid(row=1, column=0, sticky="ew")
    
    # Small arrow buttons positioned compactly
    v_up_arrow.grid(row=0, column=2, sticky="nsew", padx=(2, 0))
    v_down_arrow.grid(row=1, column=2, sticky="nsew", padx=(2, 0))
    h_left_arrow.grid(row=2, column=0, sticky="nsew", pady=(2, 0))
    h_right_arrow.grid(row=2, column=1, sticky="nsew", pady=(2, 0))
    
    # Configure grid weights
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    
    # Add content to test scrolling
    for i in range(25):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: " + "This is a long line of text that should cause horizontal scrolling when the window is narrow. " * 2)
        label.pack(pady=2, anchor=tk.W)
    
    print("✓ Compact scrollbars test started")
    print("✓ Check that scrollbars are positioned correctly:")
    print("  - Vertical scrollbar on the right side")
    print("  - Horizontal scrollbar on the bottom")
    print("  - Small arrow buttons in corners")
    print("✓ Try scrolling with arrows, scrollbars, and mouse wheel")
    
    root.mainloop()

if __name__ == "__main__":
    test_compact_scrollbars()
