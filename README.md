# 💰 Salary Prediction using Random Forest Regression

A simple Machine Learning web application that predicts employee salaries based on **Education Level**, **Job Title**, and **Years of Experience** using **Random Forest Regression** and **Streamlit**.

---

## 🚀 Features

* Predicts employee salary from professional information.
* Uses Random Forest Regression for salary prediction.
* One-Hot Encoding for categorical features.
* Standard Scaling for numerical features.
* Interactive Streamlit web interface.
* Data cleaning and preprocessing pipeline.
* Model evaluation using R² Score and Mean Absolute Error (MAE).

---

## 🛠️ Tech Stack

* Python
* NumPy
* Pandas
* Matplotlib
* Scikit-Learn
* Streamlit
* Pickle

---

## 📂 Project Structure

```text
Salary-Prediction/
│
├── app.py               # Streamlit web application
├── src.ipynb            # Model training notebook
├── Salary Data.csv      # Dataset
├── model.pkl            # Trained Random Forest model
├── preprocessor.pkl     # Saved preprocessing pipeline
├── requirements.txt     # Project dependencies
└── README.md
```

---

## 📊 Model Training Pipeline

1. Load the salary dataset.
2. Check for missing values.
3. Remove rows containing null values.
4. Drop unnecessary columns:

   * Age
   * Gender
5. Split the dataset into training and testing sets.
6. Apply preprocessing:

   * One-Hot Encoding:

     * Education Level
     * Job Title
   * Standard Scaling:

     * Years of Experience
7. Train a Random Forest Regressor.
8. Save the trained model and preprocessing pipeline using Pickle.
9. Build a Streamlit interface for salary prediction.

---

## 🤖 Model

```python
RandomForestRegressor(
    n_estimators=200,
    random_state=42
)
```

---

## 📈 Model Performance

### R² Score

```text
0.8483
```

### Mean Absolute Error (MAE)

```text
10795.50
```

The model explains approximately **84.83% of the variance** in salary data and achieves an average prediction error of around **₹10,796**.

---

## 🎯 Input Features

* Education Level
* Job Title
* Years of Experience

---

## 📤 Output

* Predicted Salary

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Salary-Prediction.git
cd Salary-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 💻 Usage

1. Open the Streamlit application in your browser.
2. Select an Education Level.
3. Select a Job Title.
4. Enter Years of Experience.
5. Click the **Predict Salary** button.
6. View the predicted salary.

---

## 📷 Example

### Input

```text
Education Level: Master's Degree
Job Title: Data Scientist
Years of Experience: 5
```

### Output

```text
Predicted Salary: ₹92,000
```

---


© 2026 Kunal Singh
