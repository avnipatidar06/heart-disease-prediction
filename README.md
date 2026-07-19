# ❤️ Heart Disease Prediction System

A Machine Learning web application that predicts the likelihood of heart disease using a Logistic Regression model trained on the UCI Heart Disease dataset.

---

## 🚀 Features

- Predicts whether a patient is at risk of heart disease.
- Interactive web interface built with Streamlit.
- Displays prediction confidence.
- Shows prediction probabilities.
- Clean and responsive UI.
- Model information displayed in the sidebar.

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## 📁 Project Structure

```
heart_disease_prediction/
│
├── app.py
├── predict.py
├── train.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── heart_disease_model.pkl
│   ├── feature_names.pkl
│   └── model_info.pkl
│
├── data/
│   └── heart-disease.csv
│
└── notebooks/
```

---

## ▶️ Installation

```bash
git clone <repository-url>

cd heart_disease_prediction

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

---

## 📊 Machine Learning Model

- Algorithm: Logistic Regression
- Accuracy: 88.52%

---

## Live Demo

https://heart-disease-prediction-b8vbug9dwgkjfdgehyd93q.streamlit.app/

## 📸 Screenshots

### Home Page

![Home](screenshots/home.png)

### Input Form

![Input](screenshots/input.png)

### Prediction Result

![Prediction](screenshots/prediction.png)


---

## 👨‍💻 Author

**Avni Patidar**

B.Tech Computer Science Engineering

Machine Learning & AI Enthusiast
