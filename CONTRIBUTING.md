# Contributing / Contribuer

🇫🇷 Version française plus bas.

## Who does what

Two-person project: **RobinCanovas** and **KouziBg**. Each person commits their own work from their own GitHub account, so the history honestly shows who did what. Each block goes through a pull request reviewed by the other person.

Roles alternate each week so that both of us can defend the whole project orally.

| Week | RobinCanovas | KouziBg |
| :-: | --- | --- |
| 1. Data | Repository skeleton (README, licence, dependencies, week-1 notebook) | Run `01_exploration.ipynb` on the real data, check the licence and codes on the UCI page, fill in "Takeaways", commit the 3 charts |
| 2. First model | Hand-written logistic-regression cost function, coefficients explained | Stratified train/test split (fixed seed), scikit-learn logistic regression, AUC |
| 3. Improve | Second model (boosted trees) and comparison table | Calibration curve and leakage checks |
| 4. Decision | Fairness check (age, sex) | Expected-profit vs threshold curve, optimal threshold, sensitivity to *m* and *L* |
| 5. Wrap-up | 2-page memo | JSON export for the demo, repository clean-up, final README with the answer |
| Every week | Half a page of notes for the memo (odd weeks) | Same (even weeks) |

## Workflow

1. One branch per block, e.g. `s2-logistic-regression`.
2. One pull request per branch, reviewed and merged by the other person.
3. Notebooks merge badly: **one notebook per person and per topic** (e.g. `02a_baseline_model.ipynb`, `02b_logistic_cost.ipynb`).
4. Clear heavy outputs before committing if a notebook grows beyond a few MB.

## Commit messages

Format: `type(scope) : short explanation`, at most 2 lines, written in French as a noun phrase ("ajout de…", "modification de…", "correction des…").

Types: `feat` (new analysis or feature), `fix` (correction), `docs` (documentation), `chore` (setup, dependencies), `refactor` (restructuring without changing results).

Examples:
```
feat(exploration) : ajout du notebook d'exploration semaine 1
fix(données) : correction du regroupement des modalités EDUCATION
docs(readme) : modification du tableau d'avancement
```

---

## Qui fait quoi (version française)

Projet à deux : **RobinCanovas** et **KouziBg**. Chacun committe son propre travail depuis son compte GitHub, pour que l'historique montre honnêtement qui a fait quoi. Chaque bloc passe par une pull request relue par l'autre. Les rôles alternent chaque semaine pour que les deux puissent défendre tout le projet à l'oral.

| Semaine | RobinCanovas | Chamssedine ZAATOUT |
| :-: | --- | --- |
| 1. Données | Squelette du dépôt (README, licence, dépendances, notebook semaine 1) | Exécuter `01_exploration.ipynb` sur les vraies données, vérifier la licence et les modalités sur la page UCI, remplir « Takeaways », committer les 3 graphiques |
| 2. Premier modèle | Fonction de coût de la régression logistique écrite à la main, explication des coefficients | Séparation apprentissage/test stratifiée (graine fixée), régression logistique scikit-learn, AUC |
| 3. Améliorer | Second modèle (arbres boostés) et tableau comparatif | Courbe de calibration et contrôle des fuites |
| 4. Décision | Point équité (âge, sexe) | Courbe résultat attendu/seuil, seuil optimal, sensibilité à *m* et *L* |
| 5. Mise en forme | Note de 2 pages | Export JSON pour la démo, nettoyage du dépôt, README final avec la réponse |
| Chaque semaine | Une demi-page de notes pour la note (semaines impaires) | Idem (semaines paires) |

**Méthode :** une branche par bloc, une pull request relue par l'autre, un notebook par personne et par sujet.

**Messages de commit :** `type(sujet) : explication courte`, 2 lignes maximum, à la forme « ajout de… », « modification de… », « correction des… ». Types : `feat`, `fix`, `docs`, `chore`, `refactor`.
