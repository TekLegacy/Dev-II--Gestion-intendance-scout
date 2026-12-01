#fichier contenant les classes

class Camp:
    def __init__(self, nb_jours : int = 12 , nb_personnes_total : int = 0 , budget_jour_personne : float = 6.5, nb_pers_tranche : list = [0, 0, 0]):
        '''
        Constructeur de la classe Camp.

        PRE:
            - nb_jours est un entier représentant le nombre de jours du camp
            - nb_personnes_total est un entier représentant le nombre total de personnes au camp
            - budget_jour_personne est un float représentant le budget par jour et par personne
            - nb_pers_tranche est une liste de trois entiers représentant le nombre de personnes dans chaque tranche d'âge

        POST:
            - Un objet Camp est créé avec les attributs nb_jours, nb_personnes_total, budget_jour_personne, nb_pers_tranche et budget
        ''' 

        if nb_jours <= 0 or nb_personnes_total < 0 or budget_jour_personne <= 0 :
            raise ValueError("Les valeurs de nb_jours, nb_personnes_total et budget_jour_personne doivent être positives.")

        self.__nb_jours = nb_jours
        self.__nb_personnes_total = nb_personnes_total
        self.__budget_jour_personne = budget_jour_personne
        self.__nb_pers_tranche = nb_pers_tranche
        self.__budget = self.__nb_jours * self.__nb_personnes_total * self.__budget_jour_personne


    def calcule_portion(self):

        '''
        Calcule la portion de nourriture nécessaire pour le camp en fonction du nombre de personnes dans chaque tranche d'âge.

        PRE:
            - self.__nb_pers_tranche est une liste de trois entiers représentant le nombre de personnes dans chaque tranche d'âge.

        POST:
            - Retourne un float représentant la portion totale de nourriture nécessaire pour le camp.

        '''
        if len(self.__nb_pers_tranche) != 3:
            raise ValueError("La liste nb_pers_tranche doit contenir exactement trois éléments.")
        if any(not isinstance(x, int) or x < 0 for x in self.__nb_pers_tranche):
            raise ValueError("Tous les éléments de nb_pers_tranche doivent être des entiers non négatifs.")
            

        portion = self.__nb_pers_tranche[0] * 0.8 + self.__nb_pers_tranche[1] * 1 + self.__nb_pers_tranche[2] * 1.1
        return portion
    
    @property
    def budget(self) -> float:
        return self.__budget 

    @property
    def nb_personnes_total(self) -> int:
        return self.__nb_personnes_total
    
    @property
    def nb_jours(self) -> int:
        return self.__nb_jours

    @property
    def budget_jour_personne(self) -> float:
        return self.__budget_jour_personne
    
    @property
    def nb_pers_tranche(self) -> list:
        return self.__nb_pers_tranche
    

    @budget.setter
    def deduire_cout(self, cout) -> None:
        '''
        Déduit le coût d'une recette du budget total du camp.

        PRE:
            - cout est un float représentant le coût d'une recette.
            - le budget doit être aussi plus grand que cout

        POST:
            - Met à jour l'attribut self.__budget en soustrayant le coût de la recette.
            - Le budget ne peut pas devenir négatif. Si le coût est supérieur au budget, une exception est levée.
        '''
        if self.budget >= cout:
            self.budget -= cout
            return self.budget
        else:
            raise ValueError("Budget insuffisant pour déduire ce coût.") 




class Recette:
    def __init__(self, nom_recette : str, nbr_ingredients : int) -> None:
        ''' 
        Constructeur de la classe Recette. 

        PRE:
            - nom_recette est un string non vide représentant le nom d'une recette
            - nbr_ingrédients est un integer plus grand que 0 représentant le nombre d'ingrédient différent dans la recette

        Post:
            - Un object Recette est crée avec les 2 attributs valide correspondant aux arguments nom_recette et nbr_ingrédients 
            ainsi qu'une liste "ingrédient" initialisé à vide. 
        '''
        if not nom_recette:
            raise ValueError
        if nbr_ingredients <= 0:
            raise ValueError
        self.__nom_recette = nom_recette
        self.__nbr_ingredients = nbr_ingredients

        self.__ingredient = []

    @property
    def nom_recette(self) -> str:
        return self.__nom_recette

    @property
    def nbr_ingredients(self) -> int:
        return self.__nbr_ingredients

    @property
    def ingredient(self) -> list:
        return self.__ingredient

    def ajout_ingredient(self, nom, prix, paquet, est_frais) -> str:
        """
        Crée un nouvelle objet ingrédient et l'ajoute à la liste ingrédients

        PRE: 
            - nom est un string non vide
            - prix est un float plus grand que 0
            - paquet est un integer plus grand que 0
            - est_frais est un booléen

        POST:
            - retourne un string validant l'ajout de l'ingrédient ou non
            - si la liste Ingrédient fait le taille de nbr_ingredients, 
            rajoute le nouvel ingrédient à la liste et augmente nbr_ingrédients de 1
            - si la taille de la liste ingrédient est plus petite que nbr_ingrédients, 
            rajoute le nouvel ingrédient à la liste
        """
        for i in self.__ingredient:
            if i.nom == nom:
                return f"L'ingrédient {nom} est déjà dans le recette"
        ing = Ingredient(nom, prix, paquet, est_frais)
        if len(self.__ingredient) < self.__nbr_ingredients:
            self.__ingredient.append(ing)
            return f"L'ingrédient {nom} à bien été ajouté à la recette"
        else:
            self.__ingredient.append(ing)
            self.__nbr_ingredients += 1
            return f"L'ingrédient {nom} à bien été ajouté à la recette"
        

    def supprimer_ingredient(self, ingre) -> str:
        """
        Supprime l'ingrédient avec le nom "ingre" de la liste ingrédient

        PRE:
            - ingre est un string non vide
            - la liste ingrédient ne peut pas être vide

        POST:
            - retourne un string confirmant ou non la suppression de l'ingrédient de la recette
            - supprime l'ingrédient de la liste
            - si l'ingrédient n'est pas dans la liste, ne fait rien
        """
        if len(self.__ingredient) == 0:
            raise ValueError
        found = False
        for i in self.__ingredient:
            if i.nom == ingre:
                found = True
        if not found:
            raise ValueError

        temp_l = []
        for i in self.__ingredient:
            if i.nom != ingre:
                temp_l.append(i)
        self.__ingredient = temp_l
        self.__nbr_ingredients = len(temp_l)
        return f"L'ingrédient {ingre} à bien été supprimé de la recette"

    def __str__(self) -> str:
        return f"La recette {self.__nom_recette} contient {self.__nbr_ingredients} ingrédients."

        
class Ingredient : 
    def __init__(self,nom : str, prix : float, paquets : int, est_frais : bool) -> None:
        ''' 
        Constructeur de la classe Ingredient. 

        PRE:
            - nom est une chaîne de caractères représentant le nom de l'ingrédient 
                Attention: le nom ne peut pas etre une chaine vide
            - prix est un nombre flottant représentant le prix de l'ingrédient 
                Attention: le prix doit etre plus grand que 0     
            - paquets est un entier représentant le nombre de paquets de l'ingrédient 
                Attention: le nombre de paquets doit etre plus grand ou egal a 1 
            - est_frais est un booléen indiquant si l'ingrédient est frais ou non

        Post:
            - Un object Ingredient est crée avec les quattre attributs valide correspond aux argument nom, prix, paquets et est_frais. 
        '''

        if not nom:
            raise ValueError("Le nom de l'ingrédient ne peut pas être vide.")
        if prix <= 0:
            raise ValueError("Le prix de l'ingrédient doit être supérieur à 0.")
        if paquets < 1:
            raise ValueError("Le nombre de paquets de l'ingrédient doit être supérieur ou égal à 1.")
        
        self.__nom = nom
        self.__prix = prix
        self.__paquets = paquets
        self.__est_frais = est_frais

    @property
    def nom(self) -> str:
        return self.__nom

    @property
    def prix(self) -> float:
        return self.__prix
        
    @property
    def paquets(self) -> int:
        return self.__paquets

    @property
    def est_frais(self) -> bool:
        return self.__est_frais

    @prix.setter
    def prix(self, prix : float) -> None:
        if prix <= 0:
            raise ValueError("Le prix de l'ingrédient doit être supérieur à 0.")
        self.__prix = prix

    def __str__(self) -> str:
        return f"L'ingrédient : {self.nom} coûte {self.prix}, s'achète par paquet de {self.paquets}, est frais : {self.est_frais}"   


class Menu:
    def __init__(self) -> None:
        '''
        Constructeur de la classe Menu.
        
        PRE: AUCUN 

        POST: 
            - Creer un objet Menu avec la liste all_recette initilisé a vide.
         
        '''
        self.__all_recette = []

    @property
    def all_recette(self) -> list:
        return self.__all_recette

    def calcul_cout(self,recette) -> float:
        """
        Calcule le coût total des ingrédients d'une recette

        Input: recette est un objet Recette
        Output: cout est un nombre (float)

        PRE:
            - recette.ingredient est une liste d'Ingrédient
            - le prix de chaque ingrédient est un nombre positif

        POST:
            - retourne la somme des prix de tous les ingrédients
            - retourne 0 si la recette n'a pas d'ingrédient
            - la liste ingredient n'est pas modifiée

        """
        cout = 0
        if len(recette.ingredient) == 0:
            return cout
        else : 
            for i in recette.ingredient:
                cout += i.prix * i.paquets
            return cout

    def contient_frais(self, recette) -> bool:
        """
        Indique si la recette contient au minimum un ingrédient frais

        Input: recette est un objet Recette
        Output: Booléen

        PRE:
            - recette.ingredient est une liste d'Ingrédient
            - l'attribut est_frais de chaque ingrédient est un booléen

        POST:
            - retourne True si un des ingrédients est frais
            - retourne False si aucun ingredient n'est frais
            - retourne False si la recette n'a aucun ingrédient
            - la recette n'est pas modifiée 

        """
        for i in recette.ingredient:
            if i.est_frais == True:
                return True
            
        return False

    def ajout_recette(self, nom_recette, nbr_ingredient) -> str:
        """
        (Antonin)
        Ajout d'une recette au menu. 

        PRE:
            - nom_recette est une chaîne de caractères
            - nbr_ingredient est un entier positif

        POST: 
            - si une recette avec le même nom existe déjà dans le menu, retourne 'erreur'.  (EXCEPTION ValueError)
            - si aucune recette avec ce nom n'existe pas dans le menu, crée une nouvelle recette et la retourne
        """
        if not nom_recette:
            raise ValueError("Le nom de la recette ne peut pas être vide.")
        if nbr_ingredient <= 0:
            raise ValueError("Le nombre d'ingrédients doit être supérieur à 0.")
        for i in self.__all_recette : 
            if i.nom_recette == nom_recette:
                raise ValueError("La recette existe déjà dans le menu.")
        new_recette = Recette(nom_recette, nbr_ingredient)
        self.__all_recette.append(new_recette)
        return 'La recette a bien été ajouté au menu'
 
    def supprime_recette(self, old_recette) -> str:
        """
        Suppression d'une recette du menu

        Input: old_recette est un objet Recette
        Output: Un message de confirmation est affiche si la suppression a réussi 

        PRE:
            - self.all_recette est une liste de recettes

        POST:
            - retourne un message de confirmation "old recette a bien été supprimé de la liste" si la suppression a réussi

            - si old_recette ne se trouve pas dans self.all_recette alors la méthode retourne ValuError "La recette n'existe pas dans le menu"

        """

        temporaire = []
        for i in self.__all_recette:
            if i.nom_recette != old_recette:
                temporaire.append(i)
        if len(temporaire) < len(self.__all_recette):
            self.__all_recette = temporaire
            return "La recette a bien ete supprime de la liste"
        raise ValueError("La recette n'existe pas dans le menu")


    def calcul_quantite(self, recette, nombre_personnes) -> dict: 
        '''
        (Anonin)
        Calcul la quantite total d'ingredient pour une recette choisie. 
        
        PRE:
            -recette est une objet RECETTE correspond a la recette choisie. 
            -nombre_personne est un entier provenant de la classe CAMP correspond au nombre total de personne presente au camp.  
        POST:
            -retourne un dictionnaire contenant chaque nom d'ingredient present dans la recette et la quantite a acheter pour la recette choisie en fonction du nombre de personnes presentes.
            -si nombre de personne est 0, retourne un message d'erreur disant que personne n'est present au camp.
        '''
        if nombre_personnes <= 0:
            raise ValueError("Aucune personne n'est présente au camp.")
        quantites= {}
        for ingredient in recette.ingredient: 
            quantite_totale = ingredient.paquets * nombre_personnes
            quantites[ingredient.nom] = quantite_totale
        return quantites

    def __str__(self) -> str: # en cours
        return f"Le menu contient {len(self.__all_recette)} recettes"

