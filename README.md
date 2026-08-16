# 🏠 AI-Based Bengaluru House Price Prediction

## 📌 Project Overview

This project is an AI-based house price prediction system developed using Machine Learning. It predicts Bengaluru house prices based on property details such as location, total area, BHK, bathrooms, balcony, and area type.

The project covers data preprocessing, exploratory data analysis, feature engineering, model training, model evaluation, and deployment using Streamlit.

## 🎯 Objectives

- Predict house prices in Bengaluru using Machine Learning.
- Analyze the factors affecting house prices.
- Compare different Machine Learning regression models.
- Build a user-friendly web application for house price prediction.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## 📊 Dataset

The Bengaluru House Price dataset was obtained from Kaggle.

Important features include:

- Location
- Total square feet
- BHK
- Bathrooms
- Balcony
- Area type
- Price

## 🔧 Data Preprocessing

The following preprocessing steps were performed:

- Missing value handling
- Data cleaning
- Outlier removal
- Feature engineering
- One-hot encoding
- Train-test splitting

A new feature called `sqft_per_bhk` was created using:

    sqft_per_bhk = total_sqft / bhk

## 🤖 Machine Learning Models

The following Machine Learning models were trained and evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

The models were evaluated using:

- R² Score
- Mean Absolute Error (MAE)

## 📈 Model Performance

After correcting target leakage and evaluating the models, the final Log-Transformed Random Forest model achieved:

- R² Score: 73.25%
- MAE: 24.98 lakhs

The `price_per_sqft` feature was removed because it was calculated using the target variable `price`, which could cause target leakage.

## 🏠 Streamlit Application

A Streamlit web application was developed for house price prediction.

Users can enter:

- Location
- Total area
- BHK
- Bathrooms
- Balcony
- Area type

The application then predicts the estimated house price in Indian lakhs.

### Example Prediction

Location: Whitefield

Total Area: 1500 sqft

BHK: 2

Bathrooms: 2

Balcony: 1

Area Type: Super built-up Area

Predicted Price: ₹75.86 Lakhs

## 📁 Project Structure

    AI-Bengaluru-House-Price-Prediction/
    │
    ├── app.py
    ├── Bengaluru_House_Data_Cleaned.csv
    ├── bengaluru_house_price_final_model.pkl
    ├── final_feature_columns.pkl
    ├── README.md
    ├── requirements.txt
    └── .gitignore

## 🚀 How to Run

### Run the Streamlit application

    streamlit run app.py

The application will open in your web browser.

## 🔮 Future Improvements

- Improve prediction accuracy.
- Add more property-related features.
- Improve handling of new locations.
- Try advanced Machine Learning algorithms.
- Add interactive data visualizations.
- Deploy the application online.

## 👩‍💻 Author

Hamsa H V
