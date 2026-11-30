# toujour mettre test en min pour que ça fonctionne


class TestInit:
    def test_menu_est_vide_a_la_creation(self, menu):
        assert menu.all_recette == []

    def test_str_menu_vide(self, menu):
        assert str(menu) == "Le menu contient 0 recettes"

    def test_all_recette_est_une_liste(self, menu):
        assert isinstance(menu.all_recette, list)

