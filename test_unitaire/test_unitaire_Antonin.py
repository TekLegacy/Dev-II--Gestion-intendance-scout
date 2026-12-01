import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe import Ingredient, Menu
import unittest


class TestUnitaireIngredient(unittest.TestCase):
    def  test_valide(self):
        ing = Ingredient("Tomate", 5.0, 2, True)

        self.assertEqual(ing.nom, "Tomate")
        self.assertEqual(ing.prix, 5.0)
        self.assertEqual(ing.paquets, 2)
        self.assertTrue(ing.est_frais)

    def test_nom_vide(self):
        self.assertRaises(ValueError, Ingredient, "", 5.0, 2, True)

    def test_prix_negatif(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", -5.0, 2, True)

    def test_prix_zero(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", 0.0, 2, True)

#Redondant ? 
    def test_prix_limite_zero_vers_negatif(self):
            self.assertRaises(ValueError, Ingredient, "Tomate", -1.0 , 2, True)

    def test_prix_limite_zero_vers_positif(self):
                self.assertEqual(Ingredient("Tomate", 1.0, 2, True).prix, 1.0)
                #IA afin de savoir commentfaire pour virifier que le prix etait bien de 1.0, je ne savait pas que je pouvais utiliser le .prix dans le assertEqual. 

# faire les borne ? 

    def test_paquets_negatif(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", 5.0, -2, True)

    def test_paquets_zero(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", 5.0, 0, True)

# Veux il verifier les setter ??   


class TestUnitaireMenuAjoutRecette(unittest.TestCase):

    def test_ajout_recette_nom_invalide(self):
        menu = Menu()
        self.assertRaises(ValueError, menu.ajout_recette, "", 10.0)

    def test_ajout_recette_nbr_ingredient_invalide(self):
        menu = Menu()
        self.assertRaises(ValueError, menu.ajout_recette, "Recette1", -5.0)
        self.assertRaises(ValueError, menu.ajout_recette, "Recette2", 0.0) 

    def test_ajout_recette_nom_existant(self):
        menu = Menu()
        menu.ajout_recette("Recette1", 5)
        self.assertRaises(ValueError, menu.ajout_recette, "Recette1", 10)

    def test_ajout_recette_valide(self):
        menu = Menu()
        menu.ajout_recette("Recette1", 5)
        self.assertEqual(menu.all_recette[0].nom_recette, "Recette1")
        self.assertEqual(menu.all_recette[0].nbr_ingredients, 5)


class TestUnitaireCalculQuantite(unittest.TestCase):

    def test_calcul_quantite_nombre_personnes_invalide(self):
        menu = Menu()
        menu.ajout_recette("Recette1", 2)
        recette = menu.all_recette[0]
        recette.ajout_ingredient("Tomate", 5.0, 2, True)
        self.assertRaises(ValueError, menu.calcul_quantite, recette, 0) #0 personne 
        self.assertRaises(ValueError, menu.calcul_quantite, recette, -3) # nombre de personne negatif

    def test_calcul_quantite_valide(self):
        menu = Menu()
        menu.ajout_recette("Recette1", 2)
        recette = menu.all_recette[0]
        recette.ajout_ingredient("Tomate", 5.0, 2, True)
        self.assertEqual(menu.calcul_quantite(recette, 3), {"Tomate": 6} )  # 2 * 3 = 6 


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
       
