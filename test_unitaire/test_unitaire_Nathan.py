import sys
import os
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Donner par IA car nous avions un problem de chemin.

from classe.classe_camp import Camp


class TestUnitaireCamp(unittest.TestCase):
    def test_affichage_variables(self):
        camp = Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=5, nb_pers_tranche=[2, 3, 5])
        self.assertEqual(camp.nb_jours, 3)
        self.assertEqual(camp.nb_personnes_total, 10)
        self.assertEqual(camp.budget, 150)
        self.assertEqual(camp.nb_pers_tranche, [2, 3, 5])
        self.assertEqual(camp.budget_jour_personne, 5)

    def test_portion_invalide(self):
        camp = Camp(nb_personnes_total=5, nb_pers_tranche=[])
        with self.assertRaises(ValueError):
            camp.calcule_portion()

        camp2 = Camp(nb_personnes_total=5, nb_pers_tranche=[-1, 2, 3])
        with self.assertRaises(ValueError):
            camp2.calcule_portion()
                
    def test_portion_valide(self):
        camp = Camp(nb_personnes_total=5, nb_pers_tranche=[2, 2, 1])
        portion = camp.calcule_portion()
        self.assertEqual(portion, 2 * 0.8 + 2 * 1 + 1 * 1.1)
    
    def test_creation_budget(self):
        camp = Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=5)
        self.assertEqual(camp.budget, 150)

        with self.assertRaises(ValueError):
            Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=-5)
        
        
        with self.assertRaises(ValueError):
            Camp(nb_jours=-3, nb_personnes_total=10, budget_jour_personne=5)

        
        with self.assertRaises(ValueError):
            Camp(nb_jours=3, nb_personnes_total=-10, budget_jour_personne=5)
        
    def test_deduire_cout(self):
        camp = Camp(nb_jours=3, nb_personnes_total=10, budget_jour_personne=5)
        with self.assertRaises(ValueError):
            camp.deduire_cout(-200)

        self.assertEqual(camp.deduire_cout(10), 140)

        self.assertEqual(camp.deduire_cout(140), 0)
    

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)

    

