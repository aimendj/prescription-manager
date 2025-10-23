import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os
import sys
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator
from autocomplete_widget import DrugSelectionWidget

def ask_yes_no_french(parent, title, message):
    """Custom dialog with French Yes/No buttons"""
    dialog = tk.Toplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.resizable(False, False)
    dialog.transient(parent)
    dialog.grab_set()
    
    # Center the dialog
    dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
    
    # Message label
    label = tk.Label(dialog, text=message, wraplength=350, justify="center")
    label.pack(pady=20)
    
    # Buttons frame
    button_frame = tk.Frame(dialog)
    button_frame.pack(pady=10)
    
    result = [False]  # Use list to allow modification in nested function
    
    def on_yes():
        result[0] = True
        dialog.destroy()
    
    def on_no():
        result[0] = False
        dialog.destroy()
    
    # French buttons
    tk.Button(button_frame, text="Oui", command=on_yes, width=10).pack(side=tk.LEFT, padx=10)
    tk.Button(button_frame, text="Non", command=on_no, width=10).pack(side=tk.LEFT, padx=10)
    
    # Wait for dialog to close
    dialog.wait_window()
    return result[0]

class PrescriptionGUI:
    """Main GUI application for prescription management"""
    
    def __init__(self, patient_info=None):
        self.root = tk.Tk()
        self.root.title("Gestion d'Ordonnances Médicales - Dr OUNISSI")
        self.root.geometry("1200x800")
        self.root.minsize(1100, 700)  # Increased horizontal minimum for better content display
        self.root.configure(bg='#f0f0f0')
        
        # Set professional window properties
        try:
            # Set window class name for professional appearance
            self.root.tk.call('wm', 'class', self.root._w, 'OrdonnanceApp')
            
            # Try to load external icon first
            icon_loaded = False
            try:
                # Try to load from current directory
                if os.path.exists('icon.png'):
                    self.root.iconphoto(True, tk.PhotoImage(file='icon.png'))
                    icon_loaded = True
                elif os.path.exists('../icon.png'):
                    self.root.iconphoto(True, tk.PhotoImage(file='../icon.png'))
                    icon_loaded = True
            except:
                pass
            
            # If external icon failed, create a programmatic one
            if not icon_loaded:
                try:
                    from tkinter import PhotoImage
                    # Create a simple 32x32 medical cross icon
                    medical_icon = PhotoImage(width=32, height=32)
                    # Fill with a simple medical cross pattern
                    for x in range(32):
                        for y in range(32):
                            if (x >= 12 and x <= 19) or (y >= 12 and y <= 19):
                                medical_icon.put('#ffffff', (x, y))  # White cross
                            else:
                                medical_icon.put('#0066cc', (x, y))  # Blue background
                    
                    # Set the medical icon
                    self.root.iconphoto(True, medical_icon)
                except:
                    # If all icon operations fail, try to clear the Python icon
                    try:
                        self.root.iconbitmap('')
                    except:
                        pass
        except:
            pass  # Continue if all icon operations fail
        
        # Set window properties for professional appearance
        self.root.resizable(True, True)
        self.root.minsize(1100, 700)
        
        # Set window to appear in center of screen
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        # Initialize prescription
        self.prescription = None
        self.pdf_generator = PrescriptionPDFGenerator()
        
        # Setup GUI
        self.setup_gui()
        
        # If patient info provided, populate patient fields
        if patient_info:
            self.populate_patient_info(patient_info)
        
        # Bind mousewheel to all widgets after they're created
        self._bind_mousewheel_to_all_widgets()
    
    def setup_gui(self):
        """Setup the main GUI layout with scrollable content"""
        # Create main container with scrollbars
        self.canvas = tk.Canvas(self.root)
        self.v_scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.h_scrollbar = ttk.Scrollbar(self.root, orient="horizontal", command=self.canvas.xview)
        self.scrollable_frame = ttk.Frame(self.canvas)
        
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.v_scrollbar.set, xscrollcommand=self.h_scrollbar.set)
        
        # Simple layout: canvas with scrollbars, arrows integrated into scrollbars
        # Main content area
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        # Configure grid weights
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # Bind mousewheel to canvas and scrollable frame
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Shift-MouseWheel>", self._on_horizontal_mousewheel)
        self.scrollable_frame.bind("<MouseWheel>", self._on_mousewheel)
        self.scrollable_frame.bind("<Shift-MouseWheel>", self._on_horizontal_mousewheel)
        
        # Make canvas focusable and set focus
        self.canvas.bind("<Button-1>", lambda e: self.canvas.focus_set())
        self.canvas.focus_set()
        
        # Main frame with padding
        main_frame = ttk.Frame(self.scrollable_frame, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.scrollable_frame.columnconfigure(0, weight=1)
        self.scrollable_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Header with title and reset button
        self.setup_header(main_frame, 0)
        
        # Patient Information Section
        self.setup_patient_section(main_frame, 1)
        
        # Doctor Information Section
        self.setup_doctor_section(main_frame, 2)
        
        # Drugs Section
        self.setup_drugs_section(main_frame, 3)
        
        # Action Buttons
        self.setup_action_buttons(main_frame, 4)
    
    def setup_header(self, parent, row):
        """Setup header with title and reset button on separate lines"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        header_frame.columnconfigure(0, weight=1)
        
        # Title - centered and bigger
        title_label = ttk.Label(header_frame, text="Gestion d'Ordonnances", font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Reset button on a new line below title
        reset_button = ttk.Button(header_frame, text="Nouvelle Ordonnance", command=self.new_prescription)
        reset_button.grid(row=1, column=0, sticky=tk.W)
    
    def setup_patient_section(self, parent, row):
        """Setup patient information section"""
        # Patient frame
        patient_frame = ttk.LabelFrame(parent, text="Informations Patiente", padding="10")
        patient_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        patient_frame.columnconfigure(1, weight=1)
        patient_frame.columnconfigure(3, weight=1)
        
        # Patient fields (read-only) - Inverted name order
        ttk.Label(patient_frame, text="Nom:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.patient_last_name = tk.StringVar()
        patient_last_entry = ttk.Entry(patient_frame, textvariable=self.patient_last_name, width=20, state='readonly')
        patient_last_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 20))
        
        ttk.Label(patient_frame, text="Prénom:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.patient_first_name = tk.StringVar()
        patient_first_entry = ttk.Entry(patient_frame, textvariable=self.patient_first_name, width=20, state='readonly')
        patient_first_entry.grid(row=0, column=3, sticky=(tk.W, tk.E))
        
        ttk.Label(patient_frame, text="Âge:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.patient_age = tk.StringVar()
        patient_age_entry = ttk.Entry(patient_frame, textvariable=self.patient_age, width=20, state='readonly')
        patient_age_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 20), pady=(10, 0))
    
    def setup_doctor_section(self, parent, row):
        """Setup doctor information section - name only"""
        doctor_frame = ttk.LabelFrame(parent, text="Informations Médecin", padding="10")
        doctor_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        doctor_frame.columnconfigure(1, weight=1)
        
        # Doctor name only
        ttk.Label(doctor_frame, text="Nom du médecin:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.doctor_name = tk.StringVar(value="Dr OUNISSI Yasmina Epse DJARI")
        doctor_entry = ttk.Entry(doctor_frame, textvariable=self.doctor_name, width=40, state='readonly')
        doctor_entry.grid(row=0, column=1, sticky=(tk.W, tk.E))
    
    def setup_drugs_section(self, parent, row):
        """Setup drugs management section"""
        drugs_frame = ttk.LabelFrame(parent, text="Médicaments", padding="10")
        drugs_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        drugs_frame.columnconfigure(0, weight=1)
        drugs_frame.rowconfigure(1, weight=1)
        
        # Drug selection widget with autocomplete
        self.drug_selection = DrugSelectionWidget(drugs_frame, on_drug_selected=self.add_drug)
        self.drug_selection.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Drugs list
        list_frame = ttk.Frame(drugs_frame)
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview for drugs list
        columns = ('Médicament', 'Présentation', 'Posologie', 'Durée/Qté', 'Actions')
        self.drugs_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.drugs_tree.heading(col, text=col)
            if col == 'Actions':
                self.drugs_tree.column(col, width=80, anchor='center')
            else:
                self.drugs_tree.column(col, width=150)
        
        # Scrollbar for drugs list
        drugs_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.drugs_tree.yview)
        self.drugs_tree.configure(yscrollcommand=drugs_scrollbar.set)
        
        self.drugs_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        drugs_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bind click on Actions column to edit drug
        self.drugs_tree.bind('<Button-1>', self._on_treeview_click)
        
        # Bind hover events for highlighting
        self.drugs_tree.bind('<Motion>', self._on_treeview_hover)
        self.drugs_tree.bind('<Leave>', self._on_treeview_leave)
        
        # Store hover state
        self.hovered_item = None
        
        # Delete functionality is now handled by the ❌ button in each row
    
    def setup_action_buttons(self, parent, row):
        """Setup action buttons"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=row, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Sauvegarder PDF", 
                  command=self.save_pdf, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Imprimer", 
                  command=self.print_prescription).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Quitter", 
                  command=self.root.quit).pack(side=tk.LEFT)
    
    def populate_patient_info(self, patient_info):
        """Populate patient information from command line arguments"""
        if 'first_name' in patient_info:
            self.patient_first_name.set(patient_info['first_name'])
        if 'last_name' in patient_info:
            self.patient_last_name.set(patient_info['last_name'])
        if 'age' in patient_info:
            # Use age directly from command line
            age = patient_info['age']
            self.patient_age.set(f"{age} ans")
    
    
    def add_drug(self, drug: Drug):
        """Add a drug to the prescription"""
        # Add to treeview with edit and delete symbols
        drug_data = (
            drug.name,
            drug.presentation,
            drug.posology,
            drug.duration,
            "✏️    ❌"  # Edit and red cross delete symbols with spacing
        )
        item_id = self.drugs_tree.insert('', 'end', values=drug_data)
        
        # Clear drug selection fields
        self.drug_selection._clear_fields()
    
    def _on_treeview_click(self, event):
        """Handle click on treeview - detect which symbol was clicked"""
        # Get the item and column clicked
        item = self.drugs_tree.identify_row(event.y)
        column = self.drugs_tree.identify_column(event.x)
        
        if not item or not column:
            return
        
        # Check if clicking on Actions column (column 5, index 4)
        if column == '#5':  # Actions column
            # Get the bounding box of the Actions column cell
            bbox = self.drugs_tree.bbox(item, column)
            if bbox:
                x, y, width, height = bbox
                cell_center_x = x + width // 2
                
                # Determine which symbol was clicked based on x position
                if event.x < cell_center_x:
                    # Clicked on edit symbol (left side)
                    self._handle_edit_click(item)
                else:
                    # Clicked on delete symbol (right side)
                    self._handle_delete_click(item)
    
    def _handle_edit_click(self, item):
        """Handle click on edit symbol"""
        # Get current values
        values = self.drugs_tree.item(item)['values']
        if len(values) < 4:
            messagebox.showerror("Erreur", "Données de médicament incomplètes.")
            return
            
        current_name = values[0]
        current_presentation = values[1]
        current_posology = values[2]
        current_duration = values[3]
        
        # Create edit dialog
        self._show_edit_dialog(item, current_name, current_presentation, 
                              current_posology, current_duration)
    
    def _handle_delete_click(self, item):
        """Handle click on delete symbol"""
        # Confirm deletion
        from tkinter import messagebox
        result = ask_yes_no_french(self.root, "Confirmer la suppression", 
                                   "Êtes-vous sûr de vouloir supprimer ce médicament ?")
        if result:
            self.drugs_tree.delete(item)
    
    def _on_treeview_hover(self, event):
        """Handle mouse hover over treeview"""
        # Get the item and column hovered
        item = self.drugs_tree.identify_row(event.y)
        column = self.drugs_tree.identify_column(event.x)
        
        # Clear previous hover
        if self.hovered_item:
            self._clear_hover()
        
        # Check if hovering over Actions column (column 5, index 4)
        if item and column == '#5':  # Actions column
            # Get the bounding box of the Actions column cell
            bbox = self.drugs_tree.bbox(item, column)
            if bbox:
                x, y, width, height = bbox
                # Check if mouse is over the symbol area (center of cell)
                cell_center_x = x + width // 2
                cell_center_y = y + height // 2
                
                # Check if mouse is within symbol area (smaller area around center)
                symbol_area = 20  # 20px area around symbol
                if (abs(event.x - cell_center_x) < symbol_area and 
                    abs(event.y - cell_center_y) < symbol_area):
                    self.hovered_item = item
                    # Change cursor to hand pointer
                    self.drugs_tree.configure(cursor='hand2')
                    # Highlight the Actions column cell
                    self._highlight_actions_cell(item)
                    return
        
        # Reset cursor if not over symbol
        self.drugs_tree.configure(cursor='')
    
    def _on_treeview_leave(self, event):
        """Handle mouse leaving treeview"""
        self._clear_hover()
    
    def _highlight_actions_cell(self, item):
        """Highlight the Actions column cell - no symbol change, just cursor"""
        # No symbol change, just visual feedback through cursor
        pass
    
    def _clear_hover(self):
        """Clear hover highlighting"""
        if self.hovered_item:
            self.hovered_item = None
        # Reset cursor
        self.drugs_tree.configure(cursor='')
    
    def _show_edit_dialog(self, item_id, name, presentation, posology, duration):
        """Show edit dialog for drug"""
        # Create edit window
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Modifier Médicament")
        edit_window.geometry("400x300")
        edit_window.transient(self.root)
        edit_window.grab_set()
        
        # Center the window
        edit_window.geometry("+%d+%d" % (self.root.winfo_rootx() + 50, self.root.winfo_rooty() + 50))
        
        # Create form
        frame = ttk.Frame(edit_window, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Drug name (read-only)
        ttk.Label(frame, text="Médicament:").grid(row=0, column=0, sticky=tk.W, pady=5)
        name_var = tk.StringVar(value=name)
        ttk.Entry(frame, textvariable=name_var, state='readonly', width=30).grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Presentation
        ttk.Label(frame, text="Présentation:").grid(row=1, column=0, sticky=tk.W, pady=5)
        presentation_var = tk.StringVar(value=presentation)
        presentation_entry = ttk.Entry(frame, textvariable=presentation_var, width=30)
        presentation_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Posology
        ttk.Label(frame, text="Posologie:").grid(row=2, column=0, sticky=tk.W, pady=5)
        posology_var = tk.StringVar(value=posology)
        posology_entry = ttk.Entry(frame, textvariable=posology_var, width=30)
        posology_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Duration/Quantity with dropdown
        ttk.Label(frame, text="Durée/Qté:").grid(row=3, column=0, sticky=tk.W, pady=5)
        
        # Parse existing duration to separate number and unit
        duration_parts = duration.split()
        duration_number = duration_parts[0] if duration_parts else ""
        duration_unit = " ".join(duration_parts[1:]) if len(duration_parts) > 1 else ""
        
        # Create frame for duration input and unit dropdown
        duration_frame = ttk.Frame(frame)
        duration_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Duration entry - only numbers allowed
        duration_var = tk.StringVar(value=duration_number)
        duration_entry = ttk.Entry(duration_frame, textvariable=duration_var, width=8)
        duration_entry.pack(side=tk.LEFT, padx=(0, 5))
        
        # Unit dropdown
        unit_var = tk.StringVar(value=duration_unit)
        unit_combo = ttk.Combobox(
            duration_frame, 
            textvariable=unit_var, 
            state='readonly', 
            width=12,
            values=['jours', 'comprimés', 'gélules', 'flacons', 'boîtes', 'tubes', 'ampoules', 'sachets', 'ml', 'g']
        )
        unit_combo.pack(side=tk.LEFT)
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        def save_changes():
            # Check if there were any modifications
            original_presentation = presentation
            original_posology = posology
            original_duration = duration
            
            new_presentation = presentation_var.get()
            new_posology = posology_var.get()
            new_duration_number = duration_var.get()
            new_duration_unit = unit_var.get()
            
            # Combine duration and unit
            new_duration = f"{new_duration_number} {new_duration_unit}" if new_duration_number and new_duration_unit else ""
            
            # Check if any changes were made
            has_changes = (new_presentation != original_presentation or 
                          new_posology != original_posology or 
                          new_duration != original_duration)
            
            # Only show confirmation if there were modifications
            if has_changes:
                from tkinter import messagebox
                result = ask_yes_no_french(self.root, "Confirmer la modification", 
                                           "Êtes-vous sûr de vouloir sauvegarder ces modifications ?")
                if not result:
                    return  # User cancelled
            
            # Update the treeview item
            new_values = (
                name,
                new_presentation,
                new_posology,
                new_duration,
                "✏️    ❌"  # Edit and red cross delete symbols with spacing
            )
            self.drugs_tree.item(item_id, values=new_values)
            edit_window.destroy()
        
        def cancel_edit():
            edit_window.destroy()
        
        ttk.Button(button_frame, text="Sauvegarder", command=save_changes).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Annuler", command=cancel_edit).pack(side=tk.LEFT, padx=5)
        
        # Focus on presentation entry
        presentation_entry.focus()
    
    def create_prescription(self):
        """Create prescription object from GUI data"""
        # Validate patient information
        if not all([self.patient_first_name.get(), self.patient_last_name.get()]):
            messagebox.showerror("Erreur", "Veuillez remplir au moins le prénom et le nom de la patiente.")
            return None
        
        # Create patient
        patient = Patient(
            first_name=self.patient_first_name.get(),
            last_name=self.patient_last_name.get(),
            date_of_birth="",  # Not used anymore
            address="",  # Not used anymore
            phone="",  # Not used anymore
            insurance_number=None  # Not used anymore
        )
        
        # Create drugs list
        drugs = []
        for item in self.drugs_tree.get_children():
            values = self.drugs_tree.item(item)['values']
            if len(values) >= 4:
                drug = Drug(
                    name=values[0],
                    presentation=values[1],
                    posology=values[2],
                    duration=values[3]
                )
                drugs.append(drug)
        
        # Create prescription
        prescription = Prescription(
            patient=patient,
            drugs=drugs,
            prescription_date=datetime.now(),
            doctor_name=self.doctor_name.get()
        )
        
        return prescription
    
    def save_pdf(self):
        """Save prescription as PDF"""
        prescription = self.create_prescription()
        if prescription is None:
            return
        
        if not prescription.drugs:
            messagebox.showwarning("Attention", "Veuillez ajouter au moins un médicament.")
            return
        
        # Generate default filename with date first
        from datetime import datetime
        today = datetime.now().strftime("%Y-%m-%d")
        patient_name = f"{prescription.patient.last_name}-{prescription.patient.first_name}"
        # Extract age from the age field (remove "ans" suffix)
        age_str = self.patient_age.get().replace(" ans", "")
        default_filename = f"{today}-Ordonnance-{patient_name}-{age_str}.pdf"
        
        # Ask for save location with standard dialog (saves to Downloads by default)
        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
            title="Sauvegarder l'ordonnance",
            initialfile=default_filename
        )
        
        if filename:
            try:
                # Get the age from the GUI
                patient_age = self.patient_age.get()
                self.pdf_generator.generate_prescription_pdf(prescription, filename, patient_age)
                messagebox.showinfo("Succès", f"Ordonnance sauvegardée: {filename}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de la sauvegarde: {str(e)}")
    
    def print_prescription(self):
        """Print prescription directly to printer"""
        prescription = self.create_prescription()
        if prescription is None:
            return
        
        if not prescription.drugs:
            messagebox.showwarning("Attention", "Veuillez ajouter au moins un médicament.")
            return
        
        try:
            # Create temporary PDF
            temp_filename = "temp_prescription.pdf"
            # Get the age from the GUI
            patient_age = self.patient_age.get()
            self.pdf_generator.generate_prescription_pdf(prescription, temp_filename, patient_age)
            
            # Open print dialog directly
            if sys.platform == "darwin":  # macOS
                # Use AppleScript to open print dialog directly
                applescript = f'''
                tell application "Preview"
                    activate
                    open POSIX file "{os.path.abspath(temp_filename)}"
                    delay 1
                    tell application "System Events"
                        keystroke "p" using command down
                    end tell
                end tell
                '''
                os.system(f'osascript -e \'{applescript}\'')
            elif sys.platform == "win32":  # Windows
                # Use Windows shell to open PDF with default viewer
                abs_path = os.path.abspath(temp_filename)
                
                try:
                    # Use Windows API to open and print
                    import subprocess
                    
                    # Method 1: Try to print directly with shell verb
                    try:
                        import win32api
                        import win32print
                        win32api.ShellExecute(0, "print", abs_path, None, ".", 0)
                    except ImportError:
                        # If win32api not available, use alternative method
                        # Open PDF with default viewer
                        os.startfile(abs_path)
                        
                        # Wait for PDF to open then simulate Ctrl+P
                        self.root.after(1500, lambda: self._send_ctrl_p_windows())
                        
                except Exception as e:
                    # Ultimate fallback: just open the PDF
                    os.startfile(abs_path)
                    messagebox.showinfo("Impression", 
                                      "PDF ouvert. Utilisez Ctrl+P ou le bouton d'impression pour imprimer.")
            else:  # Linux
                os.system(f"lp {temp_filename}")
            
            messagebox.showinfo("Impression", "Boîte de dialogue d'impression ouverte.")
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'impression: {str(e)}")
        finally:
            # Clean up temporary file after a delay
            self.root.after(5000, lambda: self._cleanup_temp_file(temp_filename))
    
    def _send_ctrl_p_windows(self):
        """Send Ctrl+P command on Windows to trigger print dialog"""
        try:
            if sys.platform == "win32":
                try:
                    # Try using pyautogui if available
                    import pyautogui
                    pyautogui.hotkey('ctrl', 'p')
                except ImportError:
                    # Use PowerShell as fallback
                    import subprocess
                    ps_script = '''
                    $wshell = New-Object -ComObject wscript.shell;
                    Start-Sleep -Milliseconds 500;
                    $wshell.SendKeys('^p')
                    '''
                    subprocess.Popen(['powershell', '-WindowStyle', 'Hidden', '-Command', ps_script],
                                   creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0)
        except:
            pass  # If automation fails, user can still print manually
    
    def _cleanup_temp_file(self, filename):
        """Clean up temporary file"""
        try:
            if os.path.exists(filename):
                os.remove(filename)
        except:
            pass  # Ignore cleanup errors
    
    def new_prescription(self):
        """Create a new prescription"""
        # Ask for confirmation before resetting
        if not ask_yes_no_french(self.root, "Nouvelle Ordonnance", 
                                "Êtes-vous sûr de vouloir créer une nouvelle ordonnance ?\nLes médicaments actuels seront supprimés."):
            return  # User cancelled
        
        # Keep patient information - do not clear patient fields
        # Only clear prescription (drugs) information
        
        # Clear drugs list
        for item in self.drugs_tree.get_children():
            self.drugs_tree.delete(item)
        
        # Clear drug selection widget
        self.drug_selection._clear_fields()
        
        messagebox.showinfo("Nouvelle Ordonnance", "Ordonnance réinitialisée. Informations patiente conservées.")
    
    def _on_mousewheel(self, event):
        """Handle vertical mousewheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def _on_horizontal_mousewheel(self, event):
        """Handle horizontal mousewheel scrolling (Shift+MouseWheel)"""
        self.canvas.xview_scroll(int(-1*(event.delta/120)), "units")
    
    def _bind_mousewheel_to_all_widgets(self):
        """Bind mousewheel to all widgets in the application"""
        def bind_to_widget(widget):
            try:
                widget.bind("<MouseWheel>", self._on_mousewheel)
                widget.bind("<Shift-MouseWheel>", self._on_horizontal_mousewheel)
                for child in widget.winfo_children():
                    bind_to_widget(child)
            except:
                pass  # Skip widgets that can't be bound
        
        # Bind to root and all its children
        bind_to_widget(self.root)
    
    
    
    def run(self):
        """Run the GUI application"""
        self.root.mainloop()

def main():
    """Main function to run the application"""
    # Parse command line arguments for patient info
    patient_info = {}
    if len(sys.argv) > 1:
        # Simple argument parsing - can be enhanced
        for i, arg in enumerate(sys.argv[1:], 1):
            if arg.startswith('--first-name='):
                patient_info['first_name'] = arg.split('=', 1)[1]
            elif arg.startswith('--last-name='):
                patient_info['last_name'] = arg.split('=', 1)[1]
            elif arg.startswith('--age='):
                patient_info['age'] = arg.split('=', 1)[1]
            elif arg.startswith('--phone='):
                patient_info['phone'] = arg.split('=', 1)[1]
            elif arg.startswith('--address='):
                patient_info['address'] = arg.split('=', 1)[1]
            elif arg.startswith('--insurance='):
                patient_info['insurance_number'] = arg.split('=', 1)[1]
    
    # Create and run GUI
    app = PrescriptionGUI(patient_info)
    app.run()

if __name__ == "__main__":
    main()
