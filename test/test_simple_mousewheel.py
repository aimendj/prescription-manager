#!/usr/bin/env python3
"""
Simple test for mousewheel functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from tkinter import ttk

def test_simple_mousewheel():
    """Simple test for mousewheel"""
    root = tk.Tk()
    root.title("Simple Mousewheel Test")
    root.geometry("400x300")
    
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
    
    # Bind mousewheel using bind_all
    def on_mousewheel(event):
        canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    root.bind_all("<MouseWheel>", on_mousewheel)
    
    # Add content
    for i in range(20):
        label = ttk.Label(scrollable_frame, text=f"Line {i+1}: This is test content for scrolling")
        label.pack(pady=2, anchor=tk.W)
    
    print("✓ Simple mousewheel test started")
    print("✓ Try scrolling with mouse wheel anywhere")
    print("✓ Should work over all content")
    
    root.mainloop()

if __name__ == "__main__":
    test_simple_mousewheel()
