# Dev-II--Gestion-intendance-scout
Ce projet a été conçu pour remplacer le cahier à spirale et le fichier Excel de Mme Delhaye, afin de tout centraliser comme la supervision du budget nourriture et l'organisation des courses pour limiter le gaspillage.


## Installation du program

1. **Clonez ce dépôt** sur votre machine locale :
   ```bash
   git clone <url soit ssh ou https>
   ```
    ```bash
   cd Dev-II--Gestion-intendance-scout
   ```


2. **Créez un environnement virtuel** :
   * **Windows** :
     ```bash
     python -m venv .venv 
     ```
   * **macOS / Linux** :
      ```bash
      python3 -m venv .venv
      ```

4. **Activez l'environnement virtuel** :
   * **Windows** :
     ```bash
     .venv\Scripts\activate
     ```
   * **macOS / Linux** :
     ```bash
     source .venv/bin/activate
     ```

5. **Installez les dépendances** :
   ```bash
   pip install -r requirements.txt
   ```

6. **Lancement du projet** :
   * **Windows** :
      ```bash
      python main.py          # lance l'interface graphique (GUI), par défaut
      python main.py -g       # lance l'interface graphique (GUI), de manière manuelle  
      python main.py -t       # lance l'interface terminal (TUI), de manière manuelle 
      ```
   
   * **macOS / Linux** :
      ```bash
      python3 main.py          # lance l'interface graphique (GUI), par défaut
      python3 main.py -g       # lance l'interface graphique (GUI), de manière manuelle  
      python3 main.py -t       # lance l'interface terminal (TUI), de manière manuelle 
      ```


## Exécution des tests unitaires

Ce projet s'appuie principalement sur **unittest** pour les tests unitaires, tandis qu'une minorité des tests est codée avec **pytest**.


