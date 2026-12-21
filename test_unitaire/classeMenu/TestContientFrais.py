from classe.classe_recette import Recette


class TestContientFrais:
    def test_recette_avec_un_ingredient_frais(self, menu):
        r = Recette("Pâtes", 2)
        r.ajout_ingredient("pâtes", 2.0, 1, False)
        r.ajout_ingredient("fromage", 3.0, 1, True)
        assert menu.contient_frais(r) is True

    def test_recette_sans_ingredient_frais(self, menu):
        r = Recette("Riz", 1)
        r.ajout_ingredient("riz", 2.0, 1, False)
        r.ajout_ingredient("sel", 1.0, 1, False)
        assert menu.contient_frais(r) is False

    def test_recette_sans_ingredient_renvoie_false(self, menu):
        r = Recette("Vide", 1)
        assert menu.contient_frais(r) is False

    def test_ne_modifie_pas_la_recette(self, menu):
        r = Recette("Pâtes", 1)
        r.ajout_ingredient("pâtes", 2.0, 1, True)
        menu.contient_frais(r)
        assert len(r.ingredient) == 1
        assert r.ingredient[0].nom == "pâtes"
        assert r.ingredient[0].prix == 2.0
        assert r.ingredient[0].est_frais is True
