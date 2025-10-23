#!/usr/bin/env python3
"""
Test script to verify autocomplete improvements for long drug names
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_autocomplete_improvements():
    """Test autocomplete improvements for long drug names"""
    print("Testing autocomplete improvements...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Autocomplete Test")
    root.geometry("600x400")
    
    # Create autocomplete entry
    autocomplete = AutocompleteEntry(root, width=40)
    autocomplete.pack(pady=20)
    
    # Add some test instructions
    instructions = tk.Label(
        root, 
        text="Test the autocomplete with long drug names:\n"
             "Try typing: 'extrait', 'chlorhydrate', 'phosphate'\n"
             "Notice: wider dropdown, tooltips for long names, better text handling",
        font=('Arial', 10),
        justify="left"
    )
    instructions.pack(pady=10)
    
    # Add test results label
    results_label = tk.Label(root, text="Test Results:", font=('Arial', 12, 'bold'))
    results_label.pack(pady=10)
    
    results_text = tk.Text(root, height=10, width=70, wrap=tk.WORD)
    results_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    def log_result(message):
        results_text.insert(tk.END, f"✓ {message}\n")
        results_text.see(tk.END)
        root.update()
    
    # Test the autocomplete functionality
    def test_autocomplete():
        log_result("Testing autocomplete with long drug names...")
        
        # Simulate typing 'extrait'
        autocomplete.var.set("extrait")
        autocomplete._on_change()
        
        if autocomplete.suggestions:
            log_result(f"Found {len(autocomplete.suggestions)} suggestions for 'extrait'")
            for i, drug in enumerate(autocomplete.suggestions):
                if len(drug.name) > 50:
                    log_result(f"  Long name {i+1}: {drug.name[:50]}... ({len(drug.name)} chars)")
                else:
                    log_result(f"  Name {i+1}: {drug.name}")
        
        # Test dropdown width
        if hasattr(autocomplete, 'listbox') and autocomplete.listbox:
            log_result("Dropdown created successfully")
            log_result("Wider dropdown should be visible for long names")
            log_result("Tooltips should appear when hovering over long names")
        else:
            log_result("Dropdown not yet created (will appear when suggestions are shown)")
        
        log_result("Test completed - check the GUI for visual improvements!")
    
    # Add test button
    test_button = tk.Button(root, text="Run Test", command=test_autocomplete)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Autocomplete test window created")
    print("✓ Test the autocomplete with long drug names")
    print("✓ Notice the improvements:")
    print("  - Wider dropdown for long names")
    print("  - Tooltips for very long names")
    print("  - Better text truncation")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_autocomplete_improvements()
