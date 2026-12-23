# Dev-II--Gestion-intendance-scout
La réalisation de ce produit est créée afin de remplacer le cahier à spiral et un fichier Excel appartenant à Mme Delhaye. L’interface proposer permettra de pouvoir supervisé le budget nourriture ainsi que la gestion des courses à faire pour éviter le gaspillage


## Installation du program

1. **Clonez ce dépôt** sur votre machine locale :
   ```bash
   git clone <url soit ssh ou https>
   ```
    ```bash
   cd Dev-II--Gestion-intendance-scout
   ```


2. **Créez un environnement virtuel** :
   ```bash
   python -m venv .venv
   ```

3. **Activez l'environnement virtuel** :
   * **Windows** :
     ```bash
     .venv\Scripts\activate
     ```
   * **macOS / Linux** :
     ```bash
     source .venv/bin/activate
     ```

4. **Installez les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

5. **Lancement du projet** :
   ```bash
   python main.py          # lance l'interface graphique (GUI), par défaut
   python main.py -g       # lance l'interface graphique (GUI), de manière manuelle  
   python main.py -t       # lance l'interface terminal (TUI), de manière manuelle 
   ```


## Exécution des tests unitaires

Ce projet s'appuie principalement sur **unittest** pour les tests unitaires, tandis qu'une partie des tests est codée avec **pytest**.


