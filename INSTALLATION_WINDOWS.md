# 🪟 Installation Python et Build Windows

## 📥 Installation de Python sur Windows

### Étape 1: Télécharger Python

1. **Aller sur** : https://www.python.org/downloads/
2. **Cliquer sur** : "Download Python" (version 3.9+ recommandée)
3. **Télécharger** : Le fichier d'installation (.exe)

### Étape 2: Installer Python

1. **Lancer** : Le fichier d'installation téléchargé
2. **IMPORTANT** : ✅ Cocher "Add Python to PATH"
3. **Cliquer** : "Install Now"
4. **Attendre** : La fin de l'installation
5. **Fermer** : L'installateur

### Étape 3: Vérifier l'Installation

Ouvrir l'Invite de commande (cmd) et taper :

```cmd
python --version
```

Vous devriez voir quelque chose comme :
```
Python 3.9.x
```

Si vous voyez une erreur, recommencez l'installation en cochant bien "Add Python to PATH".

## 🔧 Versions Python Compatibles

L'application fonctionne avec :
- ✅ Python 3.9
- ✅ Python 3.10
- ✅ Python 3.11
- ✅ Python 3.12
- ✅ Python 3.13

**Note** : Python 3.8 n'est pas requis, toute version 3.9+ fonctionne.

## 🚀 Build de l'Application

### Option 1: Build Automatique (Recommandé)

Une fois Python installé :

1. **Télécharger** le projet
2. **Double-cliquer** sur `build_windows.bat`
3. **Attendre** la fin du build
4. **Trouver** l'application dans le dossier `dist_windows/`

### Option 2: Build Manuel

```cmd
# 1. Installer les dépendances
pip install reportlab Pillow pandas openpyxl pyinstaller

# 2. Aller dans le dossier src
cd src

# 3. Créer l'exécutable
pyinstaller --onefile --windowed --icon=../icon.ico --name=PrescriptionManager gui.py

# 4. Créer le dossier de distribution
mkdir ..\dist_windows
copy dist\PrescriptionManager.exe ..\dist_windows\
copy ..\LISTE_MEDICAMENTS_ORDONNANCE.csv ..\dist_windows\
copy ..\icon.ico ..\dist_windows\
```

## 🐛 Dépannage

### Erreur "Python n'est pas reconnu"

**Problème** : Python n'est pas dans le PATH

**Solution** :
1. Désinstaller Python
2. Réinstaller en cochant "Add Python to PATH"
3. Redémarrer l'ordinateur

### Erreur "pip n'est pas reconnu"

**Solution** :
```cmd
python -m ensurepip --upgrade
```

### Erreur lors de l'installation des dépendances

**Solution** :
```cmd
# Mettre à jour pip
python -m pip install --upgrade pip

# Installer les dépendances une par une
pip install reportlab
pip install Pillow
pip install pandas
pip install openpyxl
pip install pyinstaller
```

### L'application ne se lance pas

**Vérifier** :
1. Le fichier `LISTE_MEDICAMENTS_ORDONNANCE.csv` est dans le même dossier
2. Les dépendances sont bien installées
3. Tester avec : `PrescriptionManager.exe --first-name=Test --last-name=Test --age=30`

## 📦 Alternative : Télécharger Python depuis Microsoft Store

1. **Ouvrir** : Microsoft Store
2. **Rechercher** : "Python"
3. **Installer** : Python (version 3.9+)
4. **Vérifier** : `python --version` dans cmd

## 🎯 Liens Utiles

- **Python Windows** : https://www.python.org/downloads/windows/
- **Documentation Python** : https://docs.python.org/3/
- **PyInstaller** : https://pyinstaller.org/

## 📞 Support

Pour toute question d'installation, suivez ces étapes ou contactez le support technique.

---
© 2024 - Gestion d'Ordonnances Médicales

