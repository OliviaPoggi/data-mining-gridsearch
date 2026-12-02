# Data Mining — does the best grid-search model also win on future data?

**Course:** Data Mining, MSc Data Science, ITBA (2025)

## Question
In a Kaggle classification competition scored by profit, the hyperparameters that rank best in cross-validated grid search (decision trees, `rpart` in R) are not guaranteed to perform best on the future (public leaderboard) data. This project tests that.

## What's here
- `C3-GridSearch_resultados.csv`: top grid-search configurations (cp, maxdepth, minsplit, minbucket) and their mean profit.
- `generate_experiments.py`, `generate_all_levels.py`, `kaggle_experiments.py`: generate one training notebook per configuration and competition level (managerial, junior, senior) from a base notebook.
- `verificar_notebooks.py`: checks the generated notebooks.

The base course notebooks live in my fork of the course repository: [dm2025a](https://github.com/OliviaPoggi/dm2025a).

## Stack
R (rpart) · Python · Kaggle

<!-- TODO: add the public leaderboard results and a short conclusion -->
