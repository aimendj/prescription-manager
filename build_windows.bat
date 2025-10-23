@echo off
REM Script Batch pour build Windows
REM Gestion d'Ordonnances - Dr OUNISSI

echo.
echo ========================================
echo   Build Windows - Gestion d'Ordonnances
echo   Dr OUNISSI Yasmina Epse DJARI
echo ========================================
echo.

REM Vérifier Python
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ❌ Python non trouvé!
    echo.
    echo 📥 Pour installer Python:
    echo    1. Allez sur https://www.python.org/downloads/
    echo    2. Téléchargez Python 3.9+ ou plus récent
    echo    3. Installez en cochant "Add Python to PATH"
    echo    4. Relancez ce script
    echo.
    echo Ou consultez INSTALLATION_WINDOWS.md pour plus de détails
    pause
    exit /b 1
)
echo ✅ Python trouvé

REM Vérifier PyInstaller
pyinstaller --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ⚠️  PyInstaller non trouvé, installation...
    pip install pyinstaller
)
echo ✅ PyInstaller trouvé

REM Nettoyer les anciens builds
echo 🧹 Nettoyage des anciens builds...
if exist "dist_windows" rmdir /s /q "dist_windows"
if exist "src\build" rmdir /s /q "src\build"
if exist "src\dist" rmdir /s /q "src\dist"
echo ✅ Anciens builds supprimés

REM Installer les dépendances
echo 📦 Installation des dépendances...
pip install -r requirements.txt
echo ✅ Dépendances installées

REM Aller dans le répertoire src
cd src

REM Créer le build Windows
echo 🔨 Construction de l'exécutable Windows...
pyinstaller --onefile --windowed --icon=../icon.ico --name=PrescriptionManager --add-data="../LISTE_MEDICAMENTS_ORDONNANCE.csv;." --add-data="../icon.ico;." --add-data="../icon.png;." --hidden-import=tkinter --hidden-import=tkinter.ttk --hidden-import=tkinter.messagebox --hidden-import=tkinter.filedialog --hidden-import=reportlab --hidden-import=pandas --hidden-import=PIL --hidden-import=openpyxl gui.py

REM Vérifier que l'exécutable a été créé
if not exist "dist\PrescriptionManager.exe" (
    echo ❌ Erreur: Exécutable non créé
    pause
    exit /b 1
)
echo ✅ Exécutable créé

REM Créer le dossier de distribution
mkdir ..\dist_windows

REM Copier les fichiers
echo 📋 Copie des fichiers...
copy "dist\PrescriptionManager.exe" "..\dist_windows\"
copy "..\LISTE_MEDICAMENTS_ORDONNANCE.csv" "..\dist_windows\"
copy "..\icon.ico" "..\dist_windows\"
copy "..\icon.png" "..\dist_windows\"
copy "..\README.md" "..\dist_windows\"

REM Créer le script de lancement
echo @echo off > "..\dist_windows\run_prescription.bat"
echo REM Script de lancement pour Windows >> "..\dist_windows\run_prescription.bat"
echo REM Gestion d'Ordonnances - Dr OUNISSI >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo echo. >> "..\dist_windows\run_prescription.bat"
echo echo ======================================== >> "..\dist_windows\run_prescription.bat"
echo echo   Gestion d'Ordonnances Medicales >> "..\dist_windows\run_prescription.bat"
echo echo   Dr OUNISSI Yasmina Epse DJARI >> "..\dist_windows\run_prescription.bat"
echo echo ======================================== >> "..\dist_windows\run_prescription.bat"
echo echo. >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo REM Vérifier que l'exécutable existe >> "..\dist_windows\run_prescription.bat"
echo if not exist "PrescriptionManager.exe" ^( >> "..\dist_windows\run_prescription.bat"
echo     echo ❌ Erreur: PrescriptionManager.exe non trouvé! >> "..\dist_windows\run_prescription.bat"
echo     pause >> "..\dist_windows\run_prescription.bat"
echo     exit /b 1 >> "..\dist_windows\run_prescription.bat"
echo ^) >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo REM Vérifier que le fichier CSV existe >> "..\dist_windows\run_prescription.bat"
echo if not exist "LISTE_MEDICAMENTS_ORDONNANCE.csv" ^( >> "..\dist_windows\run_prescription.bat"
echo     echo ❌ Erreur: LISTE_MEDICAMENTS_ORDONNANCE.csv non trouvé! >> "..\dist_windows\run_prescription.bat"
echo     pause >> "..\dist_windows\run_prescription.bat"
echo     exit /b 1 >> "..\dist_windows\run_prescription.bat"
echo ^) >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo echo ✅ Fichiers vérifiés >> "..\dist_windows\run_prescription.bat"
echo echo 🚀 Lancement de l'application... >> "..\dist_windows\run_prescription.bat"
echo echo. >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo REM Lancer l'application avec les arguments >> "..\dist_windows\run_prescription.bat"
echo PrescriptionManager.exe %%* >> "..\dist_windows\run_prescription.bat"
echo. >> "..\dist_windows\run_prescription.bat"
echo REM Pause si l'application se ferme immédiatement >> "..\dist_windows\run_prescription.bat"
echo if %%ERRORLEVEL%% neq 0 ^( >> "..\dist_windows\run_prescription.bat"
echo     echo. >> "..\dist_windows\run_prescription.bat"
echo     echo ❌ L'application s'est fermée avec une erreur >> "..\dist_windows\run_prescription.bat"
echo     pause >> "..\dist_windows\run_prescription.bat"
echo ^) >> "..\dist_windows\run_prescription.bat"

REM Revenir au répertoire racine
cd ..

echo.
echo ========================================
echo ✅ Build Windows terminé avec succès!
echo 📁 Répertoire de distribution: dist_windows
echo.
echo 📋 Fichiers créés:
dir /b dist_windows
echo.
echo 🎯 Instructions d'utilisation:
echo    1. Copiez le dossier 'dist_windows' sur un PC Windows
echo    2. Double-cliquez sur 'PrescriptionManager.exe'
echo    3. Ou utilisez 'run_prescription.bat' pour le lancement
echo.
echo 🎉 L'application est prête pour Windows!
pause
