import json 
import tkinter as tk
from tkinter import messagebox, simpledialog

import fonction_utile.fonction as fonction

#fichier contenant le script
from classe.classe_recette import Recette
from classe.classe_camp import Camp
from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient
from fonction_utile.fonction import *
#aide de de l'IA pour creer le chemin avec le dossier classe
#aide de l'IA pour la gestion de fenetre multiple 

#--- Fonction du calcul des personnes, nombre de jours et budget ---

    

def nb_personnes(event = None) -> None:

    zone_erreur.config(text="")

    try:
        groupe1 = int(champ_groupe1.get().strip())
        groupe2 = int(champ_groupe2.get().strip())
        groupe3 = int(champ_groupe3.get().strip())

        budget_jour_personne = float(champ_budget.get().strip())
        nb_jours = int(champ_jours.get().strip())
    except ValueError:
        zone_erreur.config(text="Veuillez entrer des valeurs correctes pour les groupes, le budget et le nombre de jours.")
        return

    groupe = [groupe1, groupe2, groupe3]

    try:
        global camp
        camp = creation_camp(groupe, nb_jours, budget_jour_personne)
        resultat_budget.config(text=f"Le budget du camp est de  {camp.budget:.2f} €")
        affichage_recette()

    except ValueError as e:
        
        if str(e) == "nb_pers_tranche":
            zone_erreur.config(text="Le nombre de personnes dans chaque tranche d'âge doit être un entier positif.")
        
        elif str(e) == "nb_personnes_total":
            zone_erreur.config(text="Le nombre total de personnes doit être un entier supérieur à 0.")
        
        elif str(e) == "budget_jour_personne":
            zone_erreur.config(text="Le budget par jour et par personne doit être un nombre supérieur à 0.")
        
        elif str(e) == "nb_jours":
            zone_erreur.config(text="Le nombre de jours du camp doit être un entier supérieur à 0.")
        
        return


#--- Pré-remplissage automatique des champs nbr personnes / nbr jour / budget journalié ---
def pre_rempli_champ() -> None:
    zone_erreur.config(text="")

    champ_groupe1.delete(0, tk.END) # au cas où, si l'user a mit un chiffre avant d'appuyer sur le bouton
    champ_groupe1.insert(0, "10")

    champ_groupe2.delete(0, tk.END)
    champ_groupe2.insert(0, "10")

    champ_groupe3.delete(0, tk.END)
    champ_groupe3.insert(0, "10")

    champ_jours.delete(0, tk.END)
    champ_jours.insert(0, "12")

    champ_budget.delete(0, tk.END)
    champ_budget.insert(0, "6.5")


#--- Creation du menu et des recettes ---
def affichage_recette() -> None:
    global menu
    menu = creation_menu()
    
    afficher_liste_recettes()

    zone_depart.pack_forget()
    fin_affichage()

#--- Affichage de la liste des recettes disponibles ---
def afficher_liste_recettes() -> None:
    resultat.config(text=liste_recettes())

#--- Fonction pour recommencer le programme ---
def recommencer() -> None:
    zone_bas.forget()
    zone_milieux_haute.forget()

    champ_groupe1.delete(0, tk.END)
    champ_groupe2.delete(0, tk.END)
    champ_groupe3.delete(0, tk.END)

    champ_budget.delete(0, tk.END)
    champ_jours.delete(0, tk.END)

    choix_recette.delete(0, tk.END)
    resultat.config(text="")
    resultat_cout.config(text="")
    resultat_quantite.config(text="")
    zone_recette.forget()

    zone_depart.pack(side="top", padx=20, pady=25)

#--- Fonction pour afficher la recette choisie et calculer le coût total et la quantité nécessaire ---
def recette_choisi(event = None) -> None:
    chiffre_choisi = choix_recette.get().strip()
    if chiffre_choisi == "" :
        resultat_quantite.config(text="")
        resultat_cout.config(text="Veuillez entrer un numéro de recette.", fg="red")
        raise ValueError
  
    try:
        chiffre_choisi = int(choix_recette.get().strip()) - 1
    except ValueError:
        resultat_quantite.config(text="")
        resultat_cout.config(text="Veuillez entrer l'entier representant le numéro de la recette.", fg="red")
        raise ValueError
    
    if chiffre_choisi < 0 or chiffre_choisi >= len(menu.all_recette):
        resultat_quantite.config(text="")
        resultat_cout.config(text=f"La recette {chiffre_choisi + 1} n'existe pas", fg="red")
        return

    try:
         affichage_quantite, cout_tot = afficher_recette(chiffre_choisi)
         resultat_budget.config(text=f"Le budget du camp est de  {camp.budget:.2f} €")
         resultat_quantite.config(text=affichage_quantite)
         resultat_cout.config(text=f"Le coût total de la recette est de {cout_tot:.2f} €", fg="green")
        
    except ValueError as e:
        if str(e) == "negatif":
            resultat_cout.config(text="Le coût total de la recette est négatif.", fg="red")
            resultat_quantite.config(text="")
        
        elif str(e) == "positif":
            resultat_cout.config(text="Le coût total de la recette dépasse le budget du camp.", fg="red")
            resultat_quantite.config(text="")

        return

#--- Pop up gestion des ingredient ---
def formulaire_ingredient(parent, titre, ingredient, valider) -> None:
    global fenetre_ingredient

    if fenetre_ingredient is not None and fenetre_ingredient.winfo_exists():
        fenetre_ingredient.lift()
        fenetre_ingredient.focus()
        return

    f = tk.Toplevel(parent)
    fenetre_ingredient = f
    f.title(titre)

    def fermer_formulaire() -> None:                                           # <--- MODIF : fonction propre de fermeture
        global fenetre_ingredient                                              # <--- MODIF
        f.destroy()                                                            # <--- MODIF : détruit la pop-up
        fenetre_ingredient = None                                              # <--- MODIF : libère la référence

    f.protocol("WM_DELETE_WINDOW", fermer_formulaire)

    valeurs = {"nom": "", "prix": "", "paquets": ""}
    if ingredient is not None:
        valeurs = {
            "nom": ingredient.nom,
            "prix": str(ingredient.prix),
            "paquets": str(ingredient.paquets),
        }

    champs = {}
    libelles = [("Nom :", "nom"), ("Prix (€) :", "prix"), ("Nombre de paquets :", "paquets")]

    for ligne, (libelle, cle) in enumerate(libelles):
        tk.Label(f, text=libelle, width=18, anchor="w").grid(row=ligne, column=0, padx=10, pady=4)
        champ = tk.Entry(f, width=20)
        champ.insert(0, valeurs[cle])
        champ.grid(row=ligne, column=1, padx=10, pady=4)
        champs[cle] = champ

    var_frais = tk.BooleanVar(value=ingredient.est_frais if ingredient is not None else False)
    tk.Checkbutton(f, text="Produit frais", variable=var_frais).grid(row=3, column=0, columnspan=2, pady=4)

    def au_valider() -> None:
        try:
            nom = champs["nom"].get().strip()
            prix = float(champs["prix"].get().strip().replace(",", "."))
            paquets = int(champs["paquets"].get().strip())
        except ValueError:
            messagebox.showerror("Erreur", "Le prix doit être un nombre et le nombre de paquets un entier.", parent=f, fg="red")
            return
        try:
            valider(nom, prix, paquets, var_frais.get())
        except ValueError as e:
            messagebox.showerror("Erreur", str(e), parent=f, fg="red")
            return
        fermer_formulaire()

    tk.Button(f, text="Valider", command=au_valider).grid(row=4, column=0, columnspan=2, pady=8)

#--- Fonction de pop up pour la gestion des recettes ---
def ouvrir_gestion_recettes() -> None:
    global fenetre_gestion_recettes

    if fenetre_gestion_recettes is not None and fenetre_gestion_recettes.winfo_exists():
        fenetre_gestion_recettes.lift()
        fenetre_gestion_recettes.focus()
        return

    fenetre_gestion = tk.Toplevel(fenetre)
    fenetre_gestion_recettes = fenetre_gestion
    fenetre_gestion.title("Gérer les recettes")

    def fermer_gestion() -> None:
        global fenetre_gestion_recettes
        fenetre_gestion.destroy()
        fenetre_gestion_recettes = None

    fenetre_gestion.protocol("WM_DELETE_WINDOW", fermer_gestion)

    fenetre_gestion.title("Gérer les recettes")

    cadre_haut = tk.Frame(fenetre_gestion)
    cadre_haut.pack()

    cadre_gauche = tk.Frame(cadre_haut)
    cadre_gauche.pack(side="left", padx=10, pady=10, fill="y")
    cadre_droite = tk.Frame(cadre_haut)
    cadre_droite.pack(side="left", padx=10, pady=10, fill="y")

    zone_erreur = tk.Label(fenetre_gestion, text="", fg="red")
    zone_erreur.pack(pady=5)
    # aide de l'IA pour fg=red pour metttre le texte en rouge. 

# --ListBox() permet de lister et de selectionner une recette. Par defaut ne selectionne qu'une recette.-- 
    tk.Label(cadre_gauche, text="Recettes").pack()
    liste_recettes = tk.Listbox(cadre_gauche, width=30, height=12, exportselection=False)
    liste_recettes.pack()
    tk.Button(cadre_gauche, text="Renommer la recette", command=lambda: action_renommer()).pack(pady=5) 

    tk.Label(cadre_droite, text="Ingrédients de la recette sélectionnée").pack()
    liste_ingredients = tk.Listbox(cadre_droite, width=60, height=12, exportselection=False)
    liste_ingredients.pack()

#--- Ajout de la zone pour les trois bouton. ---
    cadre_boutons = tk.Frame(cadre_droite)
    cadre_boutons.pack(pady=5)

# --- Fonction pour selectionner la recette et l'ingrédient selectionné. ---
    def recette_selectionnee():
        selection = liste_recettes.curselection()
        if not selection:
            zone_erreur.config(text="Aucune recette sélectionnée", fg="red")
            raise ValueError("Aucune recette sélectionnée")

        return liste_recettes.get(selection[0])
    
# --- Fonction du bouton "Renommer la recette" ---
    def action_renommer() -> None:
        global menu_recette_choisie
        nom = recette_selectionnee()
        zone_erreur.config(text="")

        if nom is None:
            return

        nouveau = simpledialog.askstring("Renommer la recette", "Nouveau nom :",initialvalue=nom, parent=fenetre_gestion)

        if nouveau is None:
            return

        try:
            menu.modifier_recette(nom, nouveau.strip())

        except ValueError:

            zone_erreur.config(text="Aucune recette ecrites ou le nom existe déjà", fg="red")
            raise ValueError("Aucune recette ecrites ou le nom existe déjà")   

        rafraichir_recettes()
        #--- Gestion de la modif du nom de la recette pour la liste des recette choisie ---
        nouvelle_liste = []
        for r in menu_recette_choisie:
            if r == nom:
                nouvelle_liste.append(nouveau)
            else:
                nouvelle_liste.append(r)
            menu_recette_choisie = nouvelle_liste
        rafraichir_recettes_choisies()

    # --- Rafraichit les recettes ---
    def rafraichir_recettes() -> None:
        liste_recettes.delete(0, tk.END)
        for recette in menu.all_recette:
            liste_recettes.insert(tk.END, recette.nom_recette)
        afficher_liste_recettes()

        
    #--- Fonction pour selctionner un ingrédient ---
    def ingredient_selectionne():
        zone_erreur.config(text="")
        selection = liste_ingredients.curselection()
        if not selection:
            zone_erreur.config(text="Aucun ingrédient sélectionné", fg="red")
            raise ValueError("Aucun ingrédient sélectionné")
        return selection[0]
    
    #--- Rafraichit les ingrédients de la recette sélectionnée ---
    def rafraichir_ingredients() -> None:
        liste_ingredients.delete(0, tk.END)
        selection = liste_recettes.curselection()
        if not selection:
            return
        recette = trouver_recette_par_nom(liste_recettes.get(selection[0]))
        if recette is None:
            return
        for i in recette.ingredient:
            statut = "frais" if i.est_frais else "non frais"
            liste_ingredients.insert(
                tk.END, f"{i.nom} | {i.prix:.2f} € | {i.paquets} paquet(s) | {statut}"
            )

    #--- Fonction pour ajouter un ingrédient à la recette sélectionnée ---
    def action_ajouter() -> None:
        nom_rec = recette_selectionnee()
        recette = trouver_recette_par_nom(nom_rec)
        if nom_rec is None:
            return

        def valider(nom, prix, paquets, est_frais) -> None:
            recette.ajout_ingredient(nom, prix, paquets, est_frais)
            rafraichir_ingredients()

        formulaire_ingredient(fenetre_gestion, "Ajouter un ingrédient", None, valider)

    #--- Fonction pour modifier un ingrédient de la recette sélectionnée ---
    def action_modifier() -> None:
        nom_rec = recette_selectionnee()
        recette = trouver_recette_par_nom(nom_rec)
        if nom_rec is None:
            return
        index = ingredient_selectionne()
        if index is None: 
            return
        ancien = trouver_recette_par_nom(nom_rec).ingredient[index]

        def valider(nom, prix, paquets, frais) -> None:
            recette.modifier_ingredient(nom_actuel = ancien.nom, nouveau_nom = nom, nouveau_prix = prix, nouveau_paquets = paquets, nouveau_est_frais = frais)
            rafraichir_ingredients()

        formulaire_ingredient(fenetre_gestion, "Modifier l'ingrédient", ancien, valider)
        
    #--- Fonction pour supprimer un ingrédient de la recette sélectionnée ---
    def action_supprimer() -> None:
        zone_erreur.config(text="")
        nom_rec = recette_selectionnee()
        recette = trouver_recette_par_nom(nom_rec)
        index = ingredient_selectionne()
        
        if nom_rec is None or index is None:
            return

        ingredient = trouver_recette_par_nom(nom_rec).ingredient[index]

        if not messagebox.askyesno("Supprimer", f"Supprimer {ingredient.nom} de la recette ?", parent=fenetre_gestion):
            return

        recette.supprimer_ingredient(ingredient.nom)

        rafraichir_ingredients()

    tk.Button(cadre_boutons, text="Ajouter", command=action_ajouter).pack(side="left", padx=5)
    tk.Button(cadre_boutons, text="Modifier", command=action_modifier).pack(side="left", padx=5)
    tk.Button(cadre_boutons, text="Supprimer", command=action_supprimer).pack(side="left", padx=5)

    liste_recettes.bind("<<ListboxSelect>>", lambda e: rafraichir_ingredients())
    rafraichir_recettes()

menu_recette_choisie = []
fenetre_ingredient = None
fenetre_gestion_recettes = None
fenetre_liste_choisies = None

#--- Fonction pour ajouter une recette au menu et deduction de cout au budget ---
def ajouter_recette_au_menu(event=None) -> None:
    global menu_recette_choisie
    zone_erreur_deduire_cout.config(text="")

    chiffre_choisi = choix_recette.get().strip()

    if chiffre_choisi == "":
        zone_erreur_deduire_cout.config(text="Veuillez entrer un numéro de recette.", fg="red")
        raise ValueError("Veuillez entrer un numéro de recette.")
        
    try :     
        index_recette = int(chiffre_choisi) - 1
    except ValueError:
        zone_erreur_deduire_cout.config(text="Veuillez entrer un entier.", fg="red")
        return

    if index_recette < 0 or index_recette >= len(menu.all_recette):
        zone_erreur_deduire_cout.config(text="Ce numéro de recette n'existe pas.", fg='red')
        raise ValueError("Ce numéro de recette n'existe pas.")

    recette_choisie = menu.all_recette[index_recette]
    menu_recette_choisie.append(recette_choisie.nom_recette)
    zone_erreur_deduire_cout.config(text=f"Recette {recette_choisie.nom_recette} ajoutée au menu.", fg="green")
    
    try:
        resultat_recette = afficher_recette(index_recette)
        cout_tot = resultat_recette[1]
        camp.deduire_cout(cout_tot)
        resultat_budget.config(text=f"Le budget du camp est de  {camp.budget:.2f} €")
    except ValueError as e :
        if str(e) == "positif":
            zone_erreur_deduire_cout.config(text="Le budget du camp est insuffisant pour cette recette.", fg="red")
            raise ValueError("Le budget du camp est insuffisant pour cette recette.")
        if str(e) == "negatif":
            zone_erreur_deduire_cout.config(text="Le coût de la recette est négatif.", fg="red")
            raise ValueError("Le coût de la recette est négatif.")
        
    recette_choisie = menu.all_recette[index_recette]
    resultat_budget.config(text=f"Le budget du camp est de  {camp.budget:.2f} €")
    zone_erreur_deduire_cout.config(text=f"Recette {recette_choisie.nom_recette} ajoutée au menu.", fg="green")   

#--Affichage des recettes choisies dans une nouvelle fenêtre---
def afficher_recettes_choisies() -> None:
    global fenetre_liste_choisies, zone_liste_recette

    if len(menu_recette_choisie) == 0:
        zone_erreur_deduire_cout.config(text="Aucune recettes n'a été placer dans le menu", fg="red")
        return

    if fenetre_liste_choisies is not None and fenetre_liste_choisies.winfo_exists():
        fenetre_liste_choisies.lift()
        fenetre_liste_choisies.focus()
        return

    fenetre_recettes_choisies = tk.Toplevel(fenetre)
    fenetre_liste_choisies = fenetre_recettes_choisies
    fenetre_recettes_choisies.title("Recettes choisies")

    def fermer_liste_choisies() -> None:
        global fenetre_liste_choisies
        fenetre_recettes_choisies.destroy()
        fenetre_liste_choisies = None

    fenetre_recettes_choisies.protocol("WM_DELETE_WINDOW", fermer_liste_choisies)

    zone_recettes_choisies = tk.Frame(fenetre_recettes_choisies)
    zone_recettes_choisies.pack(padx=50, pady=70)

    zone_liste_recette = tk.Label(zone_recettes_choisies)
    zone_liste_recette.pack(side="left")

    liste_recette_selectionner = ""

    compteur = 1
    for recette in menu_recette_choisie:
        liste_recette_selectionner += f"{compteur}. {recette} \n"
        compteur += 1

    if fenetre_liste_choisies is not None and fenetre_liste_choisies.winfo_exists():
        rafraichir_recettes_choisies()
        fenetre_liste_choisies.lift()
        fenetre_liste_choisies.focus()
        return

    zone_liste_recette.config(text=liste_recette_selectionner)

# -- Fonction pour rafraichir la liste des recette en cas de changement de nom --
def rafraichir_recettes_choisies() -> None :
    if fenetre_liste_choisies is not None and fenetre_liste_choisies.winfo_exists():
        liste_recette_selectionner = ""
        compteur = 1

        for recette in menu_recette_choisie:
            liste_recette_selectionner += f"{compteur}. {recette} \n"
            compteur += 1
        zone_liste_recette.config(text=liste_recette_selectionner)


def lancement() -> None:
    # Création de la fenêtre principale
    global resultat, fenetre, zone_depart, zone_recette, choix_recette, resultat_cout, resultat_quantite, zone_bas, zone_milieux_haute, resultat_budget, zone_erreur, champ_groupe1, champ_groupe2, champ_groupe3, champ_budget, champ_jours
    fenetre = tk.Tk()
    fenetre.title("Intedance Scout")

    zone_depart = tk.Frame(fenetre)
    zone_depart.pack(padx=20, pady=25)

    zone_depart_haut = tk.Frame(zone_depart)
    zone_depart_haut.pack(side="top", padx=20, pady=8)

    zone_groupes = tk.Frame(zone_depart)
    zone_groupes.pack(side="top", padx=20, pady=10)

    zone_autre_donnees = tk.Frame(zone_depart)
    zone_autre_donnees.pack(side="top", padx=20, pady=10)

    zone_depart_bas = tk.Frame(zone_depart)
    zone_depart_bas.pack(side="top", padx=20, pady=25)

    
    phrase_personnes = tk.Label(zone_depart_haut, text="Combien de personnes sont présentes au camp ? \n")
    phrase_personnes.pack(side="top", padx=20)


    # --- Groupe 1 ---
    ligne_groupe1 = tk.Frame(zone_groupes)
    ligne_groupe1.pack(side="top", pady=3)

    label_groupe1 = tk.Label(ligne_groupe1, text="Groupe 1 (12-14 ans) :", width=22, anchor="w")
    label_groupe1.pack(side="left")

    champ_groupe1 = tk.Entry(ligne_groupe1, width=10)
    champ_groupe1.pack(side="left")

    # --- Groupe 2 ---
    ligne_groupe2 = tk.Frame(zone_groupes)
    ligne_groupe2.pack(side="top", pady=3)

    label_groupe2 = tk.Label(ligne_groupe2, text="Groupe 2 (15-17 ans) :", width=22, anchor="w")
    label_groupe2.pack(side="left")

    champ_groupe2 = tk.Entry(ligne_groupe2, width=10)
    champ_groupe2.pack(side="left")

    # --- Groupe 3 ---
    ligne_groupe3 = tk.Frame(zone_groupes)
    ligne_groupe3.pack(side="top", pady=3)

    label_groupe3 = tk.Label(ligne_groupe3, text="Groupe 3 (18 ans et plus) :", width=22, anchor="w")
    label_groupe3.pack(side="left")

    champ_groupe3 = tk.Entry(ligne_groupe3, width=10)
    champ_groupe3.pack(side="left")

    # --- Zone autres données ---

    # --- Nombre de jours du camp ---
    ligne_jours = tk.Frame(zone_autre_donnees)
    ligne_jours.pack(side="top", pady=3)

    label_jours = tk.Label(ligne_jours, text="Nombre de jours du camp :", width=22, anchor="w")
    label_jours.pack(side="left")

    champ_jours = tk.Entry(ligne_jours, width=10)
    champ_jours.pack(side="left")

    # --- Budget par jour ---
    ligne_budget = tk.Frame(zone_autre_donnees)
    ligne_budget.pack(side="top", pady=3)

    label_budget = tk.Label(ligne_budget, text="Budget par jour :", width=22, anchor="w")
    label_budget.pack(side="left")

    champ_budget = tk.Entry(ligne_budget, width=10)
    champ_budget.pack(side="left")

    # --- Bouton valider (tout en bas) ---
    bouton_personne = tk.Button(zone_depart_bas, text="Valider", command=nb_personnes)
    bouton_personne.pack(side="top")

    # --- Bouton Auto remplisage ---
    bouton_prefill = tk.Button(zone_depart_bas, text="Auto remplisage ", command=pre_rempli_champ)
    bouton_prefill.pack(side="top", pady=15)

    # zone erreur pour afficher les erreurs de saisie
    zone_erreur = tk.Label(zone_depart_bas, text="", fg="red")
    zone_erreur.pack(side="top", pady=5)


    # --- Zone pour afficher les recettes disponibles ---

    zone_recette = tk.Frame(fenetre)
    zone_recette.pack(padx=20, pady=25)

    resultat = tk.Label(zone_recette, text="")
    resultat.pack(padx=10, pady=10)

    resultat_budget = tk.Label(zone_recette, text="")
    resultat_budget.pack(padx=10, pady=10)

    fenetre.mainloop()

def fin_affichage() -> None:
    global choix_recette, resultat_cout, resultat_quantite, zone_bas, zone_milieux_haute, zone_erreur_deduire_cout

    zone_recette.pack(padx=20, pady=25)

    zone_milieux_haute = tk.Frame(fenetre)
    zone_milieux_haute.pack(padx=20, pady=25)

    phrase_recette = tk.Label(zone_milieux_haute, text="Numéro de la recette souhaitée : \n")
    phrase_recette.pack(side="top", padx=20)

    choix_recette = tk.Entry(zone_milieux_haute, width=20)
    choix_recette.pack(side="left", padx=25)
    choix_recette.bind("<Return>", recette_choisi)

    bouton_recette = tk.Button(zone_milieux_haute, text="Informations recette", command=recette_choisi)
    bouton_recette.pack(side="left", padx=25)

    bouton_valider_recette = tk.Button(zone_milieux_haute, text="Ajouter au menu", command=ajouter_recette_au_menu)
    bouton_valider_recette.pack(side="left", padx=25)

    zone_bas = tk.Frame(fenetre)
    zone_bas.pack(padx=20, pady=25)

    resultat_cout = tk.Label(zone_bas, text="")
    resultat_cout.pack(padx=10, pady=10)

    resultat_quantite = tk.Label(zone_bas, text="")
    resultat_quantite.pack(padx=10, pady=10)

    zone_erreur_deduire_cout = tk.Label(zone_bas, text="")
    zone_erreur_deduire_cout.pack(pady=5)

    zone_boutons_fin_page = tk.Frame(zone_bas)
    zone_boutons_fin_page.pack(side="top", pady=10)

    bouton_gestion = tk.Button(zone_boutons_fin_page, text="Gérer les recettes", command=ouvrir_gestion_recettes)
    bouton_gestion.grid(row=0, column=0, padx=6, pady=6)

    bouton_afficher_recettes_choisies = tk.Button(zone_boutons_fin_page, text="Afficher les recettes choisies", command=afficher_recettes_choisies)
    bouton_afficher_recettes_choisies.grid(row=0, column=1, padx=6, pady=6)

    bouton_recommencer = tk.Button(zone_boutons_fin_page, text="Recommencer", command=recommencer)
    bouton_recommencer.grid(row=0, column=2, padx=6, pady=6)

    bouton_quitter = tk.Button(zone_boutons_fin_page, text="Quitter", command=fenetre.destroy)
    bouton_quitter.grid(row=0, column=3, padx=6, pady=6)


if __name__ == "__main__":
    lancement()
