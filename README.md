# 🏠 Pakistan House Price Prediction

A machine learning web app that predicts house prices in Pakistan's five major cities (Karachi, Lahore, Islamabad, Rawalpindi, Faisalabad) based on property details.

**Live app:** [Open the app](https://house-price-prediction-8wwuhy8eppksn57h64jhpi.streamlit.app/)

## Dataset
Zameen.com Pakistan House Price dataset from Kaggle (52,468 listings). Only "For Sale" listings were used, and 34,253 listings remained after cleaning.

## What was done
- **Data cleaning:** kept only sale listings, dropped unused columns, removed missing values and duplicates
- **Outliers:** area converted to Marla (1 Kanal = 20 Marla), outliers removed with the 3 x IQR rule plus sanity filters
- **Feature engineering:** year_added, total_rooms, rare locations grouped as "Other"
- **Encoding and scaling:** OneHotEncoder for categorical columns, StandardScaler for numeric columns
- **Models compared:** Linear Regression, Decision Tree, Random Forest, Hist Gradient Boosting
- **Tuning:** RandomizedSearchCV on Random Forest (best: max_depth=20, min_samples_leaf=2, max_features=0.8)
- **Saved model:** Joblib
- **Top features:** area, latitude and longitude

## Results
| Model | MAE (PKR) | RMSE (PKR) | R2 |
|---|---|---|---|
| Linear Regression | 5,567,816 | 8,450,509 | 0.731 |
| Decision Tree | 3,798,675 | 6,793,336 | 0.826 |
| Random Forest (before tuning) | 3,223,945 | 5,640,766 | 0.880 |
| Hist Gradient Boosting | 3,388,637 | 5,675,784 | 0.878 |
| **Random Forest (tuned, best)** | **3,191,675** | **5,534,132** | **0.884** |

Note: the tuned model uses 100 trees, while the model before tuning used 50, so part of the small improvement comes from the extra trees.

Typical error (MAE) is about 32 lakh PKR.

## App features
- Select city, location, property type, area, bedrooms and baths
- The Predict button shows the estimated price, a likely price range and the price per Marla

## Limitations
- Some listings in the raw data had unrealistic prices (for example 1 rupee)
- Typical error is around 32 lakh PKR, so the app shows a range
- Data only goes up to 2019

## Files
- `House_Price_Prediction.ipynb`: full notebook (cleaning, EDA, models, tuning)
- `app.py`: Streamlit app
- `house_price_model.pkl`: saved model
- `location_lookup.csv`: location coordinates used by the app
- `requirements.txt`: dependencies

## Run locally
The model was saved with scikit-learn 1.6.1, so use Python 3.13 or lower.

`pip install -r requirements.txt`

`streamlit run app.py`

## Tech stack
Python, Pandas, Scikit-learn, Streamlit, Joblib
## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Tech stack
Python, Pandas, Scikit-learn, Streamlit, Joblib
