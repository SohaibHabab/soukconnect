"""Exceptions métier du domaine SoukConnect."""


class ErreurSoukConnect(Exception):  # noqa: N818
    """Classe mère des exceptions métier."""


class StockInsuffisant(ErreurSoukConnect):
    """La quantité demandée dépasse le stock disponible."""

    def __init__(self, sku: str, demande: int, disponible: int):
        self.sku = sku
        self.demande = demande
        self.disponible = disponible

        super().__init__(
            f"Stock insuffisant pour {sku} : {demande} demandé(s), {disponible} disponible(s)"
        )


class QuantiteInvalide(ErreurSoukConnect):
    """La quantité ne respecte pas les règles métier."""


class PanierVide(ErreurSoukConnect):
    """Une commande ne peut pas être créée depuis un panier vide."""


class TransitionInterdite(ErreurSoukConnect):
    """L'action demandée est incompatible avec le statut actuel."""


class PaiementRefuse(ErreurSoukConnect):
    """Le moyen de paiement a refusé la transaction."""


class CodePromoInvalide(ErreurSoukConnect):
    """Le code promotionnel ne peut pas être appliqué à cet achat."""
