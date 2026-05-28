# Placement Predictor ML Project

A beginner Machine Learning web application that predicts whether a student may get placed based on:

* IQ
* CGPA

This is a dummy/learning project created to understand the complete Machine Learning Development Life Cycle (MLDLC), including:

* Data preprocessing
* Model training
* Model evaluation
* Model serialization
* Web app deployment

The project uses a Logistic Regression model trained using Scikit-learn and deployed using Streamlit.

---

# Project Demo

The web app takes:

* IQ score
* CGPA

and predicts:

* Placement Will Happen
* Placement Will NOT Happen

---

# Purpose of This Project

This is a toy Machine Learning project built to understand the Machine Learning Development Life Cycle (MLDLC).

The main goal of this project is educational learning and experimentation, including:

* Data preprocessing
* Feature scaling
* Logistic Regression
* Model training and evaluation
* Model serialization using Pickle
* Building ML web apps using Streamlit
* End-to-end ML workflow understanding

This project is not intended for real-world placement prediction use cases.


---

# Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

# Machine Learning Model

* Algorithm: Logistic Regression
* Problem Type: Binary Classification
* Features Used:

  * IQ
  * CGPA

---

# Project Structure

```bash
placement-project-logistic-regression/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── placement.csv
├── requirements.txt
├── runtime.txt
├── .gitignore
└── README.md
```

---

# Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit app:

```bash
streamlit run app.py
```

---

# Future Improvements

* Add more student features
* Use larger datasets
* Try advanced ML models
* Improve UI/UX
* Deploy using Docker and Cloud Platforms
* Add model evaluation metrics visualization
