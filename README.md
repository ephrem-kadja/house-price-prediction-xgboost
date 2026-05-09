# House Price Prediction with XGBoost

## Project Overview

This project focuses on predicting house prices using machine learning techniques and XGBoost regression.

The workflow includes:
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Encoding
- XGBoost Modeling
- Hyperparameter Tuning
- Model Evaluation

## Visualizations

### 1. Data Analysis
Avant la modélisation, l'analyse de la distribution des prix et des corrélations a permis de mieux comprendre les données.

![Correlation des variables](images/Correlation_des_variables.jpeg)
*Matrice de corrélation montrant les relations entre les caractéristiques.*

![Distribution des prix](images/Distribution_des_prix_des_maisons.jpeg)
*Distribution des prix de vente avant transformation.*

## Tech Stack

- Python
- pandas
- NumPy
- Seaborn
- SciPy
- XGBoost
- scikit-learn

## Features Used

- bedrooms
- bathrooms
- sqft_living
- waterfront
- condition
- yr_built
- renovation features
- engineered features

## Machine Learning Model

Main model used:
- XGBoost Regressor

Optimization:
- RandomizedSearchCV

## Results

### Prediction vs Reality
Le graphique ci-dessous illustre la performance du modèle en comparant les prix réels aux prix prédits.

<p align="center">
  <img src="images/visualisations_prediction_vs_real.jpeg" width="600" alt="Prédictions vs Réel">
</p>

Evaluation Metrics:
- RMSE
- MAE

Key observations:
- The model performed better on standard houses
- Luxury property predictions remained challenging
- Outliers strongly affected RMSE

## Key Learnings

- Importance of feature engineering
- Impact of outliers on regression metrics
- Challenges of high-cardinality categorical features
- Practical use of XGBoost and hyperparameter tuning

## Future Improvements

- Better outlier handling
- Advanced encoding techniques
- Ensemble models
- CatBoost / LightGBM experimentation

Author

# EPHREM KADJA