"""Tests supplémentaires de l'identité des clients."""

import pytest

from soukconnect.client import Client


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_obligatoire(nom):
    with pytest.raises(ValueError):
        Client(nom, "client@example.ma", "Fès")


def test_normalisation_des_informations():
    client = Client(
        "  Client Test  ",
        "CLIENT@EXAMPLE.MA",
        "  Casablanca  ",
    )

    assert client.nom == "Client Test"
    assert client.email == "client@example.ma"
    assert client.ville == "Casablanca"


def test_client_professionnel():
    client = Client(
        "Boutique Atlas",
        "boutique@example.ma",
        "Marrakech",
        est_pro=True,
    )

    assert client.est_pro() is True


def test_email_en_lecture_seule():
    client = Client("Client Test", "client@example.ma", "Fès")

    with pytest.raises(AttributeError):
        client.email = "autre@example.ma"


def test_hash_identique_pour_meme_identite():
    premier = Client("Client A", "client@example.ma", "Rabat")
    second = Client("Client B", "CLIENT@EXAMPLE.MA", "Fès")

    assert premier == second
    assert hash(premier) == hash(second)
    assert len({premier, second}) == 1


def test_clients_distincts():
    premier = Client("Client A", "a@example.ma", "Rabat")
    second = Client("Client B", "b@example.ma", "Rabat")

    assert premier != second
