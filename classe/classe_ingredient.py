        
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
