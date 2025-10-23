#!/usr/bin/env python3
"""
Test script to verify scrollbar arrow buttons work
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_scrollbar_arrows():
    """Test scrollbar arrow buttons"""
    root = tk.Tk()
    root.title("Scrollbar Arrows Test")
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
    
    # Create arrow buttons
    v_up_arrow = ttk.Button(root, text="▲", width=2, command=lambda: canvas.yview_scroll(-1, "units"))
    v_down_arrow = ttk.Button(root, text="▼", width=2, command=lambda: canvas.yview_scroll(1, "units"))
    h_left_arrow = ttk.Button(root, text="◀", width=2, command=lambda: canvas.xview_scroll(-1, "units"))
    h_right_arrow = ttk.Button(root, text="▶", width=2, command=lambda: canvas.xview_scroll(1, "units"))
    
    # Grid layout with arrow buttons
    v_up_arrow.grid(row=0, column=0, sticky="nsew")
    canvas.grid(row=0, column=1, sticky="nsew")
    v_scrollbar.grid(row=0, column=2, sticky="ns")
    
    h_left_arrow.grid(row=1, column=0, sticky="nsew")
    h_scrollbar.grid(row=1, column=1, sticky="ew")
    h_right_arrow.grid(row=1, column=2, sticky="nsew")
    
    v_down_arrow.grid(row=2, column=0, sticky="nsew")
    
    # Configure grid weights
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(1, weight=1)
    
    # Add content to test scrolling
    for i in range(30):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: " + "This is a very long line of text that should cause horizontal scrolling when the window is narrow. " * 2)
        label.pack(pady=2, anchor=tk.W)
    
    # Add some wide widgets
    ttk.Label(scrollable_frame, text="Wide widgets:").pack(anchor=tk.W, pady=(10, 5))
    wide_entry = ttk.Entry(scrollable_frame, width=60)
    wide_entry.pack(pady=5)
    wide_entry.insert(0, "This is a very wide entry field that should cause horizontal scrolling")
    
    print("✓ Scrollbar arrows test started")
    print("✓ Try clicking the arrow buttons:")
    print("  ▲ - Scroll up")
    print("  ▼ - Scroll down") 
    print("  ◀ - Scroll left")
    print("  ▶ - Scroll right")
    print("✓ Also try mouse wheel and scrollbars")
    
    root.mainloop()

if __name__ == "__main__":
    test_scrollbar_arrows()
