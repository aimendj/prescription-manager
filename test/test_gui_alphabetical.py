#!/usr/bin/env python3
"""
Test script to verify GUI alphabetical ordering and unlimited results
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import tkinter as tk
from autocomplete_widget import AutocompleteEntry

def test_gui_alphabetical():
    """Test GUI alphabetical ordering and unlimited results"""
    print("Testing GUI alphabetical ordering...")
    
    # Create a test window
    root = tk.Tk()
    root.title("Alphabetical Autocomplete Test")
    root.geometry("600x500")
    
    # Create autocomplete entry
    autocomplete = AutocompleteEntry(root, width=40)
    autocomplete.pack(pady=20)
    
    # Add test instructions
    instructions = tk.Label(
        root, 
        text="Test the alphabetical autocomplete:\n"
             "1. Type 'P' - should show PACLITAXEL, PALBOCICLIB, PALIVIZUMAB, etc. (alphabetical)\n"
             "2. Type 'Pa' - should show PACLITAXEL, PALBOCICLIB, PARACETAMOL, etc. (alphabetical)\n"
             "3. Type 'Par' - should show PARACETAMOL variants (alphabetical)\n"
             "4. Notice: No limit on results, dropdown fills with all matches",
        font=('Arial', 10),
        justify="left"
    )
    instructions.pack(pady=10)
    
    # Add test results label
    results_label = tk.Label(root, text="Test Results:", font=('Arial', 12, 'bold'))
    results_label.pack(pady=10)
    
    results_text = tk.Text(root, height=15, width=70, wrap=tk.WORD)
    results_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
    
    def log_result(message):
        results_text.insert(tk.END, f"✓ {message}\n")
        results_text.see(tk.END)
        root.update()
    
    # Test the autocomplete functionality
    def test_autocomplete():
        log_result("Testing alphabetical autocomplete...")
        
        # Simulate typing 'P'
        autocomplete.var.set("P")
        autocomplete._on_change()
        
        if autocomplete.suggestions:
            log_result(f"Found {len(autocomplete.suggestions)} suggestions for 'P'")
            log_result("First 10 results:")
            for i, drug in enumerate(autocomplete.suggestions[:10], 1):
                log_result(f"  {i}. {drug.name}")
            
            if len(autocomplete.suggestions) > 10:
                log_result(f"  ... and {len(autocomplete.suggestions) - 10} more results")
            
            # Check alphabetical order
            is_alphabetical = all(autocomplete.suggestions[i].name.lower() <= autocomplete.suggestions[i+1].name.lower() 
                                 for i in range(len(autocomplete.suggestions)-1))
            log_result(f"Results are in alphabetical order: {is_alphabetical}")
            
            # Check dropdown height
            if hasattr(autocomplete, 'listbox') and autocomplete.listbox:
                log_result("Dropdown created successfully")
                log_result(f"Dropdown height: {autocomplete.listbox['height']}")
                log_result("Dropdown should show up to 15 items or all results")
        else:
            log_result("No suggestions found (unexpected)")
        
        log_result("Test completed - check the GUI for visual improvements!")
    
    # Add test button
    test_button = tk.Button(root, text="Run Test", command=test_autocomplete)
    test_button.pack(pady=10)
    
    # Add close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    print("✓ Alphabetical autocomplete test window created")
    print("✓ Test the autocomplete with 'P', 'Pa', 'Par'")
    print("✓ Notice the improvements:")
    print("  - Results are in alphabetical order")
    print("  - No limit on number of results")
    print("  - Dropdown shows all matching drugs")
    print("  - Larger dropdown height (up to 15 items)")
    print("✓ Close the window when done testing")
    
    # Run the GUI
    root.mainloop()

if __name__ == "__main__":
    test_gui_alphabetical()
