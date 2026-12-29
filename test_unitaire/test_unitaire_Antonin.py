import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe.classe_menu import Menu
from classe.classe_ingredient import Ingredient 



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


    def test_paquets_negatif(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", 5.0, -2, True)

    def test_paquets_zero(self):
        self.assertRaises(ValueError, Ingredient, "Tomate", 5.0, 0, True)

    def test_paquets_virgule(self):
        ing = Ingredient("Tomate", 5.0, 0.5, True)
        
        self.assertEqual(ing.nom, "Tomate")
        self.assertEqual(ing.prix, 5.0)
        self.assertEqual(ing.paquets, 0.5)
        self.assertTrue(ing.est_frais)

    def test_paquets_un(self):
        ing = Ingredient("Tomate", 5.0, 1, True)

        self.assertEqual(ing.nom, "Tomate")
        self.assertEqual(ing.prix, 5.0)
        self.assertEqual(ing.paquets, 1)
        self.assertTrue(ing.est_frais)

    def test_prix_un(self):
        ing = Ingredient("Tomate", 1.0, 2, True)

        self.assertEqual(ing.nom, "Tomate")
        self.assertEqual(ing.prix, 1.0)
        self.assertEqual(ing.paquets, 2)
        self.assertTrue(ing.est_frais)


class TestUnitaireMenuAjoutRecette(unittest.TestCase):

    def test_ajout_recette_nom_vide(self):
        menu = Menu()
        self.assertRaises(ValueError, menu.ajout_recette, "", 1)
        self.assertEqual(len(menu.all_recette), 0)

    def test_ajout_recette_nom_non_str(self):
        menu = Menu()
        self.assertRaises(ValueError, menu.ajout_recette, 2, 1)
        self.assertEqual(len(menu.all_recette), 0)

    def test_ajout_recette_nbr_ingredient_negatif(self):
        menu = Menu()
        self.assertRaises(ValueError, menu.ajout_recette, "hachis Parmentier", -1)
        self.assertEqual(len(menu.all_recette), 0)

    def test_ajout_recette_nbr_ingredient_zero(self):
        menu = Menu()
        menu.ajout_recette("hachis Parmentier", 0)
        self.assertEqual(menu.all_recette[0].nom_recette, "hachis Parmentier")
        self.assertEqual(len(menu.all_recette), 1)

    def test_ajout_recette_nom_existant(self):
        menu = Menu()
        menu.ajout_recette("burger", 2)
        self.assertRaises(ValueError, menu.ajout_recette, "burger", 2)
        self.assertEqual(len(menu.all_recette), 1)

    def test_ajout_recette_valide(self):
        menu = Menu()
        menu.ajout_recette("hachis Parmentier", 2)
        self.assertEqual(menu.all_recette[0].nom_recette, "hachis Parmentier")
        self.assertEqual(menu.all_recette[0].nbr_ingredients, 2)


class TestUnitaireCalculQuantite(unittest.TestCase):

    def test_calcul_quantite_valide(self):
        menu = Menu()
        menu.ajout_recette("Pate Bolognaise", 2)
        recette = menu.all_recette[0]
        recette.ajout_ingredient("Carotte", 5.0, 2, True)
        recette.ajout_ingredient("Tomate", 5.0, 4, True)
        print(menu.calcul_quantite(recette, 4))
                   
        self.assertEqual(menu.calcul_quantite(recette, 4), {recette.ingredient[0]: 8, recette.ingredient[1]: 16} )

    def test_calcul_quantite_arrondi_vers_haut(self):
        menu = Menu()
        menu.ajout_recette("Pate Bolognaise", 1)
        recette = menu.all_recette[0]
        recette.ajout_ingredient("ognion", 5.0, 0.5, True)

        self.assertEqual(menu.calcul_quantite(recette, 3), {recette.ingredient[0]: 2})

    def test_calcul_quantite_recette_sans_ingredeint(self):
         menu = Menu()
         menu.ajout_recette("Pate Bolognaise", 0)
         recette = menu.all_recette[0]

         self.assertEqual(menu.calcul_quantite(recette, 4), {})   

    def test_calcul_quantite_nombre_personnes_invalide(self):
        menu = Menu()
        menu.ajout_recette("Pate Bolognaise", 2)
        recette = menu.all_recette[0]
        recette.ajout_ingredient("Carotte", 5.0, 2, True)
        recette.ajout_ingredient("Tomate", 5.0, 4, True)

        self.assertRaises(ValueError, menu.calcul_quantite, recette, 0) #0 personne 
        self.assertRaises(ValueError, menu.calcul_quantite, recette, -3) # nombre de personne negatif

    def test_calcul_quantite_recette_none(self):
        menu = Menu()

        self.assertRaises(ValueError, menu.calcul_quantite, None, 4)


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
       
