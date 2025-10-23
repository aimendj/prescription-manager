# 🚀 Démarrage Rapide - Windows

## Guide Simple pour Créer l'Application sur Windows

### 📥 Étape 1: Installer Python

**Python n'est pas installé ?** Pas de problème !

1. **Télécharger** : [Python 3.9+](https://www.python.org/downloads/)
2. **Lancer** l'installateur
3. **✅ IMPORTANT** : Cocher "Add Python to PATH"
4. **Cliquer** sur "Install Now"

### 🛠️ Étape 2: Préparer le Projet

1. **Télécharger** le projet (ZIP ou Git)
2. **Extraire** dans un dossier (ex: `C:\ordonnance\`)
3. **Ouvrir** l'Invite de commande (cmd)
4. **Naviguer** vers le dossier :
   ```cmd
   cd C:\ordonnance
   ```

### 🔨 Étape 3: Créer l'Application

**Option Simple** : Double-cliquer sur `build_windows.bat`

**Ou depuis l'invite de commande** :
```cmd
build_windows.bat
```

Le script va automatiquement :
- ✅ Vérifier Python
- ✅ Installer les dépendances
- ✅ Créer l'exécutable
- ✅ Copier tous les fichiers

### 🎉 Étape 4: Utiliser l'Application

L'application est prête dans le dossier `dist_windows/` !

**Lancer l'application** :
- Double-cliquer sur `PrescriptionManager.exe`
- Ou utiliser `run_prescription.bat`

### 📁 Fichiers Importants

```
dist_windows/
├── PrescriptionManager.exe              ← L'application
├── LISTE_MEDICAMENTS_ORDONNANCE.csv     ← Base de données
└── run_prescription.bat                 ← Script de lancement
```

## 🐛 Problèmes Courants

### ❌ "Python n'est pas reconnu"

**Solution** : Python n'est pas dans le PATH
1. Désinstaller Python
2. Réinstaller en cochant **"Add Python to PATH"**
3. Redémarrer l'ordinateur

### ❌ "pip n'est pas reconnu"

**Solution** :
```cmd
python -m ensurepip --upgrade
```

### ❌ Erreur lors du build

**Solution** :
1. Vérifier que Python est bien installé : `python --version`
2. Installer manuellement les dépendances :
   ```cmd
   pip install reportlab Pillow pandas openpyxl pyinstaller
   ```
3. Relancer le build

### ❌ L'application ne se lance pas

**Vérifier** :
1. Le fichier `LISTE_MEDICAMENTS_ORDONNANCE.csv` est présent
2. Tester avec arguments :
   ```cmd
   PrescriptionManager.exe --first-name=Test --last-name=Test --age=30
   ```

## 📝 Notes

- **Python 3.9+** : N'importe quelle version de Python 3.9 ou supérieure fonctionne
- **Pas besoin de Python 3.8** : Les versions plus récentes sont meilleures
- **Microsoft Store** : Vous pouvez aussi installer Python depuis le Microsoft Store

## 🔗 Ressources

- **Installer Python** : `INSTALLATION_WINDOWS.md`
- **Build Détaillé** : `build_windows_instructions.md`
- **Documentation** : `README.md`

## 📞 Support

En cas de problème :
1. Vérifier les fichiers de documentation
2. Suivre les étapes de dépannage ci-dessus
3. Contacter le support technique

---
© 2024 - Gestion d'Ordonnances Médicales - Dr OUNISSI

