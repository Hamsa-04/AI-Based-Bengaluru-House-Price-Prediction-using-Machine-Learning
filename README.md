# 🏠 AI-Based Bengaluru House Price Prediction

## 📌 Project Overview

This project uses Machine Learning to predict house prices in Bengaluru based on property details such as location, total area, BHK, bathrooms, balcony, and area type.

The project includes data preprocessing, exploratory data analysis, feature engineering, model training, model evaluation, and a Streamlit web application for price prediction.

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

The project uses the Bengaluru House Price dataset obtained from Kaggle.

The dataset contains information about:

- Location
- Total square feet
- BHK
- Bathrooms
- Balcony
- Area type
- Price

## 🔧 Data Preprocessing

The following preprocessing techniques were performed:

- Missing-value handling
- Data cleaning
- Outlier removal
- Feature engineering
- One-hot encoding
- Train-test splitting

A `sqft_per_bhk` feature was also created to improve prediction.

## 🤖 Machine Learning Models

The following models were evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor

Model performance was evaluated using:

- R² Score
- Mean Absolute Error (MAE)

Target leakage was identified and removed during model development to ensure a more reliable evaluation.

## 🌲 Final Prediction System

A Random Forest-based model was integrated into a Streamlit application.

Users can enter:

- Location
- Total area
- BHK
- Bathrooms
- Balcony
- Area type

The application then predicts the estimated house price in Indian lakhs.

## 💻 Running the Application

Install the required packages:

```bash
pip install -r requirements.txt
