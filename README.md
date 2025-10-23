# Prescription Manager

A professional medical application for managing prescriptions with a graphical user interface that works on both Mac and Windows. Features a medical cross icon and professional medical interface.

## Features

- **Patient Management**: Store patient information including name and age (read-only after initialization)
- **Comprehensive Drug Database**: Autocomplete with 5,145+ medications from CSV database
- **Smart Drug Selection**: Single-character autocomplete with alphabetical sorting
- **Flexible Drug Management**: Add multiple drugs with name, presentation, posology, and duration/quantity
- **Professional PDF Generation**: Medical-grade PDF prescriptions with proper formatting
- **Print Support**: Print prescriptions directly from the application
- **Cross-Platform**: Works on both macOS and Windows
- **Command Line Support**: Pass patient information as command line arguments
- **Professional Interface**: Medical cross icon, centered window, optimal sizing
- **French Localization**: All dialogs and interface in French
- **Fixed Doctor Information**: Pre-configured with "Dr OUNISSI Yasmina Epse DJARI"

## Installation

### Option 1: Run from Source
1. Install Python 3.7 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure `LISTE_MEDICAMENTS_ORDONNANCE.csv` is in the project root
4. Run the application:
   ```bash
   python main.py --first-name=Jean --last-name=Dupont --age=45
   ```

### Option 2: Build Executable
1. Run the build script:
   ```bash
   python src/build.py
   ```
2. The executable will be created in the `src/dist` folder with medical cross icon
3. Run the executable directly (no Python installation required)

## Usage

### GUI Application
1. Launch the application with patient information
2. Patient information is automatically populated and read-only
3. Add drugs using the autocomplete search (type 1+ characters)
4. Select presentation from dropdown (auto-selected if only one option)
5. Enter posology and duration/quantity with unit selection
6. Use edit (✏️) and delete (❌) buttons to modify drugs
7. Click "Sauvegarder PDF" to save as PDF or "Imprimer" to print
8. Use "Nouvelle Ordonnance" to reset (preserves patient info)

### Command Line Arguments
You can pass patient information as command line arguments:

```bash
# Example usage
./PrescriptionManager --first-name=Jean --last-name=Dupont --age=45
```

Available arguments:
- `--first-name`: Patient's first name
- `--last-name`: Patient's last name  
- `--age`: Patient's age in years

### Drug Database
The application requires `LISTE_MEDICAMENTS_ORDONNANCE.csv` in the same directory as the executable. This file contains 5,145+ medications with:
- Drug names (DENOMINATION COMMUNE INTERNATIONALE)
- Brand names (NOM DE MARQUE)
- Forms (FORME)
- Dosages (DOSAGE)

## File Structure

```
ordonnance/
├── gui.py                 # Main GUI application
├── models.py             # Data models (Patient, Drug, Prescription)
├── pdf_generator.py      # PDF generation functionality
├── drug_database.py      # Drug database with autocomplete
├── autocomplete_widget.py # Autocomplete widget for drug selection
├── build.py              # Build script for creating executables
├── test_app.py           # Test suite
├── test_drug_db.py       # Drug database tests
├── setup.py              # Setup script
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Dependencies

- `tkinter`: GUI framework (included with Python)
- `reportlab`: PDF generation
- `Pillow`: Image processing
- `pyinstaller`: Creating standalone executables

## Building Executables

The build script creates standalone executables that don't require Python to be installed:

```bash
python build.py
```

This will create:
- `PrescriptionManager` (macOS) or `PrescriptionManager.exe` (Windows)
- `run_prescription.sh` (macOS) or `run_prescription.bat` (Windows)
- `README.md` with usage instructions

## Features in Detail

### Professional Interface
- **Medical Cross Icon**: Professional medical application icon
- **Optimal Window Size**: 1200x800 default, 1100x700 minimum
- **Centered Window**: Automatically centered on screen
- **French Localization**: All dialogs and interface in French
- **Professional Title**: "Gestion d'Ordonnances Médicales - Dr OUNISSI"

### Patient Information
- First name and last name (read-only after initialization)
- Age (passed via command line)
- Patient information preserved during prescription reset

### Drug Information
- **Comprehensive Database**: 5,145+ medications from CSV file
- **Smart Autocomplete**: Single-character search with alphabetical sorting
- **Presentation Selection**: Dropdown with auto-selection for single options
- **Flexible Duration/Quantity**: Number input + unit dropdown (jours, comprimés, gélules, flacons, boîtes, tubes, ampoules, sachets, ml, g)
- **Edit/Delete Functions**: ✏️ edit and ❌ delete buttons for each drug
- **French Confirmations**: All dialogs use French "Oui/Non" buttons

### PDF Output
- **Professional Medical Format**: Doctor info (top left), date (top right)
- **Patient Information**: Name and age only
- **Drug Table**: Name, presentation, posology, duration/quantity with text wrapping
- **Doctor Signature**: Right-aligned at bottom
- **Automatic Filename**: "YYYY-MM-DD-Ordonnance-LastName-FirstName-Age.pdf"

## Troubleshooting

### Common Issues

1. **CSV File Not Found**: The application requires `LISTE_MEDICAMENTS_ORDONNANCE.csv` in the same directory as the executable. The application will fail to start without this file.

2. **ImportError**: Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

3. **PDF Generation Error**: Ensure you have write permissions in the target directory

4. **Icon Not Displayed**: The medical cross icon should appear in the title bar. If not, ensure the icon files (icon.ico, icon.png) are in the dist directory.

### Platform-Specific Notes

- **macOS**: Uses `open` command to open PDFs, medical cross icon in title bar
- **Windows**: Uses `start` command to open PDFs, medical cross icon in title bar
- **Linux**: Uses `xdg-open` command to open PDFs

### Professional Features

- **Medical Cross Icon**: Blue medical cross icon replaces Python icon
- **Window Sizing**: Optimal 1200x800 size with 1100x700 minimum
- **French Interface**: All dialogs and confirmations in French
- **Professional Branding**: "Dr OUNISSI Yasmina Epse DJARI" throughout

## File Structure

```
ordonnance/
├── main.py               # Main entry point
├── src/                  # Source code directory
│   ├── gui.py           # Main GUI application
│   ├── models.py        # Data models (Patient, Drug, Prescription)
│   ├── pdf_generator.py # PDF generation functionality
│   ├── drug_database.py # Drug database and search
│   ├── autocomplete_widget.py # Custom autocomplete widget
│   ├── build.py         # Build script for creating executables
│   └── setup.py         # Installation script
├── test/                 # Test directory
│   ├── run_tests.py     # Test runner
│   ├── test_app.py      # Main test suite
│   └── test_*.py        # Individual test files
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Development

To contribute or modify the application:

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Make your changes
4. Test the application: `python main.py --first-name=Test --last-name=Patient --age=34`
5. Run tests: `python test/run_tests.py`
6. Build executable: `python src/build.py`

## License

This project is open source. Please check with your organization's policies regarding medical software development and data handling.
