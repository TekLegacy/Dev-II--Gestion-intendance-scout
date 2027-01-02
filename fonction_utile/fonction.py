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

    if quantite == {}:
        affichage_quantite = "La recette ne contient aucun ingrédient."
        return affichage_quantite, cout_tot

    affichage_quantite = "Quantité nécessaire :\n"

    for i in quantite:
        if quantite[i] > 1:
            affichage_quantite += f"{i.nom} : {quantite[i]} paquets, "
        else:
            affichage_quantite += f"{i.nom} : {quantite[i]} paquet, "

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

def ouvrir():
    with open("recette.json", "r", encoding="utf-8") as fichier:
        return json.load(fichier)

def sauvegarder(donnees):
    with open("recette.json", "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)

def modif_json(modif, nom_ing=None, prix=None, quantite=None, frais=None, nom_recette=None, nbr_ingredient=None, new_nom_ing=None, new_nom_recette=None):
    donnees = ouvrir()
    recettes = donnees["recette"]

    if modif == "ajouter_ing":
        rec = recettes[nom_recette]
        rec.append({'nom': nom_ing, 'prix': prix, 'paquets': quantite, 'est_frais': frais})
        rec[0] += 1 

    elif modif == "modifier_ing":
        rec = recettes[nom_recette]
        for i in rec[1:]:
            if i["nom"] == nom_ing:
                i["nom"] = new_nom_ing
                i["prix"] = prix
                i["paquets"] = quantite
                i["est_frais"] = frais

    elif modif == "supprimer_ing":
        rec = recettes[nom_recette]
        for i in rec[1:]:
            if i["nom"] == nom_ing:
                rec.remove(i)
                rec[0] -= 1
                break

    elif modif == "modifier_nom_recette":
        recettes[new_nom_recette] = recettes.pop(nom_recette)

    elif modif == "supprimer_recette":
        recettes.pop(nom_recette)
    elif modif == "ajouter_recette" :
        if nom_recette not in recettes : 
            recettes[nom_recette] = [nbr_ingredient]


    sauvegarder(donnees)

