"""Gestion de l'identité des clients de SoukConnect."""

from __future__ import annotations

import re

MOTIF_EMAIL = re.compile(
    r"[^@\s]+@[^@\s]+\.[a-z]{2,}",
    re.IGNORECASE,
)


class Client:
    """Acheteur particulier ou professionnel de SoukConnect."""

    def __init__(
        self,
        nom: str,
        email: str,
        ville: str,
        est_pro: bool = False,
    ):
        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Le nom du client est obligatoire")

        if not isinstance(email, str) or not MOTIF_EMAIL.fullmatch(email):
            raise ValueError(f"Adresse électronique invalide : {email!r}")

        self._nom = nom.strip()
        self._email = email.lower()
        self._ville = ville.strip()
        self._professionnel = est_pro

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    @property
    def ville(self) -> str:
        return self._ville

    def est_pro(self) -> bool:
        """Indique si le client est un acheteur professionnel."""
        return self._professionnel

    def __eq__(self, autre: object) -> bool:
        return isinstance(autre, Client) and self._email == autre._email

    def __hash__(self) -> int:
        return hash(self._email)

    def __repr__(self) -> str:
        return f"Client(nom={self._nom!r}, ville={self._ville!r})"

    def __str__(self) -> str:
        categorie = "Professionnel" if self.est_pro() else "Particulier"
        return f"{self._nom} — {categorie}"
