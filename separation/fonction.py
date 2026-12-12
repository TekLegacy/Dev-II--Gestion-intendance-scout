import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#fichier contenant le script
from classe.classe_recette import Recette
from classe.classe_camp import Camp
from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient
#aide de de l'IA pour creer le chemin avec le dossier classe

import json
import  tkinter as tk
from tkinter import messagebox, simpledialog

#L'ajout de l'utilisation du bouton "Enter" a été fait avec l'aide de l'IA

def creation_camp(groupe: list, nb_jours: int, budget_jour_personne: float) -> None:

    nbr_personnes = groupe[0] + groupe[1] + groupe[2]

    camp = Camp(nb_jours = nb_jours, budget_jour_personne = budget_jour_personne, nb_personnes_total = nbr_personnes, nb_pers_tranche = groupe)
    
    return camp

        
def creation_menu() -> None:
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


def afficher_recette(chiffre_choisi: int) -> None:

    recette_choisi = menu.all_recette[chiffre_choisi]
    
    cout = menu.calcul_cout(recette_choisi)

    cout_tot = cout * camp.calcule_portion()
    quantite = menu.calcul_quantite(recette_choisi, camp.calcule_portion())
    
    camp.deduire_cout(cout_tot)

    resultat_budget.config(text=f"Le budget du camp est de  {camp.budget:.2f} €")

    affichage_quantite = "Quantité nécessaire :\n"

    for i in quantite:
        affichage_quantite += f"{i.nom} : {quantite[i]}, "

        if i.est_frais == True:
            affichage_quantite += " Produit frais\n"
        else:
            affichage_quantite += " Produit non frais\n"
        
        resultat_quantite.config(text=affichage_quantite)
        resultat_cout.config(text=f"Le coût total de la recette est de {cout_tot:.2f} €")



def trouver_recette_par_nom(nom):
    for recette in menu.all_recette:
        if recette.nom_recette == nom:
            return recette
    return None
           