#!/usr/bin/env python3
"""
Debug test for mousewheel functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_mousewheel_debug():
    """Debug test for mousewheel"""
    root = tk.Tk()
    root.title("Mousewheel Debug Test")
    root.geometry("500x400")
    
    # Create canvas with scrollbar
    canvas = tk.Canvas(root)
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollable_frame = ttk.Frame(canvas)
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    # Pack canvas and scrollbar
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    # Mousewheel handler with debug
    def on_mousewheel(event):
        print(f"Mousewheel event: delta={event.delta}")
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    # Bind mousewheel to multiple widgets
    canvas.bind("<MouseWheel>", on_mousewheel)
    scrollable_frame.bind("<MouseWheel>", on_mousewheel)
    root.bind("<MouseWheel>", on_mousewheel)
    
    # Make canvas focusable
    canvas.bind("<Button-1>", lambda e: canvas.focus_set())
    canvas.focus_set()
    
    # Add content
    for i in range(30):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: This is test content for scrolling")
        label.pack(pady=2, anchor=tk.W)
    
    # Add some interactive widgets
    ttk.Label(scrollable_frame, text="Interactive widgets:").pack(anchor=tk.W, pady=(10, 5))
    entry = ttk.Entry(scrollable_frame, width=40)
    entry.pack(pady=5)
    entry.insert(0, "Try scrolling over this entry field")
    
    button = ttk.Button(scrollable_frame, text="Test Button")
    button.pack(pady=5)
    
    print("✓ Mousewheel debug test started")
    print("✓ Try scrolling with mouse wheel")
    print("✓ Check console for mousewheel events")
    print("✓ Should work over all content")
    
    root.mainloop()

if __name__ == "__main__":
    test_mousewheel_debug()
