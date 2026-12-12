import GUI.gui as gui
import TUI.TUI as tui
import sys, os, json 
import tkinter as tk

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#fichier contenant le script
import fonction_utile.fonction as fonction
from classe.classe_recette import Recette
from classe.classe_camp import Camp
from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient
from fonction_utile.fonction import *
#aide de de l'IA pour creer le chemin avec le dossier classe

def choix_interface() -> None:
    print("Bienvenue dans le programme de gestion d'intendance pour les camps scouts !")
    print("Souhaitez-vous utiliser l'interface graphique (GUI) ou l'interface en ligne de commande (TUI) ?")
    choice = input("Entrez 'GUI' ou 'TUI' : ").strip().upper()

    if choice == "GUI":
        gui.lancement()
    elif choice == "TUI":
        tui.lancement()
    else:
        os.system('cls')
        print("Choix invalide. Veuillez entrer 'GUI' ou 'TUI'.")
        choix_interface()

if __name__ == "__main__":
    choix_interface()