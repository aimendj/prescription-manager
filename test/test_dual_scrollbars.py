#!/usr/bin/env python3
"""
Test script to verify both vertical and horizontal scrollbars work
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_dual_scrollbars():
    """Test both vertical and horizontal scrollbars"""
    root = tk.Tk()
    root.title("Dual Scrollbars Test")
    root.geometry("400x300")
    
    # Create canvas with both scrollbars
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
    
    # Grid layout for scrollbars
    canvas.grid(row=0, column=0, sticky="nsew")
    v_scrollbar.grid(row=0, column=1, sticky="ns")
    h_scrollbar.grid(row=1, column=0, sticky="ew")
    
    # Configure grid weights
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    
    # Mousewheel handlers
    def on_vertical_mousewheel(event):
        print(f"Vertical mousewheel: delta={event.delta}")
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def on_horizontal_mousewheel(event):
        print(f"Horizontal mousewheel: delta={event.delta}")
        canvas.xview_scroll(int(-1*(event.delta/120)), "units")
    
    # Bind mousewheel events
    canvas.bind("<MouseWheel>", on_vertical_mousewheel)
    canvas.bind("<Shift-MouseWheel>", on_horizontal_mousewheel)
    scrollable_frame.bind("<MouseWheel>", on_vertical_mousewheel)
    scrollable_frame.bind("<Shift-MouseWheel>", on_horizontal_mousewheel)
    
    # Make canvas focusable
    canvas.bind("<Button-1>", lambda e: canvas.focus_set())
    canvas.focus_set()
    
    # Add wide content to test horizontal scrolling
    for i in range(20):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: " + "This is a very long line of text that should cause horizontal scrolling when the window is narrow. " * 3)
        label.pack(pady=2, anchor=tk.W)
    
    # Add some wide widgets
    ttk.Label(scrollable_frame, text="Wide widgets:").pack(anchor=tk.W, pady=(10, 5))
    wide_entry = ttk.Entry(scrollable_frame, width=80)
    wide_entry.pack(pady=5)
    wide_entry.insert(0, "This is a very wide entry field that should cause horizontal scrolling")
    
    print("✓ Dual scrollbars test started")
    print("✓ Try vertical scrolling with mouse wheel")
    print("✓ Try horizontal scrolling with Shift+MouseWheel")
    print("✓ Resize window to see both scrollbars")
    print("✓ Check console for scroll events")
    
    root.mainloop()

if __name__ == "__main__":
    test_dual_scrollbars()
