#toujour laisse le conftest.py car sinon python ne reconait pas le fichier global du dossier

import pytest
from classe.classe_menu import Menu


@pytest.fixture  # creation de l'objet menu vide
def menu():
    return Menu()