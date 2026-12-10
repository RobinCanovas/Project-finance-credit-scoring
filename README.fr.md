# Credit scoring : où placer le seuil d'acceptation ?

🇬🇧 [English version](README.md)

## La question de décision

> **Un prêteur de crédit à la consommation veut ajuster son seuil d'acceptation. Quel seuil maximise le résultat attendu, et que perd-il si le modèle se trompe ?**

## La réponse

_À venir (semaine 4)._ Elle prendra la forme : « Avec ces hypothèses de marge et de perte, le seuil optimal est **X**, et il bouge de **Y** si la perte double. »

Aucun chiffre n'est écrit ici tant qu'il n'a pas été calculé.

## La logique économique

Pour un dossier dont le modèle estime une probabilité de défaut _p_, avec une marge _m_ si le client rembourse et une perte _L_ s'il fait défaut, accepter le dossier vaut la peine quand :

$$(1 - p)\,m - p\,L > 0 \iff p < \frac{m}{m + L}$$

Le seuil dépend donc d'abord du rapport entre marge et perte. _m_ et _L_ sont des **hypothèses explicites** (par exemple _L_ = 5 _m_), pas des chiffres de banque, et l'analyse montre comment la décision change quand on les fait varier.

## Avancement

| Semaine | Objectif               | Livrable                                                                          |   État   |
| :-----: | ---------------------- | --------------------------------------------------------------------------------- | :------: |
|    1    | Comprendre les données | [`notebooks/01_exploration.ipynb`](notebooks/01_exploration.ipynb) + 3 graphiques | en cours |
|    2    | Premier modèle         | Régression logistique, AUC, coefficients expliqués                                | à faire  |
|    3    | Améliorer sans tricher | Comparaison de modèles, calibration, contrôle des fuites                          | à faire  |
|    4    | La décision            | Courbe seuil/résultat, sensibilité, point équité                                  | à faire  |
|    5    | Mise en forme          | Note de 2 pages, démo interactive                                                 | à faire  |

## Les données

Jeu public **Default of Credit Card Clients** (UCI Machine Learning Repository) : 30 000 clients de cartes de crédit à Taïwan, d'avril à septembre 2005, et une cible « défaut de paiement le mois suivant ». Le lien de téléchargement et la licence sont dans [`data/README.md`](data/README.md). Le fichier brut n'est pas versionné.

## Relancer l'analyse

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/01_exploration.ipynb
```

Le notebook télécharge les données au premier lancement et enregistre les graphiques dans `figures/`.

## Auteurs

Projet à deux, par [@RobinCanovas](https://github.com/RobinCanovas) et [@KouziBg](https://github.com/KouziBg). La répartition du travail est dans [`CONTRIBUTING.md`](CONTRIBUTING.md), et l'historique des commits montre le travail de chacun.

## Limites

- Projet personnel, sur des données publiques. Ce n'est pas un travail réalisé pour une banque ni avec ses données.
- Les données viennent d'un seul pays et d'une seule période (Taïwan, 2005). Un modèle qui fonctionne sur ces clients ne dit rien de la population française actuelle.
- Le jeu ne contient ni les montants réellement perdus, ni le coût d'acquisition, ni les taux d'intérêt : d'où les hypothèses sur _m_ et _L_.

## Licence

Le code est publié sous [licence MIT](LICENSE). Le jeu de données ne fait pas partie du dépôt et garde sa propre licence (voir [`data/README.md`](data/README.md)).
