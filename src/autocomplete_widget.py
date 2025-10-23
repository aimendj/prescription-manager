"""
Autocomplete widget for drug selection with dropdown suggestions.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Callable, Optional
import threading
import time

# Import drug database with error handling
try:
    from runtime_drug_database import drug_db, DrugInfo
except FileNotFoundError as e:
    # Show error dialog if CSV file is missing
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showerror(
        "Fichier CSV Manquant",
        f"ERREUR: {str(e)}\n\n"
        "Le fichier LISTE_MEDICAMENTS_ORDONNANCE.csv est requis pour le fonctionnement de l'application.\n"
        "Veuillez vous assurer que ce fichier se trouve dans le même dossier que l'exécutable."
    )
    root.destroy()
    raise

class AutocompleteEntry:
    """Autocomplete entry widget with dropdown suggestions"""
    
    def __init__(self, parent, callback: Optional[Callable] = None, **kwargs):
        self.parent = parent
        self.callback = callback
        self.var = tk.StringVar()
        self.var.trace('w', self._on_change)
        
        # Create entry widget
        self.entry = ttk.Entry(parent, textvariable=self.var, **kwargs)
        self.entry.bind('<KeyPress>', self._on_key_press)
        self.entry.bind('<FocusOut>', self._on_focus_out)
        self.entry.bind('<Tab>', self._on_tab)
        
        # Dropdown listbox
        self.listbox = None
        self.listbox_frame = None
        self.suggestions = []
        self.selected_index = -1
        
        # Tooltip for long drug names
        self.tooltip = None
        self.tooltip_window = None
        
        # Flag to prevent re-showing suggestions after selection
        self._just_selected = False
        
    def _on_change(self, *args):
        """Handle text change in entry"""
        query = self.var.get()
        
        # Don't show suggestions if we just selected one (suggestions list is empty)
        if not hasattr(self, '_just_selected') or not self._just_selected:
            if len(query) >= 1:
                self.suggestions = drug_db.search_drugs(query)  # No limit - fill the dropdown
                if self.suggestions:
                    self._show_suggestions()
                else:
                    self._hide_suggestions()
            else:
                self._hide_suggestions()
        
        # Reset selected index when user types
        self.selected_index = -1
    
    def _on_key_press(self, event):
        """Handle key press events"""
        # Only handle specific keys when dropdown is visible
        if self.listbox and self.listbox.winfo_viewable():
            if event.keysym == 'Down':
                self._select_next()
                return 'break'
            elif event.keysym == 'Up':
                self._select_previous()
                return 'break'
            elif event.keysym == 'Escape':
                self._hide_suggestions()
                return 'break'
            elif event.keysym == 'Return':
                if self.selected_index >= 0:
                    self._select_suggestion(self.selected_index)
                    return 'break'
        # For all other keys, allow normal behavior
        return None
    
    def _on_focus_out(self, event):
        """Handle focus out event"""
        # Delay hiding to allow clicking on suggestions
        self.entry.after(150, self._hide_suggestions)
    
    def _on_tab(self, event):
        """Handle Tab key - trigger update and move focus"""
        # Hide suggestions first
        self._hide_suggestions()
        # Allow normal tab behavior
        return None
    
    def _show_suggestions(self):
        """Show dropdown with suggestions"""
        if not self.suggestions:
            self._hide_suggestions()
            return
        
        # Create listbox if it doesn't exist
        if self.listbox is None:
            self._create_listbox()
        
        # Clear and populate listbox with drug names and presentations
        self.listbox.delete(0, tk.END)
        for i, drug in enumerate(self.suggestions):
            # Format: "Drug Name - Presentation" with truncation for very long names
            if drug.presentations and len(drug.presentations) > 0:
                # Use the first presentation as the main one
                main_presentation = drug.presentations[0]
                display_text = f"{drug.name} - {main_presentation}"
            else:
                display_text = drug.name
            
            if len(display_text) > 80:  # Truncate very long names
                display_text = display_text[:77] + "..."
            self.listbox.insert(tk.END, display_text)
        
        # Position listbox below entry
        self._position_listbox()
        self.selected_index = -1
    
    def _create_listbox(self):
        """Create the dropdown listbox"""
        # Create frame for listbox
        self.listbox_frame = tk.Toplevel(self.parent)
        self.listbox_frame.withdraw()  # Hide initially
        self.listbox_frame.overrideredirect(True)  # Remove window decorations
        self.listbox_frame.configure(bg='white', relief=tk.SUNKEN, borderwidth=1)
        
        # Create listbox
        self.listbox = tk.Listbox(
            self.listbox_frame,
            height=min(len(self.suggestions), 15),  # Increased from 8 to 15
            font=('Arial', 12),
            relief=tk.FLAT,
            borderwidth=0,
            selectbackground='#0078d4',
            selectforeground='white',
            bg='white',
            fg='black',
            highlightthickness=0
        )
        self.listbox.pack(fill=tk.BOTH, expand=True)
        
        # Bind events
        self.listbox.bind('<Button-1>', self._on_listbox_click)
        self.listbox.bind('<Motion>', self._on_listbox_motion)
        self.listbox.bind('<Leave>', self._on_listbox_leave)
    
    def _position_listbox(self):
        """Position the listbox below the entry"""
        if self.listbox_frame is None:
            return
        
        # Get entry position
        entry_x = self.entry.winfo_rootx()
        entry_y = self.entry.winfo_rooty()
        entry_width = self.entry.winfo_width()
        entry_height = self.entry.winfo_height()
        
        # Calculate optimal width for drug names
        max_name_length = 0
        for drug in self.suggestions:
            name_length = len(drug.name)
            max_name_length = max(max_name_length, name_length)
        
        # Calculate width based on longest drug name (with some padding)
        char_width = 8  # Approximate character width in pixels
        optimal_width = max(entry_width, min(max_name_length * char_width + 20, 600))  # Max 600px width
        
        # Position listbox with better sizing
        item_height = 25  # Increased item height
        max_height = min(len(self.suggestions) * item_height + 2, 400)  # Increased max height from 200 to 400
        self.listbox_frame.geometry(f"{optimal_width}x{max_height}")
        self.listbox_frame.geometry(f"+{entry_x}+{entry_y + entry_height}")
        self.listbox_frame.deiconify()  # Show the window
    
    def _hide_suggestions(self):
        """Hide the dropdown suggestions"""
        if self.listbox_frame:
            self.listbox_frame.withdraw()
            # Also clear the listbox content to ensure it's empty
            if self.listbox:
                self.listbox.delete(0, tk.END)
        self.selected_index = -1
    
    def _select_next(self):
        """Select next suggestion"""
        if self.suggestions and self.selected_index < len(self.suggestions) - 1:
            self.selected_index += 1
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(self.selected_index)
            self.listbox.see(self.selected_index)
    
    def _select_previous(self):
        """Select previous suggestion"""
        if self.suggestions and self.selected_index > 0:
            self.selected_index -= 1
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(self.selected_index)
            self.listbox.see(self.selected_index)
    
    def _on_listbox_click(self, event):
        """Handle listbox click"""
        index = self.listbox.nearest(event.y)
        self._select_suggestion(index)
    
    def _on_listbox_motion(self, event):
        """Handle mouse motion over listbox"""
        index = self.listbox.nearest(event.y)
        if 0 <= index < len(self.suggestions):
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(index)
            self.selected_index = index
            
            # Show tooltip for long drug names
            drug = self.suggestions[index]
            if len(drug.name) > 50:  # Show tooltip for names longer than 50 characters
                self._show_tooltip(event.x_root, event.y_root, drug.name)
            else:
                self._hide_tooltip()
    
    def _on_listbox_leave(self, event):
        """Handle mouse leaving listbox"""
        self._hide_tooltip()
    
    def _show_tooltip(self, x, y, text):
        """Show tooltip with full drug name"""
        if self.tooltip_window:
            self.tooltip_window.destroy()
        
        self.tooltip_window = tk.Toplevel()
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x+10}+{y+10}")
        
        label = tk.Label(
            self.tooltip_window,
            text=text,
            background="lightyellow",
            relief="solid",
            borderwidth=1,
            font=('Arial', 9),
            wraplength=400,
            justify="left"
        )
        label.pack()
    
    def _hide_tooltip(self):
        """Hide tooltip"""
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None
    
    def _select_suggestion(self, index):
        """Select a suggestion"""
        if 0 <= index < len(self.suggestions):
            drug = self.suggestions[index]
            self.var.set(drug.name)
            # Hide suggestions immediately
            self._hide_suggestions()
            # Clear suggestions list to prevent re-showing
            self.suggestions = []
            # Set flag to prevent re-showing suggestions
            self._just_selected = True
            # Reset flag after a short delay
            self.entry.after(100, lambda: setattr(self, '_just_selected', False))
            
            # Move focus to next widget to trigger natural focus out
            self.entry.tk_focusNext().focus()
    
    def clear(self):
        """Clear the entry field"""
        self.var.set("")
        self._hide_suggestions()
    
    def get(self):
        """Get current value"""
        return self.var.get()
    
    def set(self, value):
        """Set current value"""
        self.var.set(value)
    
    def grid(self, **kwargs):
        """Grid the entry widget"""
        return self.entry.grid(**kwargs)
    
    def pack(self, **kwargs):
        """Pack the entry widget"""
        return self.entry.pack(**kwargs)
    
    def focus(self):
        """Set focus to the entry"""
        return self.entry.focus()
    
    def destroy(self):
        """Destroy the widget"""
        self._hide_tooltip()
        if self.listbox_frame:
            self.listbox_frame.destroy()
        self.entry.destroy()

class DrugSelectionWidget:
    """Widget for drug selection with autocomplete and presentation selection"""
    
    def __init__(self, parent, on_drug_selected: Optional[Callable] = None):
        self.parent = parent
        self.on_drug_selected = on_drug_selected
        self.selected_drug = None
        
        # Create main frame
        self.frame = ttk.Frame(parent)
        
        # Drug name entry with autocomplete
        ttk.Label(self.frame, text="Médicament:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.drug_entry = AutocompleteEntry(
            self.frame, 
            width=40  # Increased width for longer drug names
        )
        self.drug_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        
        # Bind focus out event to trigger update when leaving drug entry
        self.drug_entry.entry.bind('<FocusOut>', self._on_drug_entry_focus_out)
        
        # Presentation selection
        ttk.Label(self.frame, text="Présentation:").grid(row=0, column=3, sticky=tk.W, padx=(0, 5))
        self.presentation_var = tk.StringVar()
        self.presentation_combo = ttk.Combobox(
            self.frame, 
            textvariable=self.presentation_var,
            width=20,
            state='readonly'
        )
        self.presentation_combo.grid(row=0, column=4, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Posology entry
        ttk.Label(self.frame, text="Posologie:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.posology_var = tk.StringVar()
        self.posology_entry = ttk.Entry(self.frame, textvariable=self.posology_var, width=25)
        self.posology_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10), pady=(10, 0))
        
        # Duration/Quantity with dropdown for units
        ttk.Label(self.frame, text="Durée/Qté:").grid(row=1, column=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        
        # Create frame for duration input and unit dropdown
        duration_frame = ttk.Frame(self.frame)
        duration_frame.grid(row=1, column=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Duration entry - only numbers allowed
        self.duration_var = tk.StringVar()
        self.duration_entry = ttk.Entry(duration_frame, textvariable=self.duration_var, width=8)
        self.duration_entry.pack(side=tk.LEFT, padx=(0, 5))
        
        # Unit dropdown
        self.unit_var = tk.StringVar()
        self.unit_combo = ttk.Combobox(
            duration_frame, 
            textvariable=self.unit_var, 
            state='readonly', 
            width=12,
            values=['jours', 'comprimés', 'gélules', 'flacons', 'boîtes', 'tubes', 'ampoules', 'sachets', 'ml', 'g']
        )
        self.unit_combo.pack(side=tk.LEFT)
        
        # Bind validation to duration entry
        self.duration_entry.bind('<KeyPress>', self._validate_duration_input)
        # Remove automatic formatting - let user control duration/unit combination
        
        # Add drug button - centered on new line
        self.add_button = ttk.Button(
            self.frame, 
            text="Ajouter Médicament",
            command=self._add_drug
        )
        self.add_button.grid(row=2, column=0, columnspan=5, pady=(20, 0), sticky='')
    
    # Removed all automatic event handlers to prevent freezing
    
    def _validate_duration_input(self, event):
        """Validate duration input - only allow numbers"""
        # Allow backspace, delete, tab, enter, and arrow keys
        if event.keysym in ['BackSpace', 'Delete', 'Tab', 'Return', 'Left', 'Right', 'Home', 'End']:
            return None
        
        # Allow only digits
        if event.char.isdigit():
            return None
        else:
            return 'break'  # Block non-digit characters
    
    # Removed _format_duration_output method - no automatic formatting
    
    def _on_drug_entry_focus_out(self, event):
        """Handle focus out from drug entry - trigger update"""
        # Only update if there's text in the field
        drug_name = self.drug_entry.get()
        if drug_name:
            # Small delay to allow for autocomplete selection
            self.frame.after(100, self._update_drug_info_immediate)
    
    def _update_drug_info_immediate(self):
        """Update drug information immediately - most reliable method"""
        drug_name = self.drug_entry.get()
        if drug_name:
            # Look up drug information immediately
            drug_info = drug_db.get_drug_info(drug_name)
            
            if drug_info:
                self.selected_drug = drug_info
                
                # Update presentation options
                self.presentation_combo['values'] = drug_info.presentations
                # Set default only if there's exactly one presentation option
                if len(drug_info.presentations) == 1:
                    self.presentation_var.set(drug_info.presentations[0])
                else:
                    # Don't set default - force user to choose
                    self.presentation_var.set("")
                
                # Update posology with common pattern
                self.posology_var.set(drug_info.common_posology)
                
                # Force immediate GUI refresh
                self.frame.update_idletasks()
                self.frame.update()
                
                # Focus on presentation field
                self.presentation_combo.focus()
                
                # Show success message
                print(f"✓ Drug updated: {drug_info.name}")
            else:
                # Drug not found
                tk.messagebox.showwarning("Attention", f"Médicament '{drug_name}' non trouvé dans la base de données.")
    
    # Removed complex refresh methods to prevent freezing
    
    # Removed complex GUI update methods to prevent freezing
    
    def _add_drug(self):
        """Add drug to prescription"""
        # Get drug name from entry
        drug_name = self.drug_entry.get()
        if not drug_name:
            tk.messagebox.showwarning("Attention", "Veuillez saisir un médicament.")
            return
        
        # Look up drug information
        drug_info = drug_db.get_drug_info(drug_name)
        
        if not drug_info:
            tk.messagebox.showwarning("Attention", f"Médicament '{drug_name}' non trouvé dans la base de données.")
            return
        
        if not self.presentation_var.get():
            tk.messagebox.showwarning("Attention", "Veuillez sélectionner une présentation.")
            return
        
        if not self.posology_var.get():
            tk.messagebox.showwarning("Attention", "Veuillez saisir la posologie.")
            return
        
        if not self.duration_var.get():
            tk.messagebox.showwarning("Attention", "Veuillez saisir la durée/quantité.")
            return
        
        if not self.unit_var.get():
            tk.messagebox.showwarning("Attention", "Veuillez sélectionner une unité.")
            return
        
        # Combine duration and unit
        duration_value = self.duration_var.get().strip()
        unit_value = self.unit_var.get()
        combined_duration = f"{duration_value} {unit_value}"
        
        # Create drug object
        from models import Drug
        drug = Drug(
            name=drug_info.name,
            presentation=self.presentation_var.get(),
            posology=self.posology_var.get(),
            duration=combined_duration
        )
        
        # Call callback
        if self.on_drug_selected:
            self.on_drug_selected(drug)
        
        # Clear fields
        self._clear_fields()
    
    def _show_loading_popup(self):
        """Show loading popup"""
        self.loading_popup = tk.Toplevel(self.frame)
        self.loading_popup.title("Chargement...")
        self.loading_popup.geometry("300x100")
        self.loading_popup.resizable(False, False)
        
        # Center the popup
        self.loading_popup.transient(self.frame.winfo_toplevel())
        self.loading_popup.grab_set()
        
        # Add loading message
        loading_label = tk.Label(
            self.loading_popup, 
            text="Veuillez patienter...\nRecherche du médicament en cours",
            font=('Arial', 12),
            fg='blue'
        )
        loading_label.pack(expand=True)
        
        # Add progress bar
        self.progress_bar = ttk.Progressbar(
            self.loading_popup, 
            mode='indeterminate',
            length=200
        )
        self.progress_bar.pack(pady=10)
        self.progress_bar.start()
        
        # Center on screen
        self.loading_popup.update_idletasks()
        x = (self.loading_popup.winfo_screenwidth() // 2) - (300 // 2)
        y = (self.loading_popup.winfo_screenheight() // 2) - (100 // 2)
        self.loading_popup.geometry(f"300x100+{x}+{y}")
    
    def _hide_loading_popup(self):
        """Hide loading popup"""
        if hasattr(self, 'loading_popup') and self.loading_popup:
            self.loading_popup.destroy()
            self.loading_popup = None
    
    def _clear_fields(self):
        """Clear all input fields"""
        self.drug_entry.set("")
        self.presentation_var.set("")
        self.posology_var.set("")
        self.duration_var.set("")
        self.unit_var.set("")
        self.selected_drug = None
        self.presentation_combo['values'] = []
    
    def grid(self, **kwargs):
        """Grid the widget"""
        return self.frame.grid(**kwargs)
    
    def pack(self, **kwargs):
        """Pack the widget"""
        return self.frame.pack(**kwargs)
