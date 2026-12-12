import sys, os, json 
import tkinter as tk
from tkinter import messagebox, simpledialog

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#fichier contenant le script
from classe.classe_recette import Recette
from classe.classe_camp import Camp
from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient
from GUI.gui import *
#aide de de l'IA pour creer le chemin avec le dossier classe

#--- Creation du CAMP ---
def creation_camp(groupe: list, nb_jours: int, budget_jour_personne: float) -> None:
    global camp
    nbr_personnes = groupe[0] + groupe[1] + groupe[2]

    camp = Camp(nb_jours = nb_jours, budget_jour_personne = budget_jour_personne, nb_personnes_total = nbr_personnes, nb_pers_tranche = groupe)
    
    return camp


#--- Creation du MENU ---        
def creation_menu() -> None:
    global menu
    menu = Menu()

    fichier = open("recette.json", "r")
    donnees = json.load(fichier)
    recettes = donnees.get("recette", [])

    compteur = 0

    for i in recettes : 
        menu.ajout_recette(i, recettes[i][0])

        for j in recettes[i][1:]:
            menu.all_recette[compteur].ajout_ingredient(j["nom"], j["prix"], j["paquets"], j["est_frais"])
        compteur += 1
    
    return menu

#--- Affichage des recettes ---
def afficher_recette(chiffre_choisi: int) -> None:

    recette_choisi = menu.all_recette[chiffre_choisi]
    
    cout = menu.calcul_cout(recette_choisi)

    cout_tot = cout * camp.calcule_portion()
    quantite = menu.calcul_quantite(recette_choisi, camp.calcule_portion())
    
    camp.deduire_cout(cout_tot)

    affichage_quantite = "Quantité nécessaire :\n"

    for i in quantite:
        affichage_quantite += f"{i.nom} : {quantite[i]}, "

        if i.est_frais == True:
            affichage_quantite += " Produit frais\n"
        else:
            affichage_quantite += " Produit non frais\n"

    return affichage_quantite, cout_tot


#--- Trouver une recette par son nom ---
def trouver_recette_par_nom(nom):
    for recette in menu.all_recette:
        if recette.nom_recette == nom:
            return recette
    return None

#--- Affichage de la liste des recettes disponibles ---
def liste_recettes() -> str:
    texte = "Recettes disponible :\n \n"

    for numero, recette in enumerate(menu.all_recette, start=1):
        texte += f"{numero}. {recette.nom_recette}\n"
    return texte
