// Interface du TP8 : appelle l'API REST avec fetch, sans framework.
// Sécurité : on n'utilise jamais innerHTML avec des données (risque XSS) ; seulement textContent.

const API = "/api/v1";
const CLE_PANIER = "soukconnect.panierId";

const formaterDH = (centimes) =>
  (centimes / 100).toLocaleString("fr-FR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " DH";

function element(balise, texte = "", classe = "") {
  const noeud = document.createElement(balise);
  if (texte) noeud.textContent = texte;
  if (classe) noeud.className = classe;
  return noeud;
}

const parId = (id) => document.getElementById(id);

async function appeler(chemin, options = {}) {
  let reponse;
  try {
    reponse = await fetch(API + chemin, {
      headers: { "Content-Type": "application/json" },
      signal: AbortSignal.timeout(15000),
      ...options,
    });
  } catch {
    throw new Error("Connexion interrompue. Vérifiez votre réseau.");
  }
  // Toutes les opérations de cette page attendent un DTO, même le retrait de ligne.
  const donnees = reponse.status === 204 ? null : await reponse.json().catch(() => null);
  if (!reponse.ok) {
    const messages = {
      400: "Requête invalide. Vérifiez votre saisie et votre panier.",
      402: "Paiement refusé. Essayez un autre moyen de paiement.",
      403: "Accès refusé.",
      404: "Ressource introuvable.",
      409: "Stock insuffisant ou panier en conflit. Vérifiez les quantités.",
      422: Array.isArray(donnees?.detail) ? "Saisie invalide. Vérifiez les champs." : "Données invalides.",
    };
    // Ne pas refléter dans la page une valeur privée ou une trace de la passerelle.
    const erreur = new Error(messages[reponse.status] ?? "Service indisponible. Réessayez plus tard.");
    erreur.statut = reponse.status;
    throw erreur;
  }
  if (!donnees) throw new Error("Réponse du serveur vide ou illisible.");
  return donnees;
}

function afficherMessage(id, texte, estErreur = false) {
  const zone = document.getElementById(id);
  zone.textContent = texte;
  zone.classList.toggle("erreur", estErreur);
}

// --- Panier : identifiant gardé dans le navigateur ---------------------------------------
function lirePanierId() {
  try { return localStorage.getItem(CLE_PANIER); } catch { return null; }
}
function ecrirePanierId(id) {
  try { localStorage.setItem(CLE_PANIER, id); } catch { /* navigation privée : on continue */ }
}

let courant = null;
let occupe = false;
let aRelire = false;

function synchroniserBoutons() {
  const bloquer = occupe || aRelire || !courant;
  for (const bouton of document.querySelectorAll("#produits button, #lignes-panier button")) {
    bouton.disabled = bloquer || bouton.dataset.indisponible === "oui";
  }
  parId("form-commande").querySelector("button").disabled = bloquer || !courant.nombre_articles;
  parId("relire").hidden = !aRelire || occupe;
}

async function operation(action, zone = "message-panier") {
  if (occupe) return;
  occupe = true;
  synchroniserBoutons();
  afficherMessage(zone, "En cours…");
  try {
    await action();
  } catch (erreur) {
    const incertain = !erreur.statut || erreur.statut >= 500;
    aRelire = !courant || incertain || erreur.statut === 404;
    const avertissement = incertain && zone === "message-commande"
      ? " Résultat incertain. Vérifiez le panier avant toute nouvelle commande." : "";
    afficherMessage(zone, erreur.message + avertissement, true);
  } finally {
    occupe = false;
    synchroniserBoutons();
  }
}

async function restaurerPanier() {
  const id = courant?.id ?? lirePanierId();
  if (id) {
    try {
      afficherPanier(await appeler(`/paniers/${encodeURIComponent(id)}`), id);
      afficherMessage("message-panier", "");
      return;
    } catch (erreur) {
      if (erreur.statut !== 404) throw erreur;
    }
  }
  const panier = await appeler("/paniers", { method: "POST" });
  afficherPanier(panier, null);
  ecrirePanierId(panier.id);
  afficherMessage("message-panier", id ? "Panier expiré. Un nouveau panier a été créé." : "");
}

function ligneValide(ligne) {
  return typeof ligne?.sku === "string" && typeof ligne.nom === "string"
    && Number.isSafeInteger(ligne.quantite) && ligne.quantite > 0
    && Number.isSafeInteger(ligne.prix) && ligne.prix >= 0
    && Number.isSafeInteger(ligne.sous_total) && ligne.sous_total === ligne.quantite * ligne.prix;
}

function afficherPanier(panier, attendu = courant?.id) {
  if (typeof panier?.id !== "string" || !panier.id || (attendu && panier.id !== attendu)
      || !Array.isArray(panier.lignes)
      || !panier.lignes.every(ligneValide)
      || !Number.isSafeInteger(panier.nombre_articles)
      || panier.nombre_articles !== panier.lignes.reduce((n, ligne) => n + ligne.quantite, 0)
      || !Number.isSafeInteger(panier.sous_total)
      || panier.sous_total !== panier.lignes.reduce((n, ligne) => n + ligne.sous_total, 0)) {
    throw new Error("Réponse du panier invalide. Actualisez le panier pour vérifier son état.");
  }
  const liste = document.createDocumentFragment();
  const total = formaterDH(panier.sous_total);
  if (panier.lignes.length === 0) liste.append(element("li", "Votre panier est vide."));
  for (const ligne of panier.lignes) {
    const item = element("li");
    item.append(element("span", `${ligne.quantite} × ${ligne.nom} · ${formaterDH(ligne.sous_total)}`));
    const bouton = element("button", "Retirer");
    bouton.type = "button";
    bouton.setAttribute("aria-label", `Retirer ${ligne.nom}`);
    bouton.addEventListener("click", () => operation(async () => {
      afficherPanier(await appeler(`/paniers/${panier.id}/lignes/${encodeURIComponent(ligne.sku)}`, { method: "DELETE" }));
      afficherMessage("message-panier", "Ligne retirée.");
    }));
    item.append(bouton);
    liste.append(item);
  }
  parId("lignes-panier").replaceChildren(liste);
  parId("compteur").textContent = `(${panier.nombre_articles})`;
  parId("sous-total").textContent = total;
  courant = panier;
  aRelire = false;
}

// --- Catalogue -------------------------------------------------------------------------------
function carteProduit(produit) {
  const carte = element("li", "", "carte");
  carte.append(element("h3", produit.nom));
  carte.append(element("p", produit.cooperative ?? "", "cooperative"));
  carte.append(element("p", formaterDH(produit.prix), "prix"));
  const delai = produit.delai_livraison_jours;
  const libelles = {
    en_stock: `En stock : ${produit.stock}`,
    sur_mesure: "Sur mesure",
    numerique: "Accès en ligne",
  };
  const duree = delai ? `${delai} jour${delai > 1 ? "s" : ""}` : "immédiat";
  carte.append(element("span", `${libelles[produit.type]} · ${duree}`, "badge"));
  const bouton = element("button", produit.disponible ? "Ajouter au panier" : "Indisponible");
  bouton.type = "button";
  bouton.dataset.indisponible = produit.disponible ? "non" : "oui";
  bouton.addEventListener("click", () => operation(async () => {
    const corps = JSON.stringify({ sku: produit.sku, quantite: 1 });
    afficherPanier(await appeler(`/paniers/${courant.id}/lignes`, { method: "POST", body: corps }));
    afficherMessage("message-panier", "");
    afficherMessage("message-catalogue", `${produit.nom} ajouté au panier.`);
  }, "message-catalogue"));
  carte.append(bouton);
  return carte;
}

let derniersFiltres = {};
let recherche = 0;

async function chargerProduits(filtres = derniersFiltres) {
  const numero = ++recherche;
  derniersFiltres = filtres;
  const parametres = new URLSearchParams();
  if (filtres.q) parametres.set("q", filtres.q);
  if (filtres.categorie) parametres.set("categorie", filtres.categorie);
  for (const cle of ["prixMin", "prixMax"]) {
    if (filtres[cle]) parametres.set(cle, String(Math.round(Number(filtres[cle]) * 100)));
  }
  afficherMessage("message-catalogue", "Chargement…");
  parId("produits").replaceChildren();
  try {
    const produits = await appeler(`/produits?${parametres}`);
    if (numero !== recherche) return;
    parId("produits").replaceChildren(...produits.map(carteProduit));
    synchroniserBoutons();
    afficherMessage("message-catalogue", produits.length ? "" : "Aucun produit ne correspond.");
  } catch (erreur) {
    if (numero === recherche) afficherMessage("message-catalogue", erreur.message, true);
  }
}

async function chargerCategories() {
  const racine = await appeler("/categories");
  const select = document.querySelector("select[name=categorie]");
  const parcourir = (noeud, niveau) => {
    for (const enfant of noeud.enfants) {
      const option = element("option", `${"— ".repeat(niveau)}${enfant.nom} (${enfant.nombre_produits})`);
      option.value = enfant.nom;
      select.append(option);
      parcourir(enfant, niveau + 1);
    }
  };
  parcourir(racine, 0);
}

// --- Commande et assistant -----------------------------------------------------------------
function brancherCommande() {
  const moyen = parId("moyen");
  function afficherChamps() {
    for (const [id, valeur] of [["champ-carte", "carte"], ["champ-telephone", "mobile"]]) {
      const champ = parId(id);
      const saisie = champ.querySelector("input");
      saisie.disabled = champ.hidden = moyen.value !== valeur;
      if (champ.hidden) saisie.value = "";
    }
  }
  afficherChamps();
  moyen.addEventListener("change", afficherChamps);
  parId("form-commande").addEventListener("submit", (evenement) => {
    evenement.preventDefault();
    if (occupe || aRelire || !courant?.nombre_articles) return;
    const corps = Object.fromEntries(new FormData(evenement.target));
    corps.panier_id = courant.id;
    for (const champ of evenement.target.querySelectorAll("input")) champ.value = "";
    operation(async () => {
      const commande = await appeler("/commandes", { method: "POST", body: JSON.stringify(corps) });
      if (!commande.numero || !commande.statut || !Number.isInteger(commande.total)
          || !Number.isInteger(commande.delai_livraison_jours)) {
        throw new Error("Confirmation de commande incomplète.");
      }
      const delai = commande.delai_livraison_jours;
      const livraison = delai ? `livraison estimée sous ${delai} jours` : "accès immédiat";
      afficherMessage("message-commande", `Commande ${commande.numero} ${commande.statut} · total ${formaterDH(commande.total)} · ${livraison}.`);
      // Un échec de relecture ne remet pas en cause le 201 déjà reçu.
      try {
        await restaurerPanier();
      } catch (erreur) {
        aRelire = true;
        afficherMessage("message-panier", "Panier à actualiser. " + erreur.message, true);
      }
      await chargerProduits();
    }, "message-commande");
  });
}

function brancherAssistant() {
  let demande = 0;
  parId("form-assistant").addEventListener("submit", async (evenement) => {
    evenement.preventDefault();
    const numero = ++demande;
    const zone = parId("reponse-assistant");
    const question = new FormData(evenement.target).get("question").trim();
    if ([...question].length < 3 || [...question].length > 300) {
      zone.replaceChildren(element("p", "Saisissez une question de 3 à 300 caractères.", "message erreur"));
      return;
    }
    zone.replaceChildren(element("strong", question), element("p", "Recherche dans les documents de la boutique…"));
    try {
      const reponse = await appeler("/assistant/questions", { method: "POST", body: JSON.stringify({ question }) });
      if (numero !== demande) return;
      const sources = reponse.sources.length ? `Sources : ${reponse.sources.join(" ; ")}` : "";
      zone.replaceChildren(element("strong", question), element("p", reponse.reponse), element("p", sources, "sources"));
    } catch (erreur) {
      if (numero === demande) zone.replaceChildren(element("strong", question), element("p", erreur.message, "message erreur"));
    }
  });
}

parId("filtres").addEventListener("submit", (evenement) => {
  evenement.preventDefault();
  chargerProduits(Object.fromEntries(new FormData(evenement.target)));
});
parId("filtres").addEventListener("reset", () => chargerProduits({}));
parId("relire").addEventListener("click", () => operation(async () => {
  await restaurerPanier();
  await chargerProduits();
}));
brancherCommande();
brancherAssistant();
chargerCategories().catch((erreur) => afficherMessage("message-categories", "Catégories indisponibles. " + erreur.message, true));
chargerProduits();
operation(restaurerPanier);
