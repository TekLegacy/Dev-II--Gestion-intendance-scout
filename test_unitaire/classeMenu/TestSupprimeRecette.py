import pytest


class TestSupprimeRecette:
    def test_suppression_retourne_bien_un_message_de_confirmation(self, menu):
        menu.ajout_recette("Pâtes", 2)
        msg = menu.supprime_recette("Pâtes")
        assert msg == "La recette a bien ete supprime de la liste"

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
