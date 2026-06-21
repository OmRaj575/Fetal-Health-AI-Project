# Fetal-Health-AI-Project
An AI-powered web application built with Streamlit and Random Forest (96.45% Accuracy) to predict and monitor fetal health status based on medical records.


# 👶 Fetal Health AI Monitor 🩺

## 📌 Project Overview
The **Fetal Health AI Monitor** is a Machine Learning web application designed to assist healthcare professionals in predicting the health status of a fetus during pregnancy. By analyzing Cardiotocogram (CTG) medical data (such as fetal heart rate, uterine contractions, and movements), the AI model classifies the fetal health into three distinct categories:

1. **🟢 Normal:** The fetus is healthy and safe.
2. **🟡 Suspect:** Slight abnormalities detected; needs medical observation.
3. **🔴 Pathological:** High risk; requires immediate medical intervention.

## 🚀 Key Features
* **High Accuracy:** Powered by a robust `Random Forest Classifier` achieving an impressive **96.45% overall accuracy**.
* **Interactive UI:** A user-friendly web interface built using `Streamlit` for real-time predictions.
* **Data-Driven:** Trained on a comprehensive dataset of 2,126 patient records with 21 different medical features.
* **Exploratory Data Analysis (EDA):** Includes detailed visualizations like Correlation Heatmaps and Confusion Matrices.

## 🛠️ Technology Stack
* **Programming Language:** Python 3
* **Machine Learning:** Scikit-Learn (Random Forest)
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Matplotlib, Seaborn
* **Web Framework:** Streamlit
* **Model Deployment:** Pickle, LocalTunnel

## 📂 Repository Structure
* `Fetal_Health_Project.ipynb`: The complete Google Colab notebook containing Data Cleaning, EDA, Model Training, and Evaluation.
* `app.py`: The main Python script that runs the Streamlit web application.
* `fetal_health_rf_model.pkl`: The serialized (trained) Random Forest machine learning model.
* `fetal_health.csv`: The original dataset used for training and testing.

## ⚙️ How to Run Locally
If you want to run this project on your local machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YourUsername/Fetal-Health-AI-Project.git](https://github.com/YourUsername/Fetal-Health-AI-Project.git)

   pip install pandas numpy scikit-learn streamlit

   streamlit run app.py

Developed By
   Om Rajmane - Machine Learning Enthusiast | Data Analyst
