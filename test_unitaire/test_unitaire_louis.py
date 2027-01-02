import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe.classe_recette import Recette
from classe.classe_ingredient import Ingredient


recette = Recette("bolo", 2)

class TestUnitaireRecette(unittest.TestCase):
    def création_valide(self):
        self.assertEqual(recette.nom_recette, "bolo")
        self.assertEqual(recette.nbr_ingredients, 2)

    def test_valeur(self):
        self.assertRaises(ValueError, Recette, "", 2)
        self.assertRaises(ValueError, Recette, "pates", -5)

    def test_ajout_ingredient(self):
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

        self.assertRaises(ValueError, recette.ajout_ingredient, "pates", 1.0, 1, False)

    def test_supprimer_ingredient(self):
        recette.supprimer_ingredient("pates")
        self.assertNotEqual(recette.ingredient[0].nom, "pates")
        self.assertEqual(recette.ingredient[0].nom, "bolo")
        self.assertEqual(len(recette.ingredient), 1)

        self.assertEqual(recette.supprimer_ingredient("sauce"), None)

        recette.supprimer_ingredient("bolo")
        self.assertEqual(len(recette.ingredient), 0)

        self.assertRaises(ValueError, recette.supprimer_ingredient, "exemple")

    def test_trouver_index_ingredient(self):
        recette.ajout_ingredient("pates", 1.0, 1, False)
        recette.ajout_ingredient("bolo", 2.0, 1, True)
        recette.ajout_ingredient("sauce", 1.5, 1, True)
        recette.ajout_ingredient("fromage", 1.0, 1, True)
        recette.ajout_ingredient("légumes", 2.0, 1, True)

        self.assertEqual(recette.trouver_index_ingredient("pates"), 0)
        self.assertEqual(recette.trouver_index_ingredient("sauce"), 2)
        self.assertEqual(recette.trouver_index_ingredient("légumes"), len(recette.ingredient) - 1)

        self.assertRaises(ValueError, recette.trouver_index_ingredient, "burger")

    def test_modifier_ingredient(self):
        self.assertRaises(ValueError, recette.modifier_ingredient, "bolo", nouveau_nom = "")
        index = recette.trouver_index_ingredient("bolo")
        recette.modifier_ingredient("bolo", nouveau_prix=2.5, nouveau_paquets=2, nouveau_est_frais=False)
        self.assertEqual(recette.ingredient[index].prix, 2.5)
        self.assertEqual(recette.ingredient[index].nom, "bolo")
        self.assertEqual(recette.ingredient[index].paquets, 2)
        self.assertEqual(recette.ingredient[index].est_frais, False)




        
        


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)