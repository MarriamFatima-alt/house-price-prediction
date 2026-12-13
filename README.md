# 🏠 Pakistan House Price Prediction

A machine learning web app that predicts house prices in Pakistan's five major cities (Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad) based on property details.

**Live app:** (https://house-price-prediction-8wwuhy8eppksn57h64jhpi.streamlit.app/)

## Dataset
Zameen.com Pakistan House Price dataset from Kaggle. Only "For Sale" listings were used.

## What was done
- **Data cleaning:** kept only sale listings, dropped unused columns, removed missing values and duplicates
- **Outliers:** area converted to Marla (1 Kanal = 20 Marla), removed outliers using the 3 x IQR rule plus sanity filters
- **Feature engineering:** year_added, total_rooms, rare locations grouped as "Other"
- **Encoding and scaling:** OneHotEncoder for categorical columns, StandardScaler for numeric columns
- **Models compared:** Linear Regression, Decision Tree, Random Forest, Hist Gradient Boosting
- **Tuning:** RandomizedSearchCV on Random Forest (before vs after comparison)
- **Saved model:** Joblib

## Results
| Model | R2 |
|---|---|
| Random Forest (tuned, best) | 0.884 |
| Random Forest (before tuning) | 0.880 |

Typical error (MAE) is about 32 lakh PKR.

## App features
- Select city, location, property type, area, bedrooms and baths
- Predict button shows estimated price, likely price range and price per Marla

## Limitations
- Some listings in the raw data had unrealistic prices (e.g. 1 rupee)
- Typical error is around 32 lakh PKR, so the app shows a range
- Data only goes up to 2019

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Tech stack
Python, Pandas, Scikit-learn, Streamlit, Joblib
