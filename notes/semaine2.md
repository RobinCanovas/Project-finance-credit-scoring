# Semaine 2 : premier modèle (notes pour la note finale)

*Auteur : Chamssedine ZAATOUT (KouziBg). Chiffres calculés dans `notebooks/02a_baseline_model.ipynb`.*

## Ce que fait le modèle

Une régression logistique scikit-learn qui estime, pour chaque client, la probabilité de défaut le mois suivant. Elle utilise les 23 colonnes du jeu UCI telles quelles, après le nettoyage de la semaine 1 (regroupement des modalités non documentées de `EDUCATION` et `MARRIAGE`, `PAY_0` renommé `PAY_1`). Les colonnes sont standardisées dans un `Pipeline` ajusté sur l'apprentissage seul, pour éviter toute fuite d'information du test vers le modèle.

La séparation est fixée pour tout le projet : 70 % apprentissage (21 000 clients), 30 % test (9 000 clients), stratifiée sur la cible et avec une graine fixe (`random_state=42`). Le taux de défaut est de 22,12 % dans les deux parties, comme sur l'ensemble des données.

## Ce qu'il vaut

- **AUC sur le test : 0,715.** Si l'on tire au hasard un client en défaut et un client sain, le modèle donne le score le plus élevé au client en défaut environ 7 fois sur 10. Un classement au hasard donnerait 0,5.
- **Pas de surapprentissage visible :** l'AUC est de 0,727 sur l'apprentissage, soit un écart de 0,012 seulement avec le test.
- **Le retard de septembre fait l'essentiel du travail :** un modèle qui n'utilise que `PAY_1` atteint déjà 0,683 sur le test. Les 22 autres colonnes n'apportent que +0,032 d'AUC.
- **Les coefficients confirment la semaine 1 :** le retard le plus récent pèse le plus (+0,653 après standardisation), un plafond de crédit élevé réduit le risque (-0,117), les femmes sont un peu moins risquées (-0,052).

## Ce qu'on ne sait pas encore

- **Si les probabilités sont justes.** L'AUC mesure seulement la qualité du classement des clients. Pour fixer un seuil et calculer un résultat attendu, il faut que « 30 % de risque » corresponde vraiment à 30 % de défauts observés. C'est la courbe de calibration de la semaine 3.
- **Si un meilleur modèle fait nettement mieux.** Cette première version traite des codes comme des nombres (`EDUCATION`, `MARRIAGE`, les codes -2, -1 et 0 des `PAY_x`) et ne capte pas la forme en U de l'âge. Un meilleur encodage et les arbres boostés de la semaine 3 diront si l'écart avec `PAY_1` seul peut se creuser.
- **La précision de l'AUC.** Elle est mesurée sur une seule séparation, sans intervalle de confiance pour l'instant.
- **Quel seuil choisir et ce que coûte une erreur.** Aucun seuil ni résultat attendu cette semaine : c'est la question de la semaine 4.
