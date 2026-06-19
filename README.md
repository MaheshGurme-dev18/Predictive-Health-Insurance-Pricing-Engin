# 🏥 Predictive Health Insurance Pricing Engine

## 📌 Project Overview

Health insurance companies use customer demographics, lifestyle factors, and medical information to estimate insurance premiums. Accurate premium prediction helps insurers assess risk, offer fair pricing, and improve customer satisfaction.

This project develops a **Machine Learning-based Predictive Health Insurance Pricing Engine** that estimates an individual's health insurance charges based on personal, medical, and lifestyle features. The project follows a complete machine learning workflow, including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, evaluation, and model deployment preparation.

---

# 🎯 Problem Statement

Develop a machine learning regression model that accurately predicts a customer's health insurance premium based on demographic, health, and lifestyle information.

---

# 🎯 Business Objectives

- Predict health insurance premiums accurately
- Improve risk assessment
- Enable personalized pricing
- Reduce manual underwriting efforts
- Support data-driven insurance decisions
- Enhance customer experience
- Optimize pricing strategies

---

# 📊 Dataset

The dataset contains customer demographic and health-related information.

### Example Features

| Feature | Description |
|----------|-------------|
| Age | Customer age |
| Gender | Male/Female |
| BMI | Body Mass Index |
| Children | Number of dependents |
| Smoker | Smoking status |
| Region | Residential region |
| Medical History | Existing medical conditions (if available) |
| Annual Income | Customer income (optional) |
| Exercise Frequency | Weekly exercise (optional) |
| Charges | Target Variable (Insurance Premium) |

---

# 🎯 Target Variable

| Feature | Description |
|----------|-------------|
| Charges | Annual Health Insurance Premium |

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Joblib
- Jupyter Notebook

---

# 📚 Libraries Used

```python
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import joblib
```

---

# 📂 Project Structure

```
Predictive-Health-Insurance-Pricing-Engine/
│
├── data/
│      └── insurance.csv
│
├── notebooks/
│      └── Health_Insurance_Pricing.ipynb
│
├── models/
│      └── insurance_pricing_model.pkl
│
├── src/
│      ├── preprocessing.py
│      ├── train.py
│      ├── predict.py
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

---

# 🔍 Exploratory Data Analysis (EDA)

Performed analyses include:

- Dataset Overview
- Missing Value Analysis
- Duplicate Detection
- Statistical Summary
- Premium Distribution
- Age Distribution
- BMI Analysis
- Smoking Analysis
- Regional Analysis
- Correlation Matrix
- Heatmap
- Box Plot
- Pair Plot
- Scatter Plot

---

# 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Handling Missing Values
- Removing Duplicates
- Encoding Categorical Variables
- Feature Scaling
- Train-Test Split
- Feature Selection
- Pipeline Creation

---

# ⚙️ Feature Engineering

Feature engineering includes:

- One-Hot Encoding
- Standard Scaling
- BMI Categories
- Age Groups
- Lifestyle Risk Features
- Medical Risk Indicators

---

# 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- XGBoost Regressor (Optional)
- LightGBM Regressor (Optional)

The best-performing model was selected using regression metrics.

---

# 📈 Model Evaluation

Regression metrics used:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

---

# 🔄 Project Workflow

```
Insurance Dataset
        │
        ▼
Data Cleaning
        │
        ▼
EDA
        │
        ▼
Feature Engineering
        │
        ▼
Encoding
        │
        ▼
Scaling
        │
        ▼
Train-Test Split
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Model Saving
        │
        ▼
Insurance Premium Prediction
```

---

# 💾 Model Saving

The trained model is saved using Joblib.

```python
joblib.dump(model, "insurance_pricing_model.pkl")
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Predictive-Health-Insurance-Pricing-Engine.git
```

Navigate to the project directory

```bash
cd Predictive-Health-Insurance-Pricing-Engine
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

# 📦 Requirements

```
pandas
numpy
matplotlib
seaborn
plotly
scikit-learn
joblib
```

---

# 📸 Example Prediction

### Customer Information

```
Age: 45

Gender: Male

BMI: 31.2

Children: 2

Smoker: Yes

Region: Southeast
```

### Prediction

```
Predicted Annual Insurance Premium

₹ 42,850
```

---

# 📊 Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Regression Modeling
- Feature Encoding
- Feature Scaling
- Pipeline Development
- Model Evaluation
- Insurance Analytics
- Python Programming
- Data Visualization
- Model Serialization

---

# 💼 Business Impact

This project helps insurance companies:

- Automate premium estimation
- Improve underwriting efficiency
- Assess customer risk accurately
- Offer personalized insurance pricing
- Reduce pricing inconsistencies
- Support strategic business decisions

---

# 🔮 Future Improvements

- Hyperparameter Tuning
- Explainable AI (SHAP/LIME)
- Real-Time Premium Prediction API
- Streamlit Dashboard
- Flask/FastAPI Deployment
- Docker Containerization
- Cloud Deployment (AWS, Azure, GCP)
- CI/CD Pipeline
- MLOps Integration
- Integration with Electronic Health Records (EHR)

---

# 📖 Learning Outcomes

Through this project, I learned:

- Building end-to-end regression pipelines.
- Performing exploratory data analysis on insurance datasets.
- Engineering features from demographic and health-related data.
- Comparing regression models using MAE, MSE, RMSE, and R² Score.
- Building reusable preprocessing pipelines.
- Saving and deploying trained machine learning models.

---

# 👨‍💻 Author

**Mahesh Gurme**

### Skills

- Data Science
- Machine Learning
- Python
- SQL
- Power BI
- Insurance Analytics
- Business Analytics
- Artificial Intelligence

---

# ⭐ If you found this project useful, consider giving it a star on GitHub!
