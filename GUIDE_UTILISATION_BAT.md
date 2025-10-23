# 🔨 Guide d'Utilisation du Fichier .BAT

## 📝 Qu'est-ce qu'un fichier .BAT ?

Un fichier `.bat` (Batch) est un **script automatique pour Windows** qui exécute une série de commandes. C'est comme un robot qui fait tout le travail à votre place !

---

## 🚀 Comment Utiliser `build_windows.bat`

### Méthode 1: Double-Clic (Le Plus Simple) ⭐

1. **Ouvrir l'Explorateur Windows**
   - Appuyer sur `Windows + E`
   - Ou cliquer sur l'icône 📁 dans la barre des tâches

2. **Naviguer vers le dossier du projet**
   - Exemple: `C:\Users\VotreNom\ordonnance\`

3. **Trouver le fichier `build_windows.bat`**
   - C'est un fichier avec une icône d'engrenage ⚙️
   - Extension: `.bat`

4. **Double-cliquer sur `build_windows.bat`**
   - Une fenêtre noire (invite de commande) va s'ouvrir
   - Des messages vont défiler
   - **NE PAS FERMER LA FENÊTRE** - Laisser le script travailler

5. **Attendre la fin**
   - Le script va :
     - ✅ Vérifier Python
     - ✅ Installer les dépendances
     - ✅ Créer l'exécutable
     - ✅ Copier les fichiers
   - Durée: 2-5 minutes

6. **C'est terminé !**
   - La fenêtre affichera "✅ Build Windows terminé avec succès!"
   - Appuyer sur une touche pour fermer la fenêtre
   - Aller dans le dossier `dist_windows/`
   - Vous y trouverez `PrescriptionManager.exe`

### Méthode 2: Invite de Commande

1. **Ouvrir l'Invite de Commande**
   - Appuyer sur `Windows + R`
   - Taper `cmd`
   - Appuyer sur `Entrée`

2. **Naviguer vers le dossier**
   ```cmd
   cd C:\Users\VotreNom\ordonnance
   ```
   *(Remplacer par votre chemin)*

3. **Exécuter le script**
   ```cmd
   build_windows.bat
   ```

4. **Attendre la fin**
   - Suivre les messages à l'écran

### Méthode 3: Clic Droit (Alternative)

1. **Clic droit** sur `build_windows.bat`
2. Choisir **"Exécuter en tant qu'administrateur"**
3. Cliquer **"Oui"** si Windows demande une confirmation
4. Attendre la fin du script

---

## 📺 Ce que Vous Verrez

### Étape 1: Vérification
```
========================================
  Build Windows - Gestion d'Ordonnances
  Dr OUNISSI Yasmina Epse DJARI
========================================

✅ Python trouvé
✅ PyInstaller trouvé
```

### Étape 2: Nettoyage
```
🧹 Nettoyage des anciens builds...
✅ Anciens builds supprimés
```

### Étape 3: Installation
```
📦 Installation des dépendances...
Installing collected packages: reportlab, Pillow, pandas...
✅ Dépendances installées
```

### Étape 4: Build
```
🔨 Construction de l'exécutable Windows...
Building EXE from EXE-00.toc completed successfully.
✅ Exécutable créé
```

### Étape 5: Copie
```
📋 Copie des fichiers...
✅ Tous les fichiers copiés
```

### Étape 6: Terminé !
```
========================================
✅ Build Windows terminé avec succès!
📁 Répertoire de distribution: dist_windows

🎉 L'application est prête pour Windows!
```

---

## ❌ Si Python N'est Pas Installé

Le script va afficher :
```
❌ Python non trouvé!

📥 Pour installer Python:
   1. Allez sur https://www.python.org/downloads/
   2. Téléchargez Python 3.9+ ou plus récent
   3. Installez en cochant "Add Python to PATH"
   4. Relancez ce script
```

**Que faire ?**
1. Suivre les instructions affichées
2. Installer Python (voir `INSTALLATION_WINDOWS.md`)
3. Relancer `build_windows.bat`

---

## 🐛 Résolution de Problèmes

### Problème: "Impossible d'ouvrir le fichier"

**Cause**: Antivirus qui bloque

**Solution**:
1. Clic droit sur `build_windows.bat`
2. Propriétés
3. Cocher "Débloquer" (si présent)
4. Appliquer
5. OK

### Problème: "Accès refusé"

**Cause**: Permissions insuffisantes

**Solution**:
1. Clic droit sur `build_windows.bat`
2. "Exécuter en tant qu'administrateur"

### Problème: La fenêtre se ferme immédiatement

**Cause**: Erreur dans le script

**Solution**:
1. Ouvrir l'Invite de Commande manuellement
2. Naviguer vers le dossier
3. Exécuter: `build_windows.bat`
4. Lire les messages d'erreur

### Problème: "pip n'est pas reconnu"

**Cause**: pip non installé

**Solution**:
```cmd
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

---

## 📁 Résultat Final

Après l'exécution réussie, vous aurez :

```
ordonnance/
└── dist_windows/                        ← Nouveau dossier créé
    ├── PrescriptionManager.exe          ← L'application ⭐
    ├── LISTE_MEDICAMENTS_ORDONNANCE.csv ← Base de données
    ├── icon.ico                        ← Icône
    ├── icon.png                        ← Icône PNG
    ├── README.md                       ← Documentation
    └── run_prescription.bat            ← Script de lancement
```

**Pour utiliser l'application** :
- Double-cliquer sur `dist_windows/PrescriptionManager.exe`

---

## 💡 Conseils

### ✅ À Faire
- Laisser le script travailler sans interruption
- Attendre que le message "terminé avec succès" apparaisse
- Vérifier que tous les fichiers sont dans `dist_windows/`

### ❌ À Ne Pas Faire
- Ne pas fermer la fenêtre pendant l'exécution
- Ne pas lancer plusieurs fois en même temps
- Ne pas déplacer les fichiers pendant le build

---

## 🔄 Pour Reconstruire

Si vous voulez refaire le build :

1. **Supprimer** le dossier `dist_windows/` (optionnel)
2. **Relancer** `build_windows.bat`
3. Le script va tout nettoyer et reconstruire

---

## 📞 Besoin d'Aide ?

Consultez les autres guides :
- **Installation Python** : `INSTALLATION_WINDOWS.md`
- **Démarrage Rapide** : `DEMARRAGE_RAPIDE_WINDOWS.md`
- **Instructions Détaillées** : `build_windows_instructions.md`
- **Navigation** : `INDEX.md`

---

## 🎯 En Résumé

```
1. Double-cliquer sur build_windows.bat
2. Attendre (2-5 minutes)
3. Aller dans dist_windows/
4. Double-cliquer sur PrescriptionManager.exe
5. C'est prêt ! 🎉
```

---

© 2024 - Gestion d'Ordonnances Médicales - Dr OUNISSI

