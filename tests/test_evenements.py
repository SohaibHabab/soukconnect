from soukconnect.evenements import Evenements


def test_publication_sans_abonne():
    bus = Evenements()
    bus.publier("creation", 1)


def test_transmission_de_la_donnee():
    bus = Evenements()
    recus = []
    bus.abonner("creation", recus.append)
    donnee = {"id": 42}

    bus.publier("creation", donnee)

    assert recus == [donnee]


def test_ordre_inscription_des_abonnes():
    bus = Evenements()
    appels = []
    bus.abonner("creation", lambda valeur: appels.append(("premier", valeur)))
    bus.abonner("creation", lambda valeur: appels.append(("second", valeur)))

    bus.publier("creation", 42)

    assert appels == [("premier", 42), ("second", 42)]


def test_evenements_distincts():
    bus = Evenements()
    creations, suppressions = [], []
    bus.abonner("creation", creations.append)
    bus.abonner("suppression", suppressions.append)

    bus.publier("creation", 42)
    bus.publier("suppression", 7)

    assert creations == [42]
    assert suppressions == [7]


def test_abonnements_independants_entre_instances():
    premier, second = Evenements(), Evenements()
    recus_premier, recus_second = [], []
    premier.abonner("creation", recus_premier.append)
    second.abonner("creation", recus_second.append)

    premier.publier("creation", 42)
    second.publier("creation", 7)

    assert recus_premier == [42]
    assert recus_second == [7]
