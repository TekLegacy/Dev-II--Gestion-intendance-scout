import pytest

from classe.classe_recette import Recette


class TestModifierRecette:


    def test_renomme_la_recette(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        menu.modifier_recette("Pâtes", "Spaghettis")
        assert menu.all_recette[0].nom_recette == "Spaghettis"

    def test_modification_ne_renvoie_rien(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        assert menu.modifier_recette("Pâtes", "Spaghettis") is None

    def test_garde_les_autres_recettes(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        menu.all_recette.append(Recette("Riz", 1))
        menu.modifier_recette("Pâtes", "Spaghettis")
        assert [r.nom_recette for r in menu.all_recette] == ["Spaghettis", "Riz"]

    def test_recette_inexistante_leve_value_error_et_ne_modifie_pas_le_menu(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        with pytest.raises(ValueError):
            menu.modifier_recette("Riz", "Pain")
        assert [r.nom_recette for r in menu.all_recette] == ["Pâtes"]

    def test_menu_vide_leve_value_error(self, menu):
        with pytest.raises(ValueError):
            menu.modifier_recette("Pâtes", "Spaghettis")

    def test_nouveau_nom_vide_leve_value_error_et_ne_modifie_pas_la_recette(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        with pytest.raises(ValueError):
            menu.modifier_recette("Pâtes", "")
        assert menu.all_recette[0].nom_recette == "Pâtes"

    def test_nom_deja_utilise_leve_value_error_et_ne_modifie_pas_le_menu(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        menu.all_recette.append(Recette("Riz", 1))
        with pytest.raises(ValueError):
            menu.modifier_recette("Pâtes", "Riz")
        assert [r.nom_recette for r in menu.all_recette] == ["Pâtes", "Riz"]