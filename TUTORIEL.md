# 📋 Tutoriel - Gestion d'Ordonnances Médicales

## 🎯 Introduction

Ce tutoriel vous guide pas à pas dans l'utilisation de l'application **Gestion d'Ordonnances Médicales** du Dr OUNISSI. Cette application permet de créer, gérer et imprimer des ordonnances médicales de manière professionnelle.

---

## 🚀 Démarrage Rapide

### 1. Lancement de l'Application

#### **Option A : Lancement Direct**
```bash
./PrescriptionManager --first-name=Marie --last-name=Dupont --age=35
```

#### **Option B : Avec Script de Lancement**
```bash
./run_prescription.sh --first-name=Marie --last-name=Dupont --age=35
```

### 2. Arguments Requis
- `--first-name` : Prénom de la patiente
- `--last-name` : Nom de famille de la patiente  
- `--age` : Âge de la patiente

---

## 🖥️ Interface Utilisateur

### **Fenêtre Principale**
L'application s'ouvre avec une interface claire et professionnelle :

- **📋 Titre** : "Gestion d'Ordonnances" (centré, en haut)
- **🔄 Bouton Reset** : "Nouvelle Ordonnance" (en haut à gauche)
- **👩‍⚕️ Informations Patiente** : Nom, Prénom, Âge (non modifiables)
- **👨‍⚕️ Informations Médecin** : Dr OUNISSI Yasmina Epse DJARI
- **💊 Section Médicaments** : Ajout et gestion des médicaments
- **📄 Tableau des Médicaments** : Liste des médicaments prescrits

---

## 💊 Ajout de Médicaments

### **Étape 1 : Recherche du Médicament**

1. **Tapez le nom du médicament** dans le champ "Nom du médicament"
   - L'autocomplétion fonctionne dès le premier caractère
   - Tapez par exemple "par" pour voir "PARACETAMOL"
   - La liste s'affiche automatiquement avec les suggestions

2. **Sélectionnez le médicament** :
   - Cliquez sur le médicament dans la liste
   - La liste disparaît automatiquement
   - Le nom s'affiche dans le champ

### **Étape 2 : Configuration du Médicament**

#### **Présentation**
- Une liste déroulante s'affiche avec les formes disponibles
- Si une seule forme est disponible, elle est sélectionnée automatiquement
- Sinon, choisissez manuellement (comprimé, gélule, etc.)

#### **Posologie**
- Tapez la posologie (ex: "1 comprimé 3 fois par jour")
- Ce champ est libre pour personnaliser selon les besoins

#### **Durée/Quantité**
- **Nombre** : Tapez la quantité (ex: "10")
- **Unité** : Sélectionnez l'unité dans la liste déroulante :
  - Jours
  - Comprimés
  - Gélules
  - Flacons
  - Boîtes
  - Tubes
  - Ampoules
  - Sachets
  - ml
  - g

### **Étape 3 : Ajout à l'Ordonnance**

1. Cliquez sur **"Ajouter Médicament"**
2. Le médicament apparaît dans le tableau
3. Les champs se vident automatiquement pour le prochain médicament

---

## ✏️ Modification des Médicaments

### **Modification d'un Médicament Existant**

1. **Cliquez sur l'icône ✏️** dans la colonne "Actions"
2. Une fenêtre d'édition s'ouvre avec :
   - **Nom du médicament** (non modifiable)
   - **Présentation** (modifiable)
   - **Posologie** (modifiable)
   - **Durée/Quantité** (modifiable)

3. **Modifiez les informations** selon vos besoins
4. **Cliquez sur "Sauvegarder"** :
   - Si des modifications ont été faites, une confirmation apparaît
   - Cliquez sur "Oui" pour confirmer
5. **Cliquez sur "Annuler"** pour fermer sans sauvegarder

### **Suppression d'un Médicament**

1. **Cliquez sur l'icône ❌** dans la colonne "Actions"
2. Une confirmation apparaît : "Êtes-vous sûr de vouloir supprimer ce médicament ?"
3. **Cliquez sur "Oui"** pour supprimer définitivement
4. **Cliquez sur "Non"** pour annuler

---

## 📄 Génération de PDF

### **Sauvegarde en PDF**

1. **Cliquez sur "Sauvegarder PDF"**
2. Une boîte de dialogue s'ouvre avec :
   - **Nom de fichier suggéré** : `YYYY-MM-DD-Ordonnance-Nom-Prenom-Age.pdf`
   - **Dossier de destination** : Choisissez où sauvegarder

3. **Modifiez le nom** si nécessaire
4. **Cliquez sur "Sauvegarder"**

### **Structure du PDF**

Le PDF généré contient :

#### **En-tête**
- **Informations du médecin** (en haut à gauche) :
  - Dr OUNISSI Yasmina Epse DJARI
  - Spécialiste en gynécologie obstétrique
  - Ancienne maître assistante des hôpitaux d'Alger
  - Ordre des Médecins: 16/3773
  - Cité CENESTAL Bt D N50 Réghaïa
  - Tel: 023 62 71 14 / 0555 60 22 32

- **Date** (en haut à droite) : "Réghaïa, le DD/MM/YYYY"

#### **Informations Patiente**
- **Patiente** : Prénom NOM
- **Âge** : XX ans

#### **Tableau des Médicaments**
| Médicament | Présentation | Posologie | Durée/Qté |
|-------------|---------------|-----------|------------|
| [Nom] | [Forme] | [Posologie] | [Durée] |

#### **Signature**
- **Nom du médecin** (en bas à droite) : Dr OUNISSI Yasmina Epse DJARI

---

## 🖨️ Impression

### **Impression Directe**

1. **Cliquez sur "Imprimer"**
2. L'application :
   - Génère un PDF temporaire
   - Ouvre automatiquement la boîte de dialogue d'impression
   - Configure l'imprimante et les options

3. **Configurez l'impression** :
   - Choisissez l'imprimante
   - Sélectionnez le nombre de copies
   - Ajustez les options si nécessaire

4. **Cliquez sur "Imprimer"**

### **Compatibilité**
- ✅ **macOS** : Ouvre directement la boîte de dialogue d'impression
- ✅ **Windows** : Ouvre directement la boîte de dialogue d'impression
- ✅ **Linux** : Utilise le système d'impression par défaut

---

## 🔄 Gestion des Ordonnances

### **Nouvelle Ordonnance**

1. **Cliquez sur "Nouvelle Ordonnance"** (en haut à gauche)
2. Une confirmation apparaît : "Informations patiente conservées."
3. **Cliquez sur "Oui"** pour confirmer
4. **Résultat** :
   - ✅ Les informations patiente sont conservées
   - ✅ La liste des médicaments est vidée
   - ✅ Vous pouvez commencer une nouvelle ordonnance

### **Conservation des Données**
- **Informations patiente** : Toujours conservées
- **Médicaments** : Supprimés lors du reset
- **Paramètres** : Conservés pendant la session

---

## ⚠️ Gestion des Erreurs

### **Fichier CSV Manquant**

Si le fichier `LISTE_MEDICAMENTS_ORDONNANCE.csv` est manquant :

1. **Message d'erreur** s'affiche :
   ```
   Fichier CSV Manquant
   
   ERREUR: LISTE_MEDICAMENTS_ORDONNANCE.csv not found...
   
   Le fichier LISTE_MEDICAMENTS_ORDONNANCE.csv est requis pour le fonctionnement de l'application.
   Veuillez vous assurer que ce fichier se trouve dans le même dossier que l'exécutable.
   ```

2. **Solution** :
   - Vérifiez que le fichier CSV est dans le même dossier que l'exécutable
   - Redémarrez l'application

### **Autres Erreurs**

Si d'autres erreurs surviennent :

1. **Message d'erreur** s'affiche avec les détails
2. **Solution** :
   - Notez le message d'erreur
   - Redémarrez l'application
   - Contactez le support si le problème persiste

---

## 🎯 Conseils d'Utilisation

### **Optimisation de la Recherche**
- **Tapez progressivement** : "p" → "pa" → "par" → "paracetamol"
- **Utilisez les premières lettres** pour des résultats plus rapides
- **La liste s'actualise** automatiquement pendant la frappe

### **Gestion des Médicaments**
- **Vérifiez la posologie** avant d'ajouter
- **Utilisez des unités cohérentes** (jours, comprimés, etc.)
- **Modifiez si nécessaire** avec l'icône ✏️

### **Sauvegarde**
- **Sauvegardez régulièrement** en PDF
- **Vérifiez le nom de fichier** avant de sauvegarder
- **Organisez vos PDFs** dans des dossiers par date

### **Impression**
- **Testez l'impression** avec une page d'essai
- **Vérifiez la mise en page** avant l'impression finale
- **Utilisez du papier de qualité** pour les ordonnances

---

## 📁 Structure des Fichiers

### **Fichiers Requis**
```
📁 Dossier de l'Application/
├── 🖥️ PrescriptionManager          # Exécutable principal
├── 📄 LISTE_MEDICAMENTS_ORDONNANCE.csv  # Base de données (REQUIS)
├── 🚀 run_prescription.sh         # Script de lancement
├── 📖 README.md                   # Documentation
├── 🎨 icon.ico                    # Icône de l'application
└── 🎨 icon.png                   # Icône de l'application
```

### **Fichiers Générés**
- **PDFs** : Sauvegardés où vous le choisissez
- **Fichiers temporaires** : Supprimés automatiquement

---

## 🔧 Dépannage

### **L'application ne démarre pas**
1. Vérifiez que le fichier CSV est présent
2. Vérifiez les permissions d'exécution
3. Redémarrez l'ordinateur si nécessaire

### **L'autocomplétion ne fonctionne pas**
1. Vérifiez que le fichier CSV est valide
2. Redémarrez l'application
3. Vérifiez que le fichier n'est pas corrompu

### **L'impression ne fonctionne pas**
1. Vérifiez que l'imprimante est connectée
2. Testez avec une autre application
3. Vérifiez les pilotes d'imprimante

### **Le PDF ne se génère pas**
1. Vérifiez les permissions d'écriture
2. Vérifiez l'espace disque disponible
3. Essayez un autre dossier de destination

---

## 📞 Support

### **En cas de problème**
1. **Notez le message d'erreur** exact
2. **Décrivez les étapes** qui ont mené au problème
3. **Contactez le support technique**

### **Informations utiles**
- **Version** : 1.0
- **Plateforme** : macOS, Windows, Linux
- **Développeur** : Dr OUNISSI Yasmina Epse DJARI
- **Base de données** : 5145 médicaments

---

## 🎉 Félicitations !

Vous maîtrisez maintenant l'application **Gestion d'Ordonnances Médicales** ! 

Cette application vous permet de :
- ✅ Créer des ordonnances professionnelles
- ✅ Gérer une base de données de 5145 médicaments
- ✅ Générer des PDFs de qualité
- ✅ Imprimer directement
- ✅ Travailler de manière efficace et sécurisée

**Bonne utilisation !** 🏥💊

