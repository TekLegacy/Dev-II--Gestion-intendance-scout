from classe.classe_ingredient import Ingredient
#aide de de l'IA pour creer le chemin avec le dossier classe

class Recette:
    def __init__(self, nom_recette : str, nbr_ingredients : int) -> None:
        ''' 
        Constructeur de la classe Recette. 

        PRE:
            - nom_recette est un string non vide représentant le nom d'une recette
            - nbr_ingrédients est un integer plus grand ou egal à 0 représentant le nombre d'ingrédient différent dans la recette

        Post:
            - Un object Recette est crée avec les 2 attributs valide correspondant aux arguments nom_recette et nbr_ingrédients 
            ainsi qu'une liste "ingrédient" initialisé à vide. 
        '''
        if not nom_recette:
            raise ValueError
        if nbr_ingredients < 0:
            raise ValueError
        self.__nom_recette = nom_recette
        self.__nbr_ingredients = nbr_ingredients

        self.__ingredient = []

    @property
    def nom_recette(self) -> str:
        return self.__nom_recette

    @nom_recette.setter
    def nom_recette(self, nouveau_nom: str) -> None:
        if not nouveau_nom:
            raise ValueError("Le nom de la recette ne peut pas être vide.")
        self.__nom_recette = nouveau_nom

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
                raise ValueError(f"L'ingrédient {nom} est déjà dans la recette")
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


    def trouver_index_ingredient(self, nom : str) -> int:
        '''
        Retourne la position de l'ingrédient "nom" dans la liste ingredient.

        PRE:
            - nom est un string

        POST:
            - retourne l'index de l'ingrédient
            - il lève ValueError si l'ingrédient n'est pas dans la recette
        '''

        # Correction de enumerate() car pas vu en cours
        index = 0
        for i in self.__ingredient:
            if i.nom == nom:
                return index
            index += 1
        raise ValueError(f"L'ingrédient {nom} n'est pas dans la recette")

    

    def modifier_ingredient(self, nom_actuel : str, nouveau_nom  :str = None, nouveau_prix  :float = None, nouveau_paquets :int = None, nouveau_est_frais :bool = None) -> str:
        '''
        Modifie un ingrédient de la recette.
        Si un paramètre est laissé à None alors il ne modifie pas la valeur precendentes.

        PRE:
            - nom_actuel est le nom d'un ingrédient présent dans la recette
        POST:
            - l'ingrédient est remplacé par un nouvel objet Ingredient avec les valeurs mises à jour
            - il retourne un message de confirmation
            - il lève ValueError si une valeur est invalide ou si le nom est déjà utilisé alors la recette n'est pas modifiée
        '''
        index = self.trouver_index_ingredient(nom_actuel)
        
        if nouveau_nom == "": 
            raise ValueError("Le nom de l'ingrédient ne peut pas être vide.")
    
        nouvel_ingredient = Ingredient(nouveau_nom, nouveau_prix, nouveau_paquets, nouveau_est_frais)
        
        self.__ingredient[index] = nouvel_ingredient
        return f"L'ingrédient {nom_actuel} a bien été modifié"