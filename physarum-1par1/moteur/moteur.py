#!/usr/bin/env python3
"""Moteur de scoring Physarum pour la boutique 1par1.fr.

Chaque chemin vers une vente est un « tube » (un canal, un pseudopode de contenu,
une source de nourriture). Chaque semaine :

    conductance <- conductance + ALPHA * nourriture_de_la_semaine - GAMMA * conductance

Ce qui nourrit s'épaissit, ce qui ne nourrit pas s'atrophie tout seul. Les
décisions (couper / garder / doubler) appliquent les seuils gravés dans
tubes.json, qui ne bougent jamais pendant un test.

Utilisation :
    python3 moteur.py                      # rapport à la date du jour
    python3 moteur.py --date 2026-12-07    # rapport à une date donnée
    python3 moteur.py --ecrire             # écrit aussi memoire/decision-AAAA-MM-JJ.md

Aucune dépendance : bibliothèque standard Python 3.8+.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
from dataclasses import dataclass, field
from pathlib import Path

ICI = Path(__file__).resolve().parent
MEMOIRE = ICI.parent / "memoire"

# Valeur nutritive de chaque signal (ordre de SYSTEME.md : la vente nourrit le plus,
# la vue seule ne nourrit pas). Boutique fermée (pré-ouverture) : la nourriture qui
# compte est l'inscrit à la liste d'attente, un acheteur probable du Jour J.
NOURRITURE = {
    "ventes": 100.0,
    "inscrits": 50.0,
    "caisses": 30.0,
    "paniers": 20.0,
    "clics": 5.0,
    "abonnes": 3.0,
    "partages": 2.0,
    "commentaires": 1.0,
    "vues": 0.0,
}
COLONNES = ["publications", "vues", "clics", "partages", "commentaires",
            "paniers", "caisses", "ventes", "ca", "marge", "inscrits", "abonnes"]

OBJECTIF_ADULTE = 300000.0
PRIX_SWEAT = 69.90

# Stades du blob : (CA cumulé minimum en €, nom, bras actifs autorisés).
# Les seuils en ventes de SYSTEME.md sont convertis à 69,90 € le sweat.
STADES = [
    (0.0, "Spore", 3),
    (0.01, "Jeune plasmode", 4),
    (7000.0, "Plasmode", 6),
    (25000.0, "Réseau", 10),
    (300000.0, "Adulte", 10),
]

DECISIONS = {
    "a_lancer": "À LANCER",
    "trop_tot": "TROP TÔT — garder",
    "doubler": "DOUBLER — décliner ×3",
    "garder": "GARDER",
    "reduire": "RÉDUIRE au plancher",
    "couper": "COUPER — rétracter",
}


@dataclass
class Tube:
    id: str
    nom: str
    groupe: str
    debut: dt.date | None
    seuils: dict
    cumul: dict = field(default_factory=lambda: {c: 0.0 for c in COLONNES})
    semaine: dict = field(default_factory=lambda: {c: 0.0 for c in COLONNES})
    conductance: float = 0.0
    age: int = 0
    decision: str = "a_lancer"
    raison: str = ""
    part: float = 0.0


def parse_date(texte: str | None) -> dt.date | None:
    return dt.date.fromisoformat(texte) if texte else None


def charger_config(chemin: Path) -> dict:
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def charger_mesures(chemin: Path) -> list[dict]:
    if not chemin.exists():
        return []
    lignes = []
    with open(chemin, encoding="utf-8", newline="") as f:
        for brut in csv.DictReader(f):
            if not brut.get("date") or not brut.get("tube"):
                continue
            ligne = {"date": dt.date.fromisoformat(brut["date"].strip()),
                     "tube": brut["tube"].strip()}
            for c in COLONNES:
                v = (brut.get(c) or "").strip().replace(",", ".")
                ligne[c] = float(v) if v else 0.0
            lignes.append(ligne)
    return lignes


def nourriture(m: dict) -> float:
    return sum(m.get(k, 0.0) * poids for k, poids in NOURRITURE.items())


def stade(ca_cumule: float) -> tuple[str, int]:
    nom, bras = STADES[0][1], STADES[0][2]
    for seuil, n, b in STADES:
        if ca_cumule >= seuil:
            nom, bras = n, b
    return nom, bras


def prochain_lundi(jour: dt.date) -> dt.date:
    return jour + dt.timedelta(days=(7 - jour.weekday()) % 7 or 7)


def calculer(config: dict, mesures: list[dict], jour: dt.date) -> dict:
    p = config["parametres"]
    alpha, gamma, d0 = p["alpha"], p["gamma"], p["conductance_initiale"]

    tubes: list[Tube] = []
    for t in config["tubes"]:
        seuils = dict(config["seuils_par_defaut"])
        seuils.update(t.get("seuils", {}))
        tubes.append(Tube(t["id"], t["nom"], t["groupe"], parse_date(t.get("debut")), seuils))
    index = {t.id: t for t in tubes}
    inconnus = sorted({m["tube"] for m in mesures if m["tube"] not in index})

    debut_semaine = jour - dt.timedelta(days=6)
    for m in mesures:
        t = index.get(m["tube"])
        if t is None or m["date"] > jour:
            continue
        for c in COLONNES:
            t.cumul[c] += m[c]
            if m["date"] >= debut_semaine:
                t.semaine[c] += m[c]

    for t in tubes:
        if t.debut is None or t.debut > jour:
            t.decision, t.raison = "a_lancer", "pas encore lancé"
            continue
        t.age = (jour - t.debut).days
        # Mise à jour semaine par semaine depuis le lancement du tube.
        d = d0
        fin = t.debut
        while fin <= jour:
            fenetre_fin = min(fin + dt.timedelta(days=6), jour)
            flux = sum(nourriture(m) for m in mesures
                       if m["tube"] == t.id and fin <= m["date"] <= fenetre_fin)
            d = max(0.0, d + alpha * flux - gamma * d)
            fin += dt.timedelta(days=7)
        t.conductance = d
        decider(t)

    repartir(tubes, config)

    ca = sum(t.cumul["ca"] for t in tubes if t.groupe == "source")
    nom_stade, bras_max = stade(ca)
    # Un bras = une source de nourriture (B, C, D…). Les canaux d'une même source
    # (B-tiktok, B-instagram…) forment un seul bras.
    bras_actifs = sorted({t.id.split("-")[0] for t in tubes
                          if t.groupe == "source" and t.decision not in ("a_lancer", "couper")})
    return {
        "jour": jour,
        "tubes": tubes,
        "inconnus": inconnus,
        "ca": ca,
        "marge": sum(t.cumul["marge"] for t in tubes if t.groupe == "source"),
        "ventes": sum(t.cumul["ventes"] for t in tubes if t.groupe == "source"),
        "stade": nom_stade,
        "bras_max": bras_max,
        "bras_actifs": bras_actifs,
        "boutique_ouverte": config.get("boutique_ouverte", True),
        "inscrits": sum(t.cumul["inscrits"] for t in tubes if t.groupe == "source"),
        "actions": proposer_actions(tubes, bras_actifs, bras_max,
                                    config.get("boutique_ouverte", True)),
        "prochain_releve": prochain_lundi(jour),
    }


def decider(t: Tube) -> None:
    s, c = t.seuils, t.cumul
    taux_clic = c["clics"] / c["vues"] if c["vues"] else 0.0
    if t.age < s["age_min_jours"]:
        t.decision = "trop_tot"
        t.raison = f"{t.age} j < {s['age_min_jours']} j : trop tôt pour juger"
    elif c["paniers"] >= s["paniers_renfort"] or c["ventes"] > 0 or (
            c["inscrits"] >= s.get("inscrits_renfort", 3)) or (
            c["vues"] >= s["vues_min_taux"] and taux_clic >= s["taux_clic_renfort"]):
        t.decision = "doubler"
        t.raison = (f"{int(c['inscrits'])} inscrit(s), {int(c['ventes'])} vente(s), "
                    f"{int(c['paniers'])} panier(s), taux de clic boutique {taux_clic:.1%}")
    elif (c["publications"] >= s["publications_elagage"] and c["clics"] == 0
          and c["inscrits"] == 0):
        t.decision = "reduire" if t.groupe == "pseudopode" else "couper"
        t.raison = f"0 clic et 0 inscrit après {int(c['publications'])} publications"
    else:
        t.decision = "garder"
        t.raison = (f"{int(c['clics'])} clic(s), {int(c['publications'])} publication(s) : "
                    "pas encore de seuil atteint")


def repartir(tubes: list[Tube], config: dict) -> None:
    """Part d'effort par groupe, proportionnelle à la conductance, avec plancher et plafond.

    Avant la date de jugement (4 semaines pour les pseudopodes), la répartition reste égale :
    c'est un seuil gravé, on ne réalloue pas sur du bruit.
    """
    for groupe, regle in config["repartition"].items():
        vivants = [t for t in tubes if t.groupe == groupe
                   and t.decision not in ("a_lancer", "couper")]
        if not vivants:
            continue
        n = len(vivants)
        plancher = min(regle["plancher"], 1.0 / n)
        plafond = max(regle["plafond"], 1.0 / n)
        if any(t.age < regle["jugement_jours"] for t in vivants) or sum(
                t.conductance for t in vivants) == 0:
            for t in vivants:
                t.part = 1.0 / n
            continue
        # Remplissage : plancher pour tous, le reste au prorata de la conductance,
        # les tubes qui dépassent le plafond sont bloqués au plafond et on recommence.
        bloques: dict[str, float] = {}
        while True:
            libres = [t for t in vivants if t.id not in bloques]
            reste = 1.0 - sum(bloques.values()) - plancher * len(libres)
            total = sum(t.conductance for t in libres)
            parts = {t.id: plancher + (reste * t.conductance / total if total else reste / len(libres))
                     for t in libres}
            trop = [k for k, v in parts.items() if v > plafond + 1e-9]
            if not trop or len(trop) == len(libres):
                break
            for k in trop:
                bloques[k] = plafond
        parts.update(bloques)
        for t in vivants:
            t.part = parts[t.id]


def proposer_actions(tubes: list[Tube], bras_actifs: list[str], bras_max: int,
                     boutique_ouverte: bool = True) -> list[str]:
    actions = []
    if not boutique_ouverte:
        actions.append("Boutique fermée : chaque publication renvoie vers la page d'attente "
                       "1par1.fr ; la nourriture mesurée est l'inscrit (colonne `inscrits`).")
    for t in tubes:
        if t.decision == "doubler":
            actions.append(f"Décliner 3 fois ce qui nourrit dans « {t.nom} ».")
        elif t.decision == "couper":
            actions.append(f"Rétracter « {t.nom} » et noter la leçon dans memoire/.")
        elif t.decision == "reduire":
            actions.append(f"Ramener « {t.nom} » au plancher d'effort, sans le supprimer.")
    if len(bras_actifs) > bras_max:
        actions.append(f"Trop de bras ouverts ({len(bras_actifs)} pour {bras_max} autorisés au "
                       "stade actuel) : en mettre en pause avant d'en ouvrir un autre.")
    elif len(bras_actifs) < bras_max:
        a_lancer = [t for t in tubes if t.groupe == "source" and t.decision == "a_lancer"
                    and t.id.split("-")[0] not in bras_actifs]
        if a_lancer:
            actions.append(f"Place pour un bras de plus : lancer « {a_lancer[0].nom} » "
                           "avec son lien UTM et son seuil d'abandon écrit à l'avance.")
    if not any(t.cumul["clics"] or t.cumul["inscrits"] for t in tubes):
        actions.append("Aucun clic ni inscrit tracé : chaque publication doit porter son lien UTM "
                       "(sinon le blob est aveugle).")
    if not actions:
        actions.append("Rien à couper ni à doubler : publier le lot prévu et garder 20 % en exploration.")
    return actions


def euros(x: float) -> str:
    return f"{x:,.2f} €".replace(",", " ").replace(".", ",")


def rapport(r: dict) -> str:
    j = r["jour"]
    out = [f"# Décision Physarum du {j:%d/%m/%Y}", "",
           "Généré par `moteur/moteur.py` à partir de `moteur/mesures.csv` et des seuils gravés "
           "de `moteur/tubes.json`.", "",
           f"**Taille du blob** : {euros(r['ca'])} de CA cumulé, {euros(r['marge'])} de marge, "
           f"{int(r['ventes'])} vente(s) → stade **{r['stade']}**, "
           f"{len(r['bras_actifs'])} bras actif(s) ({', '.join(r['bras_actifs']) or 'aucun'}) "
           f"sur {r['bras_max']} autorisés.", "",
           f"**Vers l'adulte ({euros(OBJECTIF_ADULTE)})** : "
           f"{r['ca'] / OBJECTIF_ADULTE * 100:.1f} % du chemin".replace(".", ",")
           + f" ; il faut environ {int(OBJECTIF_ADULTE / PRIX_SWEAT):,} sweats à ".replace(",", " ")
           + f"{euros(PRIX_SWEAT)}.", ""]
    if not r.get("boutique_ouverte", True):
        out += [f"**Pré-ouverture** : boutique fermée, {int(r.get('inscrits', 0))} inscrit(s) "
                "sur la liste d'attente.", ""]
    groupes = []
    for t in r["tubes"]:
        if t.groupe not in groupes:
            groupes.append(t.groupe)
    for g in groupes:
        out += [f"## {g.capitalize()}s", "",
                "| Tube | Âge | Nourriture 7 j | Clics / inscrits / ventes (cumul) | Conductance | "
                "Décision | Part d'effort | Raison |",
                "|---|---|---|---|---|---|---|---|"]
        for t in [t for t in r["tubes"] if t.groupe == g]:
            age = f"{t.age} j" if t.debut and t.debut <= j else "—"
            part = f"{t.part:.0%}" if t.part else "—"
            c = t.cumul
            out.append(f"| {t.nom} (`{t.id}`) | {age} | {nourriture(t.semaine):.0f} | "
                       f"{int(c['clics'])} / {int(c['inscrits'])} / {int(c['ventes'])} | "
                       f"{t.conductance:.2f} | {DECISIONS[t.decision]} | {part} | {t.raison} |")
        out.append("")
    if r["inconnus"]:
        out += ["⚠️ Lignes ignorées, tube absent de `tubes.json` : "
                + ", ".join(f"`{x}`" for x in r["inconnus"]), ""]
    out += ["## Actions proposées", ""] + [f"- {a}" for a in r["actions"]]
    out += ["", f"Prochain relevé : lundi {r['prochain_releve']:%d/%m/%Y}.", ""]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--date", help="date du rapport (AAAA-MM-JJ), par défaut aujourd'hui")
    ap.add_argument("--config", default=str(ICI / "tubes.json"))
    ap.add_argument("--mesures", default=str(ICI / "mesures.csv"))
    ap.add_argument("--ecrire", action="store_true", help="écrit memoire/decision-AAAA-MM-JJ.md")
    a = ap.parse_args(argv)
    jour = parse_date(a.date) or dt.date.today()
    texte = rapport(calculer(charger_config(Path(a.config)), charger_mesures(Path(a.mesures)), jour))
    print(texte)
    if a.ecrire:
        MEMOIRE.mkdir(exist_ok=True)
        cible = MEMOIRE / f"decision-{jour.isoformat()}.md"
        cible.write_text(texte, encoding="utf-8")
        print(f"→ écrit dans {cible}")


if __name__ == "__main__":
    main()
