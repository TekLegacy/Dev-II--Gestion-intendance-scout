import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe.classe_camp import Camp


class TestUnitaireCamp(unittest.TestCase):

    def setUp(self):
        # Un camp neuf avant chaque test, pour que deduire_cout() ne modifie pas les autres tests
        self.camp = Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=5, nb_pers_tranche=[2, 3, 5])

    def test_affichage_variables(self):
        self.assertEqual(self.camp.nb_jours, 3)
        self.assertEqual(self.camp.nb_personnes_total, 10)
        self.assertEqual(self.camp.budget, 150)
        self.assertEqual(self.camp.nb_pers_tranche, [2, 3, 5])
        self.assertEqual(self.camp.budget_jour_personne, 5)

    def test_portion_invalide(self):
        camp_vide = Camp(nb_personnes_total=5, nb_pers_tranche=[])
        with self.assertRaises(ValueError):
            camp_vide.calcule_portion()

        camp_deux = Camp(nb_personnes_total=5, nb_pers_tranche=[2, 3])
        with self.assertRaises(ValueError):
            camp_deux.calcule_portion()

    def test_tranche_invalide(self):

        with self.assertRaises(ValueError) as erreur:
            Camp(nb_personnes_total=5, nb_pers_tranche=[-1, 2, 3])
        self.assertEqual(str(erreur.exception), "nb_pers_tranche")

        with self.assertRaises(ValueError) as erreur:
            Camp(nb_personnes_total=5, nb_pers_tranche=[1.5, 2, 3])
        self.assertEqual(str(erreur.exception), "nb_pers_tranche")

    def test_portion_valide(self):
        camp_local = Camp(nb_personnes_total=5, nb_pers_tranche=[2, 2, 1])
        portion = camp_local.calcule_portion()
        self.assertAlmostEqual(portion, 2 * 0.8 + 2 * 1 + 1 * 1.1)

    def test_creation_budget(self):
        self.assertEqual(self.camp.budget, 150)

    def test_creation_invalide(self):
        # Le message de l'erreur est utilisé par l'interface pour afficher le bon texte
        with self.assertRaises(ValueError) as erreur:
            Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=-5)
        self.assertEqual(str(erreur.exception), "budget_jour_personne")

        with self.assertRaises(ValueError) as erreur:
            Camp(nb_jours=-3, nb_personnes_total=10, budget_jour_personne=5)
        self.assertEqual(str(erreur.exception), "nb_jours")

        with self.assertRaises(ValueError) as erreur:
            Camp(nb_jours=3, nb_personnes_total=-10, budget_jour_personne=5)
        self.assertEqual(str(erreur.exception), "nb_personnes_total")

        with self.assertRaises(ValueError) as erreur:
            Camp(nb_jours=3, nb_personnes_total=0, budget_jour_personne=5)
        self.assertEqual(str(erreur.exception), "nb_personnes_total")

    def test_deduire_cout(self):
        with self.assertRaises(ValueError) as erreur:
            self.camp.deduire_cout(200)
        self.assertEqual(str(erreur.exception), "positif")
        self.assertEqual(self.camp.budget, 150)   

        self.assertEqual(self.camp.deduire_cout(10), 140)
        self.assertEqual(self.camp.deduire_cout(140), 0)

    def test_deduire_cout_negatif(self):
        with self.assertRaises(ValueError) as erreur:
            self.camp.deduire_cout(-5)
        self.assertEqual(str(erreur.exception), "negatif")


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)