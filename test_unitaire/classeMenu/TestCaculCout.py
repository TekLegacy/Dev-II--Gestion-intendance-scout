# mettre le import recette sur le fichier cofig  ne sert a rien vu que c'est pas utilisé
import pytest

from classe.classe_recette import Recette


class TestCalculCout:
    def test_recette_sans_ingredient_coute_zero(self, menu):
        r = Recette("vide", 1)
        assert menu.calcul_cout(r) == 0

    def test_un_ingredient_prix_fois_paquets(self, menu):
        r = Recette("Pâtes", 1)
        r.ajout_ingredient("pâtes", 2.0, 3, False)
        assert menu.calcul_cout(r) == pytest.approx(6.0)

    def test_plusieur_ingredient_sommes(self, menu):
        r = Recette("Pâtes", 2)
        r.ajout_ingredient("pâtes", 1.5, 2, False)    # prixTotal = 1.5 * 2 = 3.0
        r.ajout_ingredient("fromage", 3.0, 1, True)   # prixTotal = 3.0 * 1 = 3.0
        assert menu.calcul_cout(r) == pytest.approx(6.0)

    def test_calcul_ne_modifie_pas_la_recette(self, menu):
        r = Recette("Pâtes", 1)
        r.ajout_ingredient("pâtes", 2.0, 3, False)
        menu.calcul_cout(r)
        assert len(r.ingredient) == 1
        assert r.ingredient[0].nom == "pâtes"
        assert r.ingredient[0].prix == 2.0
        assert r.ingredient[0].paquets == 3
        assert menu.calcul_cout(r) == pytest.approx(6.0)
