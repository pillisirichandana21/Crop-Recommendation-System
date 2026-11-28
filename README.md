## 🌱 Crop Recommendation System

## Project Overview
The Crop Recommendation System is a Machine Learning-based project that recommends suitable crops based on soil nutrients and environmental conditions.

## Problem Statement
Farmers sometimes find it difficult to select suitable crops based on soil and weather conditions. This project helps suggest suitable crops using machine learning.

## Objectives
- Recommend suitable crops.
- Analyze soil nutrients.
- Consider temperature and humidity.
- Provide quick crop predictions.

## Technologies Used
- Python
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- Streamlit
- Google Colab

## Input Parameters
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

## Project Files
- `Week1_Crop_Recommendation_py.ipynb` – Model development notebook.
- `app.py` – Streamlit application.
- `crop_model (2).pkl` – Trained machine learning model.
- `crop_columns.pkl` – Feature column information.
- `requirements.txt` – Required Python libraries.

## How to Run

1. Install the required libraries:

   `pip install -r requirements.txt`

2. Run the application:

   `streamlit run app.py`

## Project Screenshot

![Crop Recommendation System](Screenshot%20%2834%29.png)

## Expected Output
The application predicts a suitable crop based on the provided input values.

## Conclusion
This project demonstrates how machine learning can help in crop selection using soil and environmental data.
