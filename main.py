#!/usr/bin/env python3
"""
Main entry point for the prescription management application.
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    # Import and run the main GUI
    from gui import main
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
    sys.exit(1)
except Exception as e:
    # Show error dialog for other errors
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showerror(
        "Erreur de l'Application",
        f"Une erreur s'est produite lors du démarrage de l'application:\n\n{str(e)}"
    )
    root.destroy()
    sys.exit(1)

if __name__ == "__main__":
    main()
