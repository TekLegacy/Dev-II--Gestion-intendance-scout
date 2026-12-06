import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe.classe_recette import Recette
from classe.classe_ingredient import Ingredient


recette = Recette("bolo", 2)

class TestUnitaireRecette(unittest.TestCase):
    def créationValide(self):
        
        self.assertEqual(recette.nom_recette, "bolo")
        self.assertEqual(recette.nbr_ingredients, 2)

    def testValeur(self):
        self.assertRaises(ValueError, Recette, "", 2)
        self.assertRaises(ValueError, Recette, "bolo", 0)
        self.assertRaises(ValueError, Recette, "pates", -5)

    def testAjoutIngredient(self):
        recette.ajout_ingredient("pates", 1.0, 1, False)
        recette.ajout_ingredient("bolo", 2.0, 1, True)
        self.assertEqual(recette.ingredient[0].nom, "pates")
        self.assertEqual(recette.ingredient[0].prix, 1.0)
        self.assertEqual(recette.ingredient[0].paquets, 1)
        self.assertEqual(recette.ingredient[0].est_frais, False)

        self.assertEqual(recette.ingredient[1].nom, "bolo")
        self.assertEqual(recette.ingredient[1].prix, 2.0)
        self.assertEqual(recette.ingredient[1].paquets, 1)
        self.assertEqual(recette.ingredient[1].est_frais, True)

        self.assertEqual(len(recette.ingredient), 2)

    def testSupprimerIngredient(self):
        recette.supprimer_ingredient("pates")
        self.assertNotEqual(recette.ingredient[0].nom, "pates")
        self.assertEqual(recette.ingredient[0].nom, "bolo")
        self.assertEqual(len(recette.ingredient), 1)

        self.assertRaises(ValueError, recette.supprimer_ingredient, "sauce")

        recette.supprimer_ingredient("bolo")
        self.assertEqual(len(recette.ingredient), 0)

        self.assertRaises(ValueError, recette.supprimer_ingredient, "exemple")

        
        


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)