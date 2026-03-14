# Credit Card Fraud Detection

## Project Overview

Credit card fraud detection is a critical problem in the financial industry. Fraudulent transactions are rare compared to legitimate transactions, making the dataset highly imbalanced and difficult for machine learning models to learn.

This project builds a machine learning system capable of identifying fraudulent transactions using multiple classification algorithms. The project focuses on handling class imbalance and evaluating models using appropriate performance metrics.

---

## Objectives

The main objectives of this project are:

* Detect fraudulent credit card transactions using machine learning.
* Handle imbalanced datasets using resampling techniques.
* Compare multiple machine learning algorithms.
* Evaluate models using appropriate fraud detection metrics.

---

## Dataset

The dataset used in this project is the **European Cardholders Credit Card Fraud Dataset** available on Kaggle.

Dataset Link:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

### Dataset Characteristics

* Total Transactions: **284,807**
* Fraudulent Transactions: **492**
* Legitimate Transactions: **284,315**
* Features: **31**

### Dataset Features

| Feature  | Description                                             |
| -------- | ------------------------------------------------------- |
| Time     | Seconds elapsed between transactions                    |
| V1 – V28 | Principal Component Analysis (PCA) transformed features |
| Amount   | Transaction amount                                      |
| Class    | Target variable (0 = Legitimate, 1 = Fraud)             |

The dataset is highly imbalanced, with fraud transactions representing only **0.172% of the total data**.

---

## Project Workflow

The complete workflow of this project includes the following steps:

1. Data Loading
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Scaling
5. Handling Imbalanced Dataset using SMOTE
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Performance Comparison

---

## Data Preprocessing

The following preprocessing steps were applied:

* Scaling the **Amount** feature using StandardScaler.
* Separating features and target variable.
* Splitting the dataset into **training and testing sets**.
* Handling class imbalance using **SMOTE (Synthetic Minority Oversampling Technique)**.

---

## Machine Learning Models Implemented

The following models were implemented and compared:

### Logistic Regression

A baseline linear model used for binary classification.

### Random Forest

An ensemble learning method that builds multiple decision trees and combines their predictions.

### Gradient Boosting

A boosting algorithm that sequentially builds models to reduce prediction errors.

### XGBoost

An optimized gradient boosting algorithm that is highly efficient and widely used in real-world machine learning applications.

---

## Model Evaluation Metrics

Because the dataset is highly imbalanced, accuracy alone is not sufficient. The following evaluation metrics were used:

* **Precision**
* **Recall**
* **F1-score**
* **ROC-AUC Score**
* **Confusion Matrix**

### Metric Explanation

| Metric    | Meaning                                                 |
| --------- | ------------------------------------------------------- |
| Precision | Percentage of predicted frauds that were actually fraud |
| Recall    | Percentage of actual frauds correctly detected          |
| F1-score  | Harmonic mean of precision and recall                   |
| ROC-AUC   | Ability of the model to distinguish between classes     |

---

## Results

The models were evaluated and compared based on fraud detection performance.

| Model               | Accuracy | ROC-AUC   |
| ------------------- | -------- | --------- |
| Logistic Regression | ~98%     | ~0.94     |
| Random Forest       | ~100%    | ~0.98     |
| Gradient Boosting   | ~99%     | ~0.97     |
| XGBoost             | ~99%     | **0.988** |

### Best Performing Model

The **XGBoost model** achieved the best performance with a **ROC-AUC score of 0.988**, indicating excellent ability to distinguish fraudulent and legitimate transactions.

---

## Project Structure

credit-card-fraud-detection
│
├── data
│   └── creditcard.csv
│
├── notebooks
│   └── fraud_detection.ipynb
│
├── src
│   ├── preprocess.py
│   ├── model.py
│   └── evaluate.py
│
├── README.md
└── requirements.txt

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/credit-card-fraud-detection.git
```

Navigate to the project folder:

```bash
cd credit-card-fraud-detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the Jupyter notebook to execute the full pipeline:

```bash
notebooks/fraud_detection.ipynb
```

The notebook includes:

* Data preprocessing
* SMOTE implementation
* Model training
* Model evaluation
* Visualization

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Imbalanced-learn
* XGBoost
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## Key Learning Outcomes

Through this project, the following concepts were explored:

* Handling imbalanced datasets
* Feature preprocessing and scaling
* Training multiple machine learning models
* Model evaluation using fraud detection metrics
* Comparing model performance

---

## Future Improvements

Possible future improvements include:

* Hyperparameter tuning
* Feature importance analysis
* Real-time fraud detection pipeline
* Deployment using an API


