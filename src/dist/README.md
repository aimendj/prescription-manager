# Prescription Manager

## Description
A Python application for managing medical prescriptions with a graphical user interface.

## Usage

### Running the Application
- **Windows**: Double-click `PrescriptionManager.exe` or run `run_prescription.bat`
- **macOS**: Double-click `PrescriptionManager` or run `./run_prescription.sh`

### Command Line Arguments
You can pass patient information as command line arguments:

```
./PrescriptionManager --first-name=John --last-name=Doe --age=34
```

### Features
- Create and manage prescriptions
- Add multiple drugs to prescriptions with autocomplete
- Generate PDF files
- Print prescriptions
- Cross-platform support (Windows, macOS)
- Dynamic drug database from CSV file

### Drug Database
The application requires a specific CSV file:
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Required drug database file
- Application will fail to start if this file is not found
- Supports autocomplete with single character search
- Shows top 3 results for each search

### Requirements
- No additional installation required (standalone executable)
- PDF viewer for printing functionality
- LISTE_MEDICAMENTS_ORDONNANCE.csv file in same directory as executable (REQUIRED)

## File Structure
- `PrescriptionManager` / `PrescriptionManager.exe` - Main application
- `run_prescription.sh` / `run_prescription.bat` - Launcher script
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Drug database (REQUIRED)
- `README.md` - This file

## Support
For issues or questions, please contact the development team.

