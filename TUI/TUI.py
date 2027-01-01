import os, json 
import tkinter as tk

#fichier contenant le script
import fonction_utile.fonction as fonction
from classe.classe_recette import Recette
from classe.classe_camp import Camp
from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient
from fonction_utile.fonction import *
#aide de de l'IA pour creer le chemin avec le dossier classe
def lancement() -> None:
    global menu
    menu = creation_menu()
    debut()
    


def pre_remplir() -> None:
    """
    Pré-remplissage automatique des champs nbr personnes / nbr jour / budget journalié
    """
    global camp
    groupe = [10, 10, 10]
    camp = creation_camp(groupe, 12, 6.5)
    os.system('cls' if os.name == 'nt' else 'clear')
    affichage_recette()


def debut() -> None:
    """
    Affiche les informations du camp dans la fenêtre principale.
    """
    global recette_choisi
    recette_choisi = []
    print("Informations du camp :")

    choix = input("Tapez 'pre' pour pré-remplir les champs automatiquement, ou appuyée sur la touche Entrée pour le saisir manuellement : ").strip().upper()
    if choix == "PRE":
        groupe = [10, 10, 10]
        nb_jours = 12
        budget_jour_personne = 6.5
    else:
        try:
            groupe1 = int(input("Nombre de personnes dans le groupe 1 (12-14 ans) : "))
            groupe2 = int(input("Nombre de personnes dans le groupe 2 (15-17 ans) : "))
            groupe3 = int(input("Nombre de personnes dans le groupe 3 (18 ans et plus) : "))

            nb_jours = int(input("Nombre de jours du camp : "))
            budget_jour_personne = float(input("Budget par jour et par personne : "))
        except ValueError:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Veuillez entrer des entiers positifs.")
            lancement()
            return

        groupe = [groupe1, groupe2, groupe3]

    try:
        global camp
        camp = creation_camp(groupe, nb_jours, budget_jour_personne)
        os.system('cls' if os.name == 'nt' else 'clear')
        affichage_recette()

    except ValueError as e:
        os.system('cls' if os.name == 'nt' else 'clear')
        if str(e) == "nb_pers_tranche":
            print("Le nombre de personnes dans chaque tranche d'âge doit être un entier positif.")
        
        elif str(e) == "nb_personnes_total":
            print("Le nombre total de personnes doit être un entier supérieur à 0.")
        
        elif str(e) == "budget_jour_personne":
            print("Le budget par jour et par personne doit être un nombre supérieur à 0.")
        
        elif str(e) == "nb_jours":
            print("Le nombre de jours du camp doit être un entier supérieur à 0.")
        
        lancement()
        return

    
def affichage_recette() -> None:
    print(menu)
    print(liste_recettes())
    print(f"\nBudget total du camp : {camp.budget} €")
    choix_recette()

def choix_recette() -> None:
    print("\n Si vous souhatez affichez les recettes déjà choisis, entrez 'afficher'.")
    print(" Si vous souhatez recommencer le programme, entrez 'recommencer'.")
    print(" Si vous souhatez quitter le programme, entrez 'quitter'.")
    chiffre_choisi = input("\n Entrez le numéro de la recette choisie : ")

    if chiffre_choisi == "" :
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Veuillez entrer un numéro de recette. \n")
        choix_recette()
        return
    
    if chiffre_choisi.lower() == "afficher":
        afficher_recettes_choisies()
        return

    if chiffre_choisi.lower() == "recommencer":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Recommencement du programme. \n")
        lancement()
        return

    if chiffre_choisi.lower() == "quitter":
        exit()    
    


    try:
        chiffre_choisi = int(chiffre_choisi) - 1
    except ValueError:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Veuillez entrer un entier. \n")
        affichage_recette()
        return

    if chiffre_choisi < 0 or chiffre_choisi >= len(menu.all_recette):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Veuillez entrer un numéro de recette valide. \n")
        affichage_recette()
        return

    affichage_quantite, cout_tot = afficher_recette(chiffre_choisi)
    print(affichage_quantite)
    print(f"Coût total de la recette : {cout_tot} €")
    
    confirmer = input("\n confirmez votre choix ? (O/N) : ").strip().upper()
    if confirmer != "O" and confirmer != "o":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Choix annulé.")
        affichage_recette()
        return

    try:
        camp.deduire_cout(cout_tot)
    except ValueError :
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n Le budget du camp est insuffisant pour cette recette.")
        input("\n Appuyez sur Entrée pour revenir à la liste des recettes.")
        affichage_recette()
        return

    recette_choisi.append(menu.all_recette[chiffre_choisi].nom_recette)
    os.system('cls')

    affichage_recette()


def afficher_recettes_choisies() -> None:
    os.system('cls')
    if recette_choisi == []:
        print("\n Aucune recette n'a été choisie.")
    else:
        print("\n Recettes choisies :")
        for i in range(len(recette_choisi)):
            print(f"{i + 1}. {recette_choisi[i]}")

    input("\n Appuyez sur Entrée pour revenir à la liste des recettes.")
    affichage_recette()

if __name__ == "__main__":
    lancement()