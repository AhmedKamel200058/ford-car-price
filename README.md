# 🚗 Ford Car Price Prediction App

An end-to-end Machine Learning project that predicts Ford car prices
using a trained pipeline and deploys it using Streamlit on Hugging Face
Spaces with Docker.

------------------------------------------------------------------------

## Overview

This project builds a complete ML pipeline to: - Preprocess raw car
data - Apply feature engineering - Train and evaluate multiple
regression models - Automatically select the best-performing model -
Deploy the model using Streamlit

------------------------------------------------------------------------

## Models Used

-   Linear Regression
-   Ridge Regression
-   Decision Tree Regressor
-   Random Forest Regressor
-   KNN Regressor
-   Support Vector Regressor (SVR)
-   CatBoost Regressor
-   XGBoost Regressor

------------------------------------------------------------------------

## Pipeline Architecture

The pipeline includes:

### 1. Preprocessing

-   StandardScaler for numerical features
-   OneHotEncoder for categorical features

### 2. Feature Engineering

-   PolynomialFeatures (degree=2)

### 3. Model Training

Each model is trained inside a Scikit-learn Pipeline

### 4. Model Selection

-   Evaluation Metric: R² Score
-   Best model selected automatically

------------------------------------------------------------------------

## Best Model

The best model is selected based on test performance and saved as:

car_price_pipeline.pkl

------------------------------------------------------------------------

## Deployment

The app is deployed using: - Streamlit - Docker - Hugging Face Spaces

### Run Locally

``` bash
pip install -r requirements.txt
streamlit run app.py
```

------------------------------------------------------------------------

## Docker

To run using Docker:

``` bash
docker build -t car-price-app .
docker run -p 8501:8501 car-price-app
```

------------------------------------------------------------------------

## Features

-   Real-time price prediction
-   Handles categorical & numerical data
-   Fully automated pipeline
-   Clean and interactive UI

------------------------------------------------------------------------

## Project Structure

    ├── app.py
    ├── car_price_pipeline.pkl
    ├── requirements.txt
    ├── Dockerfile
    ├── README.md
    └── .dockerignore

------------------------------------------------------------------------

## Important Notes

-   Ensure matching scikit-learn version to avoid loading errors
-   Pipeline includes preprocessing and model in one object
-   Optimized for deployment on Hugging Face

------------------------------------------------------------------------

## Live Demo

[Try the App](https://huggingface.co/spaces/aKamel12/ford-pre)

## Demo

![Demo](assets/demo.gif)