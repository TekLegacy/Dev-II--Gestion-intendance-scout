import math

from classe.classe_recette import Recette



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
            - Le nombre de paquets de chaque ingrédient est un entier au moins égal à 1.

        POST:
            - La méthode retourne la somme des prix de tous les ingrédients
            - La méthode retourne 0.0 si la recette n'a pas d'ingrédient
            - la liste recette.ingredient n'est pas modifiée

        """
        cout = 0.0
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
            if i.est_frais :
                return True
            
        return False


    def supprime_recette(self, old_recette) -> None:
        """
        Suppression d'une recette du menu

        Input: old_recette est un objet Recette
        Output: Un message de confirmation est affiche si la suppression a réussi 

        PRE:
            - self.all_recette est une liste de recettes
            - old_recette est une string qui contient le nom de la recette à supprimer.

        POST:
            - la liste "self.all_recette" ne contient plus la recette portant le nom "old_recette"
            - si old_recette ne se trouve pas dans self.all_recette alors la méthode retourne ValueError et le menu n'est pas modifié

        """

        temporaire = []
        for i in self.__all_recette:
            if i.nom_recette != old_recette:
                temporaire.append(i)
        if len(temporaire) < len(self.__all_recette):
            self.__all_recette = temporaire
        else:
            raise ValueError("La recette n'existe pas dans le menu")

    def ajout_recette(self, nom_recette, nbr_ingredient=0) -> None:
        """
        (Antonin)
        Ajout d'une recette au menu.

        PRE: 
            - Aucune 

        POST:
            - si nom_recette n'est pas une chaîne de caractères ou est vide, une exception valueError est levée.  
            - si nbr_ingredient est strictement negatif, une exception valueError est levée. 
            - si une recette avec le même nom existe déjà dans le menu, une exception valueError est levée. 
            - sinon une nouvelle recette est créee et ajouter dans self.__all_recette. 
        """
        if not nom_recette or not isinstance(nom_recette, str) :
            raise ValueError("Le nom de la recette ne peut pas etre vide")
        if nbr_ingredient < 0:
            raise ValueError("Le nombre d'ingrédients doit être supérieur ou egal à 0.")
        for i in self.__all_recette :
            if i.nom_recette == nom_recette:
                raise ValueError("deja existante")
            
        new_recette = Recette(nom_recette, nbr_ingredient)
        self.__all_recette.append(new_recette)
         
    def calcul_quantite(self, recette, nombre_personnes) -> dict: 
        '''
        (Antonin)
        Calcul la quantite total d'ingredient pour une recette choisie. 
        
        PRE:
            -recette est une instance de RECETTE correspond a la recette choisie (ou None). 
            -nombre_personnes est un entier
        POST:
            - Retourne un dictionnaire contenant chaque ingredient present dans la recette et la quantite (arrondie vers le haut RM-04) a acheter pour la recette choisie en fonction du nombre de personnes presentes.
            - Si nombre de personne est plus petit ou egal à 0, une exeption ValueError est levée. 
            - Retourne un dictionnaire vide si la recette ne contient aucun ingrédient. 
        '''
        quantites= {}
        if recette is None : 
            raise ValueError("La recette ne peut pas etre None")
        if nombre_personnes <= 0:
            raise ValueError("Aucune personne n'est présente au camp.")
        if not recette.ingredient:
            return quantites
        for ingredient in recette.ingredient: 
            quantite_totale = math.ceil(ingredient.paquets * nombre_personnes)
            quantites[ingredient] = quantite_totale
        return quantites


    def trouver_recette(self, nom) -> Recette:
        '''
        Retourne l'objet Recette portant le nom "nom".
        il lève ValueError si la recette n'existe pas dans le menu.
        '''
        for recette in self.__all_recette:
            if recette.nom_recette == nom:
                return recette
        raise ValueError("La recette n'existe pas dans le menu.")

    def modifier_recette(self, ancien_nom, nouveau_nom) -> None:
        """
        Renomme une recette présente dans le menu.

        PRE:
            - ancien_nom et nouveau_nom sont des strings
            - nouveau_nom n'est pas vide

        POST:
            - le nom de la recette est changé par le nouveau_nom
            - il lève ValueError si la recette n'existe pas ou si nouveau_nom est vide ou si une autre recette porte déjà ce nom alors le menu n'est pas modifié
        """
        recette = self.trouver_recette(ancien_nom)
        if not nouveau_nom:
            raise ValueError("Le nouveau nom de la recette ne peut pas être vide.")
        for r in self.__all_recette:
            if r.nom_recette == nouveau_nom:
                raise ValueError("Une recette avec ce nom existe déjà dans le menu.")
        recette.nom_recette = nouveau_nom





