import pytest

from classe.classe_recette import Recette


class TestTrouverRecette:

    def test_retourne_la_bonne_recette_trouvee(self, menu):
        rec2Pates = Recette("Pâtes", 2)
        menu.all_recette.append(rec2Pates)
        assert menu.trouver_recette("Pâtes") is rec2Pates

    def test_retourne_la_bonne_recette_parmi_plusieurs_recette(self, menu):
        riz1 = Recette("Riz", 1)
        menu.all_recette.append(Recette("Pâtes", 2))
        menu.all_recette.append(riz1)
        assert menu.trouver_recette("Riz") is riz1

    def test_recette_inexistante_leve_value_error(self, menu):
        menu.all_recette.append(Recette("Pâtes", 2))
        with pytest.raises(ValueError):
            menu.trouver_recette("Riz")

    def test_menu_vide_leve_value_error(self, menu):
        with pytest.raises(ValueError):
            menu.trouver_recette("Pâtes")