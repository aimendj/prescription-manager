# 🪟 Instructions de Build Windows

## 📋 Prérequis

Pour créer un build Windows de l'application, vous devez avoir :

1. **Système Windows** (Windows 10/11)
2. **Python 3.9+** installé (voir INSTALLATION_WINDOWS.md si vous n'avez pas Python)
3. **Git** installé (optionnel)

**Note** : Si Python n'est pas installé, consultez le fichier `INSTALLATION_WINDOWS.md` pour des instructions détaillées.

## 🚀 Étapes de Build

### 1. Préparation de l'Environnement

```cmd
# Cloner le projet (si pas déjà fait)
git clone <votre-repo>
cd ordonnance

# Ou télécharger le projet
```

### 2. Installation des Dépendances

```cmd
# Installer les dépendances Python
pip install -r requirements.txt

# Ou installer individuellement
pip install reportlab>=4.0.0
pip install Pillow>=9.0.0
pip install pandas>=1.5.0
pip install openpyxl>=3.0.0
pip install pyinstaller>=5.0.0
pip install chardet
```

### 3. Build avec PyInstaller

```cmd
# Aller dans le répertoire src
cd src

# Créer le build Windows
pyinstaller --onefile --windowed --icon=../icon.ico --name=PrescriptionManager gui.py

# Ou avec plus d'options
pyinstaller --onefile --windowed --icon=../icon.ico --name=PrescriptionManager --add-data="../LISTE_MEDICAMENTS_ORDONNANCE.csv;." gui.py
```

### 4. Copie des Fichiers

```cmd
# Créer un dossier de distribution
mkdir dist_windows
copy dist\PrescriptionManager.exe dist_windows\
copy ..\LISTE_MEDICAMENTS_ORDONNANCE.csv dist_windows\
copy ..\icon.ico dist_windows\
copy ..\icon.png dist_windows\
copy ..\README.md dist_windows\
```

### 5. Script de Lancement

Créer un fichier `run_prescription.bat` :

```batch
@echo off
echo ========================================
echo   Gestion d'Ordonnances Medicales
echo   Dr OUNISSI Yasmina Epse DJARI
echo ========================================
echo.

if not exist "PrescriptionManager.exe" (
    echo ❌ Erreur: PrescriptionManager.exe non trouvé!
    pause
    exit /b 1
)

if not exist "LISTE_MEDICAMENTS_ORDONNANCE.csv" (
    echo ❌ Erreur: LISTE_MEDICAMENTS_ORDONNANCE.csv non trouvé!
    pause
    exit /b 1
)

echo ✅ Fichiers vérifiés
echo 🚀 Lancement de l'application...
echo.

PrescriptionManager.exe %*

if %ERRORLEVEL% neq 0 (
    echo.
    echo ❌ L'application s'est fermée avec une erreur
    pause
)
```

## 📁 Structure Finale

```
dist_windows/
├── PrescriptionManager.exe              # Exécutable principal
├── LISTE_MEDICAMENTS_ORDONNANCE.csv     # Base de données
├── icon.ico                            # Icône Windows
├── icon.png                            # Icône PNG
├── README.md                           # Documentation
└── run_prescription.bat                # Script de lancement
```

## 🎯 Utilisation

### Méthode 1: Double-clic
- Double-cliquer sur `PrescriptionManager.exe`

### Méthode 2: Script
- Double-cliquer sur `run_prescription.bat`

### Méthode 3: Ligne de commande
```cmd
PrescriptionManager.exe --first-name=Marie --last-name=Dupont --age=35
```

## 🔧 Options PyInstaller Avancées

```cmd
# Build avec toutes les options
pyinstaller ^
  --onefile ^
  --windowed ^
  --icon=../icon.ico ^
  --name=PrescriptionManager ^
  --add-data="../LISTE_MEDICAMENTS_ORDONNANCE.csv;." ^
  --add-data="../icon.ico;." ^
  --add-data="../icon.png;." ^
  --hidden-import=tkinter ^
  --hidden-import=tkinter.ttk ^
  --hidden-import=tkinter.messagebox ^
  --hidden-import=tkinter.filedialog ^
  --hidden-import=reportlab ^
  --hidden-import=pandas ^
  --hidden-import=PIL ^
  --hidden-import=openpyxl ^
  gui.py
```

## 📦 Distribution

1. **Zipper le dossier** `dist_windows`
2. **Partager** le fichier ZIP
3. **Instructions** : Extraire et double-cliquer sur `PrescriptionManager.exe`

## 🐛 Dépannage

### Erreur "Module not found"
```cmd
# Ajouter les modules manquants
pyinstaller --hidden-import=module_name gui.py
```

### Erreur "File not found"
- Vérifier que `LISTE_MEDICAMENTS_ORDONNANCE.csv` est dans le même dossier
- Utiliser `--add-data` pour inclure les fichiers

### Application ne s'ouvre pas
- Vérifier les dépendances
- Tester avec `--console` au lieu de `--windowed`

## 📞 Support

Pour toute question, contactez le Dr OUNISSI Yasmina Epse DJARI.

---
© 2024 - Gestion d'Ordonnances Médicales
