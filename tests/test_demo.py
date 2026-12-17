"""Tests du scenario de demonstration SoukConnect."""

from soukconnect import demo


def test_le_scenario_de_demonstration_s_execute(capsys):
    demo.main()
    sortie = capsys.readouterr().out

    assert "payée" in sortie
    assert "Total     : 423,80 DH" in sortie


def test_demonstration_reservation_stock(capsys):
    demo.main()
    sortie = capsys.readouterr().out

    assert "Stock restant d'huile : 18" in sortie
    assert "Stock restant d'amlou : 11" in sortie


def test_demonstration_panier_vide(capsys):
    demo.main()
    sortie = capsys.readouterr().out

    assert "Panier vide : Oui" in sortie
    assert "Historique : en attente de paiement -> payée" in sortie
