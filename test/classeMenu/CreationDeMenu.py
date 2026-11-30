import pytest
from classe import Menu


@pytest.fixture  # creation de l'objet menu vide
def menu():
    return Menu()