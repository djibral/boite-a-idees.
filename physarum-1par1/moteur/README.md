# Moteur de scoring Physarum — 1par1.fr

Transforme le relevé du lundi en décisions **couper / garder / doubler**, sans intuition : ce sont les seuils gravés qui tranchent.

## Le principe

Chaque chemin vers une vente est un **tube** : un canal (TikTok, Instagram…), un pseudopode de contenu (Famille, Qualité…), une source de nourriture (B, C, D…). Chaque semaine :

```
conductance ← conductance + α × nourriture − γ × conductance      (α = 0,1 ; γ = 0,25)
```

Points de nourriture par signal (ordre de [SYSTEME.md](../SYSTEME.md)) :

| Vente | Passage en caisse | Panier | Clic boutique | Partage | Commentaire | Vue |
|---|---|---|---|---|---|---|
| 100 | 30 | 20 | 5 | 2 | 1 | 0 |

Un tube qui ne reçoit rien perd 25 % de conductance par semaine. Un tube qui amène un clic et un panier gagne +2,5.

## Les règles (seuils gravés dans `tubes.json`)

| Décision | Condition |
|---|---|
| TROP TÔT — garder | Moins de 7 jours : on ne juge jamais une piste avant |
| DOUBLER — décliner ×3 | Au moins 1 panier, ou 1 vente, ou ≥ 1 % de clics boutique sur au moins 200 vues |
| COUPER — rétracter | 5 publications ou plus et 0 clic boutique |
| RÉDUIRE au plancher | Même condition, pour un pseudopode : il descend à 10 %, il ne disparaît pas |
| GARDER | Aucun seuil atteint |

**Part d'effort** : égale tant que la date de jugement n'est pas passée (4 semaines pour les pseudopodes, 2 pour les sources). Ensuite, proportionnelle à la conductance, avec un plancher (10 % pour un pseudopode) et un plafond (40 %). Le plancher sert de budget d'exploration : le blob qui arrête d'explorer meurt quand sa source s'épuise.

**Bras** : les canaux d'une même source (B-tiktok, B-instagram…) comptent pour un seul bras. Le stade du blob (Spore → Adulte, selon le CA cumulé) fixe le nombre de bras autorisés. Le moteur propose d'ouvrir le bras suivant quand il y a de la place, et d'en fermer un quand il y en a trop.

Chaque rapport finit par au moins une action. Les dates sont calculées par le code.

## Utilisation (chaque lundi)

1. Ajouter les chiffres de la semaine dans `mesures.csv`, une ligne par tube et par jour (ou par semaine) :

   ```
   date,tube,publications,vues,clics,partages,commentaires,paniers,caisses,ventes,ca,marge,inscrits,abonnes
   2026-12-07,B-tiktok,3,1450,4,2,5,0,0,0,0,0,2,12
   2026-12-07,famille,3,1450,4,2,5,0,0,0,0,0,2,12
   ```

   **Boutique fermée (pré-ouverture)** : `"boutique_ouverte": false` dans `tubes.json`. La nourriture qui compte est alors `inscrits` (inscriptions à la liste d'attente de 1par1.fr, 50 points chacune) et `abonnes` (nouveaux abonnés, 3 points). 3 inscrits sur un tube = on double. Le jour de l'ouverture, passer `boutique_ouverte` à `true`.

   Une vente peut apparaître sur deux lignes (son canal **et** son pseudopode). Le CA, la marge et les ventes du blob sont comptés **sur les sources seulement**.

2. Lancer :

   ```
   python3 moteur.py --ecrire
   ```

   Le rapport s'écrit dans `../memoire/decision-AAAA-MM-JJ.md` : c'est la trace qui sert de mémoire, relue avant chaque nouvelle décision.

3. Quand un tube démarre, mettre sa date dans `tubes.json` (`"debut": "2026-12-08"`). Ne jamais toucher aux seuils pendant un test.

Tests : `python3 -m unittest test_moteur`.
