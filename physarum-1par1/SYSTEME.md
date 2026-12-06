# Système Blob 1par1 — architecture

Un système inspiré du Physarum polycephalum pour faire vivre 1par1.fr sur le net : il explore, sent ce qui nourrit (les ventes), renforce ce qui circule, élague les impasses et garde une mémoire de ce qu'il a appris.

Visualisations : [labyrinthe.html](./labyrinthe.html) (le blob trouve le plus court chemin entre deux sources), [croissance.html](./croissance.html) (le blob grandit de source en source vers sa taille adulte) et [motifs.html](./motifs.html) (atelier de motifs génératifs pour les produits : une graine = une pièce unique, export PNG).

Moteur de décision : [moteur/](./moteur) — transforme le relevé du lundi en décisions couper / garder / doubler (conductance, seuils gravés, part d'effort, nombre de bras). Dernière décision : [memoire/decision-2026-12-06.md](./memoire/decision-2026-12-06.md).

## Le modèle de croissance (validé le 29/11)

- **A, le point de départ = la taille du blob aujourd'hui** : 0 € de CA, 0 € de bénéfice (relevé du 25/11 : 5 sweats en vente, 213 sessions en 90 jours presque toutes en accès direct). Détail : [memoire/releve-2026-11-25.md](./memoire/releve-2026-11-25.md).
- **B, C, D, E… = des sources de nourriture.** Chacune est une façon de faire entrer du CA : un produit, un canal, un public, un partenariat. B n'est pas la fin, c'est le premier repas.
- **300 000 € = la taille adulte.** Horizon de travail : fin 2027.

Règle centrale : **plus le blob trouve de nourriture, plus il grandit ; plus il grandit, plus il peut lancer de bras en parallèle.** Un bras = une source de nourriture testée, avec son propre lien de suivi (`utm_content`) et son seuil d'abandon gravé à l'avance.

Visualisation : [croissance.html](./croissance.html).

### Taille → nombre de bras

Un nouveau bras ne part que si la nourriture déjà trouvée paie son coût (temps ou argent). Avec 0 € de budget, le coût d'un bras est du temps.

| Stade | Taille (CA cumulé) | Palier | Bras actifs en même temps |
|---|---|---|---|
| Spore | 0 € | avant P0 | 3 |
| Jeune plasmode | 1re vente → 10 ventes | P0 → P1 | 4 |
| Plasmode | 100 ventes (≈ 7 000 €) | P2 | 6 |
| Grand plasmode | 1 000 € de marge nette / mois | P3 | 8 |
| Réseau | 25 000 € de CA / mois | P4 | 10 et plus |
| **Adulte** | **300 000 €** | objectif | — |

### La carte des sources de nourriture (à tester dans cet ordre)

| Source | Ce que c'est | Distance (effort pour l'atteindre) | Statut au 29/11 |
|---|---|---|---|
| **B** Sweats brodés via shorts Famille 1 paR 1 | Le produit existant + TikTok, Reels, Shorts | Proche | Bras lancé (campagne Noël) |
| **C** Cercle proche | WhatsApp, amis, famille, clubs de sport locaux | Très proche | À lancer (lien UTM prêt) |
| **D** Pinterest cadeaux | Épingles produit, recherche « idée cadeau » | Proche | À lancer (compte à créer) |
| **E** T-shirts ~35 € | Prix d'entrée plus bas, même univers | Moyen | Prévu |
| **F** Casquettes et accessoires | Panier complémentaire, atteindre 100 € (livraison offerte) | Moyen | Prévu |
| **G** Programme numérique « Un pas à la fois » | Vidéo ou BD de Coach Ray et Inès, marge proche de 100 % | Loin | Prévu |
| **H** Partenariats salles de sport, kinés, clubs | Tenues de club brodées, ventes groupées | Loin | Idée |
| **I** Clients fidèles (e-mails) | Revente aux premiers clients, nouvelles couleurs | Se débloque après P1 | Idée |

Les paliers servent de repères de taille :

| Palier | Seuil | Ce qu'il prouve |
|---|---|---|
| P0 Allumage | 1re vente réelle (hors commande test) | Quelqu'un d'extérieur paie |
| P1 Preuve | 10 ventes | L'offre convertit ; on connaît les premiers canaux qui nourrissent |
| P2 Traction | 100 ventes (≈ 7 000 € CA) | Un canal répète ; premiers avis clients |
| P3 Rentable | 1 000 € de marge nette par mois | Le réseau se finance lui-même |
| P4 Rythme | 25 000 € de CA par mois | Cadence d'un 300 000 € annuel |

## Contexte (réponses du 25/11/2026)

- **Statut** : micro-entreprise, a priori en franchise de TVA. Demande au greffe d'Antibes refusée, motif à clarifier avant d'encaisser des ventes.
- **Livraison** (vérifié dans Shopify) : France 7,90 €, Express 10,99 €, offerte dès 100 €. UE 22 €, international 29 €. Printful facture ~7,29 € pour la France.
- **Comptes** : réseaux au nom de 1paR1.officiel ; Instagram, TikTok et YouTube reliés à Metricool, les autres pas encore.
- **Catalogue prévu** : t-shirt (~35 €), casquette ; produit numérique « Un pas à la fois » de Coach Ray et Inès (vidéo et/ou bande dessinée).
- **Budget** : 0 € par mois. Tout passe par les outils gratuits et le contenu organique.
- **Campagne en cours** : [campagnes/noel-2026.md](./campagnes/noel-2026.md).
- **Relevé automatique** : chaque lundi matin (tâche planifiée), rapport dans `memoire/releve-AAAA-MM-JJ.md`.

## Fonctions ajoutées le 29/11 (apports des vidéos d'Aywen)

Détail et sources : [memoire/apports-videos-2026-11-29.md](./memoire/apports-videos-2026-11-29.md).

- **Pseudopodes** : 4 stratégies de contenu en concurrence (Qualité, Famille, Tendance, Contre-courant), chacune avec son `utm_content`. 25 % chacune au départ, jugées après 4 semaines minimum.
- **Seuils gravés** : un seuil d'élagage fixé avant un test ne bouge jamais pendant ce test. On le corrige seulement pour le test suivant.
- **Décision écrite** : chaque décision est notée avec sa raison dans `memoire/` et relue avant d'en prendre une nouvelle.
- **Étalonnage** : mesurer le niveau de base avant chaque campagne.
- **Filtre anti-hype** : tendance ou outil viral testé en petit avant d'y investir de l'effort.
- **Veille en salle blanche** : observer ce qui marche ailleurs, noter l'idée, créer notre version. Jamais de copie.
- **Dates calculées par code** et **coût suivi** à chaque relevé.
- **Chaque relevé finit par au moins une action proposée.**
- Projet : **tableau de bord unique** (Shopify + Metricool + tendances + coûts) interrogeable en français.

## Ordre de grandeur (sweat à 69,90 €)

- Marge par sweat avant pub : environ **26 à 33 €** (prix Printful 34,37 à 42 €, moins ~2,30 € de frais de paiement). À confirmer avec le régime de TVA.
- **300 000 € de CA** ≈ 4 300 sweats ≈ 360 par mois ≈ 12 par jour.
- **300 000 € de bénéfice** ≈ 11 500 sweats ≈ 800 000 € de CA avec un seul produit.
- Avec 1 à 2 % de conversion, 4 300 ventes demandent 215 000 à 430 000 visites par an.

Conséquence : un seul produit à 70 € ne suffira pas. Il faut élargir le catalogue (prix d'entrée plus bas, produits à forte marge) et faire tourner un canal d'acquisition qui coûte moins de ~26 € par vente.

## Les organes

| Organe | Rôle biologique | Version 1par1 | Source |
|---|---|---|---|
| **Capteurs** | Sentir nutriments, lumière, obstacles | Relevé ventes, paniers, sessions, sources de trafic ; stats des posts ; tendances | Shopify, Metricool, vidIQ (TikTok/Insta/YouTube), OpenSEO |
| **Front d'exploration** | Avancer partout en éventail | Lots de contenus courts (Famille 1 paR 1), angles produits, nouveaux canaux, nouvelles fiches | [short-video-automation](../short-video-automation), [univers-1par1](../univers-1par1) |
| **Tubes** | Transporter le cytoplasme | Chaque chemin vers une vente : canal → contenu → page produit → panier | Liens UTM obligatoires sur chaque publication |
| **Renforcement** | Épaissir le tube parcouru | Plus de fréquence et de déclinaisons sur ce qui amène des clics boutique et des ventes | Règles ci-dessous |
| **Élagage** | Rétracter le tube vide, par les bouts | On arrête un format ou un angle sous le seuil | Règles ci-dessous |
| **Mémoire** | Trace laissée sur le substrat, habituation | Journal des tests, tendances absorbées, leçons | [memoire/](./memoire) |

## La nourriture (ce qui compte)

Ordre de valeur des signaux, du plus nourrissant au moins nourrissant :

1. Vente (CA, marge)
2. Passage en caisse, ajout au panier
3. Clic vers 1par1.fr (UTM)
4. Enregistrement, partage
5. Commentaire, abonnement
6. Vue, like : ne nourrit pas seul

## Le cycle (hebdomadaire au démarrage)

1. **Sentir** (lundi) : relevé Shopify + Metricool, rangé dans `memoire/`.
2. **Explorer** : proposer le lot de la semaine (ex. 5 shorts, 2 angles produit, 1 test de canal), chacun avec son UTM.
3. **Valider** : vous validez (niveau d'autonomie actuel, voir plus bas).
4. **Renforcer / élaguer** (lundi suivant) : appliquer les règles, noter la leçon dans le journal.

Règles de départ (à ajuster quand les données arrivent) :

- **Renforcer** un format ou un angle qui amène au moins 1 ajout au panier ou 1 % de clics boutique : on le décline 3 fois.
- **Élaguer** un format qui fait 0 clic boutique après 5 publications.
- **Ne jamais élaguer** une piste en moins de 7 jours : c'est trop tôt pour juger.
- **Garder 20 %** de l'effort en exploration pure, même quand une piste marche. Le blob qui arrête d'explorer meurt quand sa source s'épuise.

## Autonomie

| Niveau | Statut | Ce que le blob fait seul | Ce que vous validez |
|---|---|---|---|
| (a) | **Actif** | Lit les données, propose lots, textes, fiches, rapports | Tout ce qui est publié ou modifié |
| (b) | Prochaine étape | Publie le contenu programmé | Prix, promos, fiches produit, pub |
| (c) | Plus tard | Gère un budget pub plafonné | Le plafond et les règles d'arrêt |

## Limites à ne jamais franchir (proposition, à valider)

- Pas de promesse santé, minceur ou médicale (l'univers parle de sport et de mobilité).
- Pas de prix sous le seuil de marge fixé (à définir).
- Pas de faux avis, faux compteurs de stock ou fausse urgence.
- Pas de tendance politique, religieuse ou de drame d'actualité.
- Pas de musique sous droits dans les vidéos de marque.
