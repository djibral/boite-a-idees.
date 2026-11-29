# Apports du 29/11/2026 — deux vidéos d'Aywen

Sources (transcriptions lues via vidIQ) :
- [J'ai laissé 4 IA investir en bourse pour voir si ça rapporte](https://youtube.com/watch?v=Ug2SaOn2_Ig) — 17/10/2026, 1,3 M de vues
- [J'ai testé l'outil IA viral qui peut tout cloner (c'est effrayant)](https://youtube.com/watch?v=MfUjveHz2Tk) — 08/11/2026, 525 k vues

## Vidéo 1 — 4 IA qui investissent en bourse

**Le montage.** Chaque IA tourne dans un environnement à elle, avec des outils (fil d'actualité, filtre d'actions, données financières, navigateur, sentiment sur X et Reddit, carnet de notes, compte chez le courtier) et des « skills » (règles de métier). Deux sessions par jour pendant 28 jours. Une interface montre ce que chaque IA pense, ses décisions et son coût.

**Ce qui s'est passé, et ce que le blob en retient :**

| Observation dans la vidéo | Leçon | Nouvelle fonction du blob |
|---|---|---|
| Avec les mêmes skills très complets, les 4 IA ont pris **les mêmes décisions** | Trop de règles communes tuent l'exploration | **Pseudopodes** : une base commune + 4 stratégies de contenu différentes qui se font concurrence |
| Après correction : 4 stratégies (qualité patiente, diversifiée, sentiment + risque, contre-courant) → résultats très différents | La diversité crée l'information | Chaque pseudopode a son propre `utm_content` pour comparer |
| Le carnet de notes sert parce que l'IA oublie tout à chaque session | Sans mémoire, on répète les erreurs | Déjà en place : `memoire/` (à enrichir : décisions + raisons) |
| Stop loss et take profit fixés à l'avance | Les règles d'arrêt se décident avant, à froid | **Seuils gravés** : un seuil d'élagage ne se déplace jamais en cours de test |
| Mistral baissait son stop loss à chaque baisse et a perdu plus | Déplacer le seuil quand on a tort = réaction émotionnelle | Idem : si un seuil semble faux, on le change pour le test **suivant** |
| Mistral achète puis revend pour la même raison deux jours plus tard | Décisions incohérentes sans trace écrite | Chaque décision est notée avec sa raison, relue avant d'agir |
| Mistral s'est trompé de 3 semaines sur une date | Les IA calculent mal les dates | Les dates (délais Printful, fin de promo) sont calculées par code, pas à la main |
| ChatGPT étudiait énormément et ne faisait rien 9 fois sur 10, en coûtant le plus cher | L'analyse sans action coûte | **Budget de session** : chaque relevé finit par au moins 1 action proposée |
| Grok garde ses positions : « l'inaction est une décision » | Ne pas tout changer chaque semaine | Un pseudopode gagnant n'est pas modifié tant qu'il nourrit |
| Aywen conclut que le classement final, c'est surtout de la chance sur 28 jours | Sur une courte durée, le hasard domine | Juger un pseudopode sur **4 semaines minimum**, pas sur un jour |
| 95 € de coût IA pour 4 IA × 28 jours | Le coût doit être suivi | Coût de chaque outil noté dans le relevé (aujourd'hui 0 €) |

## Vidéo 2 — trois projets GitHub viraux testés en vrai

| Projet | Ce qu'Aywen a constaté | Leçon pour le blob |
|---|---|---|
| **Reverse Engineer Anything** (relier une IA à un outil de spécialiste) | Brancher l'IA sur des outils pro décuple ce qu'elle sait faire. Claude refuse de copier un logiciel commercial. La technique légale est la **« salle blanche »** : observer le résultat (captures) et recréer ses propres idées | **Veille en salle blanche** : on observe les formats qui marchent chez d'autres marques, on note l'idée, on crée notre version avec la Famille 1 paR 1. Jamais de copie de vidéo, visuel, musique ou texte |
| idem | « Si tout le monde peut recréer un logiciel en un week-end, la valeur sera dans ce qui ne se copie pas : le service, la communauté » | L'avantage de 1paR'1 = l'univers et les personnages, la broderie, la relation client. À protéger et nourrir en priorité |
| **RuView** (voir à travers les murs avec le wifi) | 150 000 étoiles, mais ne marche pas chez lui. Précision réelle annoncée en petit : 3 %. La hype dépasse la réalité | **Filtre anti-hype** : une tendance ou un outil viral est testé en petit avant d'y mettre de l'effort |
| idem | Étape d'étalonnage : mesurer la pièce vide avant de mesurer quelqu'un | **Étalonnage** : mesurer le niveau de base avant chaque campagne. Base Black Friday : 3 visites en 3 jours, 0 panier |
| **God's Eye View** (carte qui agrège toutes les données publiques + une IA qu'on interroge) | Chaque donnée est banale ; les réunir au même endroit avec une IA qu'on questionne crée la valeur. Projet vite codé, mais l'idée produit est forte | **Tableau de bord unique** : Shopify + Metricool + tendances + coûts Printful sur une seule page, qu'on interroge en français |
| La vidéo elle-même | Le format « je teste un truc viral et je donne un verdict honnête » fait 525 k vues | **Idée de série** : « Coach Ray teste » des tendances fitness virales, avec le verdict d'Inès |

## Les 4 pseudopodes proposés pour décembre

Base commune pour tous : ton de la marque, limites, liens UTM, la vraie photo du sweat à la fin.

| Pseudopode | Stratégie (comme les 4 IA) | Exemple | `utm_content` |
|---|---|---|---|
| **Qualité** (patient) | Montrer le produit en détail, la broderie, la matière, le geste | Gros plans broderie, « 3 détails que vous n'aviez pas vus » | `qualite` |
| **Famille** (régulier, diversifié) | Les sketchs de la Famille 1 paR 1, un personnage différent à chaque fois | Les shorts de Noël déjà écrits | `famille` |
| **Tendance** (sentiment + risque) | Reprendre vite une tendance de la semaine (son, format, mème), passée au filtre anti-hype | « Coach Ray teste… » | `tendance` |
| **Contre-courant** | Viser ce que les autres marques ignorent | Pinterest « cadeau papi », public senior actif avec Papi Lou | `contrecourant` |

Règle de répartition au départ : 25 % chacun. Après 4 semaines, le pseudopode qui amène le plus de clics boutique et de paniers passe à 40 %, le plus faible descend à 10 % sans disparaître (20 % d'exploration minimum).
