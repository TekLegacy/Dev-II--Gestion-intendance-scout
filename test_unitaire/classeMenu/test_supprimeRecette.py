import pytest


class TestSupprimeRecette:

    def test_suppression_ne_renvoie_rien(self, menu):
        menu.ajout_recette("Pâtes", 2)
        assert menu.supprime_recette("Pâtes") is None

    def test_suppression_retire_la_recette(self, menu):
        menu.ajout_recette("Pâtes", 2)
        menu.supprime_recette("Pâtes")
        assert menu.all_recette == []

    def test_suppression_garde_les_autres_recettes(self, menu):
        menu.ajout_recette("Pâtes", 2)
        menu.ajout_recette("Riz", 1)
        menu.supprime_recette("Pâtes")
        assert [r.nom_recette for r in menu.all_recette] == ["Riz"]

    def test_recette_inexistante_leve_value_error(self, menu):
        menu.ajout_recette("Pâtes", 2)
        with pytest.raises(ValueError):
            menu.supprime_recette("Riz")

    def test_recette_inexistante_ne_modifie_pas_le_menu(self, menu):
        menu.ajout_recette("Pâtes", 2)
        with pytest.raises(ValueError):
            menu.supprime_recette("Riz")
        assert len(menu.all_recette) == 1
    
    def test_menu_vide_leve_value_error(self, menu):
        with pytest.raises(ValueError):
            menu.supprime_recette("Pâtes")
