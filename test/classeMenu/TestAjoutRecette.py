# test_ajout_recette.py
import pytest


class TestAjoutRecette:
    def test_ajout_retourne_message_de_confirmation(self, menu):
        msg = menu.ajout_recette("Pâtes", 2)
        assert msg == "La recette a bien été ajouté au menu"

    def test_ajout_ajoute_la_recette_au_menu(self, menu):
        menu.ajout_recette("Pâtes", 2)
        assert len(menu.all_recette) == 1
        assert menu.all_recette[0].nom_recette == "Pâtes"

    def test_ajout_garde_le_nombre_d_ingredients(self, menu):
        menu.ajout_recette("Pâtes", 3)
        assert menu.all_recette[0].nbr_ingredients == 3

    def test_doublon_leve_value_error(self, menu):
        menu.ajout_recette("Pâtes", 2)
        with pytest.raises(ValueError):
            menu.ajout_recette("Pâtes", 3)

    def test_doublon_ne_modifie_pas_le_menu(self, menu):
        menu.ajout_recette("Pâtes", 2)
        with pytest.raises(ValueError):
            menu.ajout_recette("Pâtes", 3)
        assert len(menu.all_recette) == 1

    def test_deux_recettes_differentes_sont_acceptees(self, menu):
        menu.ajout_recette("Pâtes", 2)
        menu.ajout_recette("Riz", 1)
        assert [r.nom_recette for r in menu.all_recette] == ["Pâtes", "Riz"]

