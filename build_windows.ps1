# Script PowerShell pour build Windows
# Gestion d'Ordonnances - Dr OUNISSI

Write-Host "🏗️  Build Windows - Gestion d'Ordonnances" -ForegroundColor Cyan
Write-Host "=" * 50 -ForegroundColor Cyan

# Vérifier Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python trouvé: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python non trouvé!" -ForegroundColor Red
    Write-Host ""
    Write-Host "📥 Pour installer Python:" -ForegroundColor Yellow
    Write-Host "   1. Allez sur https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "   2. Téléchargez Python 3.9+ ou plus récent" -ForegroundColor White
    Write-Host "   3. Installez en cochant 'Add Python to PATH'" -ForegroundColor White
    Write-Host "   4. Relancez ce script" -ForegroundColor White
    Write-Host ""
    Write-Host "Ou consultez INSTALLATION_WINDOWS.md pour plus de détails" -ForegroundColor Cyan
    exit 1
}

# Vérifier PyInstaller
try {
    $pyinstallerVersion = pyinstaller --version 2>&1
    Write-Host "✅ PyInstaller trouvé: $pyinstallerVersion" -ForegroundColor Green
} catch {
    Write-Host "⚠️  PyInstaller non trouvé, installation..." -ForegroundColor Yellow
    pip install pyinstaller
}

# Nettoyer les anciens builds
Write-Host "🧹 Nettoyage des anciens builds..." -ForegroundColor Yellow
if (Test-Path "dist_windows") {
    Remove-Item -Recurse -Force "dist_windows"
    Write-Host "✅ Ancien build supprimé" -ForegroundColor Green
}

if (Test-Path "src\build") {
    Remove-Item -Recurse -Force "src\build"
    Write-Host "✅ Build PyInstaller nettoyé" -ForegroundColor Green
}

if (Test-Path "src\dist") {
    Remove-Item -Recurse -Force "src\dist"
    Write-Host "✅ Dist PyInstaller nettoyé" -ForegroundColor Green
}

# Installer les dépendances
Write-Host "📦 Installation des dépendances..." -ForegroundColor Yellow
pip install -r requirements.txt

# Aller dans le répertoire src
Set-Location src

# Créer le build Windows
Write-Host "🔨 Construction de l'exécutable Windows..." -ForegroundColor Yellow
pyinstaller --onefile --windowed --icon=../icon.ico --name=PrescriptionManager --add-data="../LISTE_MEDICAMENTS_ORDONNANCE.csv;." --add-data="../icon.ico;." --add-data="../icon.png;." --hidden-import=tkinter --hidden-import=tkinter.ttk --hidden-import=tkinter.messagebox --hidden-import=tkinter.filedialog --hidden-import=reportlab --hidden-import=pandas --hidden-import=PIL --hidden-import=openpyxl gui.py

# Vérifier que l'exécutable a été créé
if (Test-Path "dist\PrescriptionManager.exe") {
    Write-Host "✅ Exécutable créé" -ForegroundColor Green
} else {
    Write-Host "❌ Erreur: Exécutable non créé" -ForegroundColor Red
    exit 1
}

# Créer le dossier de distribution
New-Item -ItemType Directory -Path "..\dist_windows" -Force

# Copier les fichiers
Write-Host "📋 Copie des fichiers..." -ForegroundColor Yellow
Copy-Item "dist\PrescriptionManager.exe" "..\dist_windows\"
Copy-Item "..\LISTE_MEDICAMENTS_ORDONNANCE.csv" "..\dist_windows\"
Copy-Item "..\icon.ico" "..\dist_windows\"
Copy-Item "..\icon.png" "..\dist_windows\"
Copy-Item "..\README.md" "..\dist_windows\"

# Créer le script de lancement
$launcherContent = @'
@echo off
REM Script de lancement pour Windows
REM Gestion d'Ordonnances - Dr OUNISSI

echo.
echo ========================================
echo   Gestion d'Ordonnances Medicales
echo   Dr OUNISSI Yasmina Epse DJARI
echo ========================================
echo.

REM Vérifier que l'exécutable existe
if not exist "PrescriptionManager.exe" (
    echo ❌ Erreur: PrescriptionManager.exe non trouvé!
    echo Veuillez vous assurer que tous les fichiers sont présents.
    pause
    exit /b 1
)

REM Vérifier que le fichier CSV existe
if not exist "LISTE_MEDICAMENTS_ORDONNANCE.csv" (
    echo ❌ Erreur: LISTE_MEDICAMENTS_ORDONNANCE.csv non trouvé!
    echo Ce fichier est requis pour le fonctionnement de l'application.
    pause
    exit /b 1
)

echo ✅ Fichiers vérifiés
echo 🚀 Lancement de l'application...
echo.

REM Lancer l'application avec les arguments
PrescriptionManager.exe %*

REM Pause si l'application se ferme immédiatement
if %ERRORLEVEL% neq 0 (
    echo.
    echo ❌ L'application s'est fermée avec une erreur
    pause
)
'@

$launcherContent | Out-File -FilePath "..\dist_windows\run_prescription.bat" -Encoding UTF8

# Créer un README Windows
$readmeContent = @'
# Gestion d'Ordonnances Médicales - Windows

## 🏥 Application de Gestion d'Ordonnances

Application professionnelle pour la gestion d'ordonnances médicales avec interface graphique intuitive.

## 📋 Fonctionnalités

- ✅ Interface graphique complète
- ✅ Base de données de 5145 médicaments français
- ✅ Autocomplétion intelligente
- ✅ Génération PDF professionnelle
- ✅ Impression directe
- ✅ Gestion des patientes

## 🚀 Installation et Utilisation

### Méthode 1: Double-clic
1. Double-cliquez sur `PrescriptionManager.exe`
2. L'application s'ouvrira avec l'interface graphique

### Méthode 2: Script de lancement
1. Double-cliquez sur `run_prescription.bat`
2. Ou lancez depuis l'invite de commande:
   ```
   run_prescription.bat --first-name=Marie --last-name=Dupont --age=35
   ```

### Méthode 3: Ligne de commande
```
PrescriptionManager.exe --first-name=Marie --last-name=Dupont --age=35
```

## 📁 Fichiers Requis

- `PrescriptionManager.exe` - Exécutable principal
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Base de données des médicaments
- `icon.ico` - Icône de l'application
- `README.md` - Documentation

## 🎯 Utilisation

1. **Lancer l'application** avec les informations patiente
2. **Ajouter des médicaments** en utilisant l'autocomplétion
3. **Générer un PDF** avec le bouton "Sauvegarder PDF"
4. **Imprimer** directement avec le bouton "Imprimer"

## 🔧 Arguments de Ligne de Commande

- `--first-name=Prénom` - Prénom de la patiente
- `--last-name=Nom` - Nom de famille de la patiente
- `--age=Âge` - Âge de la patiente

## 📞 Support

Pour toute question ou problème, contactez le Dr OUNISSI Yasmina Epse DJARI.

---
© 2024 - Gestion d'Ordonnances Médicales
'@

$readmeContent | Out-File -FilePath "..\dist_windows\README.md" -Encoding UTF8

# Revenir au répertoire racine
Set-Location ..

Write-Host ""
Write-Host "=" * 50 -ForegroundColor Green
Write-Host "✅ Build Windows terminé avec succès!" -ForegroundColor Green
Write-Host "📁 Répertoire de distribution: dist_windows" -ForegroundColor Cyan
Write-Host ""
Write-Host "📋 Fichiers créés:" -ForegroundColor Yellow
Get-ChildItem "dist_windows" | ForEach-Object { Write-Host "   📄 $($_.Name)" -ForegroundColor White }
Write-Host ""
Write-Host "🎯 Instructions d'utilisation:" -ForegroundColor Yellow
Write-Host "   1. Copiez le dossier 'dist_windows' sur un PC Windows" -ForegroundColor White
Write-Host "   2. Double-cliquez sur 'PrescriptionManager.exe'" -ForegroundColor White
Write-Host "   3. Ou utilisez 'run_prescription.bat' pour le lancement" -ForegroundColor White
Write-Host ""
Write-Host "🎉 L'application est prête pour Windows!" -ForegroundColor Green
